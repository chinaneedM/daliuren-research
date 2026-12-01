"""Approved self-use runtime; same fail-closed checks as the verified candidate."""
import argparse
from pathlib import Path
from scripts.windows_314_candidate_audit import prepare

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--bundle", required=True, type=Path)
    prepare(p.parse_args().bundle, research_build=True)
