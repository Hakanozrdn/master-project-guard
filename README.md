# Master Project Guard

**A structured application security review framework for engineering teams and coding agents.**

[Türkçe](README.tr.md) · [Security standard](SECURITY_STANDARD.md) · [Installation](docs/INSTALLATION.md) · [Verification](docs/VERIFICATION.md)

Master Project Guard organizes application security work into **27 controls**, implementation guidance, acceptance criteria, and evidence records. It supports new projects, existing application reviews, scoped remediation, and release assessment.

A portable skill guides coding agents through discovery, review, remediation, testing, and reporting. Python utilities initialize review records and validate their completeness.

## Who it is for

For developers, technical leads, reviewers, and teams using coding agents. Apply the workflow to the actual architecture, permissions, and available test environment. Supported profiles cover PHP/MySQL, web APIs, mobile backends, and static sites; local network deployments use the relevant architecture profile.

## What the framework examines

This table defines the **review scope** for a reviewer or agent inspecting code, configuration, and behavior. The CLI does not run these application checks. See the [security standard](SECURITY_STANDARD.md) for acceptance criteria and references.

| Control | Area | Review covers |
|---|---|---|
| SEC-01 | Authentication | Protected operations, invalid or expired sessions, sign-in, sign-out, and account recovery. |
| SEC-02 | API secrets | Secret and publishable key classification, client bundles, server-side use, and provider restrictions. |
| SEC-03 | Data access | Database privileges, record ownership, tenant isolation, and access across different users. |
| SEC-04 | HTTPS | TLS configuration, insecure endpoints, proxy trust, and client certificate validation. |
| SEC-05 | Password storage | Appropriate password hashing, salts, verification, and parameter upgrades. |
| SEC-06 | Input validation | Server-side types, ranges, lengths, business rules, and writable field restrictions. |
| SEC-07 | XSS protection | Output context, unsafe rendering, HTML sanitization, and browser behavior. |
| SEC-08 | Security logging | Relevant events, access to logs, sensitive data exclusion, monitoring, and alert delivery. |
| SEC-09 | Administrative access | Server-side permissions for management pages, APIs, jobs, and exports. |
| SEC-10 | SQL queries | Parameter binding and allowlists for dynamic query structure. |
| SEC-11 | Environment configuration | Client/server separation, build output, required secrets, and exposed configuration. |
| SEC-12 | Request limits | Endpoint-specific rate limits, resource costs, distributed counters, and recovery behavior. |
| SEC-13 | CORS | Allowed origins, credential handling, preflight responses, and browser access rules. |
| SEC-14 | Security headers | Suitable response headers, content security policy, transport policy, and application compatibility. |
| SEC-15 | Session cookies | Cookie attributes, scope, lifetime, rotation, and invalidation. |
| SEC-16 | CSRF | Protection for state-changing operations that use automatically attached credentials. |
| SEC-17 | Password reset | Token secrecy, expiration, single use, and resistance to account enumeration. |
| SEC-18 | File uploads | Type, content, size, storage location, execution restrictions, and download authorization. |
| SEC-19 | Payments | Server-calculated prices, payment status, webhook signatures, freshness, and duplicate processing. |
| SEC-20 | Production errors | Debug settings, public error details, and protected internal diagnostics. |
| SEC-21 | Vulnerable dependencies | Dependency inventory, advisories, suitable updates, and regression checks. |
| SEC-22 | Unused dependencies | Removal decisions and continued build and runtime behavior. |
| SEC-23 | Exposed files | Public access to configuration, repository metadata, backups, logs, and other sensitive files. |
| SEC-24 | Repository secrets | Authorized scans of available Git history and handling of findings. |
| SEC-25 | Secret rotation | Revocation, replacement, dependent configuration, and verification after a leak. |
| SEC-26 | Overall security review | Coverage across components, trust boundaries, permissions, and unresolved risks. |
| SEC-27 | Verification and reporting | Negative tests, normal user flows, retesting, evidence, and remaining work. |

## How the components work together

| Component | Responsibility |
|---|---|
| Security standard | Defines review tasks, acceptance criteria, and evidence expectations. |
| Portable skill | Guides authorized review, implementation, testing, and reporting. |
| Record initializer | Creates project metadata, 27 unreviewed controls, and a report template. |
| Record validator | Checks schema, identifiers, states, and required fields. |
| Templates and tests | Supply integration examples and verify utility behavior. |

The validator checks records. It does not scan code, contact applications, run recorded tests, open evidence references, or prove their truth. A passing gate is not a security certification or a guarantee that an application has no vulnerabilities.

## Quick start

**Requirements:** Python 3.10+, an existing target directory, and this repository. No third-party Python packages are required. On Windows, substitute `py -3` or `python` as appropriate. Run commands from this repository and replace the example project values.

### 1. Preview the review records

```bash
python3 scripts/init_project_security.py --project-root "/path/to/project" --profile web-api --project-name "Example Application"
```

The default command writes no files. Check its target and profile.

### 2. Create the records

```bash
python3 scripts/init_project_security.py --project-root "/path/to/project" --profile web-api --project-name "Example Application" --apply
```

Creates `.security/project.json`, `.security/controls.json`, and `.security/REPORT.md` in the target project. All 27 controls start as `NOT_REVIEWED`. Existing `.security` directories cannot be overwritten; application code and project instructions remain untouched.

### 3. Review, remediate, and validate

Inspect the project, implement authorized changes, and test rejected requests and valid flows. Record the version, environment, reviewer, timestamps, and evidence, then run:

```bash
python3 scripts/validate_security_gate.py --project-root "/path/to/project" --json
```

| Exit code | Record gate | Meaning |
|---|---|---|
| `0` | `PASS` | All records satisfy the format and completion requirements. |
| `1` | `BLOCKED` | Valid records contain unresolved controls. |
| `2` | `INVALID` | Input, paths, or record structure are invalid. |

A new project returns `1` until review is complete. Resolve errors and open controls using actual evidence.

## Supported project profiles

| Profile | Intended context |
|---|---|
| `php-mysql` | PHP applications with MySQL and a server-rendered or API interface. |
| `web-api` | Web applications and services with an HTTP API. |
| `mobile-api` | Mobile applications and their backend services. |
| `static-site` | Static delivery, build configuration, dependencies, and connected services. |

Profiles supply context; none automatically passes or exempts a control. Document missing features and local network assumptions.

## Control states and evidence

| State | Meaning |
|---|---|
| `NOT_REVIEWED` | The control has not been adequately assessed. |
| `FAIL` | A finding or failed verification remains open. |
| `BLOCKED` | Required access, configuration, or a test environment is unavailable. |
| `PASS` | The record contains a rationale, evidence, reviewer, timestamp, and successful verification tests. |
| `NOT_APPLICABLE` | The control is outside scope, with a rationale, evidence, reviewer, and timestamp. |

Unresolved states block the record gate. `PASS` requires successful tests; `NOT_APPLICABLE` cannot conceal a failed test. Reassess evidence affected by changes. Reference restricted evidence without committing credentials or private data.

## Use with a coding agent

Install the complete [skill package](skills/master-project-guard/SKILL.md), including references and scripts, through your agent's supported mechanism. Cloning the repository does not automatically activate the skill.

Example request:

> Use Master Project Guard to assess this project against SEC-01 through SEC-27. Implement the authorized fixes, run relevant negative and normal-flow tests, and report the evidence and remaining controls.

Merge the appropriate `templates/` snippet into existing project instructions and correct its paths. See [WORKFLOWS.md](prompts/WORKFLOWS.md) for more requests.

## Repository contents

| Path | Purpose |
|---|---|
| [SECURITY_STANDARD.md](SECURITY_STANDARD.md) | Detailed control requirements and primary technical references. |
| [docs/SECURITY_STANDARD.tr.md](docs/SECURITY_STANDARD.tr.md) | Turkish security standard. |
| [docs/INSTALLATION.md](docs/INSTALLATION.md) | Setup, skill integration, and project adoption. |
| [docs/VERIFICATION.md](docs/VERIFICATION.md) | Verification evidence and its limits. |
| [prompts/WORKFLOWS.md](prompts/WORKFLOWS.md) | Reusable review and implementation instructions. |
| `scripts/` | Record initialization, validation, and the shared control model. |
| `templates/` | Project instructions, an example record, and optional CI workflows. |
| `skills/master-project-guard/` | Portable skill instructions, references, and scripts. |
| `tests/` | Behavioral tests for the record utilities. |
| `.github/workflows/tooling-tests.yml` | This repository's tooling test workflow. |

## Tests and CI integration

```bash
python3 -m unittest discover -s tests -v
```

The 13 unit tests cover initialization, existing records, invalid data, state requirements, and path protections. The active workflow runs them on pushes to `main`, pull requests, and manual dispatch. See [verification evidence](docs/VERIFICATION.md).

Target-project workflows are inactive `.yml.example` templates. Configure script paths, record access, and release dependencies when adopting them. They do not install branch protection or deploy applications. Release decisions also require actual application tests and review evidence.

## Technical references

The [standard](SECURITY_STANDARD.md) cites primary documentation from OWASP, PHP, PostgreSQL, GitHub, Stripe, and Gitleaks. Verify framework and provider guidance for the target versions. This baseline does not claim compliance with an external certification scheme.

Documentation revision: **1.1.0**.
