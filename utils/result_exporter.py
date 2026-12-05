"""
Result Exporter for TPT Millennium.
Exports computational results in various formats suitable for academic publication.
"""

import csv
import json
import os
from datetime import datetime
from pathlib import Path

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from version import __version__

SOFTWARE_LABEL = f"TPT Millennium v{__version__}"

# Keys that describe the run itself rather than being input parameters.
RESERVED_KEYS = {
    "parameters",
    "results_text",
    "problem",
    "timestamp",
    "software",
    "software_version",
    "precision",
}


class ResultExporter:
    """Handles exporting computational results in multiple formats."""

    def __init__(self):
        self.export_dir = Path("exports")
        self.export_dir.mkdir(exist_ok=True)

    def export_results(self, results_data, problem_name):
        """Export results in multiple formats."""
        if not results_data:
            return False

        data = self._normalise(results_data)

        # Create timestamped filename base
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_name = problem_name.replace(" ", "_").replace("'", "")
        base_name = f"{safe_name}_{timestamp}"

        try:
            # Export in standard formats
            self._export_json(data, base_name)
            self._export_csv(data, base_name)
            self._export_pdf(data, base_name, problem_name)
            self._export_latex(data, base_name, problem_name)

            # Export in problem-specific formats
            self._export_problem_specific(data, base_name, problem_name)

            return True
        except Exception as e:
            print(f"Export error: {e}")
            return False

    @staticmethod
    def _normalise(results_data):
        """Return one consistent view of a results dict for every export format.

        Parameters may come as a nested ``parameters`` dict (the GUI does this)
        or as flat keys. Every export carries the same run metadata: timestamp,
        software version and precision setting (12.15).
        """
        params = {}
        nested = results_data.get("parameters")
        if isinstance(nested, dict):
            params.update(nested)
        for key, value in results_data.items():
            if key not in RESERVED_KEYS:
                params.setdefault(key, value)

        data = {
            "problem": results_data.get("problem", ""),
            "timestamp": results_data.get("timestamp")
            or datetime.now().isoformat(timespec="seconds"),
            "software": SOFTWARE_LABEL,
            "software_version": __version__,
            "precision": params.get("precision", "not specified"),
            "results_text": results_data.get("results_text", ""),
            "parameters": params,
        }
        # Flat copies keep the problem-specific exporters working.
        for key, value in params.items():
            data.setdefault(key, value)
        return data

    def _export_json(self, data, base_name):
        """Export results as JSON."""
        filename = self.export_dir / f"{base_name}.json"

        json_data = {
            "metadata": {
                "problem": data["problem"],
                "timestamp": data["timestamp"],
                "export_format": "JSON",
                "software": data["software"],
                "software_version": data["software_version"],
                "precision": data["precision"],
            },
            "parameters": data["parameters"],
            "results": data["results_text"],
        }

        with open(filename, "w", encoding="utf-8") as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False, default=str)

    def _export_csv(self, data, base_name):
        """Export results as CSV.

        Every row carries problem, timestamp, software_version and precision, so
        each row is self-describing. Input parameters come first, then any
        "key: value" lines from the results text.
        """
        filename = self.export_dir / f"{base_name}.csv"
        columns = [
            "parameter",
            "value",
            "problem",
            "timestamp",
            "software_version",
            "precision",
        ]

        def make_row(name, value):
            return {
                "parameter": name,
                "value": value,
                "problem": data["problem"],
                "timestamp": data["timestamp"],
                "software_version": data["software_version"],
                "precision": data["precision"],
            }

        rows = [make_row(key, value) for key, value in data["parameters"].items()]

        for line in data["results_text"].strip().split("\n"):
            if (
                line.strip()
                and not line.startswith("Starting")
                and not line.startswith("Computation")
            ):
                if ":" in line:
                    key, value = line.split(":", 1)
                    rows.append(make_row(f"result: {key.strip()}", value.strip()))

        if not rows:
            rows.append(make_row("results", data["results_text"]))

        pd.DataFrame(rows, columns=columns).to_csv(
            filename, index=False, encoding="utf-8"
        )

    def _export_pdf(self, data, base_name, problem_name):
        """Export results as PDF report."""
        filename = self.export_dir / f"{base_name}.pdf"

        # Uncompressed streams keep the report text readable by plain tools and tests.
        doc = SimpleDocTemplate(str(filename), pagesize=letter, pageCompression=0)
        styles = getSampleStyleSheet()

        # Custom styles
        title_style = ParagraphStyle(
            "CustomTitle",
            parent=styles["Heading1"],
            fontSize=16,
            spaceAfter=30,
        )

        subtitle_style = ParagraphStyle(
            "CustomSubtitle",
            parent=styles["Heading2"],
            fontSize=14,
            spaceAfter=20,
        )

        story = []

        # Title
        story.append(Paragraph(f"Computational Results: {problem_name}", title_style))
        story.append(Spacer(1, 12))

        # Metadata
        story.append(Paragraph("Report Information", subtitle_style))
        metadata = [
            ["Generated", data.get("timestamp", "")],
            ["Software", SOFTWARE_LABEL],
            ["Software version", data["software_version"]],
            ["Precision", str(data["precision"])],
            ["Problem", data.get("problem", "")],
        ]

        metadata_table = Table(metadata, colWidths=[100, 300])
        metadata_table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),
                    ("TEXTCOLOR", (0, 0), (0, -1), colors.black),
                    ("ALIGN", (0, 0), (-1, -1), "LEFT"),
                    ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
                    ("FONTSIZE", (0, 0), (-1, -1), 10),
                    ("GRID", (0, 0), (-1, -1), 1, colors.black),
                ]
            )
        )
        story.append(metadata_table)
        story.append(Spacer(1, 20))

        # Parameters
        story.append(Paragraph("Computation Parameters", subtitle_style))
        params_data = []
        for key, value in data["parameters"].items():
            params_data.append([key.replace("_", " ").title(), str(value)])

        if params_data:
            params_table = Table(params_data, colWidths=[150, 250])
            params_table.setStyle(
                TableStyle(
                    [
                        ("BACKGROUND", (0, 0), (0, -1), colors.lightblue),
                        ("TEXTCOLOR", (0, 0), (0, -1), colors.black),
                        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
                        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
                        ("FONTSIZE", (0, 0), (-1, -1), 10),
                        ("GRID", (0, 0), (-1, -1), 1, colors.black),
                    ]
                )
            )
            story.append(params_table)
            story.append(Spacer(1, 20))

        # Results
        story.append(Paragraph("Computational Results", subtitle_style))
        results_text = data.get("results_text", "")
        result_paragraph = Paragraph(
            results_text.replace("\n", "<br/>"), styles["Normal"]
        )
        story.append(result_paragraph)

        doc.build(story)

    def _export_latex(self, data, base_name, problem_name):
        """Export results as LaTeX document."""
        filename = self.export_dir / f"{base_name}.tex"

        latex_content = self._generate_latex_content(data, problem_name)

        with open(filename, "w", encoding="utf-8") as f:
            f.write(latex_content)

    def _generate_latex_content(self, data, problem_name):
        """Generate LaTeX document content."""
        timestamp = data.get("timestamp", "")
        results_text = data.get("results_text", "")

        # Escape special LaTeX characters
        def escape_latex(text):
            return (
                text.replace("&", "\\&")
                .replace("%", "\\%")
                .replace("$", "\\$")
                .replace("#", "\\#")
                .replace("_", "\\_")
                .replace("{", "\\{")
                .replace("}", "\\}")
                .replace("~", "\\textasciitilde{}")
                .replace("^", "\\textasciicircum{}")
            )

        latex = (
            r"""\documentclass[11pt]{article}
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{geometry}
\geometry{margins=1in}
\usepackage{hyperref}
\usepackage{booktabs}

\title{Computational Results: """
            + escape_latex(problem_name)
            + r"""}
\author{"""
            + SOFTWARE_LABEL
            + r"""}
\date{"""
            + timestamp
            + r"""}

\begin{document}

\maketitle

\section{Report Information}

\begin{tabular}{@{}l@{}p{0.7\textwidth}@{}}
\toprule
Generated & """
            + timestamp
            + r""" \\
Software & """
            + SOFTWARE_LABEL
            + r""" \\
Software version & """
            + escape_latex(data["software_version"])
            + r""" \\
Precision & """
            + escape_latex(str(data["precision"]))
            + r""" \\
Problem & """
            + escape_latex(data.get("problem", ""))
            + r""" \\
\bottomrule
\end{tabular}

\section{Computation Parameters}

\begin{tabular}{@{}l@{}p{0.7\textwidth}@{}}
\toprule
Parameter & Value \\
\midrule
"""
        )

        # Add parameters
        for key, value in data["parameters"].items():
            param_name = key.replace("_", " ").title()
            latex += (
                escape_latex(param_name) + " & " + escape_latex(str(value)) + r""" \\
"""
            )

        latex += r"""\bottomrule
\end{tabular}

\section{Computational Results}

\begin{verbatim}
"""

        # Add results text
        latex += results_text

        latex += r"""
\end{verbatim}

\end{document}
"""

        return latex

    def _export_problem_specific(self, data, base_name, problem_name):
        """Export results in problem-specific formats."""
        problem_lower = problem_name.lower()

        if "riemann" in problem_lower:
            self._export_riemann_format(data, base_name)
        elif "bsd" in problem_lower or "birch" in problem_lower:
            self._export_bsd_format(data, base_name)
        elif "waring" in problem_lower:
            self._export_waring_format(data, base_name)
        elif (
            "landau" in problem_lower
            or "goldbach" in problem_lower
            or "twin" in problem_lower
        ):
            self._export_prime_format(data, base_name)
        elif "smale" in problem_lower:
            self._export_smale_format(data, base_name)

    def _export_riemann_format(self, data, base_name):
        """Export Riemann hypothesis results in specialized format."""
        filename = self.export_dir / f"{base_name}_riemann.dat"

        # Extract zero data from results
        results_text = data.get("results_text", "")
        lines = results_text.split("\n")

        zero_data = []
        for line in lines:
            if "Zero" in line and "t ≈" in line:
                try:
                    # Parse lines like: "Zero 1: t ≈ 12345.678900, |ζ(1/2+12345.678900i)| = 2.34e-05"
                    parts = line.split(":")
                    if len(parts) >= 2:
                        zero_info = parts[1].strip()
                        if "t ≈" in zero_info:
                            t_part = zero_info.split("t ≈")[1].split(",")[0].strip()
                            t_value = float(t_part)
                            zero_data.append(f"{t_value:.10f}")
                except (ValueError, IndexError):
                    continue

        # Write specialized Riemann format
        with open(filename, "w", encoding="utf-8") as f:
            f.write("# Riemann Zeta Function Zero Heights\n")
            f.write(f"# Generated: {data.get('timestamp', '')}\n")
            f.write(f"# Start Height: {data.get('start_height', 'N/A')}\n")
            f.write(f"# Precision: {data.get('precision', 'N/A')} digits\n")
            f.write("# Format: t_value (imaginary part of non-trivial zeros)\n")
            f.write("# Data:\n")
            for zero in zero_data:
                f.write(f"{zero}\n")

    def _export_bsd_format(self, data, base_name):
        """Export BSD conjecture results in specialized format."""
        filename = self.export_dir / f"{base_name}_bsd.dat"

        # Extract curve data from results
        results_text = data.get("results_text", "")
        lines = results_text.split("\n")

        curve_data = []
        for line in lines:
            if "Curve" in line and "L(E,1)" in line:
                try:
                    # Parse lines like: "Curve 11: L(E,1) = 0.123456, Analytic rank = 1, BSD: ✓"
                    parts = line.split(":")
                    if len(parts) >= 2:
                        curve_info = parts[1].strip()
                        conductor = parts[0].replace("Curve", "").strip()

                        # Extract L-value and rank
                        l_value = "N/A"
                        rank = "N/A"
                        bsd_status = "N/A"

                        if "L(E,1) =" in curve_info:
                            l_part = (
                                curve_info.split("L(E,1) =")[1].split(",")[0].strip()
                            )
                            l_value = l_part

                        if "Analytic rank =" in curve_info:
                            rank_part = (
                                curve_info.split("Analytic rank =")[1]
                                .split(",")[0]
                                .strip()
                            )
                            rank = rank_part

                        if "BSD:" in curve_info:
                            bsd_part = curve_info.split("BSD:")[1].strip()
                            bsd_status = bsd_part

                        curve_data.append(f"{conductor},{l_value},{rank},{bsd_status}")
                except (ValueError, IndexError):
                    continue

        # Write specialized BSD format
        with open(filename, "w", encoding="utf-8") as f:
            f.write("# BSD Conjecture Test Results\n")
            f.write(f"# Generated: {data.get('timestamp', '')}\n")
            f.write(f"# Curve Type: {data.get('curve_type', 'N/A')}\n")
            f.write(f"# Start Conductor: {data.get('start_conductor', 'N/A')}\n")
            f.write("# Format: conductor,L_value,analytic_rank,BSD_holds\n")
            f.write("# Data:\n")
            for curve in curve_data:
                f.write(f"{curve}\n")

    def _export_waring_format(self, data, base_name):
        """Export Waring's problem results in specialized format."""
        filename = self.export_dir / f"{base_name}_waring.dat"

        # Extract representation data from results
        results_text = data.get("results_text", "")
        lines = results_text.split("\n")

        representation_data = []
        g_value = "N/A"

        for line in lines:
            if "g(" in line and "≤" in line:
                try:
                    # Parse lines like: "Computed g(2) ≤ 4 for n ≤ 100"
                    g_part = line.split("g(")[1].split(")")[0]
                    bound_part = line.split("≤")[1].split("for")[0].strip()
                    g_value = f"g({g_part}) ≤ {bound_part}"
                except (ValueError, IndexError):
                    continue
            elif "=" in line and "^" in line:
                # Parse representation lines like: "5 = 1^2 + 2^2"
                try:
                    if " = " in line:
                        number_part = line.split(" = ")[0].strip()
                        representation_part = line.split(" = ")[1].strip()
                        representation_data.append(
                            f"{number_part},{representation_part}"
                        )
                except (ValueError, IndexError):
                    continue

        # Write specialized Waring format
        with open(filename, "w", encoding="utf-8") as f:
            f.write("# Waring's Problem Representations\n")
            f.write(f"# Generated: {data.get('timestamp', '')}\n")
            f.write(f"# Power k: {data.get('k', 'N/A')}\n")
            f.write(f"# Max n: {data.get('max_n', 'N/A')}\n")
            f.write(f"# Result: {g_value}\n")
            f.write("# Format: number,representation\n")
            f.write("# Data:\n")
            for rep in representation_data:
                f.write(f"{rep}\n")

    def _export_prime_format(self, data, base_name):
        """Export prime-related results in specialized format."""
        filename = self.export_dir / f"{base_name}_primes.dat"

        # Extract prime data from results
        results_text = data.get("results_text", "")
        lines = results_text.split("\n")

        prime_data = []
        twin_data = []

        for line in lines:
            if "Prime" in line and any(char.isdigit() for char in line):
                try:
                    # Extract prime numbers from various formats
                    import re

                    numbers = re.findall(r"\d+", line)
                    for num in numbers:
                        num_int = int(num)
                        if self._is_prime(num_int):
                            prime_data.append(str(num_int))
                except (ValueError, IndexError):
                    continue
            elif "twin" in line.lower() and "(" in line:
                try:
                    # Parse twin prime pairs like: "(3, 5), (5, 7), ..."
                    import re

                    pairs = re.findall(r"\((\d+),\s*(\d+)\)", line)
                    for pair in pairs:
                        twin_data.append(f"{pair[0]},{pair[1]}")
                except (ValueError, IndexError):
                    continue

        # Write specialized prime format
        with open(filename, "w", encoding="utf-8") as f:
            f.write("# Prime Number Data\n")
            f.write(f"# Generated: {data.get('timestamp', '')}\n")
            f.write(f"# Problem: {data.get('problem', 'N/A')}\n")
            f.write(f"# Max Value: {data.get('max_value', 'N/A')}\n")
            f.write("# Prime numbers found:\n")
            for prime in sorted(set(prime_data), key=int):
                f.write(f"{prime}\n")

            if twin_data:
                f.write("\n# Twin prime pairs:\n")
                for twin in twin_data:
                    f.write(f"{twin}\n")

    def _export_smale_format(self, data, base_name):
        """Export Smale's problems results in specialized format."""
        filename = self.export_dir / f"{base_name}_smale.dat"

        # Extract numerical data from results
        results_text = data.get("results_text", "")
        lines = results_text.split("\n")

        numerical_data = []

        for line in lines:
            if any(
                keyword in line.lower()
                for keyword in ["condition", "error", "iteration", "precision"]
            ):
                try:
                    # Extract numerical values
                    import re

                    numbers = re.findall(r"[\d\.\+\-e]+", line)
                    if numbers:
                        numerical_data.append(f"{line.strip()}")
                except (ValueError, IndexError):
                    continue

        # Write specialized Smale format
        with open(filename, "w", encoding="utf-8") as f:
            f.write("# Smale's Problems Computational Data\n")
            f.write(f"# Generated: {data.get('timestamp', '')}\n")
            f.write(f"# Problem Number: {data.get('problem_number', 'N/A')}\n")
            f.write(f"# Precision: {data.get('precision', 'N/A')}\n")
            f.write("# Computational results:\n")
            for data_line in numerical_data:
                f.write(f"{data_line}\n")

    def _is_prime(self, n):
        """Simple primality test for data validation."""
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        for i in range(3, int(n**0.5) + 1, 2):
            if n % i == 0:
                return False
        return True

    def get_export_directory(self):
        """Get the export directory path."""
        return str(self.export_dir)
