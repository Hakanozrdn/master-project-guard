---
name: master-project-guard
description: "Apply a 27-control application security review to new or existing software projects, implement authorized fixes, run negative and normal-flow tests, and report verifiable evidence. Use for Master Project Guard, application security reviews, release readiness, or secure implementation of authentication, authorization, tenant isolation, secrets, uploads, and payments. Adapt to PHP/MySQL, web APIs, mobile backends, static sites, and LAN deployments without treating documentation or record validation as a security guarantee."
---

# Master Project Guard

## Working agreement

Work on the actual project made available by the user. Read existing context to resolve the project path and whether the task is review or implementation. Complete useful authorized work before asking for missing context; do not guess a different target project.

Respect explicit constraints, project instructions, and existing changes. For review-only requests, do not modify application code or create project records without authorization. When security fixes are requested, implement and test scoped changes instead of stopping at recommendations. Respond in the user's language.

## Load the relevant resources

- Read [the security standard](references/standard.md) for requirements, acceptance tests, profiles, and primary references. Assess all SEC-01–SEC-27 controls for a full review; use relevant sections for a narrow change and state the limited scope.
- Read [workflow prompts](references/prompts.md) when a reusable implementation or review instruction is needed.
- Check the current official documentation for the actual framework or provider version when behavior is version-dependent. Do not assume unavailable tools, tests, credentials, or environment access.

## 1. Establish scope

Inspect project instructions, the revision, working tree, manifests, test commands, and deployment structure. Record the identity model, roles, record and tenant ownership, database, payment and upload flows, external APIs, and test environment.

Inspect environment-variable names and their use without printing sensitive values. Exclude real secrets, tokens, passwords, customer data, and payment data from evidence and reports.

## 2. Prepare review records

Read and preserve existing `.security` records. When new records are authorized, resolve `SKILL_ROOT` to this skill's actual directory and invoke the bundled initializer:

~~~bash
python3 "$SKILL_ROOT/scripts/init_project_security.py" --project-root "/path/to/project" --profile php-mysql --project-name "Project Name"
~~~

Review the dry-run target and scope. Add `--apply` when creating the records is part of the authorized task. Supported profiles are `php-mysql`, `web-api`, `mobile-api`, and `static-site`; record LAN deployment separately under the appropriate profile.

The initializer creates records without changing the application and starts every control as `NOT_REVIEWED`. It refuses to overwrite an existing `.security` directory. Do not delete records or disable checks to bypass an initialization error.

## 3. Review and implement scoped fixes

Prioritize active credential exposure, unauthorized data or administration access, SQL injection, and payment-verification weaknesses. Relate each finding to an actual file or operation. Use appropriate test data and separate user or tenant accounts.

Implement safeguards within the existing stack. Evaluate credential revocation, production database changes, history rewrites, paid operations, and live load tests against the user's actual authorization and their effects. Complete safe preparation and explain any concrete remaining blocker when access is missing.

Maintain these technical distinctions:

- Validate important API and file operations on the server; hidden client menus do not enforce authorization.
- Treat CORS as a browser response-access policy, not identity or authorization enforcement.
- Classify publishable keys and server secrets according to the provider's documentation.
- Use parameterized SQL values and allowlisted structural identifiers.
- Apply context-appropriate output handling for XSS; do not rely on HttpOnly or CSP alone.
- Select SameSite settings for the actual flow and verify CSRF defenses for state-changing cookie-authenticated requests.
- Test PostgreSQL RLS with the real application role, not a privileged role that bypasses it.
- Review upload extensions, MIME types, content, limits, storage, and download authorization together.
- Verify prices and payment outcomes on the server. Evaluate webhook signatures, freshness, and idempotency separately.
- Rotate exposed credentials; removing them from history does not revoke them.
- Choose rate limits, reset-token lifetimes, and upload limits from project risk and operational requirements rather than universal example values.

## 4. Test and document evidence

Test the rejected scenario and the valid user flow for each change. Record actual output, environment, revision, date, and evidence location. Distinguish code inspection from runtime verification.

| Status | Meaning |
|---|---|
| `NOT_REVIEWED` | Review or testing is incomplete. |
| `FAIL` | An unresolved weakness or failing test remains. |
| `BLOCKED` | Required access or environment is unavailable. |
| `PASS` | Current rationale, passing tests, and evidence support the result. |
| `NOT_APPLICABLE` | Evidence and a concrete scope rationale establish non-applicability. |

Do not assign automatic passes or unsupported non-applicability. Do not hide a failed test with a non-applicable status. Reuse valid evidence when the relevant revision and scope remain unchanged; stop additional testing after resolving the concrete risk or required gate.

## 5. Validate records and deliver the review

When records exist, run:

~~~bash
python3 "$SKILL_ROOT/scripts/validate_security_gate.py" --project-root "/path/to/project" --json
~~~

Exit code `0` means the records satisfy format and completeness rules; `1` means unresolved controls; `2` means invalid records or input. This helper does not run tests or verify that evidence is true. Do not present its success as a security guarantee.

Complete `.security/REPORT.md` or the user's requested report format with scope, controls, changes, executed tests, open findings, and release-review status. Explain:

1. Which concrete findings were fixed and the resulting behavior.
2. Which tests actually ran, including normal and negative scenarios.
3. Which controls remain open, inapplicable, or blocked, and why.
4. Which remaining actions affect the release decision.

Apply this workflow to each target project. Merge requested persistent project instructions with existing guidance. Claim an automated release gate only when its CI integration and deployment dependency have been configured and verified.
