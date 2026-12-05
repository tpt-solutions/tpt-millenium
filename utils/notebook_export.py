"""
Jupyter notebook export for a computation run (R28).

The notebook holds a short header, a code cell that re-runs the problem with
the same parameters through the command-line interface, and the recorded
results as an output cell. Only the standard library is used.
"""

import json
from pathlib import Path


def _source_lines(text):
    """Split text into the line-list form used by the notebook format."""
    lines = text.splitlines(keepends=True)
    return lines if lines else [""]


def build_notebook(
    problem_key, title, parameters, results_text, timestamp, software_version, precision
):
    """Return the notebook as a dict (nbformat 4.5)."""
    header = (
        f"# TPT Millennium: {title}\n\n"
        f"- Recorded: {timestamp}\n"
        f"- Software version: {software_version}\n"
        f"- Precision: {precision}\n"
    )
    params_src = ", ".join(f"{name}={value!r}" for name, value in parameters.items())
    code = (
        "# Re-run this computation with the command-line interface.\n"
        "# Run from the repository root.\n"
        "import subprocess, sys\n"
        "cmd = [sys.executable, '-m', 'tpt_millennium', 'run', "
        f"{problem_key!r}"
        + "".join(
            f", '--param', '{name}={value}'" for name, value in parameters.items()
        )
        + "]\n"
        "print(subprocess.run(cmd, capture_output=True, text=True).stdout)\n"
    )
    if params_src:
        code = f"# Parameters: {params_src}\n" + code

    return {
        "cells": [
            {"cell_type": "markdown", "metadata": {}, "source": _source_lines(header)},
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": _source_lines(code),
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": ["## Recorded results"],
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [
                    {
                        "output_type": "stream",
                        "name": "stdout",
                        "text": _source_lines(results_text),
                    }
                ],
                "source": [],
            },
        ],
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def write_notebook(path, **kwargs):
    """Write a notebook file and return its path."""
    notebook = build_notebook(**kwargs)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(notebook, f, indent=1, ensure_ascii=False)
        f.write("\n")
    return path
