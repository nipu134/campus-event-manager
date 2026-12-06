# GitHub Issues (create these first; one issue per branch)

| # | Title | Labels | Branch |
|---|-------|--------|--------|
| 1 | Set up database schema and project skeleton | chore | chore/1-db-schema |
| 2 | Users: registration and login | feature | feature/2-user-auth |
| 3 | Events: create, view and list events | feature | feature/3-events |
| 4 | Pricing: role-based ticket price (Strategy) | feature | feature/4-pricing-strategy |
| 5 | Notifications: in-app and email channels (Factory, Adapter) | feature | feature/5-notifications |
| 6 | Registration: register for an event, capacity check, observers | feature | feature/6-registration |
| 7 | Reports: per-event and overall summaries | feature | feature/7-reports |
| 8 | REST API and application factory | feature | feature/8-rest-api |
| 9 | Bug: registering twice for the same event returns HTTP 500 | bug | fix/9-duplicate-registration |
| 10 | Document the API with OpenAPI and Swagger UI (new tool) | documentation | feature/10-openapi-docs |
| 11 | Home page that lists events plus Selenium smoke test | feature | feature/11-web-ui |
| 14 | Web page: forms for sign-up, login, events, registration, notifications, report; demo data | feature | feature/14-web-ui-forms |
| 12 | Send SMS confirmations (proposal) | feature | feature/12-sms-channel-shortcut (rejected) |

Branch naming: `feature/<issue#>-name`, `fix/<issue#>-name`, `chore/<issue#>-name`, `docs/<issue#>-name`.
Commit style: `test:` (red), `feat:` / `fix:` (green), `chore:`, `docs:` with the issue number.
