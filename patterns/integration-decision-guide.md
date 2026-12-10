# Which Workday integration tool to use

A quick guide for picking the tool. Licensing and tenant setup change what is available, so confirm with your Workday team.

| Need | Usual choice | Why |
|---|---|---|
| One-time or periodic data load from a spreadsheet (suppliers, journals, cost centers) | EIB inbound | No code. Uses a delivered web service and a spreadsheet template. |
| Simple outbound file from a report | EIB outbound or RaaS | A custom report defines the data. EIB adds scheduling and delivery (for example SFTP). |
| Another system pulls Workday data on demand | RaaS (report as a web service) | REST call returns JSON, CSV or XML from an advanced custom report. |
| Standard outbound worker or payroll feed with change detection | Core Connector plus a transformation | Delivered template handles effective dating and change detection. |
| Packaged vendor feed (benefits, payroll providers) | Cloud Connect | Delivered and maintained integration for that vendor. |
| Complex logic: multiple sources, lookups, splitting files, error routing | Workday Studio | Full control in an IDE, with error handling and reusable components. |
| Real-time create or update from another system | Workday Web Services (SOAP) or REST APIs | Transactional, one record or a small batch at a time. |
| Low-code orchestration across Workday and other APIs | Workday Extend (Orchestrate) | Check licensing first. |
| External data reported inside Workday | Prism Analytics | Brings data in for reporting and analysis, not for transactions. |

## Questions to ask before choosing
1. Direction: inbound, outbound or both?
2. Volume and frequency: a few records a day, or a full file nightly?
3. Logic: straight mapping, or lookups, aggregation and branching?
4. Error handling: who fixes a failed record, and how do they find it?
5. Ownership: who maintains it after go-live, and do they have Studio skills?

## Rules I follow
- Start with the simplest tool that meets the need. Move to Studio only when EIB or a connector cannot do it.
- Copy delivered reports before using them as an integration source, so Workday updates do not change your integration.
- Use one Integration System User per integration or per system, not one shared ISU for everything.
- Make every integration produce a control total that someone checks.
