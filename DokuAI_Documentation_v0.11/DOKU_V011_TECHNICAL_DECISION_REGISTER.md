# Doku v0.11 Technical Decision Register

| ID | Decision | Status |
|---|---|---|
| TEC-001 | Python as primary development language | Accepted |
| TEC-002 | KivyMD as primary desktop interface | Accepted |
| TEC-003 | Django as primary backend | Accepted |
| TEC-004 | Django REST Framework for APIs | Accepted |
| TEC-005 | Independent Django-powered web applications | Accepted |
| TEC-006 | Shared backend services for desktop and web | Accepted |
| TEC-007 | Modular monolith before microservices | Accepted |
| TEC-008 | Local Django backend architecture | Accepted |
| TEC-009 | SQLite for suitable single-node prototype | Working baseline |
| TEC-010 | PostgreSQL for production multi-user deployment | Recommended baseline |
| TEC-011 | Component execution separate from Django request processing | Accepted |
| TEC-012 | Multi-process component runtime | Accepted |
| TEC-013 | Isolated third-party component execution | Accepted |
| TEC-014 | Database-backed durable event/task state initially | Accepted |
| TEC-015 | Transactional outbox for reliable events | Accepted |
| TEC-016 | Persistent background task execution | Accepted |
| TEC-017 | Formal API and service contracts | Accepted |
| TEC-018 | Single-computer prototype first | Accepted |
| TEC-019 | Local-first business operations | Accepted |
| TEC-020 | Distributed task execution rather than live-process migration | Accepted |
| TEC-021 | Rented GPU infrastructure for early AI experiments | Recommended baseline |
| TEC-022 | Separate Prime, customer data and AI processing responsibilities | Accepted |
| TEC-023 | Automated testing and controlled releases | Recommended baseline |
| TEC-024 | Incremental development and deployment | Accepted |

## Candidate Technologies Requiring Validation

The following require prototype evaluation:

- Background-job framework.
- Message broker.
- Web frontend technology.
- Desktop packaging.
- Container strategy.
- Real-time communication transport.
- Operating-system sandbox mechanisms.

Select maintained and compatible versions at implementation time.

## Technical Risks Requiring Prototypes

1. KivyMD cross-platform behaviour.
2. Third-party component sandboxing.
3. Offline conflict resolution.
4. Printer and scanner drivers.
5. GPU cost and availability.
6. Video and CCTV compatibility.
7. Payment integrations.
8. Localisation and accounting requirements.
9. Multi-tenant data isolation.
10. Multi-monitor workspace behaviour.

## Status Interpretation

The technical architecture is a working baseline.

Technology candidates must pass feasibility, security and performance testing before being treated as final production choices.