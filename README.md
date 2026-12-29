# Idempotent Orders API

![screenshot](assets/screenshot.svg)

## Industry problem
Retries and double-clicks create duplicate orders and double charges when APIs lack idempotency, rate limits and safe pagination.

## Solution
REST API with token auth, Idempotency-Key replay protection, cursor pagination, ETag caching, rate limiting and an interactive API explorer frontend.

## Architecture
Python backend (auth, idempotency, ETag, pagination) + OpenAPI spec + explorer frontend.

## Run
```bash
python3 src/server.py
python3 tests/test_api.py
```

## Live app
GitHub Pages (enable Settings → Pages → Deploy from branch → main / root): https://umerhamodi.github.io/rest-api-service/

## Research references
- Idempotency-Key pattern prevents duplicate creates on retry.

Working tool: real inputs, browser-local save/history, JSON/CSV export, file import. Backend code included for server deployment. MIT License.

## Published industry research
- Anthropic: integration 46%, cost 43%, data 42% barriers
- Boomi: 61% data failures
- Frends: only 25.5% see real impact
- Freshworks: 25% complexity barrier

This project addresses these with runnable frontend+backend, tests and traceable output.
