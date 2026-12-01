## Master Project Guard

Merge this section into the project's existing `AGENTS.md` or `CLAUDE.md`.
Preserve the surrounding instructions.

Use `SECURITY_STANDARD.md` as the control reference and
`skills/master-project-guard/SKILL.md` as the portable agent workflow. Adjust these
paths to their actual locations when adopting the toolkit. Confirm that
`scripts/security_model.py` and `scripts/validate_security_gate.py` exist at the
paths used in commands.

- Read `.security/project.json` and `.security/controls.json` when developing a
  security-sensitive feature or preparing a release.
- Assess `SEC-01` through `SEC-27` against the project's actual scope. Record a
  supported `NOT_APPLICABLE` decision when a feature is absent; retain every ID.
- Reassess earlier `PASS` records affected by a change. Historical evidence does
  not automatically establish that a new revision behaves correctly.
- Complete authorized development and verification work. Evaluate the existing
  task authorization before production changes, credential revocation,
  deployment, or Git history rewriting.
- Record `PASS` only with successful verification tests and supporting evidence.
  Record a justified manual verification as a successful check in `tests`,
  including its observed result and evidence; a review note alone is insufficient.
  `evidence.reference` must identify a reviewable file, CI run, change reference,
  or equivalent record. Exclude live secrets and personal data.
- Populate `rationale`, `evidence`, `tests`, `checked_at`, and `reviewer` for each
  `PASS` record. A `NOT_APPLICABLE` decision requires a specific rationale,
  evidence, review timestamp, and reviewer.
- Do not report release readiness while any control remains `NOT_REVIEWED`,
  `FAIL`, or `BLOCKED`.
- Run `python3 scripts/validate_security_gate.py --project-root . --json` to
  validate record completeness. The command does not scan the application,
  execute the recorded tests, or establish that evidence is authentic.
- Document fixes, executed tests, remaining work, and verification limits in
  `.security/REPORT.md`.
