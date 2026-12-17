# Endpoints that must never be cached

- POST /register – Handles new user credentials; caching could expose or replay sensitive signup data.
- POST /login – Returns a JWT access token for a specific user; caching could leak tokens between users.
- GET /recipes – Response depends on the authenticated user (public vs private recipes); caching could mix data between users and break authorization.
