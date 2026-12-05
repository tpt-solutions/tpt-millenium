"""
Problem table for the command-line interface.

Each entry gives the thread class, typed parameters with quick defaults, and a
factory that builds the thread from parsed parameter values. Defaults are
small so that a run finishes in seconds.
"""

from dataclasses import dataclass, field
from typing import Any, Callable, Dict


@dataclass(frozen=True)
class CliParam:
    name: str
    kind: type  # int, float, str or bool
    default: Any
    help: str = ""


@dataclass(frozen=True)
class CliProblem:
    key: str
    title: str
    params: tuple
    build: Callable[[Dict[str, Any]], Any] = field(compare=False)

    def defaults(self) -> Dict[str, Any]:
        return {p.name: p.default for p in self.params}

    def parse_value(self, name: str, text: str) -> Any:
        param = next((p for p in self.params if p.name == name), None)
        if param is None:
            raise KeyError(name)
        if param.kind is bool:
            lowered = text.strip().lower()
            if lowered in ("1", "true", "yes", "on"):
                return True
            if lowered in ("0", "false", "no", "off"):
                return False
            raise ValueError(f"{name}: expected true or false, got {text!r}")
        return param.kind(text)


def _riemann(p):
    from problems.riemann_zeros import RiemannComputationThread

    return RiemannComputationThread(p["start_height"], p["num_zeros"], p["precision"])


def _bsd(p):
    from problems.bsd_conjecture import BSDComputationThread

    return BSDComputationThread(p["curve_type"], p["start_conductor"], p["num_curves"])


def _waring(p):
    from problems.waring_problem import WaringComputationThread

    return WaringComputationThread(p["k"], p["max_n"], p["check_existing"])


def _p_vs_np(p):
    from problems.p_vs_np import PvsNPComputationThread

    return PvsNPComputationThread(
        p["analysis_type"], p["problem_size"], p["iterations"]
    )


def _yang_mills(p):
    from problems.yang_mills import YangMillsComputationThread

    return YangMillsComputationThread(
        p["lattice_size"], p["beta"], p["num_sweeps"], p["measurements"]
    )


def _navier_stokes(p):
    from problems.navier_stokes import NavierStokesComputationThread

    return NavierStokesComputationThread(
        p["grid_size"],
        p["reynolds_number"],
        p["time_steps"],
        p["viscosity"],
        p["inlet_velocity"],
        use_gpu=p["use_gpu"],
        use_memory_opt=p["use_memory_opt"],
    )


def _hodge(p):
    from problems.hodge_conjecture import HodgeComputationThread

    return HodgeComputationThread(
        p["manifold_dimension"], p["cohomology_degree"], p["num_cycles"], p["precision"]
    )


def _hilbert(p):
    from problems.hilbert_16th import Hilbert16thComputationThread

    return Hilbert16thComputationThread(
        p["polynomial_degree"], p["num_trajectories"], p["time_steps"], p["step_size"]
    )


def _smale(p):
    from problems.smale_problems import SmaleComputationThread

    return SmaleComputationThread(
        p["problem_number"], p["precision"], p["max_iterations"]
    )


def _landau(p):
    from problems.landau_problems import LandauComputationThread

    return LandauComputationThread(p["problem_number"], p["max_value"], p["precision"])


def _karamata(p):
    from problems.karamata_problems import KaramataComputationThread

    return KaramataComputationThread(
        p["problem_number"], p["max_value"], p["precision"]
    )


CLI_PROBLEMS = {
    p.key: p
    for p in (
        CliProblem(
            "riemann",
            "Riemann Hypothesis",
            (
                CliParam("start_height", float, 1000.0, "starting imaginary part"),
                CliParam("num_zeros", int, 2, "number of zeros to check"),
                CliParam("precision", int, 20, "decimal digits"),
            ),
            _riemann,
        ),
        CliProblem(
            "bsd",
            "Birch-Swinnerton-Dyer",
            (
                CliParam("curve_type", str, "General", "General, Rank 0 or Rank 1"),
                CliParam("start_conductor", int, 11, "first conductor"),
                CliParam("num_curves", int, 2, "number of curves"),
            ),
            _bsd,
        ),
        CliProblem(
            "waring",
            "Waring's Problem",
            (
                CliParam("k", int, 3, "power k"),
                CliParam("max_n", int, 50, "largest n tested"),
                CliParam("check_existing", bool, False, "compare with known bounds"),
            ),
            _waring,
        ),
        CliProblem(
            "p_vs_np",
            "P vs NP",
            (
                CliParam("analysis_type", str, "Randomized Testing", "analysis to run"),
                CliParam("problem_size", int, 10, "problem size"),
                CliParam("iterations", int, 10, "iterations"),
            ),
            _p_vs_np,
        ),
        CliProblem(
            "yang_mills",
            "Yang-Mills Mass Gap",
            (
                CliParam("lattice_size", int, 4, "lattice side length"),
                CliParam("beta", float, 5.5, "coupling"),
                CliParam("num_sweeps", int, 2, "Monte Carlo sweeps"),
                CliParam("measurements", int, 2, "measurements"),
            ),
            _yang_mills,
        ),
        CliProblem(
            "navier_stokes",
            "Navier-Stokes Equations",
            (
                CliParam("grid_size", int, 8, "grid points per side"),
                CliParam("reynolds_number", float, 100.0, "Reynolds number"),
                CliParam("time_steps", int, 2, "time steps"),
                CliParam("viscosity", float, 0.01, "viscosity"),
                CliParam("inlet_velocity", float, 1.0, "inlet velocity"),
                CliParam("use_gpu", bool, False, "try GPU acceleration"),
                CliParam("use_memory_opt", bool, False, "memory optimisation"),
            ),
            _navier_stokes,
        ),
        CliProblem(
            "hodge",
            "Hodge Conjecture",
            (
                CliParam("manifold_dimension", int, 3, "manifold dimension"),
                CliParam("cohomology_degree", int, 2, "cohomology degree"),
                CliParam("num_cycles", int, 2, "number of cycles"),
                CliParam("precision", int, 20, "decimal digits"),
            ),
            _hodge,
        ),
        CliProblem(
            "hilbert_16th",
            "Hilbert's 16th Problem",
            (
                CliParam("polynomial_degree", int, 2, "polynomial degree"),
                CliParam("num_trajectories", int, 5, "trajectories"),
                CliParam("time_steps", int, 5, "time steps"),
                CliParam("step_size", float, 0.1, "step size"),
            ),
            _hilbert,
        ),
        CliProblem(
            "smale",
            "Smale's Problems",
            (
                CliParam("problem_number", int, 1, "problem number"),
                CliParam("precision", int, 20, "decimal digits"),
                CliParam("max_iterations", int, 5, "iterations"),
            ),
            _smale,
        ),
        CliProblem(
            "landau",
            "Landau's Problems",
            (
                CliParam("problem_number", int, 1, "problem number"),
                CliParam("max_value", int, 100, "largest value"),
                CliParam("precision", int, 20, "decimal digits"),
            ),
            _landau,
        ),
        CliProblem(
            "karamata",
            "Karamata's Problems",
            (
                CliParam("problem_number", int, 1, "problem number"),
                CliParam("max_value", int, 100, "largest value"),
                CliParam("precision", int, 20, "decimal digits"),
            ),
            _karamata,
        ),
    )
}
