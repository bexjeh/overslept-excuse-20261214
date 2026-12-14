"""Overslept excuse entry: one line, written to the make.fun output dir."""

import os
from pathlib import Path

EXCUSE = "My cat parked her butt on my phone, snoozed nine alarms, then stared like I owed her rent, so I apologized till noon."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
