# DokuAI V1 — Superpowers Integration and Agentic Workflow Specification

**Document ID:** `DOKUAI_SUPERPOWERS_INTEGRATION_AND_AGENTIC_WORKFLOW_SPECIFICATION.md`  
**Version:** 1.0  
**Status:** Approved direction; implementation not yet authorized  
**Environment:** Windows; OpenCode 2.2.7 x64; Superpowers 7.0.2; oh-my-opencode-slim 3.0.6

## 1. Purpose

This specification defines how DokuAI will integrate the upstream Superpowers skill framework with its existing OpenCode and EGM agent environment. It establishes a governed, repeatable workflow for requirements clarification, design approval, planning, implementation, testing, review, verification, and delivery.

The integration must improve engineering workflow without weakening DokuAI's approved architecture, specifications, security boundaries, documentation standards, or project governance.

Approval of this document's direction does not authorize immediate changes to global OpenCode configuration, provider configuration, OpenProxy, credentials, model routing, or agent model assignments.

## 2. Scope

### Included
- Integration architecture for Superpowers, OpenCode, and EGM.
- Governance precedence and conflict resolution.
- Skill catalogue and invocation policy.
- Controller and specialist responsibilities.
- Delegated-agent bootstrap and instruction propagation.
- Requirements-to-implementation lifecycle.
- Planning, delegation, parallel execution, and single-writer controls.
- TDD, debugging, code review, EGM review, and verification.
- Git and branch restrictions.
- Windows/OpenCode compatibility.
- Error handling, escalation, acceptance criteria, and staged implementation.

### Excluded
- Replacing, forking, or modifying upstream Superpowers.
- Redesigning DokuAI architecture or approved UI specifications.
- Changing OpenProxy, provider accounts, credentials, model routing, or model assignments.
- Authorizing automatic commits, pushes, PRs, merges, deployments, or releases.
- Creating new global agents or changing existing agent definitions by implication.
- Treating prompt instructions as technical permission enforcement.

## 3. Integration principles

1. DokuAI governance takes precedence over generic workflow defaults.
2. A proposal, generated design, plan, or review recommendation is not an approved decision until the required authority approves it.
3. Preserve validated implementation and approved specifications.
4. Distinguish inspected facts, test results, assumptions, recommendations, and unverified claims.
5. Apply least privilege and explicit task boundaries.
6. Maintain one active writer per file/path.
7. Require explicit user authorization for Git actions with external or destructive effects.
8. Keep upstream Superpowers unmodified; project-specific behavior belongs in DokuAI-owned instructions, skills, and configuration.
9. Use Windows-compatible paths and commands.
10. Adopt incrementally, with evidence, review points, and rollback planning.

## 4. Governance precedence

Resolve conflicts in this order:

1. Explicit user-approved decisions and task-specific instructions.
2. DokuAI governance and approved architecture.
3. Approved DokuAI technical specifications and UI specifications.
4. Approved DokuAI agent and workflow policies.
5. This integration specification.
6. Upstream Superpowers skill instructions.
7. OpenCode, plugin, and agent defaults.

If approved sources materially conflict, or an action would exceed scope, the agent must stop and report the sources, the conflict, its impact, and the decision required. It must not silently choose an interpretation.

All significant work must distinguish:
- **Approved:** explicitly authorized.
- **Validated existing behavior:** observed and supported by evidence.
- **Proposal:** awaiting approval.
- **Assumption:** requires validation.
- **Open question:** unresolved.

## 5. Integration architecture

### 5.1 Upstream Superpowers
Superpowers remains an external, versioned dependency. Its skills provide reusable methods for brainstorming, planning, TDD, debugging, review, verification, and branch completion. DokuAI must not edit upstream skill source to impose project rules.

### 5.2 DokuAI governance layer
DokuAI-owned documentation and skills define authority, approval gates, agent responsibilities, file ownership, security boundaries, evidence standards, and Git restrictions. Existing authoritative sources remain in force, including:
- `DOKUAI_AI_AGENT_DEVELOPMENT_PROTOCOL.md`
- `docs/ai-agents.md`
- Approved architecture and technical specifications.
- Approved UI/design specifications.
- Approved API, SDK, and component contracts.

### 5.3 OpenCode orchestration layer
OpenCode supplies runtime, sessions, skill discovery, tools, and delegation. The controller coordinates the workflow and ensures delegated agents receive the context and instructions they need.

The audit found that Superpowers V2 bootstrap is injected into controller sessions, while child/task sessions with a parent ID are skipped by that bootstrap injection. Skills may still be discoverable, but child agents cannot be assumed to have received the controller's bootstrap instructions.

### 5.4 EGM review layer
EGM remains an independent review framework. It supplies specialized, read-only review perspectives and readiness assessments. It does not replace Superpowers implementation workflows, and Superpowers does not replace EGM review.

## 6. Superpowers skill catalogue

The audited Superpowers 7.0.2 installation exposes 15 skills:

| Skill | Intended DokuAI use |
|---|---|
| `using-superpowers` | Skill-awareness and checking relevant skills before action |
| `brainstorming` | Clarify requirements and explore options |
| `writing-plans` | Produce actionable plans after scope/design approval |
| `subagent-driven-development` | Governed delegated implementation |
| `executing-plans` | Execute an approved plan sequentially |
| `dispatching-parallel-agents` | Parallel work where ownership and dependencies are separated |
| `test-driven-development` | Test-first implementation where feasible |
| `systematic-debugging` | Evidence-led defect investigation |
| `requesting-code-review` | Request independent implementation review |
| `receiving-code-review` | Evaluate feedback and respond with evidence |
| `verification-before-completion` | Verify before making completion claims |
| `finishing-a-development-branch` | Branch completion, subject to DokuAI Git restrictions |
| `using-git-worktrees` | Isolated workspaces when approved and suitable |
| `writing-skills` | Create or maintain DokuAI-owned skills |
| `diagnosing-superpowers` | Diagnose installation, discovery, or invocation issues |

The controller selects skills by task type. It must not invoke every skill mechanically. If a relevant skill is unavailable or conflicts with higher-priority governance, record the limitation and escalate or use an approved alternative.

## 7. Skill invocation policy

| Work type | Default skill policy |
|---|---|
| Unclear feature requirements | `brainstorming` |
| Material design/architecture proposal | `brainstorming`, then approval before implementation planning |
| Approved multi-step implementation | `writing-plans`, then `executing-plans` or `subagent-driven-development` |
| Defect investigation | `systematic-debugging` |
| Testable code change | `test-driven-development`, where feasible |
| Parallel implementation | `dispatching-parallel-agents` and/or `subagent-driven-development` |
| Independent code review | `requesting-code-review`; EGM where warranted |
| Review feedback processing | `receiving-code-review` |
| Completion claim | `verification-before-completion` |
| DokuAI skill authoring | `writing-skills` |
| Superpowers malfunction | `diagnosing-superpowers` |

`using-git-worktrees` is conditional on workspace isolation being useful and approved. `finishing-a-development-branch` never grants permission to commit, push, merge, or open a PR. Small bounded tasks may use a lightweight workflow when no governance gate is skipped.

For significant work, record skills considered/invoked and material deviations. Do not create separate paperwork for trivial tasks.

## 8. Agent responsibilities

### 8.1 Controller/orchestrator
The controller is accountable for end-to-end coordination. It must:
- Read applicable governance and approved specifications.
- Check and invoke relevant Superpowers skills.
- Clarify scope, constraints, and approval gates.
- Select suitable specialists and reviewers.
- Provide delegated agents with governance, skill instructions, scope, and ownership.
- Prevent overlapping writes.
- Reconcile results and verify the integrated outcome.
- Report evidence, limitations, unresolved findings, and decisions required.

Delegation does not transfer the controller's integration or reporting responsibility.

### 8.2 Explorer
Read-only discovery and investigation: codebase searches, structural exploration, and external technical research. Do not assign implementation. Effective permissions must not be assumed technically read-only until validated.

### 8.3 Oracle
Strategic architecture, risk, complex debugging, and trade-off advice. Oracle advises; it does not approve decisions or implement changes. Effective permissions must not be assumed technically read-only until validated.

### 8.4 Designer
UI/UX hierarchy, layout, spacing, interaction, and responsive behavior. Must follow approved DokuAI UI specifications and must not redesign by preference. Controller reviews copy/content accuracy.

### 8.5 Fixer
Bounded implementation and mechanical refactoring with explicit scope and file ownership. Must not expand scope, change architecture, or resolve product decisions independently. Must report changed paths and verification.

### 8.6 EGM
EGM primary/reviewers provide independent review. The seven audited reviewer perspectives remain:
- `codebase-details`
- `comprehension`
- `design`
- `implementation-readiness`
- `structural`
- `style`
- `zoom-out`

Reviewers are read-only and do not implement fixes. Select reviewers according to task risk; all seven are not required for every task.

## 9. Controller and child-agent bootstrap

At the start of significant work, the controller establishes the requested outcome, scope, authoritative sources, relevant skills, existing implementation facts, approvals, delegation suitability, and verification requirements.

Because child/task sessions are skipped by the Superpowers V2 bootstrap injection, every delegated task must explicitly include, as applicable:
- Exact task and expected deliverable.
- Scope and exclusions.
- Relevant DokuAI governance and source specifications.
- Agent role and boundaries.
- Exact write-owned paths and read-only/out-of-scope paths.
- Required Superpowers skill names and relevant procedures/instructions.
- EGM requirements.
- Tests and verification expectations.
- Required evidence and reporting format.
- Prohibition on unapproved commit, push, PR, merge, release, or destructive actions.

If a child cannot access or invoke a required skill, it must report that limitation. The controller must not claim that a child inherited a skill, policy, or permission without runtime or transcript evidence. A prompt instruction is not proof of skill loading or compliance.

## 10. Requirements-to-implementation lifecycle

Standard lifecycle:

1. Intake and classify the request.
2. Identify authoritative documents and current implementation context.
3. Clarify requirements and constraints.
4. Explore options when the solution is not already determined.
5. Produce a material design/change proposal where needed.
6. Obtain required approval.
7. Create an implementation plan.
8. Assign tasks and file ownership.
9. Implement with appropriate testing.
10. Conduct specialist and/or EGM review.
11. Address accepted findings.
12. Verify the integrated result.
13. Report completion, limitations, and remaining work.
14. Perform Git/release actions only with explicit authorization.

Not every task needs a separate artifact at every stage. A lightweight path is acceptable for small work, but applicable approval gates must not be skipped.

## 11. Brainstorming, design, and approval

Use `brainstorming` when requirements are incomplete, alternatives exist, or product/architecture/UX implications are material.

Capture requirements, approved decisions, constraints, options, recommendation and rationale, risks, open questions, and decisions requiring approval. A generated design remains a proposal until approved. Do not proceed to material implementation merely because brainstorming is complete.

If the user has already supplied a clear approved design or exact instruction, do not repeat brainstorming unnecessarily. Verify the authoritative source and proceed within its boundaries.

## 12. Planning and task decomposition

Use `writing-plans` for approved multi-step work. A plan should identify:
- Objective and acceptance criteria.
- Authoritative documents and relevant implementation paths.
- Scope and exclusions.
- Ordered tasks and dependencies.
- File ownership.
- Test-first approach and verification commands.
- Review checkpoints and approval gates.
- Rollback/recovery considerations.
- Risks, assumptions, and unresolved questions.

Plans must not convert proposals into approved requirements. The upstream skill may suggest `docs/superpowers/plans/`; DokuAI repository conventions take precedence. Confirm the canonical location before implementation and do not create a competing documentation hierarchy without approval.

## 13. Delegation, parallelism, and single-writer control

Delegate only when independent expertise or separable work materially helps. Parallel work is allowed only when deliverables are independent, dependencies understood, write ownership non-overlapping, interfaces sufficiently stable, and integration responsibilities assigned.

A file/path may have only one active writer. The controller maintains an explicit ownership map. Shared configuration, dependency manifests, central registries, public interfaces, and project-wide documentation should normally have one designated owner. Other agents submit proposals/findings without editing those files.

If tasks need the same file, serialize them or assign one owner. Integrate sequentially and verify the combined result.

The Phase 2 permission investigation found background child agents could write despite foreground `ask` behavior. Therefore, `ask` is not a dependable background write-approval mechanism. Until technical enforcement is independently validated, do not delegate sensitive or unrestricted writes to agents with uncertain effective permissions. Prompt-level restrictions are supplementary, not a security boundary.

## 14. TDD and implementation

Use `test-driven-development` for testable code changes where the repository and task permit:
1. Identify behavior and acceptance criterion.
2. Add/update a focused test.
3. Run it and confirm relevant failure where feasible.
4. Implement the smallest satisfying change.
5. Run the focused test again.
6. Run relevant regression checks.
7. Review the diff for unintended scope expansion.

If red-green-refactor is impractical, explain why and define alternative verification. Implementation agents follow approved architecture/contracts, avoid opportunistic refactoring, preserve behavior unless authorized, avoid unapproved dependencies, protect secrets, and escalate scope expansion.

## 15. EGM review integration

Use EGM for material, high-risk, cross-cutting, architecture-sensitive, security-sensitive, or explicitly requested review. Small low-risk changes may use proportionate review where governance permits.

EGM findings use the established evidence-first contract:
- Finding ID.
- Severity: CRITICAL / HIGH / MEDIUM / LOW / INFORMATIONAL.
- Location.
- Evidence.
- Problem.
- Impact.
- Recommendation.
- Confidence.

Readiness is `READY`, `READY WITH CONDITIONS`, or `NOT READY`.

Use `receiving-code-review` to assess feedback critically. A finding's severity does not authorize changes to approved requirements or architecture. Reviewers remain read-only.

## 16. Verification and completion

Use `verification-before-completion` before claiming work is complete, fixed, tested, or ready.

Completion reports identify:
- Files changed.
- Commands executed.
- Tests/checks run and actual results.
- Review results and outstanding findings.
- Untested behavior/environmental limitations.
- Deviations from plan.
- Remaining risks and follow-up work.

Do not claim a test passed if it was not run, infer success merely because a command was issued, or claim a review occurred without evidence.

Where readiness assessment is required, use existing DokuAI readiness gates G0-G6 and EGM vocabulary. Their detailed requirements remain defined by the existing DokuAI AI Agent Development Protocol; this document does not redefine them.

Technical completion does not authorize commit, push, merge, PR, publication, deployment, or release.

## 17. Git, worktrees, and branch restrictions

`using-git-worktrees` and `finishing-a-development-branch` may guide safe practices but do not override DokuAI authorization.

Worktrees are conditional, not mandatory. Before creating one, inspect repository/branch state, intended location, ownership/integration model, and risk to existing user work.

Explicit user authorization is required for:
- `git commit` and `git push`.
- Opening/updating a PR.
- Merging branches.
- Rebasing or rewriting shared history.
- Deleting branches/worktrees.
- Resetting, cleaning, or discarding user changes.
- Publishing packages/releases or deploying.

The branch-finishing skill's options are choices for the user, not standing permission. Before destructive Git operations, inspect status and identify uncommitted/untracked work. Never discard or overwrite user work without authorization.

## 18. Windows and OpenCode compatibility

The audited environment is Windows, OpenCode 2.2.7 x64, Superpowers 7.0.2, oh-my-opencode-slim 3.0.6, with existing OpenProxy configuration and model routing.

Operational rules:
- Prefer absolute paths where ambiguity is possible.
- Use Windows-compatible PowerShell commands when running in PowerShell.
- Quote paths containing spaces.
- Escape backslashes correctly in JSON/JSONC.
- Check the actual shell before issuing platform-specific commands.
- Do not change global configuration to solve a project-local workflow issue without approval.

If skills fail to load: confirm plugin/version, confirm skill files exist, confirm OpenCode refreshed its registry, test a fresh controller session, test child-session behavior, use `diagnosing-superpowers` as appropriate, and report before changing installation/global configuration.

### 18.1 Known permission limitations

The Phase 2 investigation identified:
- Global `.env` and `.env.*` edit allows in `opencode.json` can affect effective agent permissions.
- Explorer and Oracle did not show expected explicit deny rules in the inspected runtime snapshot after the Phase 2F minimal change.
- Designer/Fixer foreground `ask` behavior did not reliably constrain background child writes.
- EGM reviewers showed the intended read-only posture in inspected tests, but that does not establish universal enforcement in all runtime states.

These are known operational limitations, not proof of universal security or insecurity. Do not represent prompt-level role boundaries as hard technical controls. This document does not reopen Phase 2 or authorize permission changes.

## 19. Error handling, escalation, and recovery

Stop and escalate if an authoritative source is missing, approved sources conflict, scope would be exceeded, ownership overlaps, tools/permissions behave unexpectedly, child context/skills are unavailable, tests cannot be run without an alternative, a security-sensitive action is required, user work may be overwritten, or a Superpowers instruction conflicts with DokuAI governance.

Reports state what happened, what was attempted, evidence, uncertainty, and the decision/access required.

For interrupted work:
1. Stop additional writes.
2. Inspect repository status and changed paths.
3. Preserve user and agent work.
4. Identify the last verified state.
5. Separate complete, partial, and unverified work.
6. Report recovery options.
7. Obtain approval before destructive rollback or cleanup.

## 20. DokuAI-owned skills and extensibility

Potential future DokuAI-owned skills (proposals only):
- Governed DokuAI development workflow.
- Task intake and approval-gate checklist.
- Delegated-agent bootstrap.
- EGM review coordination.
- Windows/OpenCode troubleshooting.
- Completion and evidence reporting.

Do not duplicate upstream Superpowers skills. New project skills require review for overlap, actual-runtime testing, clear invocation conditions, and references to authoritative governance. If rules are copied for runtime reliability, ownership and synchronization must be explicit.

## 21. Acceptance criteria

The integration is acceptable only when demonstrated that:
1. Upstream Superpowers remains unmodified.
2. Governance precedence is documented and discoverable.
3. Controller invokes relevant skills for representative tasks.
4. Delegated agents receive required DokuAI context and skill procedures.
5. Controller does not assume child sessions inherit bootstrap.
6. Role boundaries and file ownership are included in delegated tasks.
7. Parallel work has non-overlapping write ownership.
8. Material proposals require approval before implementation.
9. TDD is applied where appropriate, with exceptions documented.
10. EGM reviewers remain read-only and use the established review contract.
11. Completion claims require verification evidence.
12. Git actions require explicit authorization.
13. Windows commands/paths are validated in the actual environment.
14. Known permission limitations are disclosed, not described as solved.
15. No OpenProxy/provider/credential/model-routing changes occur without separate approval.
16. A rollback plan exists and existing instructions/specifications are not overwritten.

## 22. Staged implementation roadmap

Approval of this specification does not automatically authorize all implementation stages.

### Stage 1 — Documentation baseline
Review this specification against existing governance; resolve missing references/conflicts; confirm canonical locations for workflow documentation and plans; obtain final document approval.

### Stage 2 — Project-owned workflow instructions
Define controller instructions, delegated-agent bootstrap template, ownership handoff requirements, and skill-selection checklist. Keep changes project-local unless separately approved.

### Stage 3 — Controlled skill integration
Add only the minimum DokuAI-owned instruction/skill layer. Validate discovery and invocation in a fresh controller session and test child context propagation with bounded, non-sensitive tasks.

### Stage 4 — EGM integration
Validate reviewer selection, handoff, evidence-first findings, readiness reporting, read-only behavior, and return of findings to the controller/implementation owner.

### Stage 5 — Workflow acceptance tests
Test representative small bug fix; feature requiring brainstorming and approval; multi-file planned implementation; parallel tasks with separate ownership; code/EGM review handoff; evidence-based completion; and escalation on governance conflict.

### Stage 6 — Operational adoption
Adopt only validated workflows, record version assumptions and limitations, and reassess when OpenCode, Superpowers, EGM, or DokuAI governance changes.

## 23. Decisions and open items

### 23.1 Direction approved by the user
- Retain upstream Superpowers.
- Build a DokuAI-owned integration layer rather than modify upstream source.
- Preserve DokuAI governance and approved specifications as higher authority.
- Explicitly address the controller/child-agent bootstrap gap.
- Keep EGM as a separate review layer.
- Design/document workflows before changing OpenCode configuration.
- Keep model assignment separate for collaborative work with the user.

### 23.2 Facts from the environment audit
- OpenCode 2.2.7 x64; Superpowers 7.0.2.
- Fifteen Superpowers skills found.
- Controller receives V2 bootstrap; child/task sessions with parent ID are skipped by that bootstrap injection.
- EGM is separate, with a primary agent and seven specialist reviewers.
- Permission limitations are recorded in Section 18.1.

### 23.3 Open items before implementation
- Canonical repository location for this specification and related workflow documents.
- Whether to begin with project-level instructions only or add DokuAI-owned skills.
- Exact child-agent handoff mechanism supported by the active OpenCode runtime.
- Acceptance-test method for proving skill invocation and instruction propagation.
- Whether worktrees should be default for any task classes.
- Whether existing governance documents need updates after conflict review.

None of these open items is silently approved.

---

**End of specification.**
