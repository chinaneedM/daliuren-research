"""Frozen Windows entry. No console required; self-test writes explicit result."""
import argparse
from pathlib import Path
import traceback
from daliuren.desktop import main
from daliuren.solar_months import bundled_solar_terms
from scripts.smoke_desktop import run


def launch():
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", type=Path)
    args = parser.parse_args()
    if args.self_test is None:
        main()
        return 0
    try:
        if len(bundled_solar_terms().terms) != 96:
            raise ValueError("Missing or incomplete bundled solar term table")
        run()
    except Exception:
        args.self_test.write_text(traceback.format_exc(), encoding="utf-8")
        return 1
    args.self_test.write_text("DLR_FROZEN_SELF_TEST_OK\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(launch())
