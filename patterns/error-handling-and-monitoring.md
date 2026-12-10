# Error handling and monitoring for finance integrations

Finance integrations fail quietly. A load that runs with no error can still bring wrong numbers. These patterns catch both kinds of failure.

## Technical failures
- Retry transient errors (timeouts, HTTP 5xx) with backoff. Do not retry auth errors (401, 403); alert instead.
- Send failure alerts to a team mailbox or channel, not one person.
- Log the run ID, start and end time, row counts and file names for every run.

## Data failures
- **Control totals:** compare row count and amount totals between source and target on every run.
- **Unmapped values:** fail or warn when a source value has no mapping, and list the values.
- **Freshness:** alert if a scheduled load has not run, or if the latest period in the target is older than expected.
- **Duplicates:** check the business key (for example company + ledger account + period) is unique.

## Ownership
| Item | Owner |
|---|---|
| Integration code and schedule | Integration team |
| Mapping tables | Finance systems or FP&A |
| Source data quality | Accounting |
| Reconciliation sign-off | FP&A or controller |

## A simple run log format
```
run_id, integration, start_time, end_time, status, source_rows, target_rows, source_total, target_total, unmapped_count, notes
```
