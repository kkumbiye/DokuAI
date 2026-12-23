# DokuAI Agent Instructions

## 1. Purpose and scope

These are repository-level working instructions for AI agents and delegated coding sessions operating in DokuAI. They connect the existing governance and approved specifications to everyday agent work.

Task-specific user instructions may narrow the permitted scope. They cannot silently override higher-level governance, approved architecture, or approved specifications.

## 2. Authority and precedence

Resolve conflicts in this order:

1. Explicit user-approved decisions and task-specific instructions.
2. DokuAI governance and approved architecture.
3. Approved DokuAI technical and UI specifications.
4. Approved DokuAI agent and workflow policies.
5. The DokuAI Superpowers integration specification.
6. Upstream Superpowers skills.
7. OpenCode, plugin, and agent defaults.

Authoritative DokuAI sources include:

- `docs/agents/DOKUAI_AI_AGENT_DEVELOPMENT_PROTOCOL.md`
- `docs/ai-agents.md`
- `docs/agents/DOKUAI_SUPERPOWERS_INTEGRATION_AND_AGENTIC_WORKFLOW_SPECIFICATION.md`
- `docs/decisions/ADR-052-web-first-local-browser-client.md` and the active specifications under `docs/specifications/v1/` (the approval and repository cleanup record; it takes precedence over older KivyMD-primary text in those specs where they conflict).
- Approved architecture, technical, UI, API, SDK, and component specifications.

Doku V1 is web-first and local-first: the primary client is a local browser client served by the local Django backend. Kivy/KivyMD is the later desktop and mobile port target; `apps/desktop` is paused unless explicitly tasked.

Drafts and proposals are not approved decisions.

Do not silently choose between conflicting approved sources. Identify the conflict, cite the supporting references, stop the affected work, and request a decision when the conflict is material.

## 3. Documentation-first workflow

- Identify the applicable approved specifications before implementation.
- Do not invent functionality, screens, workflows, APIs, models, schemas, or permissions.
- Do not redesign approved interfaces by preference.
- Do not treat proposals, generated plans, or existing incomplete code as approved requirements.
- Record material design or architecture decisions through the established governance process.
- Use the documentation conventions in `docs/`; do not create a competing documentation hierarchy.

## 4. Superpowers skill usage

The installed upstream Superpowers skills are workflow aids, not authority sources. Use purposeful skill selection rather than invoking every skill mechanically.

Typical lifecycle:

1. Requirements clarification: `brainstorming` when requirements are unclear or options are material.
2. Approved design: a generated design remains a proposal until the required authority approves it.
3. Planning: `writing-plans` after approval.
4. Implementation: `subagent-driven-development` or `executing-plans`, with `dispatching-parallel-agents` only for independent work.
5. Testing: `test-driven-development` where applicable.
6. Review: `requesting-code-review`, plus EGM where warranted.
7. Verification: `verification-before-completion`.
8. Completion and reporting: evidence-based, with no unapproved Git actions.

Rules:

- Superpowers defaults never override DokuAI governance.
- Do not modify upstream Superpowers.
- Do not claim a skill was applied unless it was actually read and followed.
- Do not create project-owned skills in this stage; none are authorized.
- If a required skill is unavailable or conflicts with higher-priority governance, record the limitation and escalate or use an approved alternative.

## 5. Planning conventions

Implementation plans belong in:

`docs/engineering/plans/YYYY-MM-DD-<feature>.md`

A plan must distinguish:

- Approved requirements.
- Proposed implementation details.
- Dependencies.
- File ownership.
- Acceptance criteria.
- Verification steps.
- Risks and unresolved decisions.

Do not create a plan merely to document a trivial change. Do not create the plans directory or a plan unless the task authorizes it.

Worktrees are conditional, not mandatory. Use one only when it materially improves isolation or parallel work and is compatible with the user's instructions and repository state.

## 6. Agent responsibilities

Respect the established four core roles:

- **Explorer**: read-only investigation and external technical research.
- **Oracle**: strategic architecture, difficult trade-offs, and escalation.
- **Designer**: UI/UX design judgment within approved specifications.
- **Fixer**: bounded implementation and mechanical refactoring with explicit scope and file ownership.

Respect the existing seven independent EGM reviewers and the EGM primary agent:

- `codebase-details`
- `comprehension`
- `design`
- `implementation-readiness`
- `structural`
- `style`
- `zoom-out`

Do not redefine roles, create new agents, or change permissions.

The orchestrating/controller agent remains accountable for the overall task, integration, and final verification. The Slim orchestrator's runtime accountability has not been independently validated; do not present it as technically proven.

## 7. Delegated-agent rules

- Every delegated task must have an explicit scope and explicit file/path ownership.
- Use `docs/engineering/DELEGATED_AGENT_TASK_TEMPLATE.md` for handoffs.
- Maintain one writer per file/path at a time.
- Do not assign overlapping write ownership.
- Give delegated agents the relevant DokuAI governance and task instructions explicitly.
- Do not assume parent-session bootstrap instructions automatically reach child sessions.
- Pass relevant Superpowers skill instructions to child agents when required.
- Require evidence-based reporting.
- The controller must review delegated output before integration.
- Delegation does not transfer final accountability.

Whether `AGENTS.md` is automatically inherited by delegated child sessions has not been validated. Do not claim that it is.

## 8. Testing and verification

- Follow TDD where appropriate to the task.
- Do not fabricate test results.
- Distinguish tests actually executed from tests merely recommended.
- Verify the actual changes and their scope.
- Require evidence before any completion claim.
- Apply the existing G0-G6 readiness gates where applicable.
- Use independent EGM review where required by the existing governance protocol.
- Do not invoke every reviewer mechanically for every task.

## 9. Git and repository safety

Preserve the user's working tree.

Do not perform automatic:

- Commits.
- Pushes.
- Merges.
- Rebases.
- Resets.
- Cleans.
- Stashes that alter or obscure user work.
- Discarding or reverting unrelated changes.

Git operations that alter repository state require explicit user authorization. Inspection commands such as `git status` and `git diff` are permitted.

## 10. Security and configuration boundaries

Do not modify without explicit authorization:

- Global OpenCode configuration.
- Global agent definitions.
- Agent permissions.
- OpenProxy.
- Provider connections or credentials.
- Model assignments or routing.
- The upstream Superpowers installation or source.
- EGM configuration.
- Project dependencies or runtime configuration.

Prompt instructions do not provide technical permission enforcement. See the known permission-enforcement limitations in `docs/agents/DOKUAI_SUPERPOWERS_INTEGRATION_AND_AGENTIC_WORKFLOW_SPECIFICATION.md`, Section 18.1.

## 11. Required completion reporting

Report:

- What was changed.
- Files and paths affected.
- Applicable requirements and specifications.
- Verification performed.
- Actual test results.
- Outstanding issues and limitations.
- Decisions requiring user approval.

Do not claim completion without evidence.
