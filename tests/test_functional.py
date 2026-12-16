import pytest
from src.manager import Manager
from src.models import Parameters, ApartmentSettlement, TenantSettlement

def test_settlement_due_between_tenants_and_apartment():
    manager = Manager(Parameters())

    settlement: ApartmentSettlement = manager.get_settlement('apart-polanka', 2025, 1)
    tenants_settlements: list[TenantSettlement] = manager.create_tenants_settlements(settlement)

    assert len(tenants_settlements) == 3
    total_due = sum(ts.total_due_pln for ts in tenants_settlements)
    assert total_due == pytest.approx(settlement.total_due_pln)
    assert total_due == pytest.approx(910.0)
