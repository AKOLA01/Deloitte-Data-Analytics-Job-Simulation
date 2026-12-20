# Deloitte — Data Analytics Job Simulation

[![Program](https://img.shields.io/badge/Program-Deloitte%20%7C%20Forage-86BC25?style=flat-square)](https://www.theforage.com/)
[![Focus](https://img.shields.io/badge/Focus-Data%20Analytics-2563EB?style=flat-square)](#project-work)
[![Tools](https://img.shields.io/badge/Tools-Excel%20%7C%20Tableau-1F6FEB?style=flat-square)](#tools)

## Overview

This repository documents Abdullah Kola's completion of the **Deloitte Data Analytics Job Simulation** through Forage. The certificate is dated **26 October 2026** and identifies practical task areas in **Data analysis** and **Forensic technology**.

## Project work

### 1. Daikibo telemetry downtime analysis

The supplied telemetry JSON contains 160,704 records across four factories and nine device types. The Tableau workbook includes two worksheets—`Down Time per Device Type` and `Down Time per Factory`—and a dashboard named `Dashboard 1`.

The source data contains 160,601 `healthy` records and 103 `unhealthy` records. The Tableau workbook is included at [`Tableau/Daikibo_Downtime_Analysis.twb`](Tableau/Daikibo_Downtime_Analysis.twb). See [`Data/README.md`](Data/README.md) and [`Tableau/README.md`](Tableau/README.md) for dataset and workbook notes.

### 2. Equality analysis

The supplied Excel workbook contains 36 factory/job-role rows with an `Equality Score` field. Both the original workbook and an extracted CSV copy are included:

- [`Equality-Analysis/Task_5_Equality_Table.xlsx`](Equality-Analysis/Task_5_Equality_Table.xlsx)
- [`Equality-Analysis/equality_table.csv`](Equality-Analysis/equality_table.csv)

The source workbook's `Equality class` column was blank, so no classifications have been inferred or added.

## Equality data validation

Run the standard-library CSV validator from the repository root:

```bash
python Equality-Analysis/validate_equality_data.py
python -m unittest discover -s Equality-Analysis/tests -v
```

The validator checks required columns, missing factory / job-role values, numeric equality scores and duplicate factory-role pairs. It reports blank `Equality class` values without inventing classifications.

## Tools

- Microsoft Excel
- Tableau
- JSON data
- Data analysis and data visualization

## Repository contents

```text
.
├── Certificate/
│   ├── README.md
│   └── deloitte certificate.pdf
├── Data/
│   └── README.md
├── Equality-Analysis/
│   ├── Task_5_Equality_Table.xlsx
│   ├── equality_table.csv
│   ├── validate_equality_data.py
│   └── tests/
│       └── test_validate_equality_data.py
├── Tableau/
│   ├── Daikibo_Downtime_Analysis.twb
│   └── README.md
└── README.md
```

## Certificate

The original PDF certificate is included at [`Certificate/deloitte certificate.pdf`](Certificate/deloitte%20certificate.pdf).

## Dataset availability

The raw telemetry JSON (approximately 61 MB) is not included in this repository. The workbook references a local Windows data path, so its data connection must be updated to a local copy of the source JSON before the workbook can be refreshed on another computer. See [`Data/README.md`](Data/README.md).

---

*Completed through Forage. This repository is a personal record of the simulation; share only files you are authorized to redistribute.*
