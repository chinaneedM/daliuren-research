"""One small display after full, independent checks. Remote CI is checked separately."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from scripts.verify_project_state import ROOT
from scripts.context_review import indicators, load


def audit(head, remote=None):
    def run(*cmd):
        return subprocess.check_output(cmd, cwd=ROOT, stderr=subprocess.PIPE)

    with TemporaryDirectory() as temp:
        paths = [Path(temp) / filename for filename in ("full.json", "compact.json")]
        for i, path in enumerate(paths):
            flags = ["--compact"] if i else []
            raw = run(sys.executable, "scripts/verify_project_state.py", "--resume-head", head, *flags)
            path.write_bytes(raw)
            if remote and json.loads(Path(remote[i]).read_bytes()) != json.loads(raw):
                raise ValueError("remote receipt differs")
        run("node", "scripts/verify_recovery_receipts_r3.mjs", head, *paths)
        data = json.loads(paths[1].read_bytes())
    review = indicators(*load(head), data)
    return {**{key: data[key] for key in (
        "head", "tree", "state_version", "binding_count", "current_session_paths",
        "open_issue_count", "p0", "next_mode", "next_navigation", "next_full_sha256",
        "joint_reading", "assistant_review")},
        "receipts": "LOCAL_AND_SUPPLIED_MATCH" if remote else "LOCAL_REPLAY_ONLY",
        "ci": "CHECK_EXACT_REMOTE_RUNS", "history": "RETAINED_CHECK_RELEVANT_PAGES",
        "review": review}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--head", required=True)
    parser.add_argument("--receipts", nargs=2, metavar=("R2", "R3"))
    args = parser.parse_args()
    try:
        result = audit(args.head, args.receipts)
        output = json.dumps(result, ensure_ascii=False, separators=(",", ":"))
        if len(output) + 1 > 3000:
            raise ValueError("display limit")
        print(output)
        if result["next_navigation"] is None:
            sys.exit("READ_PINNED_NEXT_PAGES")
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
        sys.exit("RECOVERY_UNVERIFIED " + type(exc).__name__ + " | inspect pinned inputs separately")
