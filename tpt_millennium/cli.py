"""
Command-line interface for TPT Millennium (R22, R25).

Examples (run from the repository root)::

    python -m tpt_millennium list
    python -m tpt_millennium run riemann --param num_zeros=3 --format json
    python -m tpt_millennium run waring --param k=2 --param max_n=100 --format ipynb --output out/waring.ipynb
    python -m tpt_millennium sweep waring --param max_n --values 50,100,200
    python -m tpt_millennium bundle waring --param k=2 --output out/waring.bundle.json
    python -m tpt_millennium replay out/waring.bundle.json

Exit codes: 0 success, 1 replay mismatch, 2 usage or computation error.
"""

import argparse
import json
import sys
import time
from pathlib import Path

from tpt_millennium.bundle import create_bundle, replay_bundle, write_bundle
from tpt_millennium.problems_cli import CLI_PROBLEMS
from tpt_millennium.runner import run_problem
from utils.notebook_export import write_notebook
from version import __version__

EXIT_OK, EXIT_MISMATCH, EXIT_ERROR = 0, 1, 2


def _parse_overrides(problem_key, pairs):
    """Turn ``["name=value", ...]`` into a dict of parsed values."""
    spec = CLI_PROBLEMS[problem_key]
    overrides = {}
    for pair in pairs or []:
        if "=" not in pair:
            raise ValueError(f"--param expects name=value, got {pair!r}")
        name, _, text = pair.partition("=")
        overrides[name.strip()] = spec.parse_value(name.strip(), text)
    return overrides


def _cmd_list(args):
    for key, spec in CLI_PROBLEMS.items():
        print(f"{key}: {spec.title}")
        if args.verbose:
            for param in spec.params:
                print(
                    f"    {param.name} ({param.kind.__name__}, default {param.default!r})"
                    f"  {param.help}"
                )
    return EXIT_OK


def _render(result, fmt):
    if fmt == "text":
        return result["results_text"]
    payload = {
        "metadata": {
            "problem": result["problem"],
            "problem_key": result["problem_key"],
            "timestamp": result["timestamp"],
            "software_version": result["software_version"],
            "precision": result["precision"],
            "elapsed_seconds": result["elapsed_seconds"],
        },
        "parameters": result["parameters"],
        "results": result["results_text"],
    }
    return json.dumps(payload, indent=2, ensure_ascii=False, default=str)


def _cmd_run(args):
    overrides = _parse_overrides(args.problem, args.param)
    result = run_problem(args.problem, overrides)
    if result["failed"]:
        print(result["results_text"], file=sys.stderr)
        return EXIT_ERROR

    if args.format == "ipynb":
        if not args.output:
            print("--format ipynb needs --output", file=sys.stderr)
            return EXIT_ERROR
        write_notebook(
            args.output,
            problem_key=result["problem_key"],
            title=result["problem"],
            parameters=result["parameters"],
            results_text=result["results_text"],
            timestamp=result["timestamp"],
            software_version=result["software_version"],
            precision=result["precision"],
        )
        print(f"Notebook written: {args.output}")
        return EXIT_OK

    text = _render(result, args.format)
    if args.output:
        Path(args.output).parent.mkdir(parents=True, exist_ok=True)
        Path(args.output).write_text(text + "\n", encoding="utf-8")
        print(f"Written: {args.output}")
    else:
        print(text)
    return EXIT_OK


def _cmd_sweep(args):
    """Run one parameter over a list of values and report timings (R25)."""
    from utils.progress_estimator import format_progress_message

    values = [v.strip() for v in args.values.split(",") if v.strip()]
    if not values:
        print("--values needs at least one value", file=sys.stderr)
        return EXIT_ERROR
    base = _parse_overrides(args.problem, args.param_set)

    records = []
    started = time.time()
    for index, value in enumerate(values, start=1):
        overrides = dict(base)
        overrides[args.param] = CLI_PROBLEMS[args.problem].parse_value(
            args.param, value
        )
        result = run_problem(args.problem, overrides)
        records.append(
            {
                "value": value,
                "elapsed_seconds": result["elapsed_seconds"],
                "failed": result["failed"],
                "summary": (result["results_text"].splitlines() or [""])[0],
            }
        )
        print(
            format_progress_message(index, len(values), time.time() - started),
            file=sys.stderr,
        )

    if args.format == "json":
        text = json.dumps(
            {"problem_key": args.problem, "parameter": args.param, "runs": records},
            indent=2,
            ensure_ascii=False,
        )
    else:
        lines = [f"{'value':>12}  {'seconds':>10}  status  summary"]
        for rec in records:
            status = "failed" if rec["failed"] else "ok"
            lines.append(
                f"{rec['value']:>12}  {rec['elapsed_seconds']:>10.3f}  {status:<6}  {rec['summary']}"
            )
        text = "\n".join(lines)
    print(text)
    return EXIT_ERROR if any(r["failed"] for r in records) else EXIT_OK


def _cmd_bundle(args):
    overrides = _parse_overrides(args.problem, args.param)
    try:
        bundle = create_bundle(args.problem, overrides)
    except RuntimeError as exc:
        print(str(exc), file=sys.stderr)
        return EXIT_ERROR
    path = write_bundle(args.output, bundle)
    print(
        f"Bundle written: {path}  (results sha256 {bundle['results_sha256'][:16]}...)"
    )
    return EXIT_OK


def _cmd_replay(args):
    matches, report = replay_bundle(args.bundle)
    print(report)
    return EXIT_OK if matches else EXIT_MISMATCH


def build_parser():
    parser = argparse.ArgumentParser(
        prog="python -m tpt_millennium",
        description=f"TPT Millennium {__version__} command-line interface",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list", help="list problems and their parameters")
    p_list.add_argument("-v", "--verbose", action="store_true", help="show parameters")
    p_list.set_defaults(func=_cmd_list)

    p_run = sub.add_parser("run", help="run one problem headlessly")
    p_run.add_argument("problem", choices=sorted(CLI_PROBLEMS))
    p_run.add_argument(
        "--param",
        action="append",
        metavar="NAME=VALUE",
        help="set a parameter (repeatable)",
    )
    p_run.add_argument("--format", choices=["text", "json", "ipynb"], default="text")
    p_run.add_argument("--output", help="write to this file instead of stdout")
    p_run.set_defaults(func=_cmd_run)

    p_sweep = sub.add_parser("sweep", help="run one parameter over several values")
    p_sweep.add_argument("problem", choices=sorted(CLI_PROBLEMS))
    p_sweep.add_argument(
        "--param", required=True, metavar="NAME", help="parameter to vary"
    )
    p_sweep.add_argument("--values", required=True, help="comma-separated values")
    p_sweep.add_argument(
        "--set",
        dest="param_set",
        action="append",
        metavar="NAME=VALUE",
        help="fix another parameter (repeatable)",
    )
    p_sweep.add_argument("--format", choices=["table", "json"], default="table")
    p_sweep.set_defaults(func=_cmd_sweep)

    p_bundle = sub.add_parser("bundle", help="run and save a reproducibility bundle")
    p_bundle.add_argument("problem", choices=sorted(CLI_PROBLEMS))
    p_bundle.add_argument("--param", action="append", metavar="NAME=VALUE")
    p_bundle.add_argument("--output", required=True, help="bundle file to write (JSON)")
    p_bundle.set_defaults(func=_cmd_bundle)

    p_replay = sub.add_parser("replay", help="re-run a bundle and compare the results")
    p_replay.add_argument("bundle", help="bundle file to replay")
    p_replay.set_defaults(func=_cmd_replay)
    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except (KeyError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_ERROR
    except FileNotFoundError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return EXIT_ERROR
