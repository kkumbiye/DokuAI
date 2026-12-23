# Delegated Agent Task Template

Use this template for every delegated investigation, design, implementation, review, or verification task. Copy the template into the task brief, replace the placeholders, and remove or mark `N/A` for fields that do not apply.

The delegating controller remains accountable for scope, integration, and final verification. A delegated agent cannot approve its own work on behalf of the controller or the user.

Before dispatch, confirm:

- The task has one clear objective.
- Write ownership is explicit and non-overlapping.
- Relevant governance and approved specifications are named.
- Required skills and verification steps are stated.
- The reporting and acceptance rules are clear.

---

# Task: {{TASK_TITLE}}

## 1. Task identity

| Field | Value |
|---|---|
| Task title | {{TASK_TITLE}} |
| Task ID | {{TASK_ID}} |
| Requesting/controller agent | {{CONTROLLER_AGENT}} |
| Assigned agent | {{ASSIGNED_AGENT}} |
| Assigned role | {{EXPLORER / ORACLE / DESIGNER / FIXER / EGM_REVIEWER / OTHER_AUTHORIZED_ROLE}} |
| Task type | {{INVESTIGATION / DESIGN / IMPLEMENTATION / REVIEW / VERIFICATION}} |
| Priority | {{CRITICAL / HIGH / MEDIUM / LOW}} |
| Date assigned | {{YYYY-MM-DD}} |
| Required completion state | {{COMPLETED / COMPLETED WITH LIMITATIONS / BLOCKED / NOT COMPLETED / REVIEW REQUIRED}} |

## 2. Objective

**Outcome required:**

{{ONE_OR_TWO_SENTENCES_DESCRIBING_THE_EXPECTED_RESULT}}

**Why this task is required:**

{{BUSINESS_OR_ENGINEERING_REASON}}

**Relevant approved requirement:**

{{REQUIREMENT_ID_OR_REFERENCE}}

## 3. Authority and context

**Applicable DokuAI governance:**

- `AGENTS.md`
- `docs/agents/DOKUAI_AI_AGENT_DEVELOPMENT_PROTOCOL.md`
- `docs/ai-agents.md`
- {{OTHER_GOVERNANCE_REFERENCE}}

**Relevant approved specifications and decisions:**

- {{SPECIFICATION_PATH_AND_SECTION}}
- {{DECISION_OR_ADR_REFERENCE}}
- {{API_UI_OR_COMPONENT_CONTRACT}}

**Required Superpowers skills, if any:**

- {{SKILL_NAME}} — read and follow the installed skill instructions.
- {{SKILL_NAME}}
- None required.

**Approved requirements versus proposals:**

- Approved requirement(s): {{APPROVED_ITEMS}}
- Proposal(s) that must not be treated as approved: {{PROPOSALS_OR_NONE}}
- Open question(s): {{OPEN_QUESTIONS_OR_NONE}}

If an authoritative source is missing, conflicting, or materially inconsistent, stop and report the issue instead of choosing an interpretation.

## 4. Scope

**Included work:**

- {{INCLUDED_ITEM}}
- {{INCLUDED_ITEM}}

**Excluded work:**

- {{EXCLUDED_ITEM}}
- {{EXCLUDED_ITEM}}

**Explicit prohibitions:**

- Do not expand scope beyond this task.
- Do not perform unapproved Git operations.
- Do not modify files outside the ownership list in Section 5.
- Do not change architecture, permissions, configuration, dependencies, or model assignments.
- {{TASK_SPECIFIC_PROHIBITION}}

**Expected deliverables:**

- {{DELIVERABLE}}
- {{DELIVERABLE}}

## 5. File and resource ownership

**May inspect:**

- {{PATH_OR_GLOB}}
- {{PATH_OR_GLOB}}

**May modify:**

- {{EXACT_PATH}}
- {{EXACT_PATH}}

**Must not modify:**

- {{PATH}}
- {{PATH}}
- {{SHARED_OR_UNOWNED_PATH}}

**Single-writer declaration:**

This agent is the only active writer for the paths listed under "May modify" for the duration of this task.

**Known concurrent ownership conflicts:**

{{NONE_OR_DESCRIPTION_OF_OTHER_WRITERS_AND_COORDINATION_RULE}}

**Coordination required before touching additional paths:**

{{COORDINATION_REQUIREMENT}}

For investigation-only or review-only tasks, mark "May modify" as `None`.

## 6. Constraints

**Architectural constraints:**

- {{CONSTRAINT}}

**API and component contracts:**

- {{CONTRACT_REFERENCE}}

**UI and design-system constraints:**

- {{DESIGN_SYSTEM_OR_UI_SPEC_REFERENCE}}

**Compatibility requirements:**

- {{PLATFORM_VERSION_OR_BACKWARD_COMPATIBILITY_REQUIREMENT}}

**Security and data-handling constraints:**

- Do not expose secrets, credentials, tokens, or sensitive data.
- {{TASK_SPECIFIC_SECURITY_CONSTRAINT}}

**Git restrictions:**

- Do not commit, push, merge, rebase, reset, clean, or discard changes.
- Do not create a stash that alters or obscures user work.
- Inspection commands such as `git status` and `git diff` are permitted.
- Any state-changing Git action requires explicit user authorization.

**Configuration restrictions:**

- Do not modify global or project OpenCode configuration, agent definitions, permissions, OpenProxy, providers, credentials, model routing, Superpowers, or EGM.

## 7. Implementation or investigation approach

**Required workflow:**

1. {{STEP}}
2. {{STEP}}
3. {{STEP}}

**Investigation expectations:**

- Cite exact file paths, symbols, and line numbers where practical.
- Distinguish verified facts from assumptions.
- Report dead ends and unresolved questions.

**TDD expectations where applicable:**

- Add or update a focused test before production code.
- Confirm the test fails for the expected reason where feasible.
- Implement the smallest satisfying change.
- Re-run the focused test and relevant regression checks.

If TDD is impractical, state why and define alternative verification.

**Required review or escalation:**

- {{REVIEW_REQUIREMENT_OR_NONE}}
- Escalate on conflicting sources, scope expansion, ownership overlap, unavailable skills, unexpected permissions, or destructive-action risk.

**Stop conditions:**

- {{STOP_CONDITION}}
- {{STOP_CONDITION}}

## 8. Acceptance criteria

The task is acceptable only when:

- [ ] {{OBSERVABLE_TESTABLE_CONDITION}}
- [ ] {{OBSERVABLE_TESTABLE_CONDITION}}
- [ ] Required artifacts exist at the stated paths.
- [ ] Verification evidence is reported.
- [ ] No out-of-scope files were changed.

**Required artifacts:**

- {{ARTIFACT_PATH_OR_NONE}}

**Required evidence:**

- {{COMMAND_OUTPUT_TEST_RESULT_OR_REVIEW_REFERENCE}}

## 9. Verification

**Tests or checks to execute:**

- `{{COMMAND}}`
- `{{COMMAND}}`

**Static analysis or formatting checks where appropriate:**

- `{{COMMAND}}`

**Manual verification requirements:**

- {{MANUAL_CHECK_OR_NONE}}

**If verification cannot be completed:**

- Report what could not be run, why, and the resulting uncertainty.
- Do not claim the check passed.
- Mark the task `COMPLETED WITH LIMITATIONS` or `BLOCKED` as appropriate.

**Evidence rule:**

Do not fabricate results. Report actual output, exit codes, and relevant failures.

## 10. Reporting contract

Return a report with these headings:

1. **Summary** — what was done and the outcome.
2. **Files changed** — exact paths, or "None" for investigation-only tasks.
3. **Decisions made within authorized scope** — with rationale.
4. **Tests and checks** — commands run and actual results.
5. **Evidence** — paths, symbols, line references, or output excerpts.
6. **Risks and limitations** — including unverified behavior.
7. **Blockers** — what is needed to proceed.
8. **Recommended next action** — including whether controller review is required.

Also state the final completion state from Section 12.

## 11. Controller acceptance

*Completed by the controller, not the delegated agent.*

| Field | Value |
|---|---|
| Review status | {{PENDING / ACCEPTED / CORRECTIONS REQUIRED / REJECTED}} |
| Findings requiring correction | {{FINDINGS_OR_NONE}} |
| Integration decision | {{INTEGRATE / HOLD / RETURN_FOR_REWORK / DISCARD}} |
| Final acceptance status | {{ACCEPTED / ACCEPTED WITH LIMITATIONS / NOT ACCEPTED}} |
| Controller | {{CONTROLLER_AGENT}} |
| Date | {{YYYY-MM-DD}} |

The controller must inspect the produced artifacts and evidence before accepting the task. Delegated output is not integrated merely because the agent reports completion.

## 12. Completion states

Use exactly one state:

- **COMPLETED** — all acceptance criteria met and verified; no known limitations.
- **COMPLETED WITH LIMITATIONS** — scope completed, but stated checks or conditions could not be fully satisfied.
- **BLOCKED** — work cannot proceed without a decision, access, dependency, or conflict resolution.
- **NOT COMPLETED** — work was not finished and is not blocked; explain what remains.
- **REVIEW REQUIRED** — output is ready for controller or independent review but is not accepted or integrated yet.

A delegated agent may recommend a state but cannot grant final acceptance. Only the controller or the user may do that.
