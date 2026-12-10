# Dataset register — evidence and use boundaries

This register is based on the dataset inspection notes supplied with the project. It is not a substitute for re-opening and profiling the actual archives in the team's local DATASET folder. Exact publisher citations, checksums and licence evidence must be added from the source files before final submission.

| Source profile | Evidence described in supplied notes | Potential use | Restrictions / current status |
|---|---|---|---|
| Cheese flexible-flow scheduling | Anonymised real cheese plant, Jan–Apr 2025; eight batches; roughly 90–120 orders per batch; mixing, coagulation, cutting, pressing; three parallel machines per stage; yield, deadlines and changeovers | Reproduce published no-wait scheduling objectives and compare algorithms | README states CC BY 4.0. Need verify exact files, source citation and reproduce baseline before claiming results. |
| Bakery line | Workbook sheets Parameters (19×3) and BK20 (210×19); machine, employee, shift, batch, stage and duration fields | Resource-constrained bakery scheduling if units/routing/blank semantics support it | Inspect workbook directly; no model metrics claimed. |
| Beverage bottling | Four sheets: processed_hourly (272×4), daily_operation_summary (59×11), hourly_operation_breakdown (265×7), downtime_event_log (1,388×5) | Historical output/downtime metrics for the represented filling operation | Do not infer an entire multi-stage factory from a single operation workbook. |
| PIADE | Packaging-machine raw data 429,394×10, five machines, 2020–2022; derived hourly and shift tables also noted | Independent packaging machine downtime/event analytics with chronological validation | Not food-specific. Rebuild derived data from immutable raw source. |
| ALPI alarms | alarms.csv described with timestamp, alarm, serial; nested processed formats | Alarm sequence/event analysis if semantics and labels support it | Packaging context; licence unverified in notes; inspect before use or redistribution. |
| Food Freshness E-Nose | Laboratory CSVs with Ticks and MQ sensor channels | Exploratory lab sensor analysis; supervised task only with verified sample labels | Not industrial food-safety or shelf-life proof. Split by independent sample/run. |
| Blade condition archive | Six NewBlade/WornBlade CSVs, eight columns each | Exploratory condition analysis if source/labels confirmed | Only three runs per condition are described; very small independent sample count; licence/source unresolved. |
| AI4I 2020 | 10,000×14 synthetic non-food benchmark | Optional separate generic ML benchmark | Must be labelled synthetic/non-food, never food-factory evidence. |
| Messy Excel fixture | 13 imperfect data rows | Import validation tests | Not a training dataset. |

## Non-negotiable rules
- Never combine unrelated facilities into one training dataset.
- Never label synthetic, laboratory, simulated or manually configured values as factory measurements.
- Do not redistribute raw files with unresolved licences.
- No model metrics are reported by this application until a reproducible training/evaluation pipeline has actually run.
