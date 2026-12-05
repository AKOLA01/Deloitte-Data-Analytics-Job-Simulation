# Deloitte — Data Analytics Job Simulation

[![Program](https://img.shields.io/badge/Program-Deloitte%20%7C%20Forage-86BC25?style=flat-square)](https://www.theforage.com/)
[![Focus](https://img.shields.io/badge/Focus-Data%20Analytics-2563EB?style=flat-square)](#project-work)
[![Tools](https://img.shields.io/badge/Tools-Excel%20%7C%20Tableau-1F6FEB?style=flat-square)](#tools)

## Overview

This repository documents Abdullah Kola's completion of the **Deloitte Data Analytics Job Simulation** through Forage. The certificate is dated **26 October 2026** and identifies practical task areas in **Data analysis** and **Forensic technology**.

## Project work

### 1. Daikibo telemetry downtime analysis

The supplied telemetry JSON contains 160,704 records across four factories and nine device types. The provided Tableau workbook includes two worksheets—`Down Time per Device Type` and `Down Time per Factory`—and a dashboard named `Dashboard 1`.

The source data contains 160,601 `healthy` records and 103 `unhealthy` records. See [`Data/README.md`](Data/README.md) and [`Tableau/README.md`](Tableau/README.md) for dataset and workbook notes.

### 2. Equality analysis

The supplied Excel file contains 36 factory/job-role rows with an `Equality Score` field. A CSV copy of the table is included at [`Equality-Analysis/equality_table.csv`](Equality-Analysis/equality_table.csv). The source workbook's `Equality class` column was blank, so no classifications have been inferred or added.

## Tools

- Microsoft Excel
- Tableau
- JSON data
- Data analysis and data visualization

## Repository contents

```text
.
├── Certificate/
│   └── README.md
├── Data/
│   └── README.md
├── Equality-Analysis/
│   └── equality_table.csv
├── Tableau/
│   └── README.md
└── README.md
```

## Certificate

The certificate record is documented in [`Certificate/README.md`](Certificate/README.md). Add the original PDF as `Certificate/deloitte-certificate.pdf` so recruiters can view the issued certificate itself.

## Remaining source files to add

The uploaded PDF, Tableau `.twb`, Excel `.xlsx`, and raw telemetry `.json` have not been committed as binary/source files in this update. Add the original files to the corresponding folders if they are permitted to be shared. The Tableau workbook currently points to a local Windows data path and will need its connection updated to the repository data path to be portable.

---

*Completed through Forage. This repository is a personal record of the simulation; share only files you are authorized to redistribute.*
