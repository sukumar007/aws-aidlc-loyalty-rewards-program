# Frontend Components — Unit 1: Foundation
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## Base Template (base.html)

**Purpose**: Master layout inherited by all pages.

**Structure**:
- `<head>`: Bootstrap 5 CDN, Chart.js CDN, custom CSS link, page title block
- `<nav>`: Responsive Bootstrap navbar
  - Brand: "PremiumCard Rewards" logo/text
  - Authenticated customer links: Dashboard, Transactions, Catalog, Analytics, Notifications
  - Authenticated admin links: Admin Dashboard, Customers, Catalog, Categories, Notifications
  - Right side: User name + Logout button (authenticated) or Login/Register (unauthenticated)
- Flash messages block: Bootstrap alerts for success/error/info messages
- `<main>`: Content block
- `<footer>`: Copyright line

**data-testid attributes**:
- `data-testid="navbar"`, `data-testid="navbar-brand"`
- `data-testid="nav-dashboard"`, `data-testid="nav-transactions"`, `data-testid="nav-catalog"`, `data-testid="nav-analytics"`
- `data-testid="nav-admin-dashboard"`, `data-testid="nav-admin-customers"`, `data-testid="nav-admin-catalog"`
- `data-testid="nav-logout"`, `data-testid="nav-login"`, `data-testid="nav-register"`
- `data-testid="flash-messages"`

---

## Registration Form (auth/register.html)

**Extends**: base.html

**Form fields**:
| Field | Type | data-testid | Validation |
|---|---|---|---|
| First Name | text | `register-first-name` | Required, max 100 chars |
| Last Name | text | `register-last-name` | Required, max 100 chars |
| Email | email | `register-email` | Required, valid email format |
| Password | password | `register-password` | Required, min 8 chars |
| Confirm Password | password | `register-confirm-password` | Must match password |
| Submit | submit | `register-submit-button` | — |

**Interactions**:
- Client-side confirm password match check on submit
- Server-side errors displayed as Bootstrap `invalid-feedback` per field
- Link to /login for existing users

---

## Login Form (auth/login.html)

**Extends**: base.html

**Form fields**:
| Field | Type | data-testid | Validation |
|---|---|---|---|
| Email | email | `login-email` | Required |
| Password | password | `login-password` | Required |
| Submit | submit | `login-submit-button` | — |

**Interactions**:
- Generic error message shown on failed login (no field-level errors)
- "Forgot password?" link → /password-reset
- Link to /register for new users

---

## Password Reset Request Form (auth/password_reset_request.html)

**Extends**: base.html

**Form fields**:
| Field | Type | data-testid | Validation |
|---|---|---|---|
| Email | email | `reset-request-email` | Required |
| Submit | submit | `reset-request-submit-button` | — |

**Interactions**:
- Always shows generic confirmation message after submit
- If token generated: displays token/link in a highlighted `data-testid="reset-token-display"` box

---

## Password Reset Confirmation Form (auth/password_reset.html)

**Extends**: base.html

**Form fields**:
| Field | Type | data-testid | Validation |
|---|---|---|---|
| New Password | password | `reset-new-password` | Required, min 8 chars |
| Confirm Password | password | `reset-confirm-password` | Must match |
| Submit | submit | `reset-confirm-submit-button` | — |

**Interactions**:
- Invalid/expired token shows error message with link back to /password-reset
- Success redirects to /login with flash message

---

## CSS Design System (static/css/main.css)

**Color palette**:
- Primary: `#1a3a5c` (navy blue)
- Secondary: `#2c5f8a` (medium blue)
- Accent: `#c9a84c` (gold — tier indicators, highlights)
- Background: `#f8f9fa` (light grey)
- Text: `#212529` (near-black)
- Success: Bootstrap default green
- Danger: Bootstrap default red

**Typography**:
- Font: System font stack (no external font CDN)
- Headings: Bold, navy primary color
- Body: 16px base

**Component styles**:
- `.tier-badge`: Pill badge with tier-specific colors (Bronze=#cd7f32, Silver=#c0c0c0, Gold=#ffd700, Platinum=#e5e4e2)
- `.points-display`: Large bold number with gold accent
- `.card-premium`: Bootstrap card with subtle navy border-top accent
- `.navbar-brand`: Gold accent color on brand text
