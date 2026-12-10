import pytest
import algorithms
import billing
import models
import vps
def test_round_up_kg():
    assert billing.round_up_kg(2.3) == 3
    assert billing.round_up_kg(0.2) == 1
    assert billing.round_up_kg(4) == 4
def test_chargeable_weight():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5
    assert billing.chargeable_weight(7.2, 10, 10, 10) == 8
def test_parse_amount():
    assert billing.parse_amount("Rs 1,250") == 1250
    assert billing.parse_amount(" 980 ") == 980
    assert billing.parse_amount("Rs 5,000") == 5000
def test_discount_percent():
    assert billing.discount_percent(4999) == 0
    assert billing.discount_percent(5000) == 5
    assert billing.discount_percent(19999) == 5
    assert billing.discount_percent(20000) == 10
def test_add_line_creates_separate_lists():
    first = billing.add_line("Parcel A", 100)
    second = billing.add_line("Parcel B", 200)

    assert len(first) == 1
    assert len(second) == 1
    assert second[0]["description"] == "Parcel B"
def test_invoice_total_includes_first_line():
    lines = [
        {"description": "Parcel A", "amount": 3000},
        {"description": "Parcel B", "amount": 2500}
    ]

    result = billing.invoice_total(lines)

    assert result["subtotal"] == 5500
    assert result["discount"] == 275
    assert result["gst"] == 940
    assert result["total"] == 6165


def test_invoice_total_with_one_line():
    lines = [{"description": "Parcel A", "amount": 4000}]

    result = billing.invoice_total(lines)

    assert result["subtotal"] == 4000
    assert result["discount"] == 0
    assert result["gst"] == 720
    assert result["total"] == 4720
def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_standard_parcel_charge():
    p = models.make_parcel(
        "VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard"
    )
    assert p.charge() == 100


def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3


def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out
def test_invalid_service_raises_error():
    with pytest.raises(ValueError):
        models.make_parcel(
            "VPS1002", "ABC Stores", "Madurai", 2, "overnight"
        )


def test_duplicate_parcel_id_raises_error():
    hub = models.Hub("Main Hub")
    parcel = models.make_parcel(
        "VPS1003", "ABC Stores", "Madurai", 2, "standard"
    )

    hub.add(parcel)

    with pytest.raises(ValueError):
        hub.add(parcel)


def test_invalid_status_transition_raises_error():
    parcel = models.make_parcel(
        "VPS1004", "ABC Stores", "Chennai", 2, "standard"
    )

    parcel.advance()
    parcel.advance()
    parcel.advance()

    with pytest.raises(models.InvalidStatusError):
        parcel.advance()


def test_hub_count_by_status():
    hub = models.Hub("Main Hub")

    parcel1 = models.make_parcel(
        "VPS1005", "ABC Stores", "Madurai", 2, "standard"
    )
    parcel2 = models.make_parcel(
        "VPS1006", "XYZ Stores", "Chennai", 3, "express"
    )

    hub.add(parcel1)
    hub.add(parcel2)

    assert hub.count_by_status() == {"BOOKED": 2}