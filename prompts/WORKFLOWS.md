# Master Project Guard — Agent Workflows

Use these task prompts with the project's actual path, accessible test environment,
and authorized scope. The control reference is
[`SECURITY_STANDARD.md`](../SECURITY_STANDARD.md); the portable agent workflow is
[`skills/master-project-guard/SKILL.md`](../skills/master-project-guard/SKILL.md).

## 1. Start a project

> Apply the Master Project Guard security standard to this project's requirements. Identify users, roles, data, external services, payments, and upload features. Read and preserve existing project instructions. Initialize records for SEC-01 through SEC-27 with every control set to NOT_REVIEWED. Include appropriate security measures in the implementation work. As features are developed, verify normal user flows and relevant negative cases. Do not mark a control PASS without evidence. Report implemented changes, executed tests, and unresolved controls.

## 2. Review and improve an existing project

> Apply Master Project Guard to this project. Inspect the working tree, project instructions, architecture, and available tests. Assess each of the 27 controls against actual files and behavior. Prioritize findings by impact, make authorized fixes while preserving the existing architecture, and run relevant tests. Retain existing security records. Use BLOCKED when required environment access is unavailable and a supported NOT_APPLICABLE decision when a feature is absent. Do not describe an unresolved finding or an unexecuted test as a success.

## 3. Review a release

> Complete the Master Project Guard review for this release. Record the code revision, test environment, and material differences from production. Assess identity, roles, tenant isolation, pricing, payment handling, secret exposure, uploads, dependencies, and production configuration. Report actual test results and evidence. Run the record validator and state that it checks record structure and completeness only. Separately verify any CI requirements, deployment dependencies, and branch or ruleset enforcement. Do not report release readiness while required access, tests, or controls remain unresolved. Deploy only when the current task authorizes deployment.

## 4. Verify identity and data isolation

> Assess SEC-01, SEC-03, SEC-09, SEC-15, and SEC-16 together. Test protected actions as an anonymous visitor, a standard user, a user from another tenant, and an administrator. Include reads, writes, lists, exports, downloads, and background jobs where present. Verify that client-supplied ownership or role fields cannot change server-side authority. Assess cookies, CSRF protection, and session lifecycle against the actual identity model. Fix findings within scope and repeat the affected tests.

## 5. Review payment handling

> Assess SEC-19 using the payment provider's official documentation. Validate prices, discounts, amount, currency, and order association on the server. Do not accept a browser success page as payment evidence. Verify webhook signatures, freshness, duplicate delivery, event ordering, and idempotent processing in a test environment. Do not create live charges. Report unresolved controls and access limitations explicitly.

## 6. Investigate secret exposure

> Assess SEC-02, SEC-11, SEC-23, SEC-24, and SEC-25. Inspect the working tree, build artifacts, and accessible Git history. Use masked identifiers and locations in findings; do not print real credentials in logs, reports, or chat. State the scan scope and any unavailable history. If exposure is found, prepare the revocation, replacement, and dependent-service update sequence. Complete authorized safe fixes and assess the necessary scope and recovery plan for live credential revocation or history rewriting. Removing a secret from a file does not revoke it.

## 7. Perform a read-only review

> Review this project against Master Project Guard without changing source code, configuration, or external systems. For each of the 27 controls, record applicability, findings, evidence, and a proposed verification method. Perform only authorized read-only checks. State what could not be verified and why. Do not report proposed fixes as implemented changes.

## 8. Reassess a focused change

> Identify the trust boundaries affected by this change. Reassess the relevant SEC controls and determine whether previous evidence remains valid for the new revision. Repeat the affected negative cases and normal flow when security-sensitive behavior changes. Keep verification proportional to the change; when a full release review is requested, assess the status of all 27 controls.
