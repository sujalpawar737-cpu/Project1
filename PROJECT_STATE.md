# AdaptTwin project state

## Repository
Fresh implementation in `sujalpawar737-cpu/Project1`, default branch `main`. No prior implementation was copied.

## Implemented
- FastAPI + SQLite data model and API for demo workspace, machines, products, materials/lots, orders, production records, quality checks, downtime and saved scenario decisions.
- CSV/XLSX schema preview endpoint.
- Aggregate capacity-based order estimate and deterministic scenario capacity model.
- React/TypeScript responsive UI for overview, orders, assets, products, scenario lab and data preview.
- Windows setup instructions.

## Verification
Source committed to GitHub. This session cannot execute the project on the user's Windows machine. Local installation, frontend build, API smoke tests and browser checks are **not yet run**.

## Material limitations
- Authentication and organisation-level role isolation are not implemented.
- Scheduling is a first-pass aggregate capacity estimate, not detailed multi-stage optimisation.
- Lot records exist; FEFO consumption, recipe/BOM deduction and complete traceability genealogy are not implemented.
- Import is preview-only.
- No research dataset adapters or model metrics have yet been verified against the actual local archives.
- Scenario engine is deterministic and assumption-driven, not calibrated to a real factory.
- Deployment is not configured or tested.

## Next work
1. Run locally and fix runtime/build issues.
2. Inspect actual research archives and academic references; implement source-specific data adapters and honest evaluation.
3. Add complete operational forms and transaction-safe stock, quality and dispatch workflows.
4. Implement tested multi-stage scheduling and event simulation.
5. Add authentication, authorisation, migrations, integration tests and deployment configuration.
