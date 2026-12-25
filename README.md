# smartlogi-delivery-management-system
A modular delivery management system built with FastAPI, PostgreSQL, and SQLAlchemy. Features parcel lifecycle management, delivery tracking, courier assignment, REST API documentation, and an AI-powered customer support chatbot integrated with an external LLM API.

## Authentication

Set `JWT_SECRET_KEY` in `.env` to a cryptographically random value of at least 32 characters. For example, generate one with `python -c "import secrets; print(secrets.token_urlsafe(32))"`. Access tokens expire after 30 minutes by default; configure `ACCESS_TOKEN_EXPIRE_MINUTES` to change this.

`POST /auth/login` returns an `access_token` and `token_type` alongside the existing user fields. Send the token as `Authorization: Bearer <access_token>` to `GET /auth/me` to validate it and retrieve the authenticated user.
