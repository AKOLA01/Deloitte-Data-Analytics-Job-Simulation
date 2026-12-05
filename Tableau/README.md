# Tableau Downtime Analysis

The uploaded Tableau workbook (`Daikibo_Downtime_Analysis.twb`) contains:

- Worksheet: `Down Time per Device Type`
- Worksheet: `Down Time per Factory`
- Dashboard: `Dashboard 1`

The workbook references the source telemetry JSON from a local Windows directory. To make the workbook portable, update its data connection in Tableau to use the repository's `Data/daikibo-telemetry-data.json` file after that source file has been uploaded. The `.twb` workbook itself should be added to this folder.
