# ADR 8: One shared database with tenant_id
Status: accepted

## Context
PolicyDesk serves multiple organisations (such as Acme and Globex) on one small server, with a tight budget and zero tolerance for cross-organisation data leaks.

## Options
1. One shared database with `tenant_id` on every business table (plus PostgreSQL Row Level Security when scaling).
2. One separate SQLite/PostgreSQL database per customer organisation.
3. One database cluster with one schema per customer.

## Decision
Use one shared database with `tenant_id` filtered in every repository query, backed by automated cross-tenant isolation tests and a tested PostgreSQL Row Level Security script (`db/postgres/schema_rls.sql`).

## Consequences
Simple backups, single schema migration path, and low idle cost for small customers. A bug in a query that forgets `tenant_id` would expose another organisation's data, so `AGENTS.md` enforces `tenant_id` filtering on every business query and evaluation checks `access_leaks == 0`.

## Strongest counter-argument (and answer)
*"Separate databases per customer give physical isolation so a missing WHERE clause can never leak."*
True, but managing N separate SQLite files or schemas multiplies migration, connection-pool, backup, and monitoring complexity—especially when scaling to hundreds of small tenants. Using `tenant_id` now plus PostgreSQL RLS (enforced at the database engine level) gives strong isolation without operational sprawl.

## Revisit when
A regulated enterprise customer contractually requires physical database or region isolation, or one large customer's write load starves others.
