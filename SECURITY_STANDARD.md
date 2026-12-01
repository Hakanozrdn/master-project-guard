# Master Project Guard — Security Standard

**Version:** 1.1.0

**Documentation review:** 1 December 2026

**Scope:** New and existing web applications, APIs, PHP/MySQL systems, mobile application backends, static sites and local network deployments.

**Language:** English · [Türkçe](docs/SECURITY_STANDARD.tr.md)

Master Project Guard provides a structured application security review process for development teams and coding agents. It defines 27 control areas, implementation expectations, acceptance tests and evidence requirements so that findings can be assessed consistently throughout development and release review.

The standard is technology adaptable. Apply its requirements to the actual architecture, identity model, deployment environment and business operations of each project. The supporting command-line tools create review records and validate their structure and completeness; application inspection, remediation and testing remain explicit engineering tasks.

## Contents

1. [Purpose and scope](#1-purpose-and-scope)
2. [Project review workflow](#2-project-review-workflow)
3. [27-control catalog](#3-27-control-catalog)
4. [Implementation and verification requirements](#4-implementation-and-verification-requirements)
5. [Architecture profiles](#5-architecture-profiles)
6. [Evidence and release review](#6-evidence-and-release-review)
7. [Using the repository tools](#7-using-the-repository-tools)
8. [Agent instruction](#8-agent-instruction)
9. [Supplementary review areas](#9-supplementary-review-areas)
10. [Primary references](#primary-references)

## 1. Purpose and scope

Use this standard to assess authentication, authorization, data isolation, secrets, transport, input handling, browser protections, uploads, payments, dependencies, production configuration and verification quality. A review connects each control to the relevant code, deployed behavior, tests and evidence for a specific project version.

The 27 controls form a reusable baseline. They do not exhaust every application threat or establish regulatory compliance, certification or the absence of vulnerabilities. Extend the review when the project introduces additional trust boundaries or risks. [Primary references](#primary-references) provide the technical basis for individual controls.

**Evidence principle:** A documented rule, an implemented change and a successfully tested behavior are distinct outcomes. Reassess affected controls after material changes. Installing the skill or copying this repository does not modify or secure other applications automatically.

## 2. Project review workflow

### A. Establish the project context

Read the existing project instructions, working changes, execution commands and architecture. Identify the exact project root and preserve ongoing work. Record:

- Language, framework, database and hosting environment.
- Internet, local network or device-only deployment boundaries.
- User, administrator, staff and customer roles.
- Ownership of each record and its organization or tenant.
- Cookie, bearer token or external identity provider authentication.
- Payment, upload, external API, webhook and password reset features.
- Available test environment and separate test accounts.
- Production settings that cannot be verified with the available access.

### B. Register all 27 controls

Track the fixed identifiers SEC-01 through SEC-27. Initialize each control as `NOT_REVIEWED`. When a feature is absent, inspect the scope before recording a reasoned and evidenced `NOT_APPLICABLE` decision. A selected architecture profile does not determine control results.

### C. Remediate and retest

Prioritize findings by their actual impact. Address exposed secrets, cross-user data access, unauthorized administration, SQL injection and unverified payments before less consequential issues. Make scoped changes within the existing architecture.

Test both the request that must be rejected and the legitimate flow that must continue to work. Separate user or tenant accounts are necessary when checking ownership boundaries; testing only with an administrator account does not establish isolation.

### D. Deliver evidence

Record the relevant files, change, test command or name, environment, version, observed result and review date. Keep inaccessible infrastructure checks `BLOCKED`. Completing a record is not proof that its contents are true.

The standard's default review policy is: **unreviewed, failed or blocked controls prevent a completed release-readiness assessment.** This policy must be connected to the project's CI and deployment dependencies before it can enforce an automated release gate.

## 3. 27-control catalog

| ID | Review area | Expected verification |
|---|---|---|
| SEC-01 | Authentication | Invalid, expired and absent credentials fail; legitimate sign-in and sign-out work. |
| SEC-02 | Secret API keys | Server secrets are absent from client artifacts and unauthorized proxy access is denied. |
| SEC-03 | Database access and ownership | Separate users and tenants cannot read or modify one another's records. |
| SEC-04 | HTTPS and TLS | Sensitive operations use validated TLS and do not accept unsafe transport. |
| SEC-05 | Password storage | Appropriate password hashing and verification work with distinct salts. |
| SEC-06 | Server-side validation | Invalid types, boundaries and forbidden fields are rejected by the server. |
| SEC-07 | Cross-site scripting | Untrusted content does not execute in the affected rendering contexts. |
| SEC-08 | Security logging | Relevant events and alerts are observable without leaking sensitive values. |
| SEC-09 | Administrative authorization | Every privileged operation enforces the correct server-side permission. |
| SEC-10 | SQL parameterization | Input remains data; dynamic query structure uses permitted choices. |
| SEC-11 | Environment configuration | Public configuration and secrets remain separated through build and deployment. |
| SEC-12 | Request and resource limits | Limits, recovery and legitimate traffic behavior work as designed. |
| SEC-13 | CORS | Allowed browser origins work while disallowed origins cannot read protected responses. |
| SEC-14 | Security headers | Actual responses enforce the intended policies without breaking supported flows. |
| SEC-15 | Session cookies | Cookie attributes and session rotation, expiration and invalidation are verified. |
| SEC-16 | CSRF | Forged state-changing requests fail while legitimate requests succeed. |
| SEC-17 | Password reset | Expired, reused, modified and mismatched tokens are rejected. |
| SEC-18 | File uploads | Type, content, size, storage and access restrictions withstand negative tests. |
| SEC-19 | Payments and webhooks | Server totals, payment identity, signatures, freshness and duplicate handling are verified. |
| SEC-20 | Production errors | Debug details and sensitive internals stay out of public responses. |
| SEC-21 | Vulnerable dependencies | Relevant advisories are assessed and fixes pass scans and regression tests. |
| SEC-22 | Unused dependencies | Removed packages are unnecessary and clean installation and execution still work. |
| SEC-23 | Exposed files | Deployment artifacts and known sensitive paths do not disclose private content. |
| SEC-24 | Secrets in Git history | Working tree and available history are scanned with documented coverage. |
| SEC-25 | Secret revocation and rotation | Compromised credentials stop working and replacements support legitimate operations. |
| SEC-26 | Integrated security review | Trust boundaries and interactions across controls receive a scoped assessment. |
| SEC-27 | Testing and reporting | Fixes have current negative and normal-flow evidence, with unresolved work visible. |

## 4. Implementation and verification requirements

Each control requires inspection of the relevant implementation and operating environment. A control cannot become `PASS` solely because a checklist item, configuration label or source-code comment exists.

### SEC-01 — Authentication

**Implementation:** Use the project's trusted identity provider or framework authentication mechanism. Validate identity on the server for protected operations. Review password handling, sessions, sign-out and account recovery together. Assess multifactor authentication for administrator accounts according to project risk. Do not accept a role field from a user registration request as an authority source.

**Verification:** Protected APIs reject missing, invalid and expired credentials. A legitimate user can access permitted operations. An old session cannot be reused after sign-out. Failed login responses avoid unnecessary account enumeration.

**Evidence:** Sign-in and sign-out tests, the protected endpoint inventory and a secret-free authentication configuration summary. Reference: S18.

### SEC-02 — Secret API keys

**Implementation:** Keep secret keys on the server or in suitable secret management. Inspect browser bundles, mobile packages, HTML, source maps and client-delivered configuration. Determine whether a key is publishable or secret from its provider's documentation rather than its name. Move secret-dependent operations behind an authorized server endpoint.

**Verification:** Production client artifacts contain no server secrets. The application's external-service proxy does not provide unrestricted access to unauthorized callers. Publishable keys use provider-appropriate permissions and restrictions.

**Evidence:** A key inventory with names, classification, use locations and masked identifiers. Do not record actual values. Reference: S08.

### SEC-03 — Database access and data ownership

**Implementation:** Grant the application database account only the permissions it needs. Constrain record access by the authenticated user and organization or tenant. Do not trust a client-supplied `owner_id` or `tenant_id`. Cover reads, updates, deletes, lists, exports and file downloads.

**Verification:** User A cannot access or change user B's record by changing an identifier. When PostgreSQL row-level security is used, test with the normal application role. Table owners, superusers and roles with `BYPASSRLS` can produce misleading results.

**Evidence:** An access matrix tested with at least two accounts, database role or policy summaries and denied access results. References: S14, S19.

### SEC-04 — HTTPS and TLS

**Implementation:** Use valid TLS for deployed domains. Redirect browser navigation to HTTPS; sensitive API clients must not send data over HTTP before receiving a redirect. Remove code that disables certificate validation. Review trusted proxy configuration and effective protocol detection.

**Verification:** HTTPS connects without certificate errors. Mixed content and insecure WebSocket connections are absent from the relevant flows. HTTP endpoints do not process sensitive operations. Mobile clients reject invalid certificates.

**Evidence:** Domain- and environment-specific TLS and redirect results. Local network deployment does not itself remove the need for encryption. Review HSTS under SEC-14. Reference: S20.

### SEC-05 — Password hashing

**Implementation:** When the application stores passwords, use a trusted password hashing API with unique salts. Consider Argon2id for new implementations. One OWASP minimum configuration uses 19 MiB of memory, two iterations and parallelism of one; assess load and latency on the target server. Do not use plaintext, reversible storage or a fast general-purpose hash such as SHA-256 on its own.

**Verification:** Two records for the same password receive different salts and hashes. Correct passwords pass verification and incorrect passwords fail. Parameter changes have a safe rehash path.

**Evidence:** Algorithm and parameter settings and verification tests. Exclude actual user passwords and hash dumps. Document the local password-storage scope when using an external identity provider. Reference: S01.

### SEC-06 — Server-side input validation

**Implementation:** Enforce types, lengths, ranges, required fields and business rules on all inputs. Include JSON, forms, query strings, route parameters, webhooks and file metadata. Explicitly select updateable fields. Prevent mass assignment of roles, prices, balances or ownership.

**Verification:** Test negative and zero quantities, oversized values, incorrect types, unexpected fields and boundaries. The same rules hold when browser validation is bypassed.

**Evidence:** Request schemas, test inputs and expected rejection and success results. Input validation does not replace parameterized queries or context-appropriate output handling. Reference: S21.

### SEC-07 — Cross-site scripting protection

**Implementation:** Handle output according to its HTML, attribute, URL or JavaScript context. Preserve framework escaping and inspect direct insertion of untrusted HTML. Use a maintained, suitable sanitizer where rich text is required and safe text APIs for plain content.

**Verification:** Stored and reflected user content does not execute in the test environment. Test text, links and rich text separately. Subsequent processing must not turn sanitized content into executable markup.

**Evidence:** Affected rendering locations and browser tests. CSP, input validation and `HttpOnly` do not independently satisfy this control. Reference: S05.

### SEC-08 — Security logging and monitoring

**Implementation:** Record authentication failures, authorization denials, administrative actions, significant data changes and payment verification failures. Identify who performed which action, when and with what result. Define log access, retention and alert ownership.

**Verification:** Generate a sample event and verify its record and any required alert. Logs exclude passwords, tokens, full payment data and unnecessary personal data. User input cannot forge misleading log entries.

**Evidence:** Redacted event samples and alert test results. Producing a log entry alone does not establish that monitoring is operational. Reference: S22.

### SEC-09 — Administrative authorization

**Implementation:** Authorize administrative pages, APIs, background jobs and exports on the server. Hidden menus and buttons are insufficient. Apply deny-by-default decisions and assess how changed roles or permissions affect existing sessions.

**Verification:** Exercise the same action without a session, as a standard user, as a user with revoked privileges and as an authorized administrator. Direct URLs and API calls must not bypass permission checks.

**Evidence:** A role-to-operation matrix, middleware or policy locations and regression tests. Reference: S19.

### SEC-10 — Parameterized SQL

**Implementation:** Bind user data through prepared statements or the ORM's safe parameter mechanism. Do not concatenate it into SQL text. Use fixed permitted choices for dynamic columns, tables and sort directions. Structural SQL fragments are not made safe by ordinary value parameters.

**Verification:** Normal data containing quotes or special characters is stored correctly without changing query structure. Review every entry point that uses raw SQL. Test record authorization separately under SEC-03.

**Evidence:** Query-call changes and tests. Calling PDO `prepare` does not repair another unsafe concatenated query fragment. Reference: S13.

### SEC-11 — Public and secret environment configuration

**Implementation:** Classify each variable as public configuration or a server secret. Exclude actual `.env` files from the source repository. Example files contain descriptions and empty or illustrative values only. Inspect the framework's client-exposed variable rules and build process. An environment variable is not inherently private.

**Verification:** Final bundles, static JSON, source maps, error output and deployment packages contain no database passwords or server secrets. Missing required secrets cause a clear, safe startup failure.

**Evidence:** Variable names, classifications and artifact review. Do not print secret values to the terminal. Reference: S23.

### SEC-12 — Request and resource limits

**Implementation:** Define appropriate limits for sign-in, password reset, searches, uploads and expensive external API operations. Combine account, IP, session and resource-cost signals where appropriate. Review distributed counter consistency and trusted proxy boundaries.

**Verification:** Use a small, controlled request set in the test environment to check limits and recovery. Confirm the intended error or HTTP 429 response and continued legitimate usage.

**Evidence:** Endpoint limits, windows, rationale and results. Choose values according to abuse risk, service capacity and normal traffic; a fixed requests-per-second value is not a universal policy. Reference: S24.

### SEC-13 — CORS policy

**Implementation:** Where cross-origin access is required, specify permitted origins by scheme, host and port. Do not reflect arbitrary `Origin` values into responses. Review credentialed requests and preflight behavior. Avoid unnecessary CORS permissions for same-origin applications.

**Verification:** Test permitted and prohibited origins in a browser. Check caching and `Vary` behavior for dynamic responses. A direct client that spoofs `Origin` still cannot access protected data without valid identity and authorization.

**Evidence:** The allowlist, preflight responses and actual request results. CORS governs browser response access; it does not independently restrict who may send requests to an API or replace authentication. Reference: S02.

### SEC-14 — Security headers

**Implementation:** Select CSP, `frame-ancestors` or appropriate `X-Frame-Options`, `nosniff`, `Referrer-Policy` and other relevant headers for the application. Validate CSP against actual scripts, fonts and payment integrations. Review valid HTTPS, subdomains and certificate continuity before enabling HSTS. Do not add `includeSubDomains` or preload automatically.

**Verification:** Inspect actual headers on sign-in, main, sensitive and error responses. Supported framing and payment flows continue to work while prohibited framing is blocked. Document when a policy is report-only and therefore does not enforce blocking.

**Evidence:** Environment-specific response headers, CSP observations and compatibility tests. Reference: S06.

### SEC-15 — Session cookies

**Implementation:** Use `Secure`, `HttpOnly` and an explicit, flow-appropriate `SameSite` policy for session cookies. Limit `Domain` and `Path` scope. Rotate session identifiers on sign-in and privilege changes. Define sign-out, timeout and server-side invalidation behavior.

**Verification:** Inspect actual HTTPS `Set-Cookie` responses, not only configuration files. Test external authentication and payment returns, sign-out and expired sessions.

**Evidence:** Redacted cookie attributes and session lifecycle tests. `HttpOnly` prevents script from reading the cookie but does not eliminate XSS. `SameSite=Lax` can send cookies on certain cross-site top-level safe navigations. Reference: S03.

### SEC-16 — CSRF protection

**Implementation:** Use suitable framework CSRF defenses for state-changing requests where the browser automatically sends credentials. Select token, origin validation and additional supported defenses for the architecture. Do not mutate data through GET requests. Verify webhooks through their separate signature mechanism.

**Verification:** Reject missing, incorrect and cross-session tokens. Legitimate forms continue to work. A forged request from an external origin cannot perform the protected change.

**Evidence:** Credential transport, protected operations and test results. `SameSite` is usually an additional defense. Evidence any different applicability decision for bearer-header clients without automatically sent credentials; do not exempt all APIs by category. Reference: S04.

### SEC-17 — Password reset

**Implementation:** Generate unpredictable tokens with sufficient randomness, expiration and single-use behavior. Store them securely and construct reset URLs from trusted configuration. Review account enumeration and request frequency. Define what happens to existing sessions after a password change.

**Verification:** Reject expired, reused, modified and other-user tokens. Successful use prevents a second use. Reset tokens do not remain in logs.

**Evidence:** Expiration rationale and negative tests. Set lifetime according to the product's risk and recovery requirements. Reference: S17.

### SEC-18 — File uploads

**Implementation:** Validate allowed extensions and types, content signatures, byte sizes and, where necessary, decoded image or archive limits. Do not rely solely on the client's `Content-Type`. Generate safe filenames and store uploads where they cannot execute. Enforce both upload and download permissions. Assess malware scanning for relevant formats.

**Verification:** Reject false extensions or MIME types, oversized files, path-bearing filenames and another user's download requests. Valid files are available to the correct user.

**Evidence:** File policies, storage and download paths and test results. Determine limits from intended formats, resource budgets and business needs; type and size checks do not replace content inspection. Reference: S07.

### SEC-19 — Prices, payments and webhooks

**Implementation:** Calculate product prices, discounts, taxes, currency and totals from trusted server data. Do not treat a client-provided paid flag or a success page as payment proof. Match the provider result to the order, amount, currency and recipient account.

Implement the provider's documented webhook signature method. For example, Stripe verifies signatures against the unmodified raw body. Handle freshness, duplicate delivery and out-of-order events separately. Processing the same event twice must not cause duplicate fulfillment.

**Verification:** Test altered prices, wrong amounts or currency, unsigned or modified or stale webhooks, duplicate valid events and late delivery.

**Evidence:** Test-provider events and order state transitions. Do not use actual cardholder data. References: S09, S10.

### SEC-20 — Production debug and error details

**Implementation:** Disable production debug pages, detailed stack traces and development endpoints. Return useful generic errors with a reference identifier; keep technical details in restricted internal logs. Verify the actual production artifact's configuration.

**Verification:** A controlled error does not reveal database connections, file paths, SQL, tokens or framework internals to users. The internal team can locate the same reference in logs.

**Evidence:** Error responses and redacted internal records from an environment representative of production. Hiding an error page does not establish that server logs are safe. Reference: S25.

### SEC-21 — Vulnerable dependencies

**Implementation:** Compare installed and lockfile-resolved direct and transitive dependencies with current authoritative advisories. Identify affected and fixed versions and the application's usage. Apply compatible security updates rather than indiscriminately upgrading every package to a new major version.

**Verification:** Update the lockfile, rescan and run relevant build and regression tests. An unavailable scan does not support a no-vulnerabilities conclusion.

**Evidence:** Tool version, date, scan scope and remaining findings. Use actual package identities and advisories when assessing vulnerabilities. Reference: S26.

### SEC-22 — Unused dependencies

**Implementation:** Inspect imports, dynamic loading, build configuration, plugins and runtime usage before removing a package. Update manifests and lockfiles consistently. A search without an import match is not sufficient evidence of non-use.

**Verification:** Clean installation, builds, affected screens or features and tests continue to work. Removing development dependencies does not break CI or the build chain.

**Evidence:** Removal rationale, changes and rerun results. Reference: S26.

### SEC-23 — Exposed files

**Implementation:** Inspect the document root and deployment artifacts. Keep actual `.env`, `.git`, database backups, logs, temporary archives, development settings and private source files out of public directories. Protect required private downloads through web server rules and authorized delivery paths.

**Verification:** Known sensitive paths in the authorized test scope do not return private content. Do not automatically interpret an SPA's universal HTTP 200 `index.html` fallback as either a leak or a successful protection; inspect response content and actual artifacts.

**Evidence:** Artifact inventory, document root and scoped response tests. Reference: S23.

### SEC-24 — Secrets in Git history

**Implementation:** Scan the working tree and available Git history separately. Record coverage limitations from shallow clones or missing branches. Redact scanner output and keep sensitive reports out of public repositories.

**Verification:** Record scanner version, inspected references and results. Absence from the latest commit does not establish absence from history. Verify GitHub secret scanning availability for the actual account and repository instead of assuming it is enabled everywhere.

**Evidence:** A redacted report reference, scan command and coverage. Trigger SEC-25 when a genuine leak is found. References: S11, S15.

### SEC-25 — Secret revocation and rotation

**Implementation:** Treat an exposed secret as compromised. Plan provider-side revocation or rotation, dependent service updates, tests and incident review. Order changes according to active exploitation risk and service continuity. Removing a secret from Git history does not revoke it.

**Verification:** Confirm that the old credential no longer works, that the replacement supports required operations and that the leak does not recur. Perform potentially disruptive production changes within the authorized operational plan.

**Evidence:** A secret-free revocation or rotation record and provider results. If there is no leak, document scan scope and rationale for `NOT_APPLICABLE`. History rewriting is a separate coordinated operation. Reference: S12.

### SEC-26 — Integrated security review

**Implementation:** Review interactions between identity, permissions, data, networks, files, business rules, packages and payments. Check that one control does not obscure a failure in another. Identify trust boundaries and abuse cases for critical flows.

**Verification:** Base conclusions on actual code and environment evidence. Add human or agent assessment to automated scanner results. Extend the scope with project-appropriate OWASP ASVS requirements where needed.

**Evidence:** Scope, reviewed version, findings and access limitations. Completing these 27 controls does not constitute ASVS certification or prove the absence of all vulnerabilities. Reference: S16.

### SEC-27 — Testing, retesting and reporting

**Implementation:** After each material fix, run the relevant negative test and legitimate usage test. Show that the previous finding cannot be reproduced against the changed code. Report control ID, impact, location, fix, tests and remaining work.

**Verification:** Record unexecuted tests as `NOT_RUN`, access limitations as `BLOCKED` and observed failures as `FAIL` in the relevant test or control fields. Do not automatically reuse evidence from an older version for a new change.

**Evidence:** Current commit or build, test date and observed results. Keep unresolved findings visible in the final review decision. Reference: S16.

## 5. Architecture profiles

| Profile | Primary review focus | Adaptation requirements |
|---|---|---|
| PHP/MySQL (`php-mysql`) | PDO queries, sessions, cookies, CSRF, uploads, document root, error configuration and database privileges | Verify user and tenant restrictions through application queries and authorization; PostgreSQL RLS commands do not apply to MySQL. |
| Web/API (`web-api`) | Server operations, authentication middleware, client builds, CORS, permissions, webhooks and expensive APIs | Framework use does not establish coverage of every endpoint. |
| Mobile/API (`mobile-api`) | Server authorization, package secrets, token storage and renewal, TLS and any WebViews | CORS does not secure native clients; a server secret embedded in the app package is exposed to its recipient. |
| Static site (`static-site`) | Published files, third-party scripts, HTTPS, headers, build secrets and external forms | Include external forms, payment services and analytics integrations in the scope. |
| Local network deployment | Role and data isolation, TLS distribution, shared files, logs and administration | Select the applicable primary profile and record LAN details separately. Network location does not replace identity or authorization. |

Make applicability decisions from inspected project features. Adopting the standard does not require migrating an existing project to a different framework.

## 6. Evidence and release review

| Control state | Meaning | Default review effect |
|---|---|---|
| `NOT_REVIEWED` | Insufficient inspection or testing | Blocks completion |
| `FAIL` | An open weakness or failed test | Blocks completion |
| `BLOCKED` | Access, environment or another dependency prevents verification | Blocks completion |
| `PASS` | Current implementation and required test evidence are recorded | Other controls still require review |
| `NOT_APPLICABLE` | Scope excludes the control, with rationale and evidence | Accepted with the review record |

A completed `PASS` or `NOT_APPLICABLE` record includes rationale, concrete evidence, a timezone-aware review timestamp and reviewer identity. `PASS` additionally requires successful testing. Never use an applicability label to hide a failed test.

Identify the environment and commit or build in the evidence. A path in a record does not mean that a tool has opened or verified the referenced file. The validator checks record structure and completeness; it does not execute tests, scan the application or establish external evidence authenticity.

**Release integration:** Adding a validation command to CI is not enough to block deployment. The release job must depend on its success, and any necessary branch or ruleset requirements must be configured. Do not claim automated enforcement without inspecting the actual repository and deployment setup.

Report one of these outcomes explicitly: **not ready**, **records complete but technical or release verification pending**, or **release review complete for the defined scope with supporting evidence**. None is a guarantee of zero risk.

## 7. Using the repository tools

Use Python 3.10 or later. Keep the three helper Python files together; no third-party Python package is required. Run the examples from the repository root. See [installation and integration](docs/INSTALLATION.md) for the repository workflow and [verification](docs/VERIFICATION.md) for recorded checks.

### 7.1 Initialize review records

Replace the example path with an existing project directory. The first command previews the planned records without writing:

~~~bash
python3 scripts/init_project_security.py --project-root "/path/to/project" --profile php-mysql --project-name "Project Name"
~~~

Create the records after checking the target:

~~~bash
python3 scripts/init_project_security.py --project-root "/path/to/project" --profile php-mysql --project-name "Project Name" --apply
~~~

On Windows, use `py -3` or `python` instead of `python3` if required by the installation. Profiles are `php-mysql`, `web-api`, `mobile-api` and `static-site`.

The initializer creates `.security/project.json`, `.security/controls.json` and `.security/REPORT.md` in the target project. It does not modify application code or existing `AGENTS.md` or `CLAUDE.md` files, and it does not overwrite an existing `.security` directory. All controls begin as `NOT_REVIEWED`.

### 7.2 Validate records

~~~bash
python3 scripts/validate_security_gate.py --project-root "/path/to/project"
python3 scripts/validate_security_gate.py --project-root "/path/to/project" --json
~~~

Exit code `0` means the records meet the required structure and completion rules. Exit code `1` means unresolved, blocked or failed controls remain. Exit code `2` means records are invalid or missing. Fill the report template with actual findings; the validator does not update it automatically.

### 7.3 Optional secret scanning

If Gitleaks is installed, check its version and command help first. The following examples use the documented `git` and `dir` command families. Prepare a restricted report directory outside the repository:

~~~bash
gitleaks version
gitleaks git --help
gitleaks dir --help
gitleaks git --redact --log-opts="--all" --report-format=json --report-path="/private-reports/git-secrets-redacted.json" "/path/to/project"
gitleaks dir --redact --report-format=json --report-path="/private-reports/worktree-secrets-redacted.json" "/path/to/project"
~~~

Keep reports private even when redacted. `--all` covers Git references available locally; it does not retrieve missing or deleted history. These are integration examples and are not evidence that a scan has been run on a particular project. Reference: S15.

### 7.4 Integrate project instructions and CI

Merge [the AGENTS instruction snippet](templates/AGENTS-security-snippet.md) into the appropriate section of existing instructions, preserving unrelated rules. Update the standard's path to its real location in the target project. [The CLAUDE instruction snippet](templates/CLAUDE-security-snippet.md) provides an equivalent entry for projects using that file.

Project CI examples remain inactive under their `.yml.example` extensions. Their `actions/checkout` version is pinned to a [verified full commit SHA](https://github.com/actions/checkout/commit/3d3c42e5aac5ba805825da76410c181273ba90b1). Before activation, inspect file paths, runner compatibility and release dependencies. The kit's own helper tests are defined in `.github/workflows/tooling-tests.yml`; consult the actual workflow run for its result. Required branch checks need separate configuration.

## 8. Agent instruction

Use the following instruction with a project the agent is authorized to inspect. Supply the actual standard and tool locations:

> Apply the Master Project Guard security standard to this project. First inspect project instructions, ongoing changes, architecture and the test environment. Evaluate SEC-01 through SEC-27 against actual code and runtime behavior. Record evidence and rationale for features outside scope. Prioritize findings by impact, make authorized fixes and test both negative scenarios and legitimate user flows. Record each result with rationale, file or version, tests, date and evidence. Do not count unexecuted or inaccessible tests as passed. Do not expose secret values. Preserve the existing architecture. If access or production authority is missing, complete the authorized work and explain the concrete remaining blocker. Report changes, executed tests, open controls and the release review outcome.

Use the [workflow prompts](prompts/WORKFLOWS.md) for narrower review and implementation tasks. The portable skill is available at [skills/master-project-guard/SKILL.md](skills/master-project-guard/SKILL.md).

## 9. Supplementary review areas

Assess these areas when the project requires them. They extend the baseline and must have explicit scope and evidence; the included CLI does not automatically audit them:

- Backup restoration, rollback planning and data recovery ownership.
- SSRF and outbound network restrictions where the server accesses user-directed URLs.
- Tool permissions, untrusted content and prompt injection boundaries in AI or MCP integrations.
- Tenant isolation in bulk operations, search, caches, exports and background processing.
- Device storage, platform permissions and release checks for mobile applications.
- Separate specialist review of privacy, retention, notices and contractual obligations.

This technical standard does not provide a legal compliance determination or application store approval.

## Primary references

Reference review date: 1 December 2026. The requirements summarize technical principles and apply them to project verification tasks. Consult the official documentation for the versions of each framework and provider in use when implementing a control.

| ID | Primary source | Related area |
|---|---|---|
| S01 | [OWASP Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) | Password hashing |
| S02 | [OWASP CORS Security](https://cheatsheetseries.owasp.org/cheatsheets/CORS_Security_Cheat_Sheet.html) | Origins and CORS boundaries |
| S03 | [OWASP Session Management](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) | Cookies and sessions |
| S04 | [OWASP CSRF Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) | CSRF |
| S05 | [OWASP XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) | Output safety |
| S06 | [OWASP HTTP Headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html) | CSP, HSTS and headers |
| S07 | [OWASP File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html) | File handling |
| S08 | [Stripe API Keys](https://docs.stripe.com/keys) | Publishable and secret keys |
| S09 | [Stripe Webhooks](https://docs.stripe.com/webhooks) | Signatures, retries and raw body |
| S10 | [OWASP Payment Gateway Integration](https://cheatsheetseries.owasp.org/cheatsheets/Third_Party_Payment_Gateway_Integration_Cheat_Sheet.html) | Payment business rules |
| S11 | [GitHub Secret Scanning](https://docs.github.com/en/code-security/concepts/secret-security/secret-scanning) | Secret detection |
| S12 | [GitHub Removing Sensitive Data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) | Revocation, rotation and history |
| S13 | [PHP PDO Prepared Statements](https://www.php.net/manual/en/pdo.prepared-statements.php) | SQL parameters |
| S14 | [PostgreSQL Row Security](https://www.postgresql.org/docs/current/ddl-rowsecurity.html) | RLS and privileged roles |
| S15 | [Gitleaks official repository](https://github.com/gitleaks/gitleaks) | Secret scanning commands |
| S16 | [OWASP ASVS](https://asvs.owasp.org/) | Extensible verification framework |
| S17 | [OWASP Forgot Password](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html) | Password reset tokens |
| S18 | [OWASP Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html) | Authentication |
| S19 | [OWASP Authorization](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) | Object and operation permissions |
| S20 | [OWASP Transport Layer Security](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html) | HTTPS and TLS |
| S21 | [OWASP Input Validation](https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html) | Input validation |
| S22 | [OWASP Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) | Event records |
| S23 | [OWASP Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) | Secret lifecycle |
| S24 | [OWASP REST Security](https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html) | API controls |
| S25 | [OWASP Error Handling](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html) | Production errors |
| S26 | [OWASP Vulnerable Dependency Management](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html) | Dependency vulnerabilities |
