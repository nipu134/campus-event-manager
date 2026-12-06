# Pull request notes

| PR for | Outcome | Review note |
|--------|---------|-------------|
| #1-#6, #8-#10 | Accepted | Tests green in CI, one reviewer approval. |
| #7 Reports | Changes requested, then accepted | Reviewer found `event_summary` crashed with a TypeError for an unknown event. A failing test was added, then `LookupError` was raised (API returns 404). |
| #11 Web UI | Accepted after conflict resolution | Conflicted with #10 in README.md and app/__init__.py (see below). |
| #12 SMS shortcut | Rejected (closed, not merged) | It hard-codes a channel check inside RegistrationService and bypasses NotifierFactory, so every new channel would edit the service (violates Open/Closed). Resubmit as `factory.create("sms")` plus a new Notifier class. |

## Merge conflict (PR #11 merged after PR #10)
Both branches started from the same commit and both added one line right after `python run.py` in README.md, and one `register_blueprint` block in `app/__init__.py`.
Git could not decide the order, so it reported CONFLICT in both files.
Resolution: kept both sides (docs URL line and web page URL line in README; both blueprints registered in the factory), removed the conflict markers, re-ran all tests (50 passed, 1 skipped), then committed the merge.
