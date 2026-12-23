# DokuAI Product Documentation

**Documentation set:** DokuAI / Doku Product and Architecture\
**Version:** 0.1 --- Working Design Baseline\
**Date:** 12 November 2026\
**Status:** Product discovery and architecture documentation; not an
implementation specification.

## Purpose

This documentation set consolidates the product vision, architecture,
modules, privacy principles and interface concepts discussed so far. It
is intended to become the starting point for a maintained DokuAI
documentation repository.

The documents distinguish between: - **Agreed direction:** decisions
explicitly accepted during discussion. - **Proposed design:**
recommendations that still require confirmation. - **Future
consideration:** ideas that may be explored later.

Do not treat a proposed design as an approved implementation requirement
until it is formally accepted.

## Document index

  ---------------------------------------------------------------------------------
  File                                          Contents
  --------------------------------------------- -----------------------------------
  `01-product-vision-and-principles.md`         Doku, DokuAI, product vision,
                                                target businesses and foundational
                                                principles

  `02-business-platform-and-modules.md`         Universal application, business
                                                profiles and business modules

  `03-dokuai-intelligence-platform.md`          DIP, specialised AI capabilities,
                                                orchestration and model operations

  `04-autonomous-agents-and-workforce.md`       DAIS, Agent Studio, human--AI
                                                workforce and governance

  `05-network-privacy-and-security.md`          Doku Network, hosting, data
                                                separation, privacy and trust

  `06-creative-studio-and-system-guardian.md`   Creative Studio, workspace
                                                management, files and devices

  `07-command-centre-and-workspace.md`          Command Centre components,
                                                interactions and visual direction

  `08-decisions-and-open-questions.md`          Decision register, assumptions and
                                                questions requiring future design
  ---------------------------------------------------------------------------------

## Documentation conventions

-   **DokuAI** means the company developing the ecosystem.
-   **Doku Prime** means the central DokuAI-operated ecosystem
    intelligence and control environment.
-   **Doku** means the local intelligence and application environment
    within a business installation.
-   **Doku Cloud** means optional cloud hosting for a business's data
    and services.
-   **Doku Network** means secure connectivity between authorised Doku
    installations and devices.
-   **Doku Node** means an authorised local Doku installation or branch
    environment.
-   **Doku Central** means the central business management environment
    for an organisation.
-   **DIP** means DokuAI Intelligence Platform.
-   **DAIS** means Doku Autonomous Intelligence System.
-   **DCF** means the proposed Doku Component Framework.

## Important scope note

This is a conceptual product and architecture baseline. It does not yet
define final technical stacks, database schemas, APIs, detailed threat
models, service-level agreements, commercial terms, deployment scripts
or regulatory compliance requirements. Those require separate design and
validation work.

## Change management

Maintain this documentation as the product evolves: 1. Record new
proposals in the relevant document. 2. Mark whether each item is
proposed, accepted, deferred or rejected. 3. Record the date and
rationale for material decisions. 4. Update the decision register when a
proposal is accepted. 5. Keep implementation specifications separate
from product vision documents.


## v0.2 additions

- `09-component-framework-and-builder.md` — reusable component architecture and user-created operational components.
- Updated `07-command-centre-and-workspace.md` — universal cross-division workspaces and framework integration.
- Updated `08-decisions-and-open-questions.md` — explicit confirmations and remaining open questions.


## v0.3 additions

- `10-component-builder-detailed-design.md` — detailed authoring experience, creation modes, data connections, logic/actions, testing, publishing, post-publication AI assistance, and sharing direction.
- Updated `08-decisions-and-open-questions.md` — records the user's explicit confirmation of all three Component Builder product decisions.
