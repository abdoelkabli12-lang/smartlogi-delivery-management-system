# smartlogi-delivery-management-system
A modular delivery management system built with FastAPI, PostgreSQL, and SQLAlchemy. Features parcel lifecycle management, delivery tracking, courier assignment, REST API documentation, and an AI-powered customer support chatbot integrated with an external LLM API.

## Authentication

Set `JWT_SECRET_KEY` in `.env` to a cryptographically random value of at least 32 characters. For example, generate one with `python -c "import secrets; print(secrets.token_urlsafe(32))"`. Access tokens expire after 30 minutes by default; configure `ACCESS_TOKEN_EXPIRE_MINUTES` to change this.

`POST /auth/login` returns an `access_token` and `token_type` alongside the existing user fields. Send the token as `Authorization: Bearer <access_token>` to `GET /auth/me` to validate it and retrieve the authenticated user.

### Role-based access

Logistics endpoints require a valid Bearer token. Logistics managers can manage all logistics records and delete user accounts. Senders can manage their own client profile and create/read parcels tied to that profile. Couriers can read their own profile and assigned parcels, then record status/history only for assigned parcels. Recipients can manage their own profile and read their parcels and delivery history. Only managers can manage zones, create/delete profiles, modify/delete parcels, or delete users. Public registration always creates a sender account; provision logistics-manager, courier, and recipient accounts through the database/seed process.
