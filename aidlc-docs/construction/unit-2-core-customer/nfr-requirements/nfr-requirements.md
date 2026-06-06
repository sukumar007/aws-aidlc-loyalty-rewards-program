# NFR Requirements — Unit 2: Core Customer

## Performance
| ID | Requirement |
|---|---|
| PERF-01 | Dashboard must load within 1 second for up to 1,000 customers |
| PERF-02 | Transaction list queries must use indexed user_id and date columns |
| PERF-03 | Annual spend aggregation must use a single SQL SUM query, not Python iteration |

## Reliability
| ID | Requirement |
|---|---|
| REL-01 | Transaction creation and points update must be atomic (single db.session.commit) |
| REL-02 | Tier recalculation failure must not roll back the transaction creation |

## Usability
| ID | Requirement |
|---|---|
| USE-01 | Dashboard must show meaningful empty states for new customers with no transactions |
| USE-02 | Transaction filter state must be preserved in URL query parameters |
| USE-03 | Add transaction form must show validation errors inline |

## Security
| ID | Requirement |
|---|---|
| SEC-01 | All customer routes require @login_required and role='customer' |
| SEC-02 | Transaction queries must always filter by current_user.id — no cross-user data access |
