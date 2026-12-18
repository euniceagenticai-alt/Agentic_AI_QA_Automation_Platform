## Positive Test Cases

# Positive Test Cases

**Note:** P01 and P02 describe the same user action, so they are merged into TC-POS-001. Test data are placeholders for an existing registered account. The dashboard URL and content, the masking character, and the submit method are TBD because the requirement does not specify them.

---

**Test Case ID:** TC-POS-001
**Requirement ID:** R1, R2, R3, R5
**Test Case Title:** Registered user logs in with valid credentials and is redirected to the dashboard
**Test Type:** Positive
**Preconditions:**
1. The application is accessible and the login page is displayed.
2. A registered user account exists.
3. The user is not logged in.

**Test Data:**
- Username: `<valid_registered_username>`
- Password: `<matching_valid_password>`

**Execution Steps:**
1. Open the login page.
2. Enter the valid username in the username field.
3. Enter the matching valid password in the password field.
4. Submit the login form.

**Expected Result:**
- Login completes successfully.
- The user is redirected to the dashboard.
- The dashboard URL and content are TBD.

---

**Test Case ID:** TC-POS-002
**Requirement ID:** R4
**Test Case Title:** Password characters are masked while typing
**Test Type:** Positive
**Preconditions:**
1. The login page is displayed.
2. The password field is empty.

**Test Data:**
- Password: `<any_password_value>`, for example a 8-character string

**Execution Steps:**
1. Click the password field.
2. Type the password characters.
3. Observe the password field as it is displayed on screen.

**Expected Result:**
- The typed characters are not displayed as plain text.
- The masking character is TBD.

---

**Test Case ID:** TC-POS-003
**Requirement ID:** R2, R3
**Test Case Title:** No mandatory-field validation failure when both username and password are populated
**Test Type:** Positive
**Preconditions:**
1. The login page is displayed.
2. Both fields are empty.

**Test Data:**
- Username: `<valid_registered_username>`
- Password: `<matching_valid_password>`

**Execution Steps:**
1. Enter a value in the username field.
2. Enter a value in the password field.
3. Observe the form for any mandatory-field validation message.
4. Submit the login form.
5. Observe the result for any mandatory-field validation message.

**Expected Result:**
- No mandatory-field validation failure is shown for either the username or the password field.
- The form is accepted for processing.
- Any message text or presentation is TBD.

---

**Test Case ID:** TC-POS-004
**Requirement ID:** R1, R4, R5
**Test Case Title:** Password stays masked through submission and login succeeds
**Test Type:** Positive
**Preconditions:**
1. The login page is displayed.
2. A registered user account exists.
3. The user is not logged in.

**Test Data:**
- Username: `<valid_registered_username>`
- Password: `<matching_valid_password>`

**Execution Steps:**
1. Enter the valid username.
2. Enter the matching valid password and confirm it is displayed masked.
3. Without altering the field, submit the login form.
4. Observe the outcome.

**Expected Result:**
- The password is masked, not shown as plain text, up to submission.
- The masked password is accepted as entered.
- The user is logged in and redirected to the dashboard.
- The dashboard URL is TBD.

## Negative Test Cases

Test Case ID: TC-NEG-001
Requirement ID: R2, R1, R5
Test Case Title: Login with empty username and populated password
Test Type: Negative
Preconditions:
1. The application is accessible and the login page is displayed.
2. At least one registered user exists.
Test Data:
- Username: (empty)
- Password: the registered user's valid password
Execution Steps:
1. Open the login page.
2. Leave the username field empty.
3. Enter the test data password in the password field.
4. Submit the login form.
Expected Result:
- Login is not completed.
- The user is not redirected to the dashboard.
- Error message text and presentation: TBD.
- Whether the form is blocked at the client or the server: TBD.

---

Test Case ID: TC-NEG-002
Requirement ID: R3, R1, R5
Test Case Title: Login with populated username and empty password
Test Type: Negative
Preconditions:
1. The application is accessible and the login page is displayed.
2. At least one registered user exists.
Test Data:
- Username: a registered username
- Password: (empty)
Execution Steps:
1. Open the login page.
2. Enter the registered username.
3. Leave the password field empty.
4. Submit the login form.
Expected Result:
- Login is not completed.
- The user is not redirected to the dashboard.
- Error message text and presentation: TBD.

---

Test Case ID: TC-NEG-003
Requirement ID: R2, R3, R1, R5
Test Case Title: Login with both mandatory fields empty
Test Type: Negative
Preconditions:
1. The application is accessible and the login page is displayed.
Test Data:
- Username: (empty)
- Password: (empty)
Execution Steps:
1. Open the login page.
2. Leave both the username and password fields empty.
3. Submit the login form.
Expected Result:
- Login is not completed.
- The user is not redirected to the dashboard.
- Whether one combined message or separate per-field messages are shown: TBD.

---

Test Case ID: TC-NEG-004
Requirement ID: R1, R5
Test Case Title: Login with registered username and incorrect password
Test Type: Negative
Preconditions:
1. The application is accessible and the login page is displayed.
2. A registered user exists with a known valid password.
Test Data:
- Username: the registered username
- Password: a value that does not match the registered user's password (for example, "WrongPass#000")
Execution Steps:
1. Open the login page.
2. Enter the registered username.
3. Enter the incorrect password.
4. Submit the login form.
Expected Result:
- The user is not redirected to the dashboard.
- Error message, whether the user stays on the login page, and any lockout behavior: TBD.

---

Test Case ID: TC-NEG-005
Requirement ID: R1, R5
Test Case Title: Login with unregistered username
Test Type: Negative
Preconditions:
1. The application is accessible and the login page is displayed.
2. The username used in the test data does not belong to any registered user.
Test Data:
- Username: a value that is not registered (for example, "unregistered_user_01")
- Password: any value (for example, "AnyPass#123")
Execution Steps:
1. Open the login page.
2. Enter the unregistered username.
3. Enter the password.
4. Submit the login form.
Expected Result:
- The user is not redirected to the dashboard.
- Error message and post-failure behavior: TBD.

---

Test Case ID: TC-NEG-006
Requirement ID: R4
Test Case Title: Password is not displayed as plain text when entered
Test Type: Negative
Preconditions:
1. The application is accessible and the login page is displayed.
Test Data:
- Username: any value
- Password: "Sample#123"
Execution Steps:
1. Open the login page.
2. Enter the username.
3. Type the password into the password field.
4. Visually inspect the password field while typing and after typing.
Expected Result:
- The typed password is not displayed as plain text in the field.
- The masking character: TBD.
- Show/hide password option, and copy/paste behavior: TBD (not covered by this test).

## Validation Test Cases

# Validation Test Cases

**Note:** The usernames and passwords below are placeholder data. Replace them with real test accounts.

---

**Test Case ID:** TC-VAL-001
**Requirement ID:** R2, R1, R5
**Test Case Title:** Login with empty username and populated password
**Test Type:** Validation – Mandatory Field
**Preconditions:**
1. The login page is accessible.
2. A registered user exists.

**Test Data:** Username: *(empty)*. Password: `ValidPass@123` (the registered user's password).
**Execution Steps:**
1. Open the login page.
2. Leave the username field empty.
3. Enter the password in the password field.
4. Submit the login form.

**Expected Result:**
- Login is not completed.
- The user is not redirected to the dashboard.
- The error message text and presentation are TBD.

---

**Test Case ID:** TC-VAL-002
**Requirement ID:** R3, R1, R5
**Test Case Title:** Login with populated username and empty password
**Test Type:** Validation – Mandatory Field
**Preconditions:**
1. The login page is accessible.
2. A registered user exists.

**Test Data:** Username: `registered_user`. Password: *(empty)*.
**Execution Steps:**
1. Open the login page.
2. Enter the username.
3. Leave the password field empty.
4. Submit the login form.

**Expected Result:**
- Login is not completed.
- The user is not redirected to the dashboard.
- The error message text and presentation are TBD.

---

**Test Case ID:** TC-VAL-003
**Requirement ID:** R2, R3, R1, R5
**Test Case Title:** Login with both mandatory fields empty
**Test Type:** Validation – Mandatory Field
**Preconditions:** The login page is accessible.
**Test Data:** Username: *(empty)*. Password: *(empty)*.
**Execution Steps:**
1. Open the login page.
2. Leave both fields empty.
3. Submit the login form.

**Expected Result:**
- Login is not completed.
- The user is not redirected to the dashboard.
- Whether one combined message or separate per-field messages are shown is TBD.

---

**Test Case ID:** TC-VAL-004
**Requirement ID:** R2, R3, R1
**Test Case Title:** Whitespace-only input in the username and password fields
**Test Type:** Validation – Input Format / Whitespace
**Preconditions:**
1. The login page is accessible.
2. A registered user exists.

**Test Data:**
- Set A: Username: `"   "` (spaces only). Password: `ValidPass@123`.
- Set B: Username: `registered_user`. Password: `"   "` (spaces only).

**Execution Steps:**
1. Open the login page.
2. Enter the Set A values and submit the form. Record the outcome.
3. Reload the login page.
4. Enter the Set B values and submit the form. Record the outcome.

**Expected Result:**
- TBD for both sets. The requirement does not state whether whitespace-only input counts as empty.
- Record the actual behavior: whether the input is rejected as empty, trimmed, or accepted, and whether a dashboard redirect occurs. Confirm it with the Product Owner.

---

**Test Case ID:** TC-VAL-005
**Requirement ID:** R4, R2
**Test Case Title:** Password remains masked while typing and after a failed validation submit
**Test Type:** Validation – Password Masking
**Preconditions:** The login page is accessible.
**Test Data:** Username: *(empty)*. Password: `ValidPass@123`.
**Execution Steps:**
1. Open the login page.
2. Type the password into the password field and observe the field.
3. Leave the username empty and submit the form.
4. Observe the password field after the validation failure.

**Expected Result:**
- After step 2, the password characters are masked and not shown as plain text. The masking character is TBD.
- After step 4, login is not completed and the password is still not shown as plain text.
- Whether the password field is retained or cleared after the failure is TBD.

---

**Test Case ID:** TC-VAL-006
**Requirement ID:** R1, R5
**Test Case Title:** Populated but invalid credentials do not redirect to the dashboard
**Test Type:** Validation – Invalid Credential Input
**Preconditions:**
1. The login page is accessible.
2. A registered user `registered_user` exists.
3. The username `unknown_user` is not registered.

**Test Data:**
- Set A: Username: `unknown_user`. Password: `AnyPass@123`.
- Set B: Username: `registered_user`. Password: `WrongPass@999`.

**Execution Steps:**
1. Open the login page.
2. Enter the Set A values and submit the form.
3. Reload the login page.
4. Enter the Set B values and submit the form.

**Expected Result:**
- For both sets, the user is not redirected to the dashboard.
- The error message, the page the user remains on, and any other behavior are TBD.

---

**Not covered because of the 6-case limit:** The following scenarios have an unspecified expected result (TBD) and should be added once the Product Owner clarifies them:
- Minimum and maximum field lengths (V09–V12).
- Special characters (V13, V14).
- Case sensitivity (V15).
- Leading and trailing space trimming (V16).
- Paste behavior in the password field (V08).

## Security Test Cases

# Security Test Cases

**Test Case ID:** TC-SEC-001
**Requirement ID:** R4
**Test Case Title:** Password is masked while typing
**Test Type:** Security
**Preconditions:**
1. The login page is accessible.
2. The password field is empty.

**Test Data:** Password: `Sample@Pass1` (any characters)
**Execution Steps:**
1. Open the login page.
2. Click the password field.
3. Type the test password one character at a time.
4. Inspect the field on screen after each character and after the full entry.

**Expected Result:**
- The typed characters are not shown as plain text at any point.
- The masking character is TBD (not specified).
- Show/hide password behavior is TBD (not specified), so it is not verified here.

---

**Test Case ID:** TC-SEC-002
**Requirement ID:** R1, R4, R5
**Test Case Title:** Password stays masked through submission, and valid login redirects to the dashboard
**Test Type:** Security
**Preconditions:**
1. A registered user account exists.
2. The login page is accessible.

**Test Data:** Username: `<registered_username>`; Password: `<matching_valid_password>`
**Execution Steps:**
1. Open the login page.
2. Enter the registered username.
3. Enter the matching password and confirm it is masked.
4. Submit the login form.
5. Observe the password field up to the moment of submission, then observe the resulting page.

**Expected Result:**
- The password remains masked while it is entered and when the form is submitted.
- The user is redirected to the dashboard after the valid credentials are submitted.
- The dashboard URL and content are TBD (not specified).

---

**Test Case ID:** TC-SEC-003
**Requirement ID:** R1, R5
**Test Case Title:** Registered username with incorrect password does not grant access
**Test Type:** Security
**Preconditions:**
1. A registered user account exists.
2. The user is not logged in.

**Test Data:** Username: `<registered_username>`; Password: `<incorrect_password>` (different from the registered password)
**Execution Steps:**
1. Open the login page.
2. Enter the registered username.
3. Enter the incorrect password.
4. Submit the login form.
5. Observe the resulting page.

**Expected Result:**
- The user is not redirected to the dashboard.
- The error message, generic-message behavior, and whether the user stays on the login page are TBD (not specified).

---

**Test Case ID:** TC-SEC-004
**Requirement ID:** R1, R5
**Test Case Title:** Unregistered username does not grant access
**Test Type:** Security
**Preconditions:**
1. The user is not logged in.
2. The chosen username does not belong to any registered user.

**Test Data:** Username: `<unregistered_username>`; Password: `AnyPass@123`
**Execution Steps:**
1. Open the login page.
2. Enter the unregistered username.
3. Enter the password.
4. Submit the login form.
5. Observe the resulting page.

**Expected Result:**
- The user is not redirected to the dashboard.
- The error message and other post-failure behavior are TBD (not specified).

---

**Test Case ID:** TC-SEC-005
**Requirement ID:** R2, R3, R5
**Test Case Title:** Login cannot be completed with a missing mandatory credential
**Test Type:** Security
**Preconditions:**
1. A registered user account exists.
2. The user is not logged in.

**Test Data:**
- Set A: Username `<registered_username>`, Password empty
- Set B: Username empty, Password `<valid_password>`
- Set C: Username empty, Password empty

**Execution Steps:**
1. Open the login page.
2. Enter the Set A values and submit the form. Observe the result.
3. Reload the login page, enter the Set B values, and submit. Observe the result.
4. Reload the login page, enter the Set C values, and submit. Observe the result.

**Expected Result:**
- For each set, login is not completed and the user is not redirected to the dashboard.
- Error message text and presentation are TBD (not specified).
- Whether validation is client-side or server-side is TBD (not specified).

---

**Test Case ID:** TC-SEC-006
**Requirement ID:** R4, R2
**Test Case Title:** Password remains masked after a failed submission
**Test Type:** Security
**Preconditions:**
1. The login page is accessible.
2. The user is not logged in.

**Test Data:** Username: empty; Password: `Sample@Pass1`
**Execution Steps:**
1. Open the login page.
2. Leave the username empty.
3. Enter the password in the password field.
4. Submit the login form.
5. Inspect the password field after the failed submission.

**Expected Result:**
- If the password field still holds a value, it is displayed masked and not as plain text.
- Whether the field is retained or cleared is TBD (not specified).
- The user is not redirected to the dashboard.