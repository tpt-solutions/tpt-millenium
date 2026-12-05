"""
Problem registry for TPT Millennium.

The GUI builds its problem tabs from this registry instead of hard-coded
imports. Built-in problems are listed in ``BUILTIN_PROBLEMS``. Third-party
packages can add problems by declaring an entry point in the
``tpt_millennium.problems`` group, for example in their ``pyproject.toml``::

    [project.entry-points."tpt_millennium.problems"]
    my_problem = "my_package.tpt:PROBLEM"

where ``PROBLEM`` is a ``ProblemSpec`` instance. A failing third-party entry
point is logged and skipped so it cannot stop the application from starting.
"""

import importlib
import sys
from dataclasses import dataclass
from importlib.metadata import entry_points
from typing import List

ENTRY_POINT_GROUP = "tpt_millennium.problems"

# Status badges shown on the problem tabs (R27):
#   verified     - checked against known results by tests
#   heuristic    - numerical search or estimate; not a proof
#   illustrative - simplified model or demonstration only
STATUS_LEVELS = ("verified", "heuristic", "illustrative")


@dataclass(frozen=True)
class ProblemSpec:
    """Describes one problem tab.

    Attributes:
        key: Stable identifier (used in configuration and tests).
        title: Tab title shown in the GUI.
        widget_path: Location of the QWidget class, as ``"module:ClassName"``.
        status: One of ``STATUS_LEVELS``, shown as a badge on the tab.
    """

    key: str
    title: str
    widget_path: str
    status: str = "heuristic"

    def __post_init__(self):
        if self.status not in STATUS_LEVELS:
            raise ValueError(
                f"status must be one of {STATUS_LEVELS}, got {self.status!r}"
            )

    def load_widget_class(self):
        """Import and return the widget class named by ``widget_path``."""
        module_name, _, class_name = self.widget_path.partition(":")
        if not module_name or not class_name:
            raise ValueError(
                f"Invalid widget path for {self.key!r}: {self.widget_path!r}"
            )
        module = importlib.import_module(module_name)
        return getattr(module, class_name)


BUILTIN_PROBLEMS = (
    ProblemSpec(
        "riemann",
        "Riemann Hypothesis",
        "problems.riemann_zeros:RiemannZerosWidget",
        "heuristic",
    ),
    ProblemSpec(
        "bsd",
        "Birch-Swinnerton-Dyer",
        "problems.bsd_conjecture:BSDConjectureWidget",
        "heuristic",
    ),
    ProblemSpec(
        "waring",
        "Waring's Problem",
        "problems.waring_problem:WaringProblemWidget",
        "verified",
    ),
    ProblemSpec("p_vs_np", "P vs NP", "problems.p_vs_np:PvsNPWidget", "illustrative"),
    ProblemSpec(
        "yang_mills",
        "Yang-Mills Mass Gap",
        "problems.yang_mills:YangMillsWidget",
        "illustrative",
    ),
    ProblemSpec(
        "navier_stokes",
        "Navier-Stokes Equations",
        "problems.navier_stokes:NavierStokesWidget",
        "illustrative",
    ),
    ProblemSpec(
        "hodge",
        "Hodge Conjecture",
        "problems.hodge_conjecture:HodgeConjectureWidget",
        "illustrative",
    ),
    ProblemSpec(
        "hilbert_16th",
        "Hilbert's 16th Problem",
        "problems.hilbert_16th:Hilbert16thWidget",
        "heuristic",
    ),
    ProblemSpec(
        "smale",
        "Smale's Problems",
        "problems.smale_problems:SmaleProblemsWidget",
        "heuristic",
    ),
    ProblemSpec(
        "landau",
        "Landau's Problems",
        "problems.landau_problems:LandauProblemsWidget",
        "verified",
    ),
    ProblemSpec(
        "karamata",
        "Karamata's Problems",
        "problems.karamata_problems:KaramataProblemsWidget",
        "heuristic",
    ),
)


def _discover_entry_point_problems() -> List[ProblemSpec]:
    """Load ProblemSpec objects from installed entry points, skipping broken ones."""
    specs: List[ProblemSpec] = []
    try:
        found = entry_points(group=ENTRY_POINT_GROUP)
    except TypeError:  # Python < 3.10 returns a dict keyed by group
        found = entry_points().get(ENTRY_POINT_GROUP, [])
    for ep in found:
        try:
            spec = ep.load()
        except Exception as exc:  # pragma: no cover - depends on third-party packages
            print(f"Skipping problem plugin {ep.name!r}: {exc}", file=sys.stderr)
            continue
        if isinstance(spec, ProblemSpec):
            specs.append(spec)
        else:
            print(
                f"Skipping problem plugin {ep.name!r}: not a ProblemSpec",
                file=sys.stderr,
            )
    return specs


def get_problem_specs(include_entry_points: bool = True) -> List[ProblemSpec]:
    """Return built-in problems followed by any entry-point problems.

    Duplicate keys are dropped; the first definition (built-in wins) is kept.
    """
    specs = list(BUILTIN_PROBLEMS)
    if include_entry_points:
        specs.extend(_discover_entry_point_problems())

    unique: List[ProblemSpec] = []
    seen = set()
    for spec in specs:
        if spec.key in seen:
            continue
        seen.add(spec.key)
        unique.append(spec)
    return unique
