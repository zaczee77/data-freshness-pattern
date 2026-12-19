# Pattern note: check data freshness before a review

## Why freshness is checked before a review

A review is only as good as the records under it. If one record in a pack is stale, the conclusion drawn from the pack can be wrong even when every other step is careful. Checking freshness first puts the problem at the intake step, where the fix is to request a fresh record rather than to redo a finished review.

Sorting accepted records into current, aging, and stale also gives the reviewer a clear next step. A current record can be used at once. An aging record can be used with care while a refresh is requested. A stale record comes back with a plain request for fresh data, while the context it carried is kept for comparison.

## Why a rejected record is never sorted

A record with no identifier cannot be told apart from a repeat of itself, and a record from an unknown source cannot be judged against a source anyone trusts. Sorting either one would produce a label that nobody can trace. Holding rejected records out of the sort keeps each result explainable, record by record.

## Why the known source list lives in one place

When the known sources are scattered, two parts of a system can accept different sources and neither part is clearly wrong. Holding the list in one place gives the whole system a single definition of a trusted source, and adding a source becomes one deliberate edit that can be reviewed.

## Why stated age drives the sort

Freshness in this note follows the age stated with the record, not a guess about the building. A record may look detailed and still be old, and a short record may have arrived yesterday. Letting the stated age drive the sort keeps the label tied to a fact supplied with the record, and a record with no stated age is reported honestly as rejected rather than guessed at.

## What the demo models

1. A known source list holding utility bill, site survey, and energy filing.
2. Intake checks for identifier, duplicate, source, and stated age.
3. A sort of accepted records into current, aging, and stale by their stated age in days.
4. A count of records updated, which stays at zero.

## What the demo does not model

1. Collection. The demo fetches no fresh record from any source.
2. Verification. The demo checks no record against an outside system.
3. Filing. The demo submits nothing to anyone.
4. Advice. The demo offers no compliance advice for any real building.

## Grounding

The pattern connects to Zeinloop, founded by Nirmeet Rao and presented on his portfolio at nirmeetrao.com. Zeinloop is a real estate compliance SaaS built around New York City decarbonization data, taken from concept to MVP. No metrics, users, savings, or outcomes are claimed for Zeinloop here, and no date is attached to the Zeinloop work itself. The records and ages in the demo are invented for illustration.
