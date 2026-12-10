from app.engine import simulate

class FakeQuery:
    def all(self):
        class Machine:
            capacity_per_hour = 100
            availability = 0.9
        return [Machine()]

class FakeDB:
    def query(self, _model):
        return FakeQuery()

def test_scenario_calculates_capacity_and_documents_assumptions():
    result = simulate(FakeDB(), outage=1, extra_shift=2, staffing=1)
    assert result["baseline_capacity_per_8h"] == 720.0
    assert result["scenario_capacity"] >= 0
    assert result["assumptions"]
