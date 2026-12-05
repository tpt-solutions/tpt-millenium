"""Allow ``python -m tpt_millennium ...``."""

import sys

from tpt_millennium.cli import main

if __name__ == "__main__":
    sys.exit(main())
