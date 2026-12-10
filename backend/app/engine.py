from datetime import date
from sqlalchemy.orm import Session
from . import models

def schedule_order(db: Session, order: models.Order):
    product = db.get(models.Product, order.product_id)
    machines = db.query(models.Machine).filter(models.Machine.status == "available").all()
    if not product or not machines:
        return {"feasible": False, "reason": "Product or available machine configuration is missing."}
    rate = sum(m.capacity_per_hour * m.availability for m in machines)
    hours = order.quantity * product.process_hours_per_unit
    capacity_hours = order.quantity / rate if rate else float("inf")
    estimate = max(hours, capacity_hours)
    return {
        "feasible": True,
        "order_id": order.id,
        "estimated_hours": round(estimate, 2),
        "available_capacity_per_hour": round(rate, 2),
        "machine_count": len(machines),
        "due_date": order.due_date,
        "assumptions": ["Configured machine capacities and availability are used.", "This first-pass planner does not model detailed stage precedence, changeovers or worker skills."]
    }

def simulate(db: Session, outage: float, extra_shift: float, staffing: float):
    machines = db.query(models.Machine).all()
    if not machines:
        return {"feasible": False, "reason": "Configure at least one machine."}
    nominal = sum(m.capacity_per_hour * m.availability for m in machines)
    baseline_hours = 8.0
    scenario_rate = nominal * staffing
    lost_capacity = max(0, outage) * nominal
    scenario_hours = max(0, baseline_hours + outage - extra_shift)
    return {
        "baseline_capacity_per_8h": round(nominal * 8, 2),
        "scenario_capacity": round(max(0, scenario_rate * scenario_hours - lost_capacity), 2),
        "capacity_change_percent": round(((max(0, scenario_rate * scenario_hours - lost_capacity) / max(nominal * 8, 0.001)) - 1) * 100, 1),
        "assumptions": ["Eight-hour baseline shift.", "Outage is applied to aggregate configured capacity.", "Staffing factor scales effective capacity.", "Scenario outputs are deterministic estimates, not guaranteed production."]
    }
