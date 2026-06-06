# Business Logic Model — Unit 1: Foundation
# PremiumCard Financial Services — Loyalty & Rewards Program

---

## 1. Registration Flow

```
Input: email, password, first_name, last_name

1. Normalize email to lowercase
2. Validate: email format valid?         → if not: return error "Invalid email format"
3. Validate: password length >= 8?       → if not: return error "Password must be at least 8 characters"
4. Validate: first_name, last_name not empty? → if not: return error "Name fields required"
5. Check: email already exists?          → if yes: return error "Email already registered"
6. Hash password using bcrypt
7. Create User(email, password_hash, first_name, last_name, role='customer',
               points_balance=0, current_tier='Bronze')
8. Persist User to database
9. Call NotificationService.notify_welcome(user.id)
10. Set session: {user_id, role, first_name}
11. Return (user, None)
```

---

## 2. Login Flow

```
Input: email, password

1. Normalize email to lowercase
2. Find User by email                    → if not found: return (None, "Invalid credentials")
3. Check: account locked?                → if yes: return (None, "Account locked. Try again in X minutes")
4. Verify bcrypt hash(password, user.password_hash)
   → if mismatch: increment failed_attempts; if >= 5: set lock_until = now + 15min
                  return (None, "Invalid credentials")
5. Reset failed_attempts to 0
6. Set session: {user_id: user.id, role: user.role, first_name: user.first_name}
7. Return (user, None)
```

---

## 3. Logout Flow

```
1. Clear all session keys (session.clear())
2. Redirect to /login
```

---

## 4. Password Reset Request Flow

```
Input: email

1. Normalize email to lowercase
2. Find User by email
   → if not found: return generic message (no enumeration)
3. Generate token = secrets.token_urlsafe(32)
4. Set user.reset_token = token
5. Set user.reset_token_expiry = utcnow + 1 hour
6. Persist changes
7. Return token (displayed in UI as simulated email)
```

---

## 5. Password Reset Confirmation Flow

```
Input: token, new_password

1. Find User where reset_token == token
   → if not found: return error "Invalid or expired reset link"
2. Check: reset_token_expiry > utcnow?
   → if expired: return error "Reset link has expired. Please request a new one"
3. Validate: new_password length >= 8?
   → if not: return error "Password must be at least 8 characters"
4. Hash new_password using bcrypt
5. Set user.password_hash = new hash
6. Set user.reset_token = None
7. Set user.reset_token_expiry = None
8. Persist changes
9. Return success
```

---

## 6. Session Guard (RBAC Decorator)

```
@require_role(role):
  1. Check session has 'user_id'          → if not: redirect to /login
  2. Load User from DB by session user_id → if not found: clear session, redirect to /login
  3. Check user.role == required role     → if not: abort(403)
  4. Inject current_user into g (Flask global)
  5. Proceed to route handler
```

---

## 7. Database Initialization Flow

```
On application startup (create_app):
  1. Call db.create_all() — creates tables if not exist
  2. Call SeedService.seed_database()
     a. Check: any User records exist?   → if yes: skip (already seeded)
     b. Create TierConfig records (Bronze, Silver, Gold, Platinum)
     c. Create Category records (7 categories with default multipliers)
     d. Create admin User
     e. Create 5 sample customer Users
     f. Create CatalogItem records (10+ items)
     g. For each sample customer:
        - Create 10–20 Transaction records (current year, varied categories)
        - Call TierService.recalculate_user_tier(user.id) to set correct tier + points
```

---

## 8. Frontend Component Flows (Auth Templates)

### Registration Page
- Form fields: First Name, Last Name, Email, Password, Confirm Password
- Client-side: confirm password match before submit
- Server-side: all BR-AUTH-01 and BR-AUTH-02 validations
- On success: redirect to /dashboard with flash "Welcome to PremiumCard Rewards!"
- On error: re-render form with field-level error messages, preserve non-password inputs

### Login Page
- Form fields: Email, Password
- On success: redirect to /dashboard (customer) or /admin/dashboard (admin)
- On error: show generic "Invalid email or password" message
- Show "Forgot password?" link to /password-reset

### Password Reset Request Page
- Form field: Email
- On submit: always show "If that email is registered, a reset link will appear below"
- Display reset token/link in a highlighted box (simulated email)

### Password Reset Confirmation Page
- Form fields: New Password, Confirm New Password
- On success: redirect to /login with flash "Password updated successfully"
- On error: show validation messages
