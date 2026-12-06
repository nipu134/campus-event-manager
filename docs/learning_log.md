# Learning log: OpenAPI / Swagger UI (self-directed tool)

Draft: edit dates, hours and resource opinions to match what you actually did.

| Step | What was done | Result |
|------|---------------|--------|
| 1 | Read why API documentation drifts from code and compared Swagger/OpenAPI with Postman collections | Chose OpenAPI: spec is text in Git, reviewable in PRs, and testable |
| 2 | Learned the structure of an OpenAPI 3 file: paths, parameters, requestBody, responses, components | Wrote app/openapi.yaml for all 9 endpoints |
| 3 | Served the spec as /openapi.json and a Swagger UI page at /docs | Endpoints can be tried from the browser |
| 4 | Wrote a test (TDD) that fails if a Flask route is missing from the spec | The documentation can no longer silently go out of date |
| 5 | First attempt used `<int:event_id>` in spec paths; tests showed OpenAPI needs `{event_id}` | Added a regex conversion in the test |

## Challenges
- Flask route syntax and OpenAPI path syntax differ.
- Swagger UI loads scripts from a CDN, so it cannot be tested offline; only the spec and the served page are tested.
- 409 response for duplicates had to be added to the spec after bug #9.

## Evaluation of resources (edit with your honest opinion)
- Official OpenAPI Specification and Swagger UI documentation: accurate and complete but dense for a beginner.
- Short tutorials/videos: quick to start but often skip error responses and components.
- AI assistant: fast for generating the first YAML draft; every part was read and checked against the running routes.
