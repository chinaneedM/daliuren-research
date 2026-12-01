"""Local, source-labelled solar term exchange; no inference or online requests."""
import json
from datetime import datetime, timedelta
from pathlib import Path
from .solar_months import SolarTerm, SolarTermTable

FORMAT = "DLR_SOLAR_TERM_TABLE_R1"


def _unique(pairs):
    d = {}
    for key, value in pairs:
        if key in d:
            raise ValueError("Duplicate solar table key: " + key)
        d[key] = value
    return d


def loads_table(text):
    obj = json.loads(text, object_pairs_hook=_unique)
    if type(obj) is not dict or set(obj) != {"format", "source", "tolerance_seconds", "terms"}:
        raise ValueError("Invalid solar term table fields")
    if obj["format"] != FORMAT or type(obj["source"]) is not str:
        raise ValueError("Unsupported solar term table or source")
    tolerance = obj["tolerance_seconds"]
    if type(tolerance) is not int or not 0 <= tolerance < 86400:
        raise ValueError("Solar term tolerance must be whole seconds in [0,86400)")
    if type(obj["terms"]) is not list:
        raise ValueError("Expected ordered solar terms")
    terms = []
    for row in obj["terms"]:
        if type(row) is not dict or set(row) != {"longitude", "utc_time"}:
            raise ValueError("Invalid solar term fields")
        if type(row["longitude"]) is not int or type(row["utc_time"]) is not str:
            raise ValueError("Invalid solar term field type")
        terms.append(SolarTerm(row["longitude"], datetime.fromisoformat(row["utc_time"])))
    return SolarTermTable(obj["source"], timedelta(seconds=tolerance), tuple(terms))


def dumps_table(table):
    seconds = table.time_tolerance.total_seconds()
    if not seconds.is_integer():
        raise ValueError("Table exchange requires whole-second tolerance")
    obj = {"format": FORMAT, "source": table.source, "tolerance_seconds": int(seconds),
           "terms": [{"longitude": x.longitude, "utc_time": x.utc_time.isoformat()}
                     for x in table.terms]}
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def load_table(path):
    return loads_table(Path(path).read_text(encoding="utf-8"))


def save_table(path, table):
    with Path(path).open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(dumps_table(table))
