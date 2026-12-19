"""Data freshness check reference demo.

Plain Python, no external packages, no network calls.
Every record below is invented for illustration.
This updates no record and files nothing.
"""

KNOWN_SOURCES = {"utility bill", "site survey", "energy filing"}

SAMPLE_RECORDS = [
    {"id": "record 1", "source": "utility bill", "age_days": 10},
    {"id": "record 2", "source": "site survey", "age_days": 45},
    {"id": "record 3", "source": "energy filing", "age_days": 120},
    {"id": "record 4", "source": "utility bill", "age_days": 30},
    {"id": "record 5", "source": "site survey", "age_days": 90},
    {"id": "record 6", "source": "energy filing", "age_days": 5},
    {"id": "record 6", "source": "energy filing", "age_days": 7},
    {"id": "", "source": "utility bill", "age_days": 10},
    {"id": "record 7", "source": "social post", "age_days": 10},
    {"id": "record 8", "source": "utility bill", "age_days": None},
]


def check_records(records):
    accepted = []
    rejections = []
    seen_ids = set()
    current = []
    aging = []
    stale = []

    for item in records:
        item_id = item.get("id", "")
        if not item_id:
            rejections.append("missing identifier")
            continue
        if item_id in seen_ids:
            rejections.append("duplicate item")
            continue
        if item.get("source", "") not in KNOWN_SOURCES:
            rejections.append("unknown source")
            continue
        if item.get("age_days") is None:
            rejections.append("missing age")
            continue
        seen_ids.add(item_id)
        accepted.append(item)
        age = item["age_days"]
        if age <= 30:
            current.append(item_id)
        elif age <= 90:
            aging.append(item_id)
        else:
            stale.append(item_id)

    return {
        "received": len(records),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "current": current,
        "aging": aging,
        "stale": stale,
        "records_updated": 0,
    }


def main():
    result = check_records(SAMPLE_RECORDS)

    print("Data freshness check reference demo")
    print("All sample records are invented.")
    print(f"Records received: {result['received']}")
    print(f"Records accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    print(f"Current: {', '.join(result['current'])}")
    print(f"Aging: {', '.join(result['aging'])}")
    print(f"Stale: {', '.join(result['stale'])}")
    print(f"Records updated: {result['records_updated']}")

    assert result["received"] == 10
    assert result["accepted"] == 6
    assert result["rejections"] == [
        "duplicate item",
        "missing age",
        "missing identifier",
        "unknown source",
    ]
    assert result["current"] == ["record 1", "record 4", "record 6"]
    assert result["aging"] == ["record 2", "record 5"]
    assert result["stale"] == ["record 3"]
    assert result["records_updated"] == 0

    print("All checks passed.")


if __name__ == "__main__":
    main()
