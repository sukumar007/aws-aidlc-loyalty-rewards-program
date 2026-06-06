# NFR Design Patterns — Unit 2: Core Customer

## Pattern 1: Atomic Transaction + Points Update
All transaction creation, points balance update, and tier recalculation happen within a single service call. The route handler calls one method; the service manages the commit.

## Pattern 2: URL-Preserved Filter State
Filter parameters (category, date_range, page) passed as GET query params so browser back/forward works and links are shareable.

## Pattern 3: Database-Level Aggregation
Annual spend and summary stats computed via SQLAlchemy `func.sum()` — never loaded into Python lists for aggregation.

## Pattern 4: Milestone Deduplication
Before creating a milestone notification, query for existing notification of type='milestone' with matching threshold in message. Prevents duplicate notifications on repeated transactions.

## Pattern 5: Lazy Tier Recalculation
Tier recalculation triggered only on transaction add — not on every page load. Dashboard reads `user.current_tier` directly from the User model (already up to date).
