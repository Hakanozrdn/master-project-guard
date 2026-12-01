# Installation and project adoption

Master Project Guard can be used as a standalone review toolkit or integrated with a coding agent and a project's delivery process. Start with the [README](../README.md) for the control scope and the [security standard](../SECURITY_STANDARD.md) for detailed acceptance criteria. A [Turkish overview](../README.tr.md) is also available.

## 1. Obtain the repository

Use the clone URL shown by the repository's hosting service. Replace `<repository-url>` in the following example before running it:

```bash
git clone <repository-url> master-project-guard
cd master-project-guard
```

For a private repository, authenticate through your normal Git hosting workflow. Keep credentials out of command examples, scripts, and project records. An archive download can also be extracted to a local folder; it does not include a Git remote or provide an automatic update mechanism.

The Python utilities require **Python 3.10 or newer** and use only the standard library. On Windows, the appropriate command may be `py -3` or `python` instead of `python3`.

## 2. Select the target project

The target project directory must already exist. Identify its framework, database, deployment environment, identity model, roles, ownership boundaries, and available test environment. Choose one profile:

| Profile | Application context |
|---|---|
| `php-mysql` | PHP with MySQL. |
| `web-api` | Web applications and HTTP services. |
| `mobile-api` | Mobile applications and their backends. |
| `static-site` | Static publishing, build processes, and connected services. |

Local network deployments use the relevant architecture profile. Record network assumptions separately. Profiles do not automatically pass or exempt controls.

## 3. Initialize review records

From the toolkit directory, preview the proposed records:

```bash
python3 scripts/init_project_security.py --project-root "/path/to/project" --profile web-api --project-name "Example Application"
```

If the target and scope are correct, create them:

```bash
python3 scripts/init_project_security.py --project-root "/path/to/project" --profile web-api --project-name "Example Application" --apply
```

The initializer creates `.security/project.json`, `.security/controls.json`, and `.security/REPORT.md` in the target project. All controls begin as `NOT_REVIEWED`. It refuses to overwrite an existing `.security` directory. Preserve existing records and update them during review instead of deleting them to rerun initialization.

The utilities reject symlinked project paths and invalid record inputs. If an interrupted initialization leaves `.INIT_INCOMPLETE`, inspect and resolve the incomplete records before removing the marker. Application code is not changed by initialization.

## 4. Integrate with a coding agent

The portable package is [skills/master-project-guard/](../skills/master-project-guard/SKILL.md). Its entry point is `SKILL.md`; its `references/` and `scripts/` directories are required resources. Keep the complete package together.

Use the installation mechanism supported by your agent or editor. The repository does not contain a universal installer and does not install itself merely by being cloned. Verify that the agent can find the skill and resolve its bundled paths before relying on it.

For persistent project instructions, merge the relevant file from `templates/` into the project's existing instruction file. Preserve existing instructions and use the real path of the copied standard and utilities. Refer to [WORKFLOWS.md](../prompts/WORKFLOWS.md) for review, implementation, and release assessment requests.

## 5. Record evidence and validate

Follow the standard against actual code and configuration, apply authorized fixes, and test rejected and successful requests. Update control rationale, evidence, tests, reviewer, and timestamps. Record inaccessible environments as `BLOCKED` and absent features as `NOT_APPLICABLE` only after confirming their absence.

```bash
python3 scripts/validate_security_gate.py --project-root "/path/to/project" --json
```

| Exit | Meaning |
|---|---|
| `0` | Records meet format and completion requirements. |
| `1` | Valid records contain unresolved controls. |
| `2` | Input or record structure is invalid. |

The validator checks record completeness. It does not run recorded tests or verify referenced evidence. Keep sensitive evidence in an appropriate controlled location and record references without including real secrets or private customer data.

## 6. Adopt CI deliberately

This repository's `.github/workflows/tooling-tests.yml` tests the toolkit. The target-project templates in `templates/` have an inactive `.yml.example` extension.

To adopt the record gate, copy `scripts/security_model.py` and `scripts/validate_security_gate.py` into suitable project paths, adapt the example workflow, and make the intended `.security` records available to the runner. Check the target project's ignore rules and evidence permissions. Configure required checks and release dependencies through the project's normal process if the gate must affect delivery.

A workflow file alone does not establish branch protection or block every deployment path. The application tests and security review remain separate required work. No example workflow deploys an application.

## 7. Maintain the integration

Pin or record the toolkit version used by each project. When adopting an update, review changes to the standard, scripts, and skill together; preserve project records and reconsider evidence affected by code or configuration changes.

From the toolkit repository, run the utility tests when updating an integrated copy:

```bash
python3 -m unittest discover -s tests -v
```

For the toolkit's documented checks and limitations, see [VERIFICATION.md](VERIFICATION.md).
