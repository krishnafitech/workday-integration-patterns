# Workday Integration Patterns

Practical patterns, checklists and Python samples for Workday integrations, focused on finance: Workday Financials, Workday HCM data for planning, and loads into Workday Adaptive Planning.

## What is inside

| Item | What it covers |
|---|---|
| [Integration decision guide](patterns/integration-decision-guide.md) | When to use EIB, RaaS, Core Connectors, Cloud Connect, Studio, web services, Extend or Prism |
| [EIB design checklist](patterns/eib-design-checklist.md) | Reference IDs, templates, testing and production steps |
| [Workday to Adaptive actuals](patterns/workday-to-adaptive-actuals.md) | Load options, design decisions, reconciliation and common causes of breaks |
| [Error handling and monitoring](patterns/error-handling-and-monitoring.md) | Retries, control totals, unmapped values, freshness and ownership |
| [RaaS client](raas/) | Python client for Workday Report as a Service with ISU setup steps and an offline demo |

## Quick start
```
pip install -r requirements.txt
python raas/raas_client.py --demo
```

## Coming next
- Workday Studio design patterns
- Worker data extract for workforce planning
- Prism Analytics use cases for finance

## Sources
- [Workday documentation: Reports as a Service](https://doc.workday.com/admin-guide/en-us/reporting-and-analytics/custom-reports-and-analytics/reports-as-a-service-raas-/dan1370797813643.html)
- [Workday education: using report data with Workday Studio](https://doc.workday.com/workday-education/en-us/course-manuals/creating-integrations-using-workday-studio/using-report-data-with-workday-studio.html)
- [Adaptive Planning API changes by release](https://doc.workday.com/adaptive-planning/en-us/workday-adaptive-planning-documentation/integration/managing-data-integration/api-documentation/understanding-the-adaptive-planning-rest-api/vmo1623708512342.html)

## Notes
- No client tenants, reports or credentials are included. All samples are made up.
- Product features and licensing change. Check the official Workday documentation for your release.
- Workday is a trademark of Workday, Inc. This repo is not affiliated with Workday.

## Related
- [financeaidata](https://github.com/krishnafitech/financeaidata)
- [finance-ai-agents](https://github.com/krishnafitech/finance-ai-agents)
- [adaptive-planning-toolkit](https://github.com/krishnafitech/adaptive-planning-toolkit)
- [finance-data-architecture](https://github.com/krishnafitech/finance-data-architecture)

## License

MIT. Copyright (c) 2026 Krishna Singh. You may use, change and share this code if you keep the copyright notice. See [LICENSE](LICENSE).
