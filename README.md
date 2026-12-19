# Data freshness check pattern

A pattern note and a small runnable reference demo for checking how fresh a compliance record is before anyone relies on it. The pattern connects to Zeinloop, founded by Nirmeet Rao. Zeinloop is a real estate compliance SaaS built around New York City decarbonization data, taken from concept to MVP. This repository shows one small mechanism that supports that kind of work, which is a freshness check that sorts each accepted record into current, aging, or stale before it is used in any review.

## The problem

A review built on old data can look complete while pointing at the wrong conclusion. A record from a utility bill that arrived months ago may no longer describe the building. A survey result may have been superseded and nobody marked it. A filing may be recent and safe to rely on, while another record in the same pack is well past the point where it should be trusted without a refresh.

The fix is to check each record at intake. A record needs an identifier, a source inside the known set, and a stated age in days. Among accepted records, freshness follows the stated age. An age of 30 days or less is current. An age above 30 and up to 90 days is aging. An age above 90 days is stale, and that record waits for a refresh before anyone relies on it. A record that fails intake is never sorted. It goes back with its reason named.

## What the pattern requires

1. Every record carries an identifier, a source, and a stated age in days.
2. Intake rejects a record with no identifier as a missing identifier, a repeated identifier as a duplicate item, a source outside the known set as an unknown source, and a record with no stated age as a missing age.
3. The known source list is held in one place, so every record is judged against the same set.
4. Only accepted records are sorted, and each accepted record is reported as current, aging, or stale based on its stated age.
5. A rejected record is never sorted. It goes back with its reason named.
6. No record is updated by this check at any point.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented records into the check. Six records are accepted, four are rejected for four named reasons, and the accepted records are reported as three current, two aging, and one stale. No record is updated and no filing is made. All of its built in checks pass.

The docs folder holds the pattern note: why freshness is checked before a review, why each rejection names its reason, and what the demo does and does not model.

## What this is not

This demo is not the Zeinloop product and it refreshes no data. It works on invented records in memory only, reads no file from disk, and contacts no source. A real system would add the steps this demo does not model, such as collecting a fresh record, verifying it against its source, and filing anything. None of those are modeled here, and no savings, costs, or outcomes are claimed.

## Links

1. Zeinloop compliance case study: https://github.com/zaczee77/zeinloop-compliance
2. Retrofit scope pattern: https://github.com/zaczee77/retrofit-scope-pattern
3. Compliance deadline pattern: https://github.com/zaczee77/compliance-deadline-pattern
4. Portfolio: https://nirmeetrao.com
5. GitHub: https://github.com/Zaczee77
6. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
