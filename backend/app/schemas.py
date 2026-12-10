from pydantic import BaseModel, Field
from typing import Optional

class MachineIn(BaseModel):
    name: str
    stage: str
    capacity_per_hour: float = Field(gt=0)
    availability: float = Field(default=1, ge=0, le=1)
class ProductIn(BaseModel):
    name: str
    category: str = "Food"
    unit: str = "kg"
    process_hours_per_unit: float = Field(gt=0)
class MaterialIn(BaseModel):
    name: str
    unit: str = "kg"
    unit_cost: float = Field(default=0, ge=0)
class LotIn(BaseModel):
    material_id: int
    lot_code: str
    quantity: float = Field(gt=0)
    expiry_date: Optional[str] = None
class OrderIn(BaseModel):
    order_code: str
    product_id: int
    quantity: float = Field(gt=0)
    due_date: str
    priority: str = "normal"
class ProductionIn(BaseModel):
    order_id: int
    good_quantity: float = Field(ge=0)
    rejected_quantity: float = Field(default=0, ge=0)
class QualityIn(BaseModel):
    order_id: int
    check_name: str
    result: str
    notes: str = ""
class DowntimeIn(BaseModel):
    machine_id: int
    duration_minutes: float = Field(gt=0)
    reason: str
class ScenarioIn(BaseModel):
    title: str
    machine_outage_hours: float = Field(default=0, ge=0)
    extra_shift_hours: float = Field(default=0, ge=0)
    staffing_factor: float = Field(default=1, gt=0, le=2)
