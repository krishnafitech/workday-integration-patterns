# Workday RaaS client

`raas_client.py` pulls a Workday advanced custom report that is enabled as a web service, flattens the JSON rows under `Report_Entry`, runs basic checks and saves a CSV.

## Workday setup
1. Create an advanced custom report with the fields you need. Copy delivered reports before using them.
2. Select **Enable As Web Service** on the report.
3. Create an Integration System User (ISU). Select **Do Not Allow UI Sessions**, and exempt it from password expiry so the integration does not stop.
4. Add the ISU to an integration system security group, give the group access to the domains the report reads, then activate pending security policy changes.
5. Share the report with the ISU.
6. On the report, go to **Actions > Web Service > View URLs** and copy the JSON URL.

The URL has this form:
```
https://<host>/ccx/service/customreport2/<tenant>/<report_owner>/<Report_Name>?format=json
```
Report prompts are added as query parameters. Other formats include csv and simplexml.

## Run
```
python raas_client.py --demo
```
For a real tenant, set the environment variables listed at the top of the script, then:
```
python raas_client.py --prompt Period=2026-06
```

## Security notes
- Keep credentials in environment variables or a secrets manager, never in code.
- OAuth (for example JWT bearer with an API client) is often preferred over Basic auth. Ask your Workday security team which one they allow.
- Give the ISU only the domains the report needs.
