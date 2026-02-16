# Feature: Authentication (Better Auth + JWT)

## Summary
Use Better Auth in JWT mode as the authentication provider. Frontend receives JWT and uses it for backend API calls.

## User Stories
- As a user, I can log in via Better Auth and obtain a JWT.
- As a user, my requests to the API are authenticated using JWT.

## Acceptance Criteria
- Login via Better Auth yields a JWT with `sub` claim representing the user id.
- Backend verifies token signature and `exp` claim.
- Missing/invalid token results in 401 responses.

## JWT Specs
- Secret sharing: backend reads `JWT_SECRET` from env. Better Auth must be configured to sign tokens with same `JWT_SECRET` (or provide a public key for RS256 and backend uses `JWT_PUBLIC_KEY`).
- Algorithm: `HS256` by default.
- Token expiry: tokens expire within 1 hour (configurable via `JWT_EXPIRY_SECONDS`), refresh flow optional.
- Header format: `Authorization: Bearer <token>`.
- Middleware: a FastAPI dependency validates token, checks `exp`, extracts `sub` as `user_id`, and returns `current_user` object.

## Security Rules
- Reject missing token -> 401.
- Reject invalid signature or expired token -> 401.
- Reject mismatched `user_id` in URL -> 403.
- Log authentication failures but avoid sensitive data in logs.
