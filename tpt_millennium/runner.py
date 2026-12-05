"""
Headless computation runner shared by the CLI, the bundles and the tests.

Runs a problem's computation thread synchronously (no GUI, no event loop) and
returns the result text with run metadata.
"""

import hashlib
import re
from datetime import datetime

from PyQt6.QtCore import QCoreApplication

from tpt_millennium.problems_cli import CLI_PROBLEMS
from version import __version__

# Lines whose content changes between runs (timings) are left out of hashes and diffs.
VOLATILE_LINE = re.compile(r"(?i)\b(time|seconds?|elapsed|duration)\b")
FAILURE_PREFIX = "Computation failed"

_qt_app = None


def _ensure_qt():
    """QThread signals need a Qt core application to be created first."""
    global _qt_app
    if QCoreApplication.instance() is None:
        _qt_app = QCoreApplication([])


def normalise_text(text):
    """Remove volatile lines and trailing spaces so runs can be compared."""
    kept = [
        line.rstrip() for line in text.splitlines() if not VOLATILE_LINE.search(line)
    ]
    return "\n".join(kept).strip()


def sha256_of(text):
    return hashlib.sha256(normalise_text(text).encode("utf-8")).hexdigest()


def run_problem(key, overrides=None):
    """Run one problem headlessly and return a results dict.

    Args:
        key: Key from ``CLI_PROBLEMS`` (for example ``"riemann"``).
        overrides: Parameter values as strings or typed values. Missing names use defaults.

    Raises:
        KeyError: Unknown problem key or parameter name.
        ValueError: A parameter value cannot be parsed.
    """
    if key not in CLI_PROBLEMS:
        raise KeyError(f"unknown problem {key!r}")
    spec = CLI_PROBLEMS[key]
    params = spec.defaults()
    for name, value in (overrides or {}).items():
        if isinstance(value, str):
            value = spec.parse_value(name, value)
        elif name not in params:
            raise KeyError(name)
        params[name] = value

    _ensure_qt()
    thread = spec.build(params)
    received = []
    thread.result_ready.connect(received.append)
    start = datetime.now()
    thread.run()
    elapsed = (datetime.now() - start).total_seconds()

    text = received[-1] if received else ""
    return {
        "problem_key": key,
        "problem": spec.title,
        "parameters": params,
        "precision": params.get("precision", "not specified"),
        "software_version": __version__,
        "timestamp": start.isoformat(timespec="seconds"),
        "elapsed_seconds": round(elapsed, 3),
        "results_text": text,
        "failed": (not text) or text.startswith(FAILURE_PREFIX),
    }
