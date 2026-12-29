# REST API Service

Zero-dependency Python REST API with token auth, CRUD, pagination, validation, health endpoint, and integration tests.

![Project screenshot](assets/screenshot.svg)

## Architecture
HTTP layer → auth middleware → in-memory repository (swap for Postgres) → JSON responses with consistent error shape.

## Run
```bash
API_TOKEN=demo-token python3 -m src.server 8000
```

## Test
```bash
python3 -m unittest discover -s tests -v
```

## What this demonstrates
- Production-style structure, validation and error handling
- Automated tests with no paid service required for the demo
- Clear configuration through environment variables where applicable
- Honest scope: demo data is labelled and no fake customers or metrics are claimed

Built by Muhammad Umer Mubarik.
