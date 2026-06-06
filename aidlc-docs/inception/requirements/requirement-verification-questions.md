# Requirements Clarification Questions
# PremiumCard Financial Services - Loyalty & Rewards Program

Please answer each question by filling in the letter choice after the `[Answer]:` tag.
If none of the options match your needs, choose the last option (Other) and describe your preference.
Let me know when you're done.

---

## Section 1: Security Extension

## Question 1
Should security extension rules be enforced for this project?

A) Yes — enforce all SECURITY rules as blocking constraints (recommended for production-grade applications)
B) No — skip all SECURITY rules (suitable for PoCs, prototypes, and experimental projects)
C) Other (please describe after [Answer]: tag below)

[Answer]: No

---

## Section 2: Application Scope & Users

## Question 2
Who are the primary users of this application?

A) Customers only (cardholders viewing their points, tiers, and redeeming rewards)
B) Customers + Admin staff (cardholders + internal staff managing the program)
C) Customers + Admin + Partners (cardholders + internal staff + merchant/partner portal)
D) Other (please describe after [Answer]: tag below)

[Answer]: B

## Question 3
What is the expected number of customer accounts for the initial version?

A) Small scale — up to 1,000 customers (demo/pilot)
B) Medium scale — up to 10,000 customers
C) Large scale — up to 100,000+ customers
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Section 3: Core Features & Functionality

## Question 4
Which core features are required for the initial release? (Select the most complete option)

A) Basic — Customer dashboard, points balance, transaction history, tier display
B) Standard — Basic + points earning simulation, rewards catalog browsing, redemption requests
C) Full — Standard + real-time analytics, spending insights, notifications, milestone tracking
D) Other (please describe after [Answer]: tag below)

[Answer]: B

## Question 5
How should transactions/spending be recorded in the system?

A) Manual entry — Admin or customer manually enters transactions
B) Simulated — Pre-loaded sample transactions with ability to add new ones via UI
C) Bulk import — CSV/file upload of transaction data
D) Other (please describe after [Answer]: tag below)

[Answer]: B

## Question 6
What spending categories should be supported for the point multiplier system?

A) Basic set — Dining, Travel, Groceries, Gas (4 categories)
B) Standard set — Dining, Travel, Groceries, Gas, Shopping, Entertainment, Healthcare (7 categories)
C) Full set — All of the above plus Hotels, Airlines, Streaming, Utilities, Online Shopping (12+ categories)
D) Other (please describe after [Answer]: tag below)

[Answer]: B

## Question 7
What redemption options should be available in the rewards catalog?

A) Cashback only
B) Cashback + Travel (flights, hotels)
C) Cashback + Travel + Merchandise + Experiences
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## Section 4: Tier System

## Question 8
How should tier progression work?

A) Annual spend-based — Tier determined by total annual spending amount
B) Points-based — Tier determined by cumulative points earned
C) Both — Tier can be achieved via either annual spend or points threshold
D) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 9
Should tier benefits be displayed and enforced in the application?

A) Display only — Show tier benefits as informational content, no enforcement
B) Enforce multipliers — Apply tier-specific point multipliers automatically on transactions
C) Full enforcement — Apply multipliers + unlock exclusive catalog items + show tier-specific offers
D) Other (please describe after [Answer]: tag below)

[Answer]: A

---

## Section 5: Analytics & Reporting

## Question 10
What analytics and reporting features are needed?

A) Basic — Points balance, tier status, recent transactions
B) Standard — Basic + spending by category charts, points earning history, redemption history
C) Comprehensive — Standard + personalized recommendations, spending trends, milestone progress, goal tracking
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## Section 6: UI/UX & Design

## Question 11
What is the desired visual design style for the frontend?

A) Professional/Corporate — Clean, minimal, business-focused (similar to banking portals)
B) Premium/Luxury — Rich visuals, gold/dark color scheme, premium feel (inspired by Amex Platinum)
C) Modern/Vibrant — Colorful, engaging, consumer-friendly (similar to fintech apps)
D) Other (please describe after [Answer]: tag below)

[Answer]: A

## Question 12
Should the application be responsive (mobile-friendly)?

A) Desktop only — Optimized for desktop browsers only
B) Responsive — Works well on both desktop and mobile browsers
C) Mobile-first — Primarily designed for mobile with desktop support
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## Section 7: Authentication & Security

## Question 13
What authentication approach should be used?

A) Simple login — Username/email + password (no registration flow, pre-seeded accounts)
B) Full auth — Registration, login, password reset, session management
C) Demo mode — No authentication, single shared demo account
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## Section 8: Data & Sample Content

## Question 14
Should the application be pre-loaded with sample/demo data?

A) Yes — Pre-load with realistic sample customers, transactions, and rewards catalog items
B) Minimal — Pre-load only the rewards catalog; customers start fresh
C) No — Empty database, all data entered manually
D) Other (please describe after [Answer]: tag below)

[Answer]: Yes

## Question 15
How many sample customers and transactions should be pre-loaded (if applicable)?

A) Minimal — 3-5 customers, 10-20 transactions each
B) Standard — 10-20 customers, 50-100 transactions each
C) Rich — 50+ customers, 200+ transactions each for realistic analytics
D) Other (please describe after [Answer]: tag below)

[Answer]: Minimal

---

## Section 9: Technical Preferences

## Question 16
The intent.md specifies Python Flask with in-memory database. Should this be confirmed as the tech stack?

A) Yes — Python Flask + in-memory database (SQLite in-memory or Python dict/list structures)
B) Python Flask + SQLite file-based (persists between restarts, still local/no external deps)
C) Python Flask + SQLAlchemy with SQLite (ORM-based, file-based persistence)
D) Other (please describe after [Answer]: tag below)

[Answer]: C

## Question 17
Should the application include a REST API layer (separate from the Flask HTML views)?

A) No — HTML-only Flask app with server-side rendering (Jinja2 templates)
B) Yes — REST API endpoints + HTML frontend (API-first with Flask serving both)
C) Yes — REST API only (JSON responses, no server-side HTML rendering)
D) Other (please describe after [Answer]: tag below)

[Answer]: B

---

## Section 10: Notifications & Engagement

## Question 18
What notification/engagement features should be included?

A) None — No notifications needed
B) In-app only — Notification banner/feed within the dashboard (no email)
C) In-app + simulated email — Show notification log, simulate email content (no actual sending)
D) Other (please describe after [Answer]: tag below)

[Answer]: C
