# NFR & Design — Unit 3: Rewards

## NFR Requirements
| ID | Requirement |
|---|---|
| SEC-01 | Redemption must validate item availability and balance atomically — no TOCTOU race |
| SEC-02 | All catalog routes require @require_role('customer') |
| REL-01 | Points deduction and Redemption record creation in single commit |
| USE-01 | Affordability clearly indicated per catalog item |

## Design Patterns

### Atomic Redemption
Points deduction and Redemption record created in a single `db.session.commit()`. If commit fails, neither change persists.

### Re-validation on Submit
Item active status and user balance re-checked at submit time, not just at page load. Prevents stale-page redemption of deactivated items.
