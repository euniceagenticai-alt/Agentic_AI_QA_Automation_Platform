# Optimized QA Test Suite

## 1. Optimization Summary
- Original test cases: **22** (Positive 4, Negative 6, Validation 6, Security 6).
- Optimized test cases: **10**.
- Reduction: **12 cases (about 55%)**.
- Requirement coverage R1–R5 is preserved, and no stated or analysed scenario was dropped.
- Multi-data-set cases (TC-VAL-004, TC-VAL-006, TC-SEC-005) were split so that each data set has its own pass/fail result.
- The "6-case limit" justification was removed. Deferred scenarios are now described as blocked pending clarification (Section 4).
- Placeholder data come from the original suite. No new expected results were added.

## 2. Optimized Test Cases

Common precondition (CP): the login page is accessible and the user is not logged in. "Registered user" is taken as stated in the requirement, with no further definition (see Section 4).

---

**TC-OPT-001: Valid login redirects to the dashboard, with the password masked on entry**
- **Req:** R1, R2, R3, R4, R5
- **Scenarios:** P01, P02, P04, P05, S02, S08
- **Preconditions:** CP. A registered user account exists.
- **Test Data:** Username `<valid_registered_username>`; Password `<matching_valid_password>`
- **Steps:**
  1. Open the login page.
  2. Enter the username.
  3. Enter the password and confirm it is displayed masked.
  4. Submit the login form.
- **Expected Result:**
  - The password is not shown as plain text up to submission.
  - No mandatory-field validation failure is shown.
  - Login completes and the user is redirected to the dashboard.
  - Dashboard URL and content: **TBD**.
  - Masking character: **TBD**.

---

**TC-OPT-002: Empty username with populated password**
- **Req:** R2, R1, R5
- **Scenarios:** N01, V01, S04
- **Preconditions:** CP. A registered user exists.
- **Test Data:** Username *(empty)*; Password the registered user's valid password (`<valid_password>`)
- **Steps:**
  1. Open the login page.
  2. Leave the username empty.
  3. Enter the password.
  4. Submit the form.
- **Expected Result:**
  - Login is not completed.
  - The user is not redirected to the dashboard.
  - Error message text and presentation: **TBD**.
  - Client-side or server-side enforcement: **TBD**.

---

**TC-OPT-003: Populated username with empty password**
- **Req:** R3, R1, R5
- **Scenarios:** N02, V02, S03
- **Preconditions:** CP. A registered user exists.
- **Test Data:** Username `<registered_username>`; Password *(empty)*
- **Steps:**
  1. Open the login page.
  2. Enter the username.
  3. Leave the password empty.
  4. Submit the form.
- **Expected Result:**
  - Login is not completed.
  - The user is not redirected to the dashboard.
  - Error message text and presentation: **TBD**.

---

**TC-OPT-004: Both mandatory fields empty**
- **Req:** R2, R3, R1, R5
- **Scenarios:** N03, V03, S05
- **Preconditions:** CP.
- **Test Data:** Username *(empty)*; Password *(empty)*
- **Steps:**
  1. Open the login page.
  2. Leave both fields empty.
  3. Submit the form.
- **Expected Result:**
  - Login is not completed.
  - The user is not redirected to the dashboard.
  - One combined message or separate per-field messages: **TBD**.

---

**TC-OPT-005: Registered username with incorrect password**
- **Req:** R1, R5
- **Scenarios:** N04, V18, S06
- **Preconditions:** CP. A registered user exists with a known valid password.
- **Test Data:** Username `<registered_username>`; Password `WrongPass#000` (does not match the registered password)
- **Steps:**
  1. Open the login page.
  2. Enter the username.
  3. Enter the incorrect password.
  4. Submit the form.
- **Expected Result:**
  - The user is not redirected to the dashboard.
  - Error message (including whether it is generic), page the user remains on, and lockout behavior: **TBD**.

---

**TC-OPT-006: Unregistered username**
- **Req:** R1, R5
- **Scenarios:** N05, V17, S07
- **Preconditions:** CP. The test username does not belong to any registered user.
- **Test Data:** Username `unregistered_user_01`; Password `AnyPass#123`
- **Steps:**
  1. Open the login page.
  2. Enter the unregistered username.
  3. Enter the password.
  4. Submit the form.
- **Expected Result:**
  - The user is not redirected to the dashboard.
  - Error message and post-failure behavior: **TBD**.

---

**TC-OPT-007: Password is masked while typing**
- **Req:** R4
- **Scenarios:** P03, N06, V06, S01
- **Preconditions:** The login page is accessible and the password field is empty.
- **Test Data:** Password `Sample@Pass1`
- **Steps:**
  1. Click the password field.
  2. Type the password one character at a time.
  3. Inspect the field on screen after each character and after the full entry.
- **Expected Result:**
  - Typed characters are never displayed as plain text.
  - Masking character: **TBD**.
  - Show/hide toggle and copy/paste behavior: **TBD** (not verified here).

---

**TC-OPT-008: Password remains masked after a failed submission (missing username)**
- **Req:** R4, R2
- **Scenario:** V07
- **Preconditions:** CP.
- **Test Data:** Username *(empty)*; Password `Sample@Pass1`
- **Steps:**
  1. Open the login page.
  2. Leave the username empty.
  3. Type the password and confirm it is masked.
  4. Submit the form.
  5. Inspect the password field after the failure.
- **Expected Result:**
  - Login is not completed and there is no dashboard redirect.
  - If the password field still holds a value, it is not displayed as plain text.
  - Whether the field is retained or cleared: **TBD**.

---

**TC-OPT-009: Whitespace-only username with populated password**
- **Req:** R2, R1
- **Scenario:** V04
- **Preconditions:** CP. A registered user exists.
- **Test Data:** Username `"   "` (spaces only); Password `<valid_password>`
- **Steps:**
  1. Open the login page.
  2. Enter the spaces-only username.
  3. Enter the password.
  4. Submit the form and record the outcome.
- **Expected Result:** **TBD**. The requirement does not say whether whitespace-only input counts as empty. Record the actual behavior (rejected as empty, trimmed, or accepted, and whether a dashboard redirect occurs) for Product Owner confirmation.
- **Status:** Blocked pending clarification (M4).

---

**TC-OPT-010: Whitespace-only password with populated username**
- **Req:** R3, R1
- **Scenario:** V05
- **Preconditions:** CP. A registered user exists.
- **Test Data:** Username `<registered_username>`; Password `"   "` (spaces only)
- **Steps:**
  1. Open the login page.
  2. Enter the username.
  3. Enter the spaces-only password.
  4. Submit the form and record the outcome.
- **Expected Result:** **TBD** (same reason as TC-OPT-009). Record the actual behavior.
- **Status:** Blocked pending clarification (M4).

## 3. Merging and Removal Log

| Optimized ID | Original IDs | Action and reason |
|---|---|---|
| TC-OPT-001 | TC-POS-001 (retained as base), TC-POS-004, TC-SEC-002, TC-POS-003 | POS-004 and SEC-002 are identical valid-login-with-masking flows and are merged into the base. POS-003 repeated the same flow with a vague "accepted for processing" assertion. Its observable check (no mandatory-field failure) is now an expected result of OPT-001. |
| TC-OPT-002 | TC-NEG-001, TC-VAL-001, TC-SEC-005 (Set B) | Same data and same outcome in three categories. SEC-005 was split and Set B merged here. |
| TC-OPT-003 | TC-NEG-002, TC-VAL-002, TC-SEC-005 (Set A) | Same reason. |
| TC-OPT-004 | TC-NEG-003, TC-VAL-003, TC-SEC-005 (Set C) | Same reason. |
| TC-OPT-005 | TC-NEG-004, TC-SEC-003, TC-VAL-006 (Set B) | Identical wrong-password check. VAL-006 was split by data set. |
| TC-OPT-006 | TC-NEG-005, TC-SEC-004, TC-VAL-006 (Set A) | Identical unregistered-user check. |
| TC-OPT-007 | TC-POS-002, TC-NEG-006, TC-SEC-001 | Identical masking-while-typing check. NEG-006 was a positive check mislabeled as Negative. |
| TC-OPT-008 | TC-VAL-005, TC-SEC-006 | Identical masking-after-failed-submit check. |
| TC-OPT-009, TC-OPT-010 | TC-VAL-004 | Split into one case per data set (Set A and Set B). Expected result remains TBD. |

- **Removed outright:** none. Every original case is merged into an optimized case above, with no loss of data sets.
- **Duplicates eliminated:** 12 (22 original cases mapped to 10).
- **Preserved:** every distinct data set, including the three mandatory-field combinations, both invalid-credential types, and both whitespace sets.
- **Dropped step:** "Reload the login page" between data sets is no longer needed, because each set now has its own case. This also removes an implicit assumption about page state.

## 4. Unresolved Clarifications

Only outstanding TBD behaviors are listed.

| # | TBD Behavior | Affects | Analysis Ref |
|---|---|---|---|
| 1 | Invalid-credential behavior: error message, whether it is generic, page the user stays on, lockout. | OPT-005, 006 | M1, M8, C2 |
| 2 | Mandatory-field behavior: message text, field-level or form-level, one combined message or per-field messages, client-side or server-side. | OPT-002, 003, 004 | M2, C3 |
| 3 | Whitespace handling (empty, trimmed, or accepted). | OPT-009, 010 | M4, V04, V05 |
| 4 | Masking details: masking character, show/hide toggle, copy/paste, autofill. | OPT-001, 007, 008 | M5, C1 |
| 5 | Field retention or clearing after a failed submission. | OPT-008 | V07 |
| 6 | Dashboard destination (URL or identifiable content) and whether it varies by user type. | OPT-001 | M6, A5 |
| 7 | Definition of "registered user" (for example active or verified). | All cases with a registered-user precondition | A1 |
| 8 | Whether the dashboard is reachable without logging in. Raised by the evaluator. It has no analysis scenario ID, so no case was created. | None | (none) |
| 9 | Submission method (Enter key vs button). | None | M11 |

**Scenarios deferred as blocked pending clarification (no case created, because the expected result is entirely TBD):**
- V08: paste behavior.
- V09–V12: minimum and maximum lengths.
- V13, V14: special characters.
- V15: case sensitivity.
- V16: leading and trailing spaces.

These map to M3, M4 and M5. Add one case per scenario once the Product Owner supplies the rules.

## 5. Requirement Traceability

| Test ID | Req ID(s) | Scenario ID(s) |
|---|---|---|
| TC-OPT-001 | R1, R2, R3, R4, R5 | P01, P02, P04, P05, S02, S08 |
| TC-OPT-002 | R1, R2, R5 | N01, V01, S04 |
| TC-OPT-003 | R1, R3, R5 | N02, V02, S03 |
| TC-OPT-004 | R1, R2, R3, R5 | N03, V03, S05 |
| TC-OPT-005 | R1, R5 | N04, V18, S06 |
| TC-OPT-006 | R1, R5 | N05, V17, S07 |
| TC-OPT-007 | R4 | P03, N06, V06, S01 |
| TC-OPT-008 | R2, R4 | V07 |
| TC-OPT-009 | R1, R2 | V04 |
| TC-OPT-010 | R1, R3 | V05 |

**Requirement coverage:**
- R1: OPT-001 to 006, 009, 010.
- R2: OPT-001, 002, 004, 008, 009.
- R3: OPT-001, 003, 004, 010.
- R4: OPT-001, 007, 008.
- R5: OPT-001 to 006.

## 6. Final Assessment
- **Automation readiness:**
  - Eight cases (OPT-001 to 008) have a supported, assertable outcome and can be automated now.
  - Their stated outcomes are "login not completed / no dashboard redirect" and "password not shown as plain text".
  - Detecting the redirect and masking needs a defined observable on the dashboard and the field. The dashboard identifier is TBD (item 6), so OPT-001 can assert only that a redirect occurs until the destination is specified.
- **Remaining blockers:**
  - OPT-009 and OPT-010 cannot pass or fail until the whitespace rule is defined (item 3).
  - Failure-message assertions (items 1 and 2) and the masking and retention details (items 4 and 5) must stay unasserted until the Product Owner clarifies them.
  - Scenarios V08–V16 cannot become cases until their rules are defined.
- **Outcome:** The suite is 55% smaller, keeps full R1–R5 coverage, and has one executable check per data set. It contains no invented behavior.