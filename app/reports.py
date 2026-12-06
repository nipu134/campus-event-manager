"""Reports module: summaries built from events and registrations."""


class ReportService:
    def __init__(self, reg_repo, event_repo):
        self.reg_repo = reg_repo
        self.event_repo = event_repo

    def event_summary(self, event_id):
        event = self.event_repo.get(event_id)
        if event is None:
            raise LookupError(f"event {event_id} not found")
        regs = self.reg_repo.list_for_event(event_id)
        return {
            "event_id": event_id,
            "title": event["title"],
            "registered": len(regs),
            "seats_left": event["capacity"] - len(regs),
            "revenue": round(sum(r["amount"] for r in regs), 2),
        }

    def overall_summary(self):
        summaries = [self.event_summary(e["id"]) for e in self.event_repo.list_all()]
        return {
            "events": len(summaries),
            "total_registrations": sum(s["registered"] for s in summaries),
            "total_revenue": round(sum(s["revenue"] for s in summaries), 2),
        }
