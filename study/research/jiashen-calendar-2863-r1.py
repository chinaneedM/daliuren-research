"""Research-only conditional calendar reconstruction, not production chart policy."""
import json
from datetime import date, timedelta
from pathlib import Path

STEMS = "甲乙丙丁戊己庚辛壬癸"
BRANCHES = "子丑寅卯辰巳午未申酉戌亥"
CYCLE = [STEMS[i % 10] + BRANCHES[i % 12] for i in range(60)]
DATA = Path(__file__).resolve().parents[1] / "data" / "jiashen-calendar-2863-r1.json"

def verify(data=None):
    if data is None:
        data = json.loads(DATA.read_text(encoding="utf-8"))
    anchor = date.fromisoformat(data["day_anchor"][0])
    def day_at(d):
        return CYCLE[(CYCLE.index(data["day_anchor"][1]) + (d-anchor).days) % 60]
    start = date.fromisoformat(data["month_chain_start"])
    months = {}
    for key, first, size in data["month_chain"]:
        assert day_at(start) == first
        assert size in (29, 30)
        months[key] = start, first, size
        start += timedelta(days=size)
    assert [start.isoformat(), day_at(start)] == data["expected_next"]
    for key, start, first, size in data["extra_months"]:
        start = date.fromisoformat(start)
        assert day_at(start) == first
        months[key] = start, first, size
    counts = dict(no_date=0, match=0, mismatch=0, boundary=0)
    for row in data["rows"]:
        name, key, day, hour, expected, offset, civil, lunar_day, pillar, solar, generals = row
        start, first, size = months[key]
        index = (CYCLE.index(day) - CYCLE.index(first)) % 60
        assert index == offset, name
        assert STEMS[(CYCLE.index(day) % 5 * 2 + BRANCHES.index(hour)) % 10] + hour == pillar, name
        if index >= size:
            assert civil is None and lunar_day is None and solar is None and not generals, name
            counts["no_date"] += 1
            continue
        actual = start + timedelta(days=index)
        assert actual.isoformat() == civil and day_at(actual) == day and lunar_day == index + 1, name
        assert all(0 <= x < 360 for x in solar), name
        mapped = list(dict.fromkeys(BRANCHES[(10-int(x // 30)) % 12] for x in solar))
        assert mapped == generals, name
        counts["boundary" if len(mapped) > 1 else "match" if mapped[0] == expected else "mismatch"] += 1
    assert counts == data["counts"]
    return counts

if __name__ == "__main__":
    print(verify())
