# User Stories
# PremiumCard Financial Services — Loyalty & Rewards Program

**Breakdown Approach**: Persona-Based (Customer stories, then Admin stories)
**Estimates**: Fibonacci (1, 2, 3, 5, 8, 13)
**Prioritization**: MoSCoW (Must Have, Should Have, Could Have, Won't Have)
**Acceptance Criteria**: Standard (3–5 bullet points per story)

---

## Story Map

| User Journey | Phase 1 — Core | Phase 2 — Engagement | Phase 3 — Insights |
|---|---|---|---|
| **Authentication** | Register, Login, Logout | Password Reset | — |
| **Customer Dashboard** | Points balance, Tier status, Recent transactions | Tier progress bar, Notifications feed | — |
| **Transaction History** | View transactions, Filter by category/date | Add transaction (simulate) | — |
| **Rewards Catalog** | Browse catalog, View item details | Filter by category | — |
| **Redemption** | Redeem reward, View redemption history | — | — |
| **Spending Analytics** | Spending by category chart | Points earning history chart | Redemption history list |
| **Notifications** | In-app notification feed | Simulated email log (Admin) | — |
| **Admin Dashboard** | Program overview stats | — | — |
| **Customer Management** | View customer list, View customer profile | Add transaction for customer | — |
| **Catalog Management** | Add/edit/deactivate catalog items | — | — |
| **Category Config** | View multipliers | Update multipliers | — |

---

## CUSTOMER STORIES

---

### Epic 1: Authentication

---

#### US-001: Customer Registration
**As a** new cardholder,
**I want to** register for an account using my name, email, and password,
**so that** I can access the loyalty program and start earning rewards.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Must Have |
| **Estimate** | 3 |

**Acceptance Criteria:**
- Given I am on the registration page, when I submit valid name, email, and password, then my account is created and I am redirected to the dashboard
- Given I submit a registration form, when the email is already registered, then I see a clear error message and the form is not submitted
- Given I submit a registration form, when the password is fewer than 8 characters, then I see a validation error before submission
- Given registration succeeds, then my account starts at Bronze tier with 0 points balance
- Given registration succeeds, then I receive a welcome in-app notification

---

#### US-002: Customer Login
**As a** registered cardholder,
**I want to** log in with my email and password,
**so that** I can securely access my loyalty account.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Must Have |
| **Estimate** | 2 |

**Acceptance Criteria:**
- Given I am on the login page, when I enter valid credentials, then I am redirected to my dashboard
- Given I enter an incorrect password or unregistered email, then I see a generic error message (no indication of which field is wrong)
- Given I am logged in, when I navigate to the login page, then I am redirected to my dashboard
- Given my session has expired, then I am redirected to the login page with an informational message

---

#### US-003: Customer Logout
**As a** logged-in cardholder,
**I want to** log out of my account,
**so that** my account is secure when I am done.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Must Have |
| **Estimate** | 1 |

**Acceptance Criteria:**
- Given I click the logout button, then my session is invalidated and I am redirected to the login page
- Given I have logged out, when I navigate to a protected page, then I am redirected to the login page

---

#### US-004: Password Reset
**As a** cardholder who has forgotten my password,
**I want to** reset my password,
**so that** I can regain access to my account.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Should Have |
| **Estimate** | 3 |

**Acceptance Criteria:**
- Given I submit my email on the password reset page, when the email is registered, then a simulated reset token/link is displayed on screen
- Given I submit my email, when the email is not registered, then I see a generic confirmation message (no account enumeration)
- Given I use a valid reset token, then I can set a new password and am redirected to login
- Given I use an expired or invalid token, then I see a clear error message

---

### Epic 2: Customer Dashboard

---

#### US-005: View Points Balance and Tier
**As a** cardholder,
**I want to** see my current points balance and tier on my dashboard,
**so that** I know my rewards status at a glance.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Must Have |
| **Estimate** | 2 |

**Acceptance Criteria:**
- Given I am on my dashboard, then I can see my current points balance prominently displayed
- Given I am on my dashboard, then I can see my current tier (Bronze, Silver, Gold, or Platinum) with a visual indicator
- Given I am on my dashboard, then I can see my total annual spend for the current calendar year
- Given my annual spend crosses a tier threshold, then my tier is updated and reflected on the dashboard immediately

---

#### US-006: View Tier Progress
**As a** cardholder,
**I want to** see how close I am to the next tier,
**so that** I am motivated to spend more to unlock better benefits.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Must Have |
| **Estimate** | 2 |

**Acceptance Criteria:**
- Given I am on my dashboard, then I can see a progress bar showing my annual spend toward the next tier threshold
- Given I am on my dashboard, then I can see the spend amount remaining to reach the next tier
- Given I am already at Platinum tier, then the progress section shows a "Maximum Tier Achieved" message instead of a progress bar

---

#### US-007: View Recent Transactions on Dashboard
**As a** cardholder,
**I want to** see my most recent transactions on my dashboard,
**so that** I can quickly review recent activity without navigating away.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Must Have |
| **Estimate** | 2 |

**Acceptance Criteria:**
- Given I am on my dashboard, then I can see the 5 most recent transactions with date, merchant, amount, category, and points earned
- Given I have no transactions, then I see a friendly empty state message
- Given I click "View All Transactions", then I am taken to the full transaction history page

---

#### US-008: View In-App Notifications
**As a** cardholder,
**I want to** see notifications about my account activity and milestones,
**so that** I stay informed about my rewards progress.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Should Have |
| **Estimate** | 3 |

**Acceptance Criteria:**
- Given I am on my dashboard, then I can see a notifications feed showing recent notifications
- Given I reach a points milestone (1,000 / 5,000 / 10,000 points), then a notification appears in my feed
- Given my tier is upgraded, then a tier upgrade notification appears in my feed
- Given I complete a redemption, then a redemption confirmation notification appears in my feed
- Given I have no notifications, then I see a friendly empty state message

---

### Epic 3: Transaction History

---

#### US-009: View Full Transaction History
**As a** cardholder,
**I want to** view my complete transaction history,
**so that** I can review all my spending and points earned.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Must Have |
| **Estimate** | 3 |

**Acceptance Criteria:**
- Given I am on the transaction history page, then I can see all my transactions with date, merchant, amount, category, and points earned
- Given I have many transactions, then they are displayed in reverse chronological order (newest first)
- Given I have no transactions, then I see a friendly empty state message

---

#### US-010: Filter Transactions by Category and Date
**As a** cardholder,
**I want to** filter my transaction history by category and date range,
**so that** I can find specific transactions and understand my spending patterns.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Should Have |
| **Estimate** | 3 |

**Acceptance Criteria:**
- Given I am on the transaction history page, then I can filter by spending category (All, Dining, Travel, Groceries, Gas, Shopping, Entertainment, Healthcare)
- Given I apply a category filter, then only transactions in that category are shown
- Given I am on the transaction history page, then I can filter by date range (Last 30 days, Last 90 days, Last 12 months, All time)
- Given I apply a date filter, then only transactions within that range are shown
- Given no transactions match the applied filters, then I see a "No transactions found" message

---

#### US-011: Add a Simulated Transaction
**As a** cardholder,
**I want to** add a new simulated transaction,
**so that** I can see how spending in different categories affects my points balance.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Should Have |
| **Estimate** | 3 |

**Acceptance Criteria:**
- Given I am on the transaction history page, then I can access an "Add Transaction" form
- Given I submit a valid transaction (merchant, amount, category, date), then it is saved and appears at the top of my transaction list
- Given the transaction is saved, then my points balance is updated immediately based on the category multiplier
- Given I submit an invalid amount (negative or zero), then I see a validation error
- Given the transaction is saved, then my annual spend and tier are recalculated

---

### Epic 4: Rewards Catalog & Redemption

---

#### US-012: Browse Rewards Catalog
**As a** cardholder,
**I want to** browse the rewards catalog,
**so that** I can discover available rewards and plan my redemptions.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Must Have |
| **Estimate** | 2 |

**Acceptance Criteria:**
- Given I am on the catalog page, then I can see all active catalog items with name, description, category, and points cost
- Given I am on the catalog page, then I can filter items by category (All, Cashback, Travel)
- Given a catalog item is deactivated, then it does not appear in the catalog
- Given I have insufficient points for an item, then the item is shown with a visual indicator that I cannot afford it yet

---

#### US-013: Redeem a Reward
**As a** cardholder,
**I want to** redeem a reward from the catalog,
**so that** I can get value from my accumulated points.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Must Have |
| **Estimate** | 5 |

**Acceptance Criteria:**
- Given I have sufficient points, when I click "Redeem" on a catalog item and confirm, then the redemption is processed and my points balance is reduced by the item's cost
- Given I have insufficient points, then the "Redeem" button is disabled and I see a message showing how many more points I need
- Given a redemption is successful, then I see a confirmation message and a notification is added to my feed
- Given a redemption is successful, then it appears in my redemption history
- Given I attempt to redeem an item that has been deactivated since I loaded the page, then I see an error message and my points are not deducted

---

#### US-014: View Redemption History
**As a** cardholder,
**I want to** view my redemption history,
**so that** I can track what rewards I have redeemed.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Should Have |
| **Estimate** | 2 |

**Acceptance Criteria:**
- Given I am on the redemption history page, then I can see all my past redemptions with item name, points spent, and redemption date
- Given I have no redemptions, then I see a friendly empty state message
- Given redemptions are listed, then they are shown in reverse chronological order

---

### Epic 5: Spending Analytics

---

#### US-015: View Spending by Category Chart
**As a** cardholder,
**I want to** see a chart of my spending broken down by category,
**so that** I can understand where I spend the most and which categories earn me the most points.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Should Have |
| **Estimate** | 5 |

**Acceptance Criteria:**
- Given I am on the analytics page, then I can see a chart (pie or bar) showing my spending distribution across categories
- Given I select a date range filter, then the chart updates to reflect only transactions in that period
- Given I have no transactions in the selected period, then I see a friendly empty state message
- Given I hover over a chart segment, then I see the category name, total spend, and percentage

---

#### US-016: View Points Earning History Chart
**As a** cardholder,
**I want to** see a chart of my points earned over time,
**so that** I can track my rewards accumulation trend.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Should Have |
| **Estimate** | 5 |

**Acceptance Criteria:**
- Given I am on the analytics page, then I can see a line or bar chart showing points earned per month
- Given I select a date range filter, then the chart updates accordingly
- Given I have no transactions in the selected period, then I see a friendly empty state message

---

#### US-017: View Redemption History on Analytics Page
**As a** cardholder,
**I want to** see my redemption history on the analytics page,
**so that** I have a complete picture of my rewards activity in one place.

| Attribute | Value |
|---|---|
| **Persona** | Customer |
| **Priority** | Could Have |
| **Estimate** | 2 |

**Acceptance Criteria:**
- Given I am on the analytics page, then I can see a list of my past redemptions with item name, points spent, and date
- Given I have no redemptions, then I see a friendly empty state message

---

## ADMIN STORIES

---

### Epic 6: Admin Authentication

---

#### US-018: Admin Login
**As an** admin,
**I want to** log in with my admin credentials,
**so that** I can access the program management portal.

| Attribute | Value |
|---|---|
| **Persona** | Admin |
| **Priority** | Must Have |
| **Estimate** | 2 |

**Acceptance Criteria:**
- Given I am on the login page, when I enter valid admin credentials, then I am redirected to the admin dashboard
- Given I enter invalid credentials, then I see a generic error message
- Given I am logged in as admin, then I can see admin-only navigation items
- Given a customer tries to access an admin page, then they are redirected with an "Access Denied" message

---

#### US-019: Admin Logout
**As an** admin,
**I want to** log out of the admin portal,
**so that** the system is secure when I am done.

| Attribute | Value |
|---|---|
| **Persona** | Admin |
| **Priority** | Must Have |
| **Estimate** | 1 |

**Acceptance Criteria:**
- Given I click logout, then my session is invalidated and I am redirected to the login page
- Given I have logged out, when I navigate to an admin page, then I am redirected to the login page

---

### Epic 7: Admin Dashboard

---

#### US-020: View Program Overview Dashboard
**As an** admin,
**I want to** see a program overview dashboard with key metrics,
**so that** I can monitor the health and performance of the loyalty program.

| Attribute | Value |
|---|---|
| **Persona** | Admin |
| **Priority** | Must Have |
| **Estimate** | 5 |

**Acceptance Criteria:**
- Given I am on the admin dashboard, then I can see total number of registered customers
- Given I am on the admin dashboard, then I can see total points issued across all customers
- Given I am on the admin dashboard, then I can see total number of redemptions processed
- Given I am on the admin dashboard, then I can see a breakdown of top spending categories by total transaction volume
- Given I am on the admin dashboard, then I can see a summary of customers per tier (Bronze, Silver, Gold, Platinum counts)

---

### Epic 8: Customer Management

---

#### US-021: View Customer List
**As an** admin,
**I want to** view a list of all registered customers,
**so that** I can quickly find and access any customer account.

| Attribute | Value |
|---|---|
| **Persona** | Admin |
| **Priority** | Must Have |
| **Estimate** | 3 |

**Acceptance Criteria:**
- Given I am on the customer list page, then I can see all customers with their name, email, tier, points balance, and join date
- Given there are many customers, then the list is paginated or scrollable
- Given I search or filter by name or email, then only matching customers are shown
- Given I click on a customer, then I am taken to their detailed profile page

---

#### US-022: View Customer Profile
**As an** admin,
**I want to** view a customer's full profile including transactions and redemptions,
**so that** I can support customers and investigate account issues.

| Attribute | Value |
|---|---|
| **Persona** | Admin |
| **Priority** | Must Have |
| **Estimate** | 3 |

**Acceptance Criteria:**
- Given I am on a customer's profile page, then I can see their personal details, tier, points balance, and annual spend
- Given I am on a customer's profile page, then I can see their full transaction history
- Given I am on a customer's profile page, then I can see their full redemption history
- Given I am on a customer's profile page, then I can see their notification history

---

#### US-023: Add Transaction for a Customer
**As an** admin,
**I want to** add a transaction on behalf of a customer,
**so that** I can correct missing transactions or assist customers with account issues.

| Attribute | Value |
|---|---|
| **Persona** | Admin |
| **Priority** | Should Have |
| **Estimate** | 3 |

**Acceptance Criteria:**
- Given I am on a customer's profile page, then I can access an "Add Transaction" form
- Given I submit a valid transaction, then it is saved to the customer's account and their points balance and tier are recalculated
- Given I submit an invalid amount (negative or zero), then I see a validation error
- Given the transaction is saved, then it appears at the top of the customer's transaction history

---

### Epic 9: Catalog Management

---

#### US-024: View Rewards Catalog (Admin)
**As an** admin,
**I want to** view all catalog items including inactive ones,
**so that** I have full visibility into the rewards catalog.

| Attribute | Value |
|---|---|
| **Persona** | Admin |
| **Priority** | Must Have |
| **Estimate** | 2 |

**Acceptance Criteria:**
- Given I am on the admin catalog page, then I can see all catalog items including deactivated ones
- Given I am on the admin catalog page, then each item shows its name, category, points cost, and active/inactive status
- Given I filter by status (Active / Inactive / All), then only matching items are shown

---

#### US-025: Add a Catalog Item
**As an** admin,
**I want to** add a new item to the rewards catalog,
**so that** customers have fresh and relevant rewards to redeem.

| Attribute | Value |
|---|---|
| **Persona** | Admin |
| **Priority** | Must Have |
| **Estimate** | 3 |

**Acceptance Criteria:**
- Given I submit a valid new catalog item (name, description, category, points cost), then it is saved and immediately visible in the customer-facing catalog
- Given I submit a form with missing required fields, then I see validation errors and the item is not saved
- Given the item is saved, then it defaults to Active status

---

#### US-026: Edit a Catalog Item
**As an** admin,
**I want to** edit an existing catalog item,
**so that** I can update descriptions, points costs, or other details.

| Attribute | Value |
|---|---|
| **Persona** | Admin |
| **Priority** | Should Have |
| **Estimate** | 2 |

**Acceptance Criteria:**
- Given I click "Edit" on a catalog item, then I see a pre-populated form with the item's current details
- Given I submit valid changes, then the item is updated and the changes are reflected immediately in the customer-facing catalog
- Given I submit invalid data, then I see validation errors and the item is not updated

---

#### US-027: Deactivate a Catalog Item
**As an** admin,
**I want to** deactivate a catalog item,
**so that** I can remove it from the customer-facing catalog without permanently deleting it.

| Attribute | Value |
|---|---|
| **Persona** | Admin |
| **Priority** | Should Have |
| **Estimate** | 2 |

**Acceptance Criteria:**
- Given I click "Deactivate" on an active catalog item, then the item's status changes to Inactive
- Given an item is deactivated, then it no longer appears in the customer-facing catalog
- Given an item is deactivated, then I can reactivate it from the admin catalog page
- Given I deactivate an item, then existing redemptions of that item are not affected

---

### Epic 10: Category Configuration

---

#### US-028: View Category Multipliers
**As an** admin,
**I want to** view the current point multipliers for all spending categories,
**so that** I can understand the current rewards structure.

| Attribute | Value |
|---|---|
| **Persona** | Admin |
| **Priority** | Must Have |
| **Estimate** | 1 |

**Acceptance Criteria:**
- Given I am on the category configuration page, then I can see all 7 spending categories with their current multiplier values
- Given I am on the page, then multipliers are displayed clearly (e.g., "3x", "2x", "1.5x")

---

#### US-029: Update a Category Multiplier
**As an** admin,
**I want to** update the point multiplier for a spending category,
**so that** I can adjust the rewards structure to meet business objectives.

| Attribute | Value |
|---|---|
| **Persona** | Admin |
| **Priority** | Should Have |
| **Estimate** | 3 |

**Acceptance Criteria:**
- Given I edit a category multiplier and submit a valid value (between 1.0 and 5.0), then the multiplier is updated and applied to all future transactions in that category
- Given I submit a multiplier value outside the valid range, then I see a validation error
- Given the multiplier is updated, then new transactions in that category use the new multiplier value
- Given the multiplier is updated, then existing transactions are not retroactively recalculated

---

### Epic 11: Notification Log

---

#### US-030: View Simulated Email Notification Log
**As an** admin,
**I want to** view a log of all simulated email notifications sent to customers,
**so that** I can verify the program is communicating correctly with customers.

| Attribute | Value |
|---|---|
| **Persona** | Admin |
| **Priority** | Could Have |
| **Estimate** | 3 |

**Acceptance Criteria:**
- Given I am on the notification log page, then I can see all simulated email notifications with recipient, subject, content, and timestamp
- Given I filter by customer name or email, then only notifications for that customer are shown
- Given no notifications have been generated, then I see a friendly empty state message
- Given a notification is generated (tier upgrade, milestone, redemption), then it appears in this log

---

## Story Summary

| Category | Count | Must Have | Should Have | Could Have |
|---|---|---|---|---|
| Customer Stories | 17 | 9 | 6 | 2 |
| Admin Stories | 13 | 8 | 4 | 1 |
| **Total** | **30** | **17** | **10** | **3** |

### Stories by Epic

| Epic | Stories | Total Points |
|---|---|---|
| Epic 1: Authentication | US-001 to US-004 | 9 |
| Epic 2: Customer Dashboard | US-005 to US-008 | 9 |
| Epic 3: Transaction History | US-009 to US-011 | 9 |
| Epic 4: Rewards Catalog & Redemption | US-012 to US-014 | 9 |
| Epic 5: Spending Analytics | US-015 to US-017 | 12 |
| Epic 6: Admin Authentication | US-018 to US-019 | 3 |
| Epic 7: Admin Dashboard | US-020 | 5 |
| Epic 8: Customer Management | US-021 to US-023 | 9 |
| Epic 9: Catalog Management | US-024 to US-027 | 8 |
| Epic 10: Category Configuration | US-028 to US-029 | 4 |
| Epic 11: Notification Log | US-030 | 3 |
| **Total** | **30 stories** | **80 points** |
