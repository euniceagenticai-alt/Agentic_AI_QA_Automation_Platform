## Requirement Breakdown and Positive Scenarios

# Requirement Breakdown and Positive Scenarios

## 1. Requirement Breakdown

| Req ID | Requirement | Source Statement |
|--------|-------------|------------------|
| R1 | Registered users can log in using their username and password. | "The application should allow registered users to log in using their username and password." |
| R2 | The username field is mandatory. | "The username and password fields are mandatory." |
| R3 | The password field is mandatory. | "The username and password fields are mandatory." |
| R4 | The password must be masked. | "The password must be masked." |
| R5 | When valid credentials are entered, the user is redirected to the dashboard. | "If valid credentials are entered, the user should be redirected to the dashboard." |

## 2. Positive Scenarios

| Scenario ID | Scenario | Expected Result | Req ID(s) |
|-------------|----------|-----------------|-----------|
| P01 | A registered user enters a valid username and the matching valid password, then submits the login form. | The user is logged in successfully. | R1, R2, R3 |
| P02 | A registered user enters valid credentials and submits the login form. | The user is redirected to the dashboard. | R5, R1 |
| P03 | A user types characters into the password field. | The entered password is masked and not shown as plain text. | R4 |
| P04 | A registered user enters a valid username and a masked password, then submits the form. | The masked password is accepted as entered, and the user is logged in and redirected to the dashboard. | R1, R4, R5 |
| P05 | A user provides values in both the username and password fields. | The form accepts both mandatory fields as populated, with no mandatory-field validation failure. | R2, R3 |

## 3. Traceability Summary

| Req ID | Covered By (Positive) |
|--------|-----------------------|
| R1 | P01, P02, P04 |
| R2 | P01, P05 |
| R3 | P01, P05 |
| R4 | P03, P04 |
| R5 | P02, P04 |

## 4. Notes
- The requirement does not specify the exact mandatory-field error messages, credential format rules, the definition of the masking character, or the behavior for invalid credentials. These are not covered here, and no behavior has been assumed.
- The requirement ID map above (R1–R5) is the canonical map for all later sections.

## Negative Scenarios

# Negative Scenarios

| Scenario ID | Scenario | Expected Result | Req ID(s) |
|-------------|----------|-----------------|-----------|
| N01 | A user leaves the username field empty, enters a password, and submits the login form. | The login is not completed because the mandatory username field is not populated. The user is not redirected to the dashboard. | R2, R1, R5 |
| N02 | A user enters a username, leaves the password field empty, and submits the login form. | The login is not completed because the mandatory password field is not populated. The user is not redirected to the dashboard. | R3, R1, R5 |
| N03 | A user leaves both the username and password fields empty and submits the login form. | The login is not completed because both mandatory fields are not populated. The user is not redirected to the dashboard. | R2, R3, R1, R5 |
| N04 | A user enters a username and a password that is not valid for that username, then submits the login form. | The user is not treated as having entered valid credentials and is not redirected to the dashboard. | R1, R5 |
| N05 | A user enters a username that does not belong to a registered user, with any password, and submits the login form. | The user is not treated as having entered valid credentials and is not redirected to the dashboard. | R1, R5 |
| N06 | A user types characters into the password field. | The password is not displayed as plain text in the field. | R4 |

## Traceability Summary (Negative)

| Req ID | Covered By (Negative) |
|--------|-----------------------|
| R1 | N01, N02, N03, N04, N05 |
| R2 | N01, N03 |
| R3 | N02, N03 |
| R4 | N06 |
| R5 | N01, N02, N03, N04, N05 |

## Notes
- The requirement does not specify the error messages, whether the user stays on the login page, account lockout, or other behavior after a failed login. The expected results above are limited to what is supported: login does not complete and no dashboard redirect occurs.
- Whether mandatory-field validation happens on the client side or the server side is not specified, and no assumption has been made.
- N06 verifies the negative condition of the masking rule (password not shown in plain text). It is the inverse of P03.

## Validation Scenarios

# Validation Scenarios

## 1. Mandatory Field Validation

| Scenario ID | Scenario | Expected Result | Req ID(s) |
|-------------|----------|-----------------|-----------|
| V01 | The username field is left empty and the password field is populated with a value, then the login form is submitted. | The login is not completed, because the username is mandatory. The user is not redirected to the dashboard. The error message text and presentation are TBD. | R2, R1, R5 |
| V02 | The password field is left empty and the username field is populated with a value, then the login form is submitted. | The login is not completed, because the password is mandatory. The user is not redirected to the dashboard. The error message text and presentation are TBD. | R3, R1, R5 |
| V03 | Both the username and password fields are left empty, then the login form is submitted. | The login is not completed, because both fields are mandatory. The user is not redirected to the dashboard. Whether one combined message or separate per-field messages are shown is TBD. | R2, R3, R1, R5 |
| V04 | The username field contains only whitespace and the password field is populated, then the login form is submitted. | TBD. The requirement does not state whether whitespace-only input counts as empty. | R2, R1 |
| V05 | The password field contains only whitespace and the username field is populated, then the login form is submitted. | TBD. The requirement does not state whether whitespace-only input counts as empty. | R3, R1 |

## 2. Password Masking Validation

| Scenario ID | Scenario | Expected Result | Req ID(s) |
|-------------|----------|-----------------|-----------|
| V06 | Characters are typed into the password field. | The characters are masked and not displayed as plain text. The masking character is TBD. | R4 |
| V07 | The login form is submitted with a missing username while the password field contains a value. | The password remains masked after the validation failure. Whether the field is retained or cleared is TBD. | R4, R2 |
| V08 | A password is pasted into the password field. | The pasted password is masked. Whether pasting is permitted is TBD. | R4 |

## 3. Boundary and Input Format Validation

| Scenario ID | Scenario | Expected Result | Req ID(s) |
|-------------|----------|-----------------|-----------|
| V09 | A username with the minimum allowed length is entered. | TBD. The minimum length is not specified. | R1, R2 |
| V10 | A username with the maximum allowed length is entered, and a username exceeding it is also tested. | TBD. The maximum length is not specified. | R1, R2 |
| V11 | A password with the minimum allowed length is entered. | TBD. The minimum length is not specified. | R1, R3 |
| V12 | A password with the maximum allowed length is entered, and a password exceeding it is also tested. | TBD. The maximum length is not specified. | R1, R3 |
| V13 | A username containing special characters is entered. | TBD. Allowed character sets are not specified. | R1, R2 |
| V14 | A password containing special characters is entered. | TBD. Allowed character sets are not specified. | R1, R3 |
| V15 | A username is entered with different letter casing from the registered username. | TBD. Case sensitivity is not specified. | R1, R2 |
| V16 | A username or password with leading or trailing spaces is entered. | TBD. Whether spaces are trimmed or rejected is not specified. | R1, R2, R3 |

## 4. Invalid Credential Input Validation

| Scenario ID | Scenario | Expected Result | Req ID(s) |
|-------------|----------|-----------------|-----------|
| V17 | Both fields are populated, but the username is not a registered user. | The user is not redirected to the dashboard, because redirection applies only to valid credentials. The error handling is TBD. | R1, R5 |
| V18 | Both fields are populated with a registered username and an incorrect password. | The user is not redirected to the dashboard, because redirection applies only to valid credentials. The error handling is TBD. | R1, R5 |

## 5. Traceability Summary (Validation)

| Req ID | Covered By (Validation) |
|--------|-------------------------|
| R1 | V01–V05, V09–V18 |
| R2 | V01, V03, V04, V07, V09, V10, V13, V15, V16 |
| R3 | V02, V03, V05, V11, V12, V14, V16 |
| R4 | V06, V07, V08 |
| R5 | V01, V02, V03, V17, V18 |

## 6. Notes
- Requirement IDs R1–R5 are reused unchanged from the canonical map.
- Not specified in the requirement, and therefore marked TBD: error message content and display, whitespace handling, minimum and maximum field lengths, permitted characters, case sensitivity, trimming, the masking character, paste behavior, field retention after failed submission, and invalid-credential behavior.
- The requirement states only that redirection occurs for valid credentials. V17 and V18 assert only that the dashboard redirect does not occur, which follows from the stated condition. All other outcomes are TBD.

## Security Scenarios

# Security Scenarios

## 1. Scope

Only the following requirements have a security aspect:

- **R4** (the password must be masked) is the only explicit security statement.
- **R1** (login with username and password) and **R5** (redirect to the dashboard only when credentials are valid) support authentication and access-control checks.
- **R2** and **R3** (mandatory fields) support checks that login cannot be completed with a missing credential.

The requirement does not mention lockout, rate limiting, session handling, encryption, transport security, password rules, CAPTCHA, MFA, or audit logging. No scenarios are created for them.

## 2. Security Scenarios

| Scenario ID | Scenario | Expected Result | Req ID(s) |
|-------------|----------|-----------------|-----------|
| S01 | Type characters into the password field and inspect the field as displayed on screen. | The password is masked and not shown as plain text. | R4 |
| S02 | Enter a valid username and password, then check that the password stays masked until the form is submitted. | The password remains masked while the user is entering it and when login is submitted. | R4, R1 |
| S03 | Submit the login form with a valid username and an empty password. | Login is not completed. The user is not redirected to the dashboard. | R3, R5 |
| S04 | Submit the login form with an empty username and a valid password. | Login is not completed. The user is not redirected to the dashboard. | R2, R5 |
| S05 | Submit the login form with both fields empty. | Login is not completed. The user is not redirected to the dashboard. | R2, R3, R5 |
| S06 | Submit credentials that are not valid, for example a registered username with an incorrect password. | The user is not redirected to the dashboard. | R1, R5 |
| S07 | Submit a username that does not belong to a registered user, with any password. | The user is not redirected to the dashboard. | R1, R5 |
| S08 | Enter valid credentials and submit the login form. | The user is redirected to the dashboard only after valid credentials are submitted. | R1, R5 |

## 3. Traceability Summary

| Req ID | Covered By (Security) |
|--------|-----------------------|
| R1 | S02, S06, S07, S08 |
| R2 | S04, S05 |
| R3 | S03, S05 |
| R4 | S01, S02 |
| R5 | S03, S04, S05, S06, S07, S08 |

## 4. Clarifications Needed

| # | Area | Why Clarification Is Needed | Related Req ID(s) |
|---|------|-----------------------------|-------------------|
| C1 | Masking scope | The requirement says the password "must be masked" but does not define the masking character. It does not say whether a show-password option is allowed, or whether copy or paste of the masked value is restricted. S01 and S02 therefore check only that the password is not shown as plain text. | R4 |
| C2 | Invalid-credential behavior | The requirement does not say what happens when credentials are invalid, including the error message, whether it is generic, or whether the user stays on the login page. S06 and S07 therefore verify only that the dashboard redirect does not occur. | R1, R5 |
| C3 | Mandatory-field handling | The requirement does not say how missing fields are reported or whether validation happens on the client or the server. S03–S05 therefore verify only that login does not complete. | R2, R3 |
| C4 | Other security controls | Lockout, rate limiting, session management, secure transmission, password storage, and injection protection are not stated. They cannot be tested as requirements until they are specified. | R1, R4, R5 |

## 5. Notes

- Requirement IDs R1–R5 are reused exactly as defined in the canonical map.
- S06 and S07 treat "valid credentials" as a registered username with its matching password, as stated in R1 and R5. Any other combination is treated as not valid, and only the absence of redirect is asserted.
- No security behavior beyond password masking and the valid-credential redirect has been assumed.

## Assumptions and Missing Requirements

# Assumptions and Missing Requirements

## 1. Assumptions

The requirement does not support the following assumptions, so none are relied upon in the test design.

| ID | Assumption Not Made | Related Req ID(s) | Note |
|----|---------------------|-------------------|------|
| A1 | "Registered user" is not defined, for example how registration happens or whether an account must be active or verified. | R1 | Only the term "registered users" is stated. |
| A2 | "Valid credentials" means a username and password that match a registered user's account. | R1, R5 | This is the natural reading, but matching rules are not stated, such as case sensitivity or whitespace handling. |
| A3 | "Mandatory" means the form cannot be submitted, or the login fails, when a field is empty. | R2, R3 | The enforcement mechanism and user feedback are not specified. |
| A4 | "Masked" means characters are replaced by symbols in the field. | R4 | The masking character and any show/hide toggle are not specified. |
| A5 | "Dashboard" is a single, known post-login page. | R5 | Its URL, content, and any role-based variations are not specified. |

## 2. Missing Requirements

| ID | Missing Information | Related Req ID(s) | Clarification Needed from Product Owner |
|----|---------------------|-------------------|------------------------------------------|
| M1 | Behavior for invalid credentials (wrong username, wrong password, unregistered user). | R1, R5 | What should happen, and what message, if any, should be shown? Should the user remain on the login page? |
| M2 | Behavior when a mandatory field is empty. | R2, R3 | Is the error shown at the field level or the form level? What is the exact message? Is validation client-side, server-side, or both? |
| M3 | Format rules for username and password, such as length, allowed characters, and case sensitivity. | R1, R2, R3 | Are there constraints that define a well-formed or invalid input? |
| M4 | Whitespace-only inputs and leading/trailing spaces. | R2, R3 | Are they treated as empty, trimmed, or accepted as entered? |
| M5 | Masking details. | R4 | What is the masking character? Is a show/hide password option allowed? Are copy/paste and browser autofill permitted? |
| M6 | Dashboard redirection details. | R5 | What is the destination, and does it differ by user type? Is there a "return to the originally requested page" behavior? |
| M7 | Session and authentication handling after login. | R1, R5 | How long does the session last? Are "remember me", logout, or timeout behaviors in scope? |
| M8 | Account lockout, retry limits, and brute-force protection. | R1 | Are there limits on failed attempts? The requirement is silent. |
| M9 | Password recovery and registration links on the login page. | R1 | Are they in scope? The requirement does not mention them. |
| M10 | Non-functional expectations: security of credential transmission, performance, accessibility, browser/device support. | R1–R5 | Are there standards that the login feature must meet? |
| M11 | Submission method and keyboard behavior. | R1, R2, R3 | Can the form be submitted with the Enter key as well as a button? Is a button label specified? |

## 3. Items Requiring Product Owner Clarification (Priority)

1. **High:** M1 (invalid credentials), M2 (mandatory-field errors), and M6 (dashboard redirection). These directly affect the expected results of R1, R2, R3, and R5.
2. **Medium:** M3 and M4 (input format and whitespace), M5 (masking details), and M8 (lockout). These affect how input boundaries and security behavior are tested.
3. **Lower:** M7, M9, M10, and M11. These are likely outside the stated scope but should be confirmed so they are not wrongly assumed in or out of testing.

## 4. Traceability Note

Requirement IDs R1–R5 are reused unchanged from the canonical map. The gaps above affect each requirement as follows:

| Req ID | Affected By |
|--------|-------------|
| R1 | A1, A2, M1, M3, M7, M8, M9, M10, M11 |
| R2 | A3, M2, M3, M4, M10, M11 |
| R3 | A3, M2, M3, M4, M10, M11 |
| R4 | A4, M5, M10 |
| R5 | A2, A5, M1, M6, M7 |