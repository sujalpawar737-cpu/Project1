# Technical decisions

## Product boundary
AdaptTwin is a manual-first decision-support layer / early Digital Shadow for data-sparse manufacturing. It does not claim live physical connectivity, regulatory certification or replacement of an ERP.

## Architecture
- Modular monolith: FastAPI API + SQLAlchemy persistence + React/TypeScript client.
- SQLite for low-friction local setup. A PostgreSQL migration path should be added before hosted multi-user deployment.
- Local file preview is separate from operational records; raw data is not silently loaded into factory tables.
- No paid AI API or external service is required for local operation.

## Why this is deliberately conservative
The available evidence spans different plants, machine types, industries and data collection protocols. Each dataset needs an independent adapter and evaluation. A single cross-dataset predictive model would be misleading.

## Current planner limitation
The first planner uses configured aggregate machine capacity and product processing-time assumptions. It is a feasibility-oriented estimate, not a detailed no-wait flow-shop solver. Stage routing, worker calendars, setup/changeover, queue constraints and material reservation must be added before claiming production-grade scheduling.

## Data provenance policy
Mark every value as one of: source-measured, manually configured, derived, laboratory, synthetic, or simulated. Preserve original data and record hashes and licence evidence before redistributing anything.
