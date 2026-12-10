# Workday Financials to Adaptive Planning: actuals load patterns

## The flow

```mermaid
flowchart LR
  A[Workday Financials<br/>journals and balances] --> B[Custom report<br/>trial balance by period]
  B --> C{Load method}
  C -->|Native Workday data source| D[Adaptive Data Designer]
  C -->|File or API| E[Staging and mapping]
  E --> D
  D --> F[Adaptive actuals version]
  F --> G[Reconciliation check]
  G -->|breaks| H[Fix mapping or source]
```

## Load options
1. **Native Workday data source in Adaptive.** Adaptive Planning integration can read Workday data through its data designer. This has the fewest moving parts. Check the current Adaptive documentation for the supported objects and setup.
2. **File-based.** A Workday report exports a file (for example through an EIB to SFTP), and Adaptive imports it. Useful when you need staging, enrichment or data from more than one ERP.
3. **API-based.** A middleware or script calls the Adaptive API (for example `importStandardData`) with mapped rows. Gives full control but needs code ownership.

## Design decisions
- **Grain:** load at the account and cost center level that Adaptive plans at, not every natural account and every worktag.
- **Mapping ownership:** finance owns the ledger account to Adaptive account mapping. Decide who updates it when a new GL account appears.
- **Worktags:** decide which Workday worktags (cost center, region, project, spend category) become Adaptive levels, dimensions or nothing.
- **Periods:** decide how many periods to reload each time. Reloading the open period plus the prior one catches late journals.
- **Sign:** keep one sign convention from Workday through Adaptive to reports.
- **Timing:** schedule after the close calendar step that freezes journals, and again after final close.

## After every load
Run a reconciliation by account x level x period between the Workday trial balance and the Adaptive actuals. The script `load_validation.py` in [adaptive-planning-toolkit](https://github.com/krishnafitech/adaptive-planning-toolkit) does this and lists unmapped GL rows.

## Common causes of breaks
| Symptom | Likely cause |
|---|---|
| Small differences in one account | Late journal posted after the load |
| One new account missing completely | New ledger account not in the mapping |
| Whole cost center missing | New or inactive cost center not mapped to a level |
| Totals match, split by level differs | Mapping by worktag changed in Workday |
| Sign flipped | Revenue or contra accounts mapped with the wrong sign rule |
