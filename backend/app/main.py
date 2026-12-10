from fastapi import FastAPI, Depends, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func
from pathlib import Path
import pandas as pd, json, uuid
from .db import Base, engine, get_db
from . import models, schemas
from .engine import schedule_order, simulate

Base.metadata.create_all(bind=engine)
app = FastAPI(title="AdaptTwin API", version="0.1.0", description="Manual-first food manufacturing operations and decision support.")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.get("/api/health")
def health(): return {"status":"ok","mode":"local"}

@app.post("/api/demo/seed")
def seed(db: Session = Depends(get_db)):
    if db.query(models.Machine).count(): return {"message":"Workspace already contains data."}
    db.add(models.Factory(name="Northstar Foods — Demonstration Factory", location="Illustrative demo data"))
    db.add_all([
        models.Machine(name="Mixing Vessel M-01", stage="Mixing", capacity_per_hour=180, availability=.96),
        models.Machine(name="Thermal Processor P-02", stage="Processing", capacity_per_hour=150, availability=.91),
        models.Machine(name="Filling Line F-01", stage="Filling", capacity_per_hour=220, availability=.94),
    ])
    db.add_all([
        models.Product(name="Cultured Dairy Base", category="Dairy", unit="kg", process_hours_per_unit=.012),
        models.Product(name="Fruit Beverage", category="Beverage", unit="litre", process_hours_per_unit=.006),
    ])
    db.add_all([models.Material(name="Milk base",unit="kg",unit_cost=42),models.Material(name="Food-grade packaging",unit="unit",unit_cost=2.4)])
    db.commit()
    return {"message":"Illustrative demo workspace created. Values are configurable assumptions, not partner-factory measurements."}

@app.get("/api/dashboard")
def dashboard(db: Session = Depends(get_db)):
    machines=db.query(models.Machine).all()
    orders=db.query(models.Order).all()
    checks=db.query(models.QualityCheck).filter(models.QualityCheck.result.ilike("fail")).count()
    good=db.query(func.coalesce(func.sum(models.ProductionRecord.good_quantity),0)).scalar()
    rejects=db.query(func.coalesce(func.sum(models.ProductionRecord.rejected_quantity),0)).scalar()
    return {"machines":len(machines),"orders":len(orders),"open_orders":sum(o.status not in ("complete","dispatched") for o in orders),"quality_holds":checks,"good_output":float(good),"rejected_output":float(rejects),"availability":round(sum(m.availability for m in machines)/len(machines)*100,1) if machines else 0}

@app.get("/api/machines")
def machines(db: Session=Depends(get_db)): return db.query(models.Machine).order_by(models.Machine.id).all()
@app.post("/api/machines")
def add_machine(x: schemas.MachineIn, db: Session=Depends(get_db)):
    row=models.Machine(**x.model_dump()); db.add(row); db.commit(); db.refresh(row); return row
@app.get("/api/products")
def products(db: Session=Depends(get_db)): return db.query(models.Product).all()
@app.post("/api/products")
def add_product(x: schemas.ProductIn, db: Session=Depends(get_db)):
    row=models.Product(**x.model_dump()); db.add(row); db.commit(); db.refresh(row); return row
@app.get("/api/materials")
def materials(db: Session=Depends(get_db)): return db.query(models.Material).all()
@app.post("/api/materials")
def add_material(x: schemas.MaterialIn, db: Session=Depends(get_db)):
    row=models.Material(**x.model_dump()); db.add(row); db.commit(); db.refresh(row); return row
@app.get("/api/lots")
def lots(db: Session=Depends(get_db)): return db.query(models.MaterialLot).all()
@app.post("/api/lots")
def add_lot(x: schemas.LotIn, db: Session=Depends(get_db)):
    if not db.get(models.Material,x.material_id): raise HTTPException(404,"Material not found")
    row=models.MaterialLot(**x.model_dump()); db.add(row); db.commit(); db.refresh(row); return row
@app.get("/api/orders")
def orders(db: Session=Depends(get_db)): return db.query(models.Order).order_by(models.Order.id.desc()).all()
@app.post("/api/orders")
def add_order(x: schemas.OrderIn, db: Session=Depends(get_db)):
    if not db.get(models.Product,x.product_id): raise HTTPException(404,"Product not found")
    if db.query(models.Order).filter_by(order_code=x.order_code).first(): raise HTTPException(409,"Order code already exists")
    row=models.Order(**x.model_dump()); db.add(row); db.commit(); db.refresh(row); return row
@app.post("/api/orders/{order_id}/schedule")
def plan(order_id:int, db:Session=Depends(get_db)):
    order=db.get(models.Order,order_id)
    if not order: raise HTTPException(404,"Order not found")
    result=schedule_order(db,order)
    if result.get("feasible"):
        order.estimated_hours=result["estimated_hours"]; db.commit()
    return result
@app.post("/api/production")
def record_production(x:schemas.ProductionIn, db:Session=Depends(get_db)):
    order=db.get(models.Order,x.order_id)
    if not order: raise HTTPException(404,"Order not found")
    row=models.ProductionRecord(**x.model_dump()); db.add(row)
    total=db.query(func.sum(models.ProductionRecord.good_quantity)).filter_by(order_id=order.id).scalar() or 0
    if total+x.good_quantity >= order.quantity: order.status="complete"
    else: order.status="in_progress"
    db.commit(); db.refresh(row); return row
@app.post("/api/quality")
def quality(x:schemas.QualityIn, db:Session=Depends(get_db)):
    if not db.get(models.Order,x.order_id): raise HTTPException(404,"Order not found")
    row=models.QualityCheck(**x.model_dump()); db.add(row); db.commit(); db.refresh(row); return row
@app.post("/api/downtime")
def downtime(x:schemas.DowntimeIn, db:Session=Depends(get_db)):
    if not db.get(models.Machine,x.machine_id): raise HTTPException(404,"Machine not found")
    row=models.DowntimeEvent(**x.model_dump()); db.add(row); db.commit(); db.refresh(row); return row
@app.post("/api/scenarios")
def scenario(x:schemas.ScenarioIn, db:Session=Depends(get_db)):
    result=simulate(db,x.machine_outage_hours,x.extra_shift_hours,x.staffing_factor)
    decision=models.Decision(title=x.title,scenario=json.dumps(x.model_dump()),outcome=json.dumps(result))
    db.add(decision); db.commit(); db.refresh(decision)
    return {"decision_id":decision.id,**result}
@app.get("/api/decisions")
def decisions(db:Session=Depends(get_db)): return db.query(models.Decision).order_by(models.Decision.id.desc()).all()

@app.post("/api/import/preview")
async def import_preview(file: UploadFile=File(...)):
    suffix=Path(file.filename or "").suffix.lower()
    if suffix not in (".csv",".xlsx"): raise HTTPException(400,"Upload CSV or XLSX only")
    raw=await file.read()
    if len(raw)>10*1024*1024: raise HTTPException(413,"Maximum file size is 10 MB")
    tmp=Path("tmp")/f"{uuid.uuid4().hex}{suffix}"; tmp.parent.mkdir(exist_ok=True); tmp.write_bytes(raw)
    try:
        df=pd.read_csv(tmp) if suffix==".csv" else pd.read_excel(tmp)
        preview=df.head(8).where(pd.notna(df),None).to_dict(orient="records")
        return {"filename":file.filename,"rows":len(df),"columns":[{"name":str(c),"missing":int(df[c].isna().sum()),"dtype":str(df[c].dtype)} for c in df.columns],"duplicate_rows":int(df.duplicated().sum()),"preview":preview,"note":"Preview only: source file has not been imported into operational records."}
    except Exception as e: raise HTTPException(400,f"Could not parse file: {e}")
    finally: tmp.unlink(missing_ok=True)
