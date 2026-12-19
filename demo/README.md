# Demo: data freshness check

A small reference demo in plain Python. It needs no external packages, makes no network calls, and reads no file from disk. Every record in it is invented for illustration.

## How to run it

Run this command from the demo folder:

    python3 freshness_demo.py

## What it does

1. It receives 10 invented records, each with an identifier, a source, and a stated age in days.
2. Intake rejects a duplicate item, a missing identifier, an unknown source, and a missing age, which leaves 6 accepted records.
3. It sorts the accepted records by their stated age. An age of 30 days or less is current, an age above 30 and up to 90 days is aging, and an age above 90 days is stale.
4. It reports three current records, two aging records, and one stale record.
5. It updates no record and files nothing. The records updated count stays at zero.

## Expected result

Six records are accepted and four are rejected, one for each named reason. The script ends by printing that all checks passed, and it raises an error instead if any built in check fails.

## What it is not

This is a reference demo of a pattern, not the Zeinloop product. It collects no fresh data, verifies nothing against an outside system, and offers no compliance advice for any real building. It sorts invented records by their stated age only, which is a first signal and not a full review.
