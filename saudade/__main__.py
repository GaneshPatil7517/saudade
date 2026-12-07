"""Allow `python -m saudade` execution."""

from saudade.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
