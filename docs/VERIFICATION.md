# Verification Record

This record distinguishes verification of the **Master Project Guard toolkit**
from verification of an application that adopts it. Passing the toolkit tests
does not establish that the 27 controls have been implemented in a customer
application.

The control reference is [`SECURITY_STANDARD.md`](../SECURITY_STANDARD.md).
The portable agent workflow is
[`skills/master-project-guard/SKILL.md`](../skills/master-project-guard/SKILL.md).

## 1. Tooling verification

The existing helper suite contains 13 tests. It previously passed on
2026-12-01. That result is historical evidence of the implementation at that
time. The current terminology update retains the JSON schema, control IDs,
validation rules, exit codes, and file-preservation behavior.

The existing suite is run once after the current edits using:

```bash
python3 -m unittest discover -s tests -v
```

**Current result:** all 13 tests passed in the single post-edit local run.
Actual output is retained in [`tooling-tests.txt`](verification/tooling-tests.txt).
No application test or historical synthetic exercise was rerun in this step.

The suite covers:

- Dry runs that create no files.
- Initialization of all 27 controls as `NOT_REVIEWED`.
- Profiles that never automatically assign `PASS` or `NOT_APPLICABLE`.
- Preservation of existing records on repeated initialization.
- Rejection of missing or duplicate control IDs and duplicate JSON fields.
- Required evidence for `PASS` and `NOT_APPLICABLE` records.
- Release blocking for `FAIL`, `BLOCKED`, and `NOT_REVIEWED` states.
- Rejection of a `NOT_APPLICABLE` record containing a failed test.
- Symlink, traversal, and incomplete-initialization checks.
- A synthetic completed record passing the record-completeness check only.

## 2. Historical synthetic application exercise

The following evidence is retained from a local exercise performed on
2026-12-01. It predates the current terminology update and was **not rerun** for
this update. It must not be presented as a fresh release review.

The agent workflow was applied to a small Python module containing notes owned
by two synthetic users. The required behavior was that each user could read
only their own notes.

**Before the fix:** the existing function did not verify note ownership. The
six-test suite produced four failing cross-user access subcases.

**Change made during that exercise:** the function compared the trusted
`authenticated_user_id` with `owner_id`. Unauthorized and missing records used
the same `LookupError` behavior, and the existing module structure was retained.

**After the fix:** all six tests passed. The suite covered owner access,
cross-user access in both directions, an unknown user, anonymous access, a
missing record, and prevention of caller mutation through the returned object.

The fixture does not provide an independent authentication system. Its review
record therefore retained an unresolved authentication boundary:

| Historical record | Result |
|---|---|
| `PASS` | 2 controls, limited to note ownership and related verification |
| `BLOCKED` | 1 control: the unavailable external authentication boundary |
| `NOT_REVIEWED` | 24 controls |
| Record gate | `BLOCKED`, exit code 1, no format errors |

This demonstrates the intended distinction between a successful local fix and
a complete application release review.

Evidence retained:

- [Before-fix output](verification/skill-before-tests.txt)
- [After-fix output](verification/skill-after-tests.txt)
- [Record-gate output](verification/skill-gate.json)
- [Synthetic module](verification/fixture/service.py)
- [Six-test source](verification/fixture/test_service.py)

For portability, the absolute local directory in the historical before-fix
tracebacks has been replaced with `<validation-project>`. Test names, traceback
line numbers, outcomes, and recorded execution duration are preserved. The
other historical result files have not been regenerated.

To reproduce the fixture tests in a future review:

```bash
cd docs/verification/fixture
python3 -B -m unittest -v
```

## 3. Agent workflow validation

The renamed `master-project-guard` skill passed the skill creator's format
validator on 2026-12-01. Validation targeted the actual personal-skill directory
and returned `Skill is valid!`. The display name and invocation metadata were
updated to Master Project Guard. This check validates the skill format and
naming requirements; it does not test application behavior.

The portable package carries the same helper scripts as the repository. Its
standard and workflow references use paths that resolve inside the standalone
skill layout. Installation on another device still requires that device's
supported skill mechanism. The six-test application exercise above remains
historical evidence and is not presented as a new run of the renamed workflow.

## 4. CI scope

The workflow configuration pins `actions/checkout` to commit
[`3d3c42e5aac5ba805825da76410c181273ba90b1`](https://github.com/actions/checkout/commit/3d3c42e5aac5ba805825da76410c181273ba90b1).
The earlier verification record identifies this as the v7.0.1 release checked
on 2026-12-01. Reassess version currency and runner compatibility when adopting
the workflow.

The toolkit test workflow checks the helpers. The application record-gate
template is a separate integration. Local evidence files do not establish a
current GitHub Actions result, deployment dependency, or branch protection
requirement; inspect those systems when making a release decision.

## 5. Work outside this verification

This record does not establish completion of:

- A 27-control review and remediation of an existing customer application.
- Live TLS, security-header, session, or authorization checks.
- Production credential rotation, payment processing, or database changes.
- Live load testing or a comprehensive application vulnerability scan.

These checks require the relevant application, environment access, and task
scope. Record their results separately when they are actually performed.
