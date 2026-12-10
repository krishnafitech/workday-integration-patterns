# Workday Financials to Adaptive Planning: actuals load patterns

## The flow

```mermaid
flowchart LR
  A[Workday Financials<br/>journals and balances] --> B{Source in Workday}
  B -->|Journal line summaries| C[Workday data source<br/>in Adaptive Design Integrations]
  B -->|Advanced report<br/>web service + worksheets| C
  B -->|Report to file or API| E[Staging and mapping<br/>outside Adaptive]
  C --> D[Staging tables]
  E --> D
  D --> L[Planning loaders<br/>levels, dimensions, attributes, accounts, data]
  L --> F[Adaptive actuals version]
  F --> G[Reconciliation check]
  G -->|breaks| H[Fix mapping or source]
```

## Load options
1. **Workday data source in Adaptive.** This is the native option and has the fewest moving parts. What the current documentation describes:
   - **Where:** in Adaptive, Integration > Design Integrations > Component Library > Data Sources > Create New Data Source > Workday. You need the Data Designer and Integration Operator permissions.
   - **What it imports:** Workday advanced reports and journal line summaries. Reports must have *Enable as Web Service* and *Enable for Worksheets* turned on. Journal line summaries can be imported as actuals.
   - **Journal line summary fields:** Company, Fiscal Period, Ledger Account and Ledger/Budget Amount for Natural Debit or Credit populate automatically. Company, Ledger, Period Start Date and Period End Date are required prompts. Other fields can be added as options.
   - **How data lands:** each report or journal line summary becomes its own staging table. Planning loaders then load levels, dimensions, attributes, accounts and data from staging into the model.
   - **Security:** an integration system user (ISU) and API client for data import. Share the advanced reports with the ISU's integration system security group. Reports that contain Prism data also need the ISU to have access to the Prism data set domains.
   - **Large reports:** an optional enhanced data import uses a newer extraction framework that removes the import timeout for larger reports.
   - **Beyond actuals:** a Workday external system enables drilling from Adaptive back into Workday and publishing approved plans to Workday.
   - **AP&C customers:** the Manage Financial Planning Configuration task in Workday can set up the data sources, loaders and integration tasks in Adaptive.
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

## Sources
- [Steps: Set Up Workday Data Sources for Adaptive Planning](https://doc.workday.com/admin-guide/en-us/adaptive-planning/set-up-adaptive-planning-for-hcm-and-financials/data-imports-into-adaptive-planning/aac1575672101940.html)
- [Create New Data Sources](https://doc.workday.com/adaptive-planning/en-us/workday-adaptive-planning-documentation/integration/managing-data-integration/design-integrations/data-sources/aon1657563410451.html)
- [Actuals Import from Workday Financials (2023R2 release notes)](https://doc.workday.com/adaptive-planning/en-us/what-s-new/releases/2023r2-release-notes/actuals-import-from-workday-financials.html)
- [Concept: Adaptive Planning with AP&C](https://doc.workday.com/admin-guide/en-us/adaptive-planning-and-consolidation/adaptive-planning/concept--adaptive-planning-with-ap-c.html)

Checked against Workday documentation in December 2026. Menu names and options change by release, so confirm in your tenant.
