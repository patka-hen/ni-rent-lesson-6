import pytest

from src.manager import Manager
from src.models import Parameters, Transfer


# Zadanie 1: Lista dłużników
def test_nobody_is_a_debtor_when_everyone_paid_the_rent():
    manager = Manager(Parameters())
    # w data/transfers.json każdy najemca przelał 2500 zł za 01/2025, czynsze to 1300-1500 zł
    debtors = manager.get_debtors(apartment_key='apart-polanka', month=1, year=2025)
    assert debtors == []


def test_everyone_is_a_debtor_when_nobody_paid():
    manager = Manager(Parameters())
    # brak przelewów za 02/2025
    debtors = manager.get_debtors(apartment_key='apart-polanka', month=2, year=2025)
    assert sorted(t.name for t in debtors) == ['Adam Kowalski', 'Ewa Adamska', 'Jan Nowak']


def test_debtors_with_own_test_data():
    # test niezależny od plików w katalogu data - sami ustalamy przelewy
    manager = Manager(Parameters())
    manager.transfers = [
        # Jan Nowak (czynsz 1500) płaci dokładnie czynsz w dwóch ratach -> nie jest dłużnikiem
        Transfer(tenant='tenant-1', amount_pln=1000.0, date='2025-03-02', settlement_year=2025, settlement_month=3),
        Transfer(tenant='tenant-1', amount_pln=500.0, date='2025-03-09', settlement_year=2025, settlement_month=3),
        # Adam Kowalski (czynsz 1400) płaci za mało -> dłużnik
        Transfer(tenant='tenant-2', amount_pln=1399.99, date='2025-03-03', settlement_year=2025, settlement_month=3),
        # Ewa Adamska (czynsz 1300) płaci, ale za inny miesiąc -> w marcu dłużnik
        Transfer(tenant='tenant-3', amount_pln=1300.0, date='2025-04-03', settlement_year=2025, settlement_month=4),
    ]

    debtors = manager.get_debtors(apartment_key='apart-polanka', month=3, year=2025)
    assert sorted(t.name for t in debtors) == ['Adam Kowalski', 'Ewa Adamska']

    debtors = manager.get_debtors(apartment_key='apart-polanka', month=4, year=2025)
    assert sorted(t.name for t in debtors) == ['Adam Kowalski', 'Jan Nowak']


def test_debtors_for_unknown_apartment_and_wrong_month():
    manager = Manager(Parameters())
    assert manager.get_debtors(apartment_key='apart-nie-istnieje', month=1, year=2025) == []
    with pytest.raises(ValueError):
        manager.get_debtors(apartment_key='apart-polanka', month=13, year=2025)
