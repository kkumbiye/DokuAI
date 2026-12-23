# 3. DokuAI Intelligence Platform (DIP)

## 3.1 Purpose

The **DokuAI Intelligence Platform (DIP)** is the shared intelligence
infrastructure supporting Doku installations and AI-powered services.

The chosen direction is a collection of specialised AI capabilities
coordinated by a central orchestration architecture, rather than one
monolithic model.

The capability categories do not necessarily require eight separate
models. One model may serve several capabilities, and a capability may
use multiple models.

## 3.2 Specialised capability departments

1.  **Doku Language AI:** conversation, reasoning, writing and
    instructions.
2.  **Doku Vision AI:** image, document and visual understanding.
3.  **Doku Creative AI:** image generation, design and creative
    assistance.
4.  **Doku Speech AI:** speech recognition.
5.  **Doku Voice AI:** spoken responses and text-to-speech.
6.  **Doku Document AI:** document understanding, extraction, formatting
    and analysis.
7.  **Doku Business AI:** business analysis, financial insights and
    operational reasoning.
8.  **Doku Coding AI:** development, debugging and technical assistance.

These are functional categories, not a requirement to operate one unique
model for each.

## 3.3 Core platform services

### Doku AI Orchestrator

Receives requests, interprets intent, plans tasks, selects capabilities,
coordinates tools and workflows, validates results and delivers
responses.

### Model Registry

Maintains approved model information: - Model identifier and name. -
Version and capabilities. - Format and licence. - Context length. -
Hardware requirements. - Cloud/local availability. - Cost and
performance profile. - Approval and deployment status.

### Model Router

Selects an appropriate model based on task capability, availability,
performance, cost, latency, privacy route, hardware and fallback policy.

Private content must not be sent to an unapproved provider or route.

### Model Serving Engine

Loads, runs and unloads models.

### GPU Resource Manager

Monitors GPU memory, load, queues, model loading time, resource use and
cost. It should use demand-aware scheduling and avoid unnecessary
repeated model loading.

Potential request priorities: - Critical. - High. - Normal. -
Background.

### Workflow Engine

Coordinates multi-stage AI workflows and tool use.

### Evaluation Centre

Tests and compares models against Doku tasks, including business
terminology and practical workflows relevant to PNG and other target
markets.

### Monitoring and Usage Management

Tracks health, performance, usage limits and estimated costs.

### Intelligence Gateway

Handles authentication, business identity, capability entitlement, usage
limits, privacy policy checks, routing and result delivery. It must not
create a hidden access path into customer business records.

### Privacy Gateway

Enforces approved data-transfer policies and blocks prohibited
transfers.

## 3.4 Local and cloud intelligence

**Doku Local Intelligence** is the AI layer available within a business
installation.

It may use: - Local models for suitable tasks. - Approved cloud models
for demanding tasks. - A hybrid approach based on privacy settings,
connectivity, cost and hardware.

Hardware-aware operation should support low-, medium- and high-resource
computers, including systems with dedicated GPUs.

Essential business operations must remain usable when AI services are
unavailable.

## 3.5 Model lifecycle

Proposed lifecycle: 1. Identify candidate model. 2. Evaluate
capabilities. 3. Verify licence and commercial rights. 4. Conduct
security review. 5. Test hardware requirements. 6. Measure performance
and cost. 7. Approve model. 8. Register and deploy. 9. Monitor in
operation. 10. Re-evaluate and improve.

Models should be replaceable. Commercially permitted open-weight models
may be useful initially. Any future fine-tuning or DokuAI model
development must use properly licensed and authorised data.

## 3.6 Deterministic services

Financial calculations and other high-integrity operations should use
deterministic application services. AI can interpret requests and
explain verified outputs, but must not invent calculations.

## 3.7 Orchestration architecture

The orchestration design contains nine logical components:

1.  **Request Interpreter:** understands text, voice, images, documents,
    interface actions and events.
2.  **Context Manager:** retrieves permitted conversation, user,
    business and task context.
3.  **Task Planner:** decomposes requests into tasks and dependencies.
4.  **Permission Engine:** verifies identity, business, branch, role and
    action authority.
5.  **Workflow Orchestrator:** coordinates models, tools, dependencies,
    progress and recovery.
6.  **Result Validator:** checks outputs and labels them verified,
    requiring review or failed validation.
7.  **Approval Manager:** requests human approval for consequential
    actions.
8.  **Delivery Manager:** routes results to conversation, dashboards,
    Creative Studio, notifications, files or printing queues.
9.  **Task Memory:** stores workflow state, checkpoints and history
    under retention rules.

### Workflow states

Received → Interpreting → Planning → Authorising → Queued → Executing →
Validating → Awaiting Approval → Completed.

Failure and cancellation states must also be supported. Workflows should
be resumable where safe.

### Reliability

The platform should support: - Controlled retries. - Checkpointing. -
Approved model fallback. - Persistent queues. - Idempotent execution. -
Cancellation. - Recovery. - Verification before retrying financial or
record-changing actions.

Models may propose or generate. Trusted application services enforce
permissions and execute approved actions.

## 3.8 Task Centre

Doku Task Centre is a detachable interface for inspecting: - Task and
workflow. - Current stage. - Assigned capability or agent. - Progress
and status. - Next stage. - Pause, resume and cancel controls. -
Approval requests. - Execution history.

## 3.9 Deployment evolution

### Development

Use persistent infrastructure for Prime, gateway, registry, databases,
object storage, monitoring and backups. Rent GPU capacity for model
testing as needed.

### Pilot

Separate control-plane services from inference. Add dedicated model
serving, resource scheduling, usage tracking, isolation and load
testing.

### Production

Introduce model-specific scaling, load balancing, redundancy, disaster
recovery and regional deployment where justified.

Do not treat one small VPS hosting Prime, all customer databases and GPU
inference as a suitable long-term production architecture. GPU capacity
may be rented or autoscaled, but business records and the only copy of
models should not depend on ephemeral GPU instances.
