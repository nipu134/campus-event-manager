from unittest.mock import Mock
from app.reports import ReportService

EVENT = {"id": 2, "title": "Fest", "date": "2026-12-20", "capacity": 3, "fee": 100.0}


def build():
    events, regs = Mock(), Mock()
    events.get.return_value = EVENT
    events.list_all.return_value = [EVENT]
    regs.list_for_event.return_value = [{"amount": 50.0}, {"amount": 100.0}]
    return ReportService(regs, events)


def test_event_summary_counts_seats_and_revenue():
    summary = build().event_summary(2)
    assert summary == {"event_id": 2, "title": "Fest", "registered": 2,
                       "seats_left": 1, "revenue": 150.0}


def test_overall_summary_totals_all_events():
    overall = build().overall_summary()
    assert overall["events"] == 1
    assert overall["total_registrations"] == 2
    assert overall["total_revenue"] == 150.0


def test_event_summary_for_missing_event_raises_lookup_error():
    import pytest
    service = build()
    service.event_repo.get.return_value = None
    with pytest.raises(LookupError):
        service.event_summary(99)
