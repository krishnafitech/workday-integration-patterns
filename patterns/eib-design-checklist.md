# EIB design checklist

## Before build
- [ ] Which web service operation does the load use? Confirm the version.
- [ ] Generate the spreadsheet template from the EIB, and do not edit its structure.
- [ ] Reference IDs: which ID type does each field use (for example Cost_Center_Reference_ID)? Mismatched ID types cause most load errors.
- [ ] Effective dates agreed for every record.
- [ ] Business process behaviour: does the load trigger approvals, or auto-complete?

## Data preparation
- [ ] Source data cleaned: no blank required fields, no trailing spaces, consistent date format.
- [ ] Reference values exist in the tenant before the load (companies, cost centers, ledger accounts).
- [ ] Row counts and control totals recorded before the load.

## Testing
- [ ] Load 5 to 10 records in a non-production tenant first.
- [ ] Check the results in Workday screens, not only the EIB status.
- [ ] Review every error message and fix the source, not the template.

## Production
- [ ] Load during an agreed window.
- [ ] Compare control totals after the load.
- [ ] Keep the loaded file, the EIB event and the error report as evidence.
