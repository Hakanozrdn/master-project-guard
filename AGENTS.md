# Master Project Guard contributor instructions

This repository provides an application security review standard, reusable agent workflow, and record-validation tools. Keep its documented capabilities consistent with its actual behavior.

- Use `SECURITY_STANDARD.md` as the canonical standard. Preserve the SEC-01–SEC-27 identifiers and keep `docs/SECURITY_STANDARD.tr.md` aligned.
- Use neutral, professional product language. Keep documentation, examples, paths, prompts, and metadata consistent with the Master Project Guard name.
- Retain primary technical references. Distinguish security guidance, observed test results, and project-specific decisions.
- Work only within the user's authorized project and task scope. Preserve existing user changes.
- Keep real credentials, customer data, private security evidence, and application records out of this repository.
- Keep the Python helpers within the standard library. Preserve dry-run defaults, non-overwrite behavior, record schemas, and profile identifiers unless a scoped change explicitly requires otherwise.
- When behavior affecting file writes or record validation changes, run the relevant existing tests: `python3 -m unittest discover -s tests -v`.
- Keep the portable skill in `skills/master-project-guard/` aligned with the canonical standard, workflow prompts, and helper scripts. Resolve relative links for the standalone skill layout.
- Keep English and Turkish entry-point documentation consistent. Use `README.md` and `README.tr.md`, respectively.
- Describe the CLI as a record-completeness validator. It does not scan applications, execute recorded tests, verify evidence, or independently certify security.
- Record the scope, environment, revision, command, and actual outcome of verification. A passing tooling suite does not complete an application security review.
- Check existing task authorization for publishing, external changes, or credential rotation. Instruction files do not grant new authority.
