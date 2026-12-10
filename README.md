# AdaptTwin — Food Manufacturing Intelligence & Digital Operations

Manual-first operational decision support for food and beverage manufacturers. The project follows the approved AdaptTwin direction: make existing factory records useful for planning and decisions without requiring continuous IoT connectivity.

## Current implementation
- FastAPI backend with persistent local SQLite storage.
- React + TypeScript responsive operations interface.
- Machine, product, material, lot, order, production, quality, downtime and decision records.
- Capacity-based order estimate and transparent deterministic scenario calculation.
- CSV/XLSX import preview with schema, missing-value and duplicate checks. Preview only; it does not silently import records.
- Clearly labelled illustrative demo workspace.

This is a substantial starting implementation, not a certified ERP, HACCP system or live-connected Digital Twin. Detailed multi-stage optimisation, complete FEFO deduction and genealogy, authentication/roles, OCR, source-specific ML training and deployment hardening remain to be implemented and validated. No dataset results are claimed until the actual files are profiled.

## Windows setup (PowerShell)
Install Python 3.11+ and Node.js 20 LTS. Open this repository in VS Code.

Terminal 1:
```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Terminal 2:
```powershell
cd frontend
npm install
npm run dev
```

Open http://localhost:5173. API docs: http://127.0.0.1:8000/docs. Click **Load demo data**. These values are illustrative assumptions, not partner-factory measurements.

## Data handling
Keep research source files outside Git unless their licence permits redistribution. The import endpoint accepts CSV/XLSX up to 10 MB for preview only. Keep unrelated facilities and datasets in separate source profiles.

## Configuration
Set `ADAPTTWIN_DB` to change the SQLite file path. CORS currently permits the local Vite development origin. Review CORS, authentication, HTTPS, secrets, backups and storage before deployment.

## Verification
The source has been committed to GitHub but has not been executed on the team's Windows machine in this session. Do not treat local installation, browser rendering or tests as passed until run and recorded.
