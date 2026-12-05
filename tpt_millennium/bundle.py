"""
Reproducibility bundles (R23).

A bundle is one JSON file that records a run: the inputs, the package and
Python versions, the precision, the results, and a SHA-256 hash of the
normalised results. ``replay`` re-runs the same inputs and compares the hash,
printing a diff if the output has changed.
"""

import difflib
import importlib.metadata
import json
import platform
import sys
from pathlib import Path

from tpt_millennium.runner import normalise_text, run_problem, sha256_of
from version import __version__

BUNDLE_FORMAT = 1
TRACKED_PACKAGES = [
    "numpy",
    "mpmath",
    "sympy",
    "pandas",
    "matplotlib",
    "reportlab",
    "psutil",
    "PyQt6",
]


def _package_versions():
    versions = {}
    for name in TRACKED_PACKAGES:
        try:
            versions[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            versions[name] = "not installed"
    return versions


def create_bundle(key, overrides=None):
    """Run a problem and return the bundle as a dict."""
    result = run_problem(key, overrides)
    if result["failed"]:
        raise RuntimeError(f"computation failed: {result['results_text'][:200]}")
    return {
        "bundle_format": BUNDLE_FORMAT,
        "software_version": __version__,
        "python_version": sys.version.split()[0],
        "platform": platform.platform(),
        "packages": _package_versions(),
        "problem_key": result["problem_key"],
        "problem": result["problem"],
        "parameters": result["parameters"],
        "precision": result["precision"],
        "timestamp": result["timestamp"],
        "results_text": result["results_text"],
        "results_sha256": sha256_of(result["results_text"]),
    }


def write_bundle(path, bundle):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(bundle, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return path


def read_bundle(path):
    bundle = json.loads(Path(path).read_text(encoding="utf-8"))
    if bundle.get("bundle_format") != BUNDLE_FORMAT:
        raise ValueError(f"unsupported bundle format: {bundle.get('bundle_format')!r}")
    return bundle


def replay_bundle(path):
    """Re-run a bundle and compare results.

    Returns:
        (matches, report) where ``report`` is a short text with any differences.
    """
    bundle = read_bundle(path)
    notes = []
    if bundle.get("software_version") != __version__:
        notes.append(
            f"note: bundle was made with version {bundle.get('software_version')}, "
            f"this is {__version__}"
        )
    current_versions = _package_versions()
    for name, recorded in bundle.get("packages", {}).items():
        if current_versions.get(name) != recorded:
            notes.append(
                f"note: {name} is {current_versions.get(name)}, bundle has {recorded}"
            )

    result = run_problem(bundle["problem_key"], bundle["parameters"])
    if result["failed"]:
        return False, "\n".join(
            notes + ["replay failed: " + result["results_text"][:200]]
        )

    new_hash = sha256_of(result["results_text"])
    if new_hash == bundle["results_sha256"]:
        notes.append(f"match: results hash {new_hash[:16]}... is unchanged")
        return True, "\n".join(notes)

    diff = difflib.unified_diff(
        normalise_text(bundle["results_text"]).splitlines(),
        normalise_text(result["results_text"]).splitlines(),
        fromfile="bundle",
        tofile="replay",
        lineterm="",
    )
    notes.append("MISMATCH: results differ from the bundle")
    notes.extend(diff)
    return False, "\n".join(notes)
