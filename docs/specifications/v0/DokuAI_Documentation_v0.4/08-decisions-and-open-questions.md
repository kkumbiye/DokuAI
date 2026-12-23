# DokuAI — Decisions and Open Questions

**Project:** DokuAI  
**Platform:** Doku  
**Version:** 0.4  
**Status:** Living decision register

---

# 1. Purpose

This document records important architectural and product decisions
made during the design of Doku.

It distinguishes between:

- Confirmed decisions.
- Proposed designs.
- Open questions.
- Future considerations.

The purpose is to prevent contradictions and preserve the direction
of the DokuAI project.

---

# 2. Confirmed Foundational Decisions

| ID | Decision | Status |
|---|---|---|
| D001 | Doku will be one universal application. | Confirmed |
| D002 | Business Profiles will configure relevant modules and workflows. | Confirmed |
| D003 | Doku will support local, cloud and hybrid deployment. | Confirmed |
| D004 | Doku Prime will manage the Doku ecosystem. | Confirmed |
| D005 | Doku Prime must not receive private customer business data. | Confirmed |
| D006 | Local Doku will provide business-level intelligence. | Confirmed |
| D007 | Multiple specialised AI models will be used. | Confirmed |
| D008 | DokuAI Intelligence Platform (DIP) is the intelligence architecture. | Confirmed |
| D009 | Doku Autonomous Intelligence System (DAIS) will support autonomous business operations. | Confirmed |
| D010 | Doku Agent Studio will support agent creation and management. | Confirmed |
| D011 | Doku components must support detachable and movable workspaces. | Confirmed |
| D012 | Doku Command Centre will serve as a central business operating environment. | Confirmed |
| D013 | Documentation will be maintained at major design milestones. | Confirmed |

---

# 3. Confirmed Intelligence Architecture Decisions

| ID | Decision | Status |
|---|---|---|
| D014 | DIP will use multiple specialised models rather than one monolithic model. | Confirmed |
| D015 | Model selection will be coordinated by the Doku AI Orchestrator. | Confirmed |
| D016 | Doku will support local and cloud intelligence. | Confirmed |
| D017 | Models must be replaceable without redesigning the entire platform. | Confirmed |
| D018 | Exact financial calculations must use trusted deterministic services. | Confirmed |
| D019 | AI may interpret calculations but must not invent financial figures. | Confirmed |
| D020 | Business data must remain isolated between businesses. | Confirmed |

---

# 4. Confirmed Autonomy and Agent Decisions

| ID | Decision | Status |
|---|---|---|
| D021 | AI agents will have distinct identities. | Confirmed |
| D022 | Agents will operate with explicitly defined responsibilities. | Confirmed |
| D023 | Agent permissions must be independently configurable. | Confirmed |
| D024 | Autonomy will be configurable per action category. | Confirmed |
| D025 | Consequential actions will require appropriate approval. | Confirmed |
| D026 | Agents must not grant themselves additional permissions. | Confirmed |
| D027 | Agent workflows must be coordinated through the Orchestrator. | Confirmed |
| D028 | Agent testing must occur in an isolated sandbox before activation. | Proposed foundational design |

---

# 5. Confirmed Workforce Architecture Decisions

| ID | Decision | Status |
|---|---|---|
| D029 | Humans and AI agents will have distinct identities. | Confirmed |
| D030 | Tasks may be assigned to humans, agents or collaborative teams. | Proposed foundational design |
| D031 | Human and AI responsibilities must be distinguishable. | Confirmed |
| D032 | Consequential employment decisions remain under human authority. | Confirmed |
| D033 | Significant actions must have an attributable record. | Confirmed |

---

# 6. Confirmed Workspace and Component Decisions

| ID | Decision | Status |
|---|---|---|
| D034 | Doku components will be reusable across divisions. | Confirmed |
| D035 | Components will support docked, floating and detached states. | Confirmed |
| D036 | Users will be able to arrange components across multiple monitors. | Confirmed |
| D037 | Workspace layouts can be saved as profiles. | Confirmed |
| D038 | Command Centre will compose existing Doku services rather than duplicate business logic. | Confirmed |
| D039 | Role-specific workspaces will respect permissions. | Confirmed |

---

# 7. Doku Component Intelligence Decisions

These decisions were explicitly accepted during the DCI design
milestone.

| ID | Decision | Status |
|---|---|---|
| D040 | AI capabilities will be available by default for newly created components. | Confirmed |
| D041 | Users can disable AI capabilities for individual components. | Confirmed |
| D042 | Component AI functions must match the component's purpose. | Confirmed |
| D043 | Components can request authorised intelligence from other Doku divisions even when those divisions are not open in the workspace. | Confirmed |
| D044 | Users can configure individual component communication personalities. | Confirmed |
| D045 | Component personality must not change permissions, authority or security restrictions. | Confirmed |
| D046 | Intelligence capability levels are separate from action permissions and autonomy. | Confirmed |
| D047 | Component intelligence must operate through the Doku Orchestrator and Permission Engine. | Confirmed |
| D048 | Components must distinguish verified information from estimates and recommendations. | Confirmed |

---

# 8. Important Proposed Designs

The following designs have been developed but should not all be
treated as final implementation commitments.

| ID | Design | Status |
|---|---|---|
| P001 | Doku Human-AI Workforce System. | Proposed |
| P002 | Doku Component Intelligence Engine as a collection of logical services. | Proposed |
| P003 | Component Intelligence Profiles. | Proposed |
| P004 | Component Intelligence Panel. | Proposed |
| P005 | Four component intelligence capability levels. | Proposed |
| P006 | Doku Agent Marketplace. | Future proposal |
| P007 | Dedicated intelligence infrastructure for premium customers. | Future proposal |

---

# 9. Open Architectural Questions

The following questions require further design.

## 9.1 Component Architecture

- How will components be packaged and distributed?
- What is the standard component interface?
- How will component versions and dependencies be managed?
- How will components communicate with one another?
- How will third-party components be supported?

## 9.2 Component Intelligence

- How will users configure component intelligence?
- How will component-specific instructions be managed?
- How will intelligence usage and costs be displayed?
- How will proactive monitoring frequency be configured?
- How will component intelligence be tested and evaluated?

## 9.3 AI Infrastructure

- Which initial AI models will power each capability?
- What hardware will be required for local inference?
- Which cloud providers will be supported?
- How will model fallback operate?
- How will AI costs be distributed between DokuAI and customers?

## 9.4 Business Operations

- How will businesses configure complex approval hierarchies?
- How will multi-branch synchronisation conflicts be resolved?
- How will different business profiles share common workflows?
- How will business-specific customisations be maintained?

## 9.5 Security and Privacy

- What encryption architecture will be used?
- How will customer-controlled encryption keys work?
- How will AI providers process approved private information?
- How will data exports and migrations be secured?
- What retention policies will apply to AI task history?

---

# 10. Documentation Policy

DokuAI documentation will be updated at major design milestones.

Documentation must:

1. Preserve confirmed decisions.
2. Identify proposed designs.
3. Record unresolved questions.
4. Avoid presenting speculation as an approved feature.
5. Maintain consistent terminology.
6. Reflect architectural dependencies.
7. Use version numbers for significant releases.

Small discussions do not require a new documentation release.

---

# 11. Current Project Status

**Latest documented milestone:** Doku Component Intelligence.

**Documentation version:** 0.4

**Completed design areas:**

- Universal Doku platform.
- Business Profiles.
- Doku Command Centre.
- Doku Component Framework.
- Component Builder.
- DokuAI Intelligence Platform.
- Doku AI Orchestration.
- Doku Autonomous Intelligence System.
- Doku Agent Studio.
- Human-AI Workforce design.
- Doku Component Intelligence.

**Next major design area:** To be established in the next design milestone.