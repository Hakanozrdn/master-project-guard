## Master Project Guard

Apply `SEC-01` through `SEC-27` from `SECURITY_STANDARD.md`. Use the portable
workflow in `skills/master-project-guard/SKILL.md` where appropriate. Resolve
these paths against the toolkit's actual location in the project.

- Follow the existing project instructions and the user's authorized scope.
- Assess applicable controls against real code, configuration, and test results.
- Update `.security/controls.json` with evidence; preserve existing review records.
- Require verification before `PASS`. Support every `NOT_APPLICABLE` decision
  with a specific scope rationale and evidence.
- Exclude live credentials and personal data from reports.
- Report code changes, verification results, and release status separately.
- Check the task's existing authorization before deployment, chargeable actions,
  production changes, or credential revocation.

Merge this section into the existing `CLAUDE.md`; preserve its other instructions.
