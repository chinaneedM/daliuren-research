"""Check an in-memory plan at a work boundary. No scheduler, network, or persistent state."""
import argparse
from collections import Counter
import json
import sys

from scripts.review_cycle import bounded, require, unique_keys

# The caller supplies just the finite, authorised work for this request.
STATES = {"ready", "repair", "checking", "accepted", "blocked"}


def label(s):
    return isinstance(s, str) and 0 < len(s.strip()) <= 160 and s.isprintable()


def check(plan):
    """Classify a checkpoint, using explicit dependencies instead of time or quantity."""
    require(isinstance(plan, dict) and {"goal", "tasks"} <= plan.keys() <=
            {"goal", "tasks", "interrupt"}, "expected goal and tasks")
    require(label(plan["goal"]), "state a finite delivery goal")
    tasks = plan["tasks"]
    require(type(tasks) is list and bool(tasks), "supply at least one task")
    states, keys, units = {}, set(), Counter()
    for task in tasks:
        require(isinstance(task, dict) and {"id", "state"} <= task.keys() <=
                {"id", "state", "after", "evidence", "results"}, "invalid task")
        key, state = task["id"], task["state"]
        require(label(key) and key not in states, "task IDs must be distinct")
        require(isinstance(state, str) and state in STATES, "invalid task state")
        after = task.get("after", [])
        # Producer first. This also rejects unknown, cyclic and self dependencies.
        require(isinstance(after, list) and all(label(d) and d in states for d in after)
                and len(set(after)) == len(after), "list prerequisites first")
        if state != "ready":
            require(label(task.get("evidence")), "state needs evidence or a concrete blocker")
        if state not in ("ready", "blocked"):
            require(all(states[d] == "accepted" for d in after), "prerequisite unverified")
        results = task.get("results", [])
        require(isinstance(results, list) and all(label(x) for x in results), "invalid result IDs")
        require(not results or state in ("accepted", "checking"), "unproduced work is not a result")
        for item in results:
            require(item not in keys, "a result can be attributed only once")
            keys.add(item)
            units[state] += 1
        states[key] = state

    def decision(action, task=None):
        return {"action": action, "task": task,
                "can_finish": action in ("complete", "blocked", "user_stop", "observed_limit"),
                "goal_met": action == "complete",
                "accepted_results": units["accepted"], "pending_results": units["checking"],
                "open_tasks": len(tasks) - sum(s == "accepted" for s in states.values()),
                "blocked_tasks": sum(s == "blocked" for s in states.values())}

    if "interrupt" in plan:
        stop = plan["interrupt"]
        require(isinstance(stop, dict) and set(stop) == {"reason", "evidence"}
                and stop["reason"] in ("user_stop", "observed_limit")
                and label(stop["evidence"]), "interrupt needs an observed cause")
        return decision(stop["reason"])

    for desired in ("repair", "ready", "checking"):
        for task in tasks:
            if task["state"] == desired and all(states[d] == "accepted" for d in task.get("after", [])):
                return decision({"ready": "continue", "repair": "repair", "checking": "verify"}[desired],
                                task["id"])
    for key, state in states.items():
        if state == "blocked":
            return decision("blocked", key)
    require(all(v == "accepted" for v in states.values()), "unresolved dependencies")
    return decision("complete")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--finish", action="store_true", help="exit 2 if the plan still has runnable work")
    args = parser.parse_args()
    try:
        result = check(json.load(sys.stdin, object_pairs_hook=unique_keys))
    except (ValueError, TypeError, RecursionError) as exc:
        sys.exit("INVALID_PLAN " + (str(exc)[:90] if type(exc) is ValueError else type(exc).__name__))
    print(bounded(result))
    if args.finish and not result["can_finish"]:
        sys.exit(2)


if __name__ == "__main__":
    main()
