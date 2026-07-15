# Kronvel — Project Dashboard

> Single source of truth for MVP progress. Update this file at the end of every work session. Links back to [`README.md`](README.md), [`docs/ROADMAP.md`](docs/ROADMAP.md), and [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

## Project Metadata

| Field | Value |
|--------|-------|
| **Project** | Kronvel |
| **Version** | v0.1.0-dev |
| **Status** | 🚧 Active Development |
| **Last Updated** | July 15, 2026 |
| **Maintainer** | Kazi Akil Ahmed |
| **License** | Kronvel Community License 1.0 (KCL-1.0) |

---

## Overall Progress

| Metric | Value |
|---|---|
| **Overall MVP Completion** | `15%` `[███░░░░░░░░░░░░░░░░░]` |
| **Current Milestone** | M2 — Backend Skeleton + Repositories |
| **Next Milestone** | M3 — Collection Pipeline + Anomaly Detection |
| **Current Focus** | Repository scaffolding, documentation package |
| **Estimated Remaining Work** | 7 days (see [Day-by-Day Plan](#day-by-day-plan)) |
| **Blocking Issues** | None currently |

**Milestones**

| Milestone | Target Day | Status |
|---|---|---|
| M0 — Repo & Docs Foundation | Day 0 | 🟢 Complete |
| M1 — Simulator + Prometheus Live | Day 1 | 🟢 Complete |
| M2 — Backend Skeleton + Repositories | Day 2 | ⚪ Not Started |
| M3 — Collection Pipeline + Anomaly Detection | Day 3 | ⚪ Not Started |
| M4 — Dashboard v1 + Agent Tools | Day 4 | ⚪ Not Started |
| M5 — Copilot Agent Live | Day 5 | ⚪ Not Started |
| M6 — Closed-Loop Remediation + Audit Trail | Day 6 | ⚪ Not Started |
| M7 — Deployed Demo-Ready MVP | Day 7 | ⚪ Not Started |

Status legend: ⚪ Not Started · 🟡 In Progress · 🟢 Complete · 🔴 Blocked

---

## Day-by-Day Plan

### Day 1 — Foundations + Simulator
- **Goal:** Simulator emitting realistic fault-injected GPU metrics; Prometheus scraping successfully.
- **Deliverables:** `simulator/`, `infra/docker-compose.yml`, Prometheus config.
- **Tasks:**
  - [x] `shared/schemas` defined
  - [x] `simulator/dcgm_sim.py` — `/metrics` endpoint
  - [x] `simulator/scenarios.py` — ≥2 fault scenarios (thermal, XID/ECC)
  - [x] `infra/docker-compose.yml` — full local stack skeleton
  - [x] Prometheus config scraping simulator
- **Estimated Duration:** 1 day
- **Dependencies:** None
- **DoD:** `docker-compose up` → Prometheus UI shows scraped metrics; ≥2 scenarios triggerable via env var.
- **Progress:** `[ ]` Not started

### Day 2 — Backend Skeleton + Repositories
- **Goal:** FastAPI boots, connects to Redis + Postgres, repository interfaces implemented.
- **Deliverables:** `core/config.py`, `repositories/`, `models/node.py`, `models/anomaly.py`, `/health` route.
- **Tasks:**
  - [ ] `core/config.py`, `core/exceptions.py`
  - [ ] `repositories/base.py` (Protocol/ABC)
  - [ ] `redis_repository.py`, `postgres_repository.py`
  - [ ] `models/node.py`, `models/anomaly.py`
  - [ ] `/health` route with live connectivity checks
  - [ ] Unit tests for repository CRUD
- **Estimated Duration:** 1 day
- **Dependencies:** None (parallel-safe with Day 1)
- **DoD:** `/health` returns 200 with Redis + Postgres checks; repository unit tests pass.
- **Progress:** `[ ]` Not started

### Day 3 — Collection Pipeline + Anomaly Detection (v1)
- **Goal:** Metrics collected, feature-engineered, anomaly detected, persisted.
- **Deliverables:** `pipeline/`, `ml/anomaly/`, `services/anomaly_service.py`, `/anomalies` route.
- **Tasks:**
  - [ ] `pipeline/collector.py`
  - [ ] `pipeline/processor.py`
  - [ ] `pipeline/worker.py` (APScheduler, single replica)
  - [ ] `ml/anomaly/features.py` + `detector.py` (statistical baseline)
  - [ ] `services/anomaly_service.py`
  - [ ] `/anomalies` route
  - [ ] Measure fault-to-detection latency
- **Estimated Duration:** 1 day
- **Dependencies:** Day 1, Day 2
- **DoD:** Injected fault → detected anomaly visible via `GET /anomalies` within one polling cycle.
- **Progress:** `[ ]` Not started

### Day 4 — Frontend Dashboard (v1) + Agent Tools
- **Goal:** Visual dashboard live; agent tools built and unit-tested standalone.
- **Deliverables:** `frontend/` scaffold, dashboard components, `agents/tools/`.
- **Tasks:**
  - [ ] `frontend/` Vite + React scaffold
  - [ ] `components/dashboard/` node grid + anomaly timeline
  - [ ] `agents/tools/prometheus.py`
  - [ ] `agents/tools/node_state.py`
  - [ ] `agents/tools/kubectl.py` (kind/minikube target)
  - [ ] kind/minikube cluster provisioned
  - [ ] Tool unit tests
- **Estimated Duration:** 1 day
- **Dependencies:** Day 3
- **DoD:** Dashboard updates within 5s of fault injection; each tool has a passing unit test.
- **Progress:** `[ ]` Not started

### Day 5 — Copilot Agent + Prompts + Policy Gate
- **Goal:** ReAct agent live, tool-calling, wrapped in policy/dry-run gate.
- **Deliverables:** `prompts/`, `agents/copilot.py`, `agents/policy.py`, `services/copilot_service.py`, chat UI.
- **Tasks:**
  - [ ] `prompts/registry.py` + versioned templates
  - [ ] `agents/provider.py`
  - [ ] `agents/copilot.py` — ReAct loop, iteration cap + timeout
  - [ ] `agents/policy.py` — risk classification
  - [ ] `services/copilot_service.py`
  - [ ] `/copilot/chat` SSE route
  - [ ] `frontend/components/copilot/` chat UI
  - [ ] SSE tested against real Vercel deploy
- **Estimated Duration:** 1 day
- **Dependencies:** Day 4
- **DoD:** Chat UI answers "why is node-3 unhealthy" with tool-grounded, non-hallucinated response.
- **Progress:** `[ ]` Not started

### Day 6 — Remediation + Audit Trail + Scheduler Scoring
- **Goal:** Closed loop — proposal → policy → dry_run → execution → audit.
- **Deliverables:** `models/action_audit.py`, `services/remediation_service.py`, `ml/scheduler/`, audit UI.
- **Tasks:**
  - [ ] `models/action_audit.py`
  - [ ] `postgres_repository.py` audit methods
  - [ ] `services/remediation_service.py` (policy → dry_run → kubectl → audit)
  - [ ] `/remediation/execute`, `/remediation/history` routes
  - [ ] `ml/scheduler/scorer.py` (heuristic)
  - [ ] `/scheduler/score` route
  - [ ] Frontend audit trail view
  - [ ] Live execution rehearsed against disposable kind cluster (cordon action)
- **Estimated Duration:** 1 day
- **Dependencies:** Day 5, Day 3
- **DoD:** Full trail visible in UI: policy score → dry_run → audit record; ≥1 live action type works against test cluster.
- **Progress:** `[ ]` Not started

### Day 7 — Polish, Deploy, Demo Script
- **Goal:** Deployed, demo scripted and rehearsed, docs finalized.
- **Deliverables:** Railway + Vercel deployments, `scripts/demo_scenario.py`, final docs.
- **Tasks:**
  - [ ] Railway deploy: backend, simulator, prometheus
  - [ ] Vercel deploy: frontend
  - [ ] Cross-service env var dry-run
  - [ ] `scripts/demo_scenario.py` finalized
  - [ ] `.github/workflows/*` basic CI
  - [ ] Full demo rehearsal (<3 min, unattended)
  - [ ] README screenshots added
- **Estimated Duration:** 1 day
- **Dependencies:** All prior days
- **DoD:** Fresh clone → `scripts/setup.sh` reproduces stack; deployed URLs work end-to-end; demo runs unattended.
- **Progress:** `[ ]` Not started

---

## Development Progress

### Repository Setup
- **Status:** 🟡 In Progress
- **Checklist:**
  - [x] Architecture blueprint finalized
  - [x] README.md drafted
  - [x] Repo scaffolded per structure
  - [x] `.gitignore`, `Makefile`, `LICENSE` added
  - [ ] CI workflows added
- **Notes:** Documentation package complete as of this update.
- **Blocking Issues:** None
- **Priority:** High

### Frontend
- **Status:** ⚪ Not Started
- **Checklist:**
  - [ ] Vite + React scaffold
  - [ ] Dashboard components
  - [ ] Copilot chat UI
  - [ ] Audit trail view
  - [ ] Type generation from OpenAPI
- **Notes:** —
- **Blocking Issues:** None
- **Priority:** High (Day 4+)

### Backend
- **Status:** ⚪ Not Started
- **Checklist:**
  - [ ] `core/` config, exceptions, logging, security
  - [ ] `repositories/` interfaces + implementations
  - [ ] `services/` orchestration layer
  - [ ] `models/` domain models
  - [ ] API routes (thin controllers)
- **Notes:** —
- **Blocking Issues:** None
- **Priority:** Critical (Day 2+)

### AI Agents
- **Status:** ⚪ Not Started
- **Checklist:**
  - [ ] `prompts/` versioned templates
  - [ ] `agents/provider.py`
  - [ ] `agents/copilot.py` ReAct loop
  - [ ] `agents/policy.py` risk classification
  - [ ] Agent tools (prometheus, kubectl, node_state, alert)
- **Notes:** Core differentiator — protect this scope over ML sophistication.
- **Blocking Issues:** Requires reachable K8s cluster (see Kubernetes Integration)
- **Priority:** Critical (Day 5+)

### ML Models
- **Status:** ⚪ Not Started
- **Checklist:**
  - [ ] Anomaly detection — statistical baseline
  - [ ] Anomaly detection — trained model *(Nice to Have)*
  - [ ] Scheduler scoring — heuristic
  - [ ] Model registry / versioning *(Nice to Have)*
- **Notes:** Baseline detector is sufficient for MVP; do not start trained model until Must-Haves are demo-ready.
- **Blocking Issues:** None
- **Priority:** Medium

### Kubernetes Integration
- **Status:** ⚪ Not Started
- **Checklist:**
  - [ ] kind/minikube cluster provisioned
  - [ ] Scoped ServiceAccount + RBAC allowlist
  - [ ] `agents/tools/kubectl.py`
  - [ ] `dry_run` gate implemented and defaulted true
  - [ ] Live cordon action tested
- **Notes:** Highest infrastructure risk item in the whole roadmap — provision cluster by Day 3.
- **Blocking Issues:** None yet
- **Priority:** Critical

### Redis
- **Status:** ⚪ Not Started
- **Checklist:**
  - [ ] Railway managed instance provisioned
  - [ ] `redis_repository.py` implemented
  - [ ] Hot state (node status, in-flight actions) wired
- **Notes:** —
- **Blocking Issues:** None
- **Priority:** High (Day 2)

### Prometheus
- **Status:** ⚪ Not Started
- **Checklist:**
  - [x] `infra/prometheus/prometheus.yml` configured
  - [x] Scraping simulator `/metrics`
  - [ ] Backend PromQL query client (`pipeline/collector.py`)
- **Notes:** —
- **Blocking Issues:** None
- **Priority:** High (Day 1)

### Simulator
- **Status:** ⚪ Not Started
- **Checklist:**
  - [x] `/metrics` endpoint, valid exposition format
  - [x] Thermal spike scenario
  - [x] XID/ECC error scenario
  - [ ] OOM scenario *(Should Have)*
  - [ ] Scenario switchable via env var
- **Notes:** —
- **Blocking Issues:** None
- **Priority:** Critical (Day 1)

### Testing
- **Status:** ⚪ Not Started
- **Checklist:**
  - [ ] Repository unit tests
  - [ ] Agent tool unit tests
  - [ ] Anomaly pipeline integration test
  - [ ] Fault-to-detection latency measured
- **Notes:** —
- **Blocking Issues:** None
- **Priority:** Medium

### Deployment
- **Status:** ⚪ Not Started
- **Checklist:** *(see [Deployment Tracker](#deployment-tracker) below)*
- **Notes:** —
- **Blocking Issues:** None
- **Priority:** High (Day 7)

### Documentation
- **Status:** 🟡 In Progress
- **Checklist:**
  - [x] README.md
  - [x] Project dashboard
  - [ ] `docs/ARCHITECTURE.md`
  - [ ] `docs/ROADMAP.md`
  - [ ] `docs/SETUP.md`
  - [ ] `docs/DEVELOPMENT.md`
  - [ ] `docs/api.md` (generated)
- **Notes:** —
- **Blocking Issues:** None
- **Priority:** Medium

---

## Bug Tracker

### 🔴 Critical
_None currently._

### 🟠 High
_None currently._

### 🟡 Medium
_None currently._

### 🟢 Low
_None currently._

> Format when adding: `- [ ] [#issue-number] Short description — reported by X — assigned to Y`

---

## Feature Tracker

### Planned
- [ ] Trained ML anomaly model + model registry
- [ ] Kubernetes-native deployment of Kronvel (`deploy/k8s`, Helm)
- [ ] Multi-provider LLM fallback (Anthropic + OpenAI)
- [ ] OpenAPI → TS type generation in CI

### In Progress
- [ ] Repository & documentation scaffolding

### Completed
- [x] Architecture blueprint
- [x] README.md
- [x] Project dashboard

### Deferred (Post-MVP)
- [ ] Multi-cluster / multi-tenant support
- [ ] Horizontal scaling of collection pipeline (queue-based worker)
- [ ] Automated drift detection + retraining pipeline
- [ ] Fine-grained RBAC beyond single ServiceAccount

---

## Deployment Tracker

| Environment | Status | Notes |
|---|---|---|
| **Local Development** (`docker-compose.yml`) | ⚪ Not Started | Full stack, standard polling interval |
| **Railway — Backend** | ⚪ Not Started | Pin to 1 replica (single-instance APScheduler) |
| **Railway — Simulator** | ⚪ Not Started | No external deps |
| **Railway — Prometheus** | ⚪ Not Started | Scrapes simulator |
| **Railway — Redis (Managed)** | ⚪ Not Started | Hot state |
| **Railway — Postgres (Managed)** | ⚪ Not Started | Audit + history |
| **Vercel — Frontend** | ⚪ Not Started | SSE tested against live deploy, not just localhost |
| **Docker (local demo stack)** | ⚪ Not Started | `docker-compose.demo.yml`, seeded + fast polling |
| **CI/CD** | ⚪ Not Started | Lint + test on push; type-drift check |
| **Production Readiness** | ⚪ Not Started | Not an MVP goal — tracked for post-MVP |

---

## Demo Checklist

### Functional Validation
- [ ] Fault injection → detection → agent reasoning → remediation → audit, full loop works unattended
- [ ] Dry-run path fully verified before any live-execution rehearsal
- [ ] Live cordon action tested against disposable cluster
- [ ] Fallback plan ready if live kubectl action fails on stage (dry-run narrative)

### UI Polish
- [ ] Dashboard node grid + anomaly timeline visually clear at demo resolution
- [ ] Copilot chat streaming renders smoothly
- [ ] Audit trail view is the closing "trust" beat — pre-loaded and legible

### Performance
- [ ] Fault-to-detection latency acceptable for a live 3-minute demo
- [ ] SSE streaming verified on deployed Vercel environment
- [ ] No visible lag in dashboard polling/streaming during demo

### Documentation
- [ ] README finalized with real screenshots
- [ ] Architecture diagram accurate to final build
- [ ] `docs/api.md` reflects actual OpenAPI schema

### Deployment
- [ ] All Railway services live and healthy
- [ ] Vercel frontend live and pointed at correct backend URL
- [ ] Full cross-service env var dry-run completed

### Presentation Readiness
- [ ] Elevator pitch rehearsed (see README)
- [ ] Demo script timed under 3 minutes
- [ ] Anticipated judge objections prepared (safety/policy gate, scaling, ML sophistication)
- [ ] Backup recording available in case of live demo failure
