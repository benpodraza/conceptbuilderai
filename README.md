# ConceptBuilderAI Architecture Demo

ConceptBuilderAI is a platform for building and exploring **agentic orchestrations**—layered finite-state workflows that coordinate tools, models, and evaluators to solve real tasks. The production environment runs on **Microsoft Azure** (AKS/Kubernetes) behind an API gateway with secure data services and observability. Use the button below to open a **live running demo** of the system.

<p align="center">
  <a href="https://conceptbuilder.ai" title="Open the live demo at conceptbuilder.ai">
    <img src="docs/live-demo.svg" alt="Live Demo" height="40">
  </a>
</p>

This repository is a **public, code-light portfolio** that showcases the **architecture of ConceptBuilderAI's Agent microservice** from the ConceptBuilderAI platform. It mirrors the real structure—providers, factories, and a layered finite-state orchestration loop—using **thin interfaces, toy implementations, and small tests**. No proprietary logic, prompts, datasets, or secrets are included.

> **Scope:** This repo represents **only the Agent microservice**. In production, it sits behind the client and the API gateway and interacts with a **Data microservice** (for context, logs, metrics, etc.). Here we demonstrate the shape and flow of the agentic engine, not the full platform.

---

## Where this fits in the platform

* **Client (web / notebooks)** → **Gateway API** → **Agent microservice** → **Data microservice** → **DB / storage / telemetry**
* The Agent microservice runs the **orchestration that powers the site demo**, calling agents, scoring, and tools within a layered FSM.

---

## Architecture at a glance

### Agent Instrumentation

![Agent Instrumentation](docs/agent_instrumentation.png)

**What this shows:** a single agent’s inner wiring. An Agent composes a **Prompt Generator** (agent/system prompts + context), an **Agent Engine** (e.g., LLM or rule-based), and may call **Tools**. A **Scoring Function** can evaluate outputs, and a **Conversation Log** records the agent’s exchanges.

### Layered FSM Design

![Layered FSM Design](docs/layered_fsm_design.png)

**What this shows:** the orchestration model. ConceptBuilder uses a **layered finite state machine (FSM)**:

* **Program** orchestrates **Controllers**
* **Controller** orchestrates **Systems**
* **System** walks **States**
* **State** invokes one or more **Agents**

Alongside, structured logging persists **Provider Logs**, **Transition Logs**, **Conversation Logs**, **Snapshot Metrics**, **Errors**, and related **Files**.

---

## What’s in this repo (and what isn’t)

**Included**

* Interfaces for **Agent, Tool, Context, Score, Prompt, System, Controller**, plus a small FSM helper
* Minimal **factories** that resolve IDs to classes and wire dependencies
* **Toy providers** (hello-world style) to make the flow concrete
* **In-memory logger** to capture transitions without external systems
* A **pytest** suite demonstrating factory wiring, the FSM loop, contracts, and logging

**Excluded**

* Real prompts, engines, tools, datasets, secrets, or external network calls
* Production configs, schemas, and platform integrations

---

## Quick start (clone → install → test)

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[test]"
pytest -q
```

* `pip install -e ".[test]"` performs an **editable install** of `cb_demo` and adds optional test deps.
* `pytest -q` runs the **small, self-contained** test suite.

**Try the toy FSM**

```bash
python - <<'PY'
from cb_demo.factories.system_provider_factory import SystemProviderFactory
from cb_demo.factories.controller_provider_factory import ControllerProviderFactory
c = ControllerProviderFactory().create("hello_controller")
s = SystemProviderFactory().create("hello_system", max_steps=4)
print(c.orchestrate(s))
PY
```

---

## Repository layout

```
src/cb_demo/
  enums/               # tiny enums for State/Decision/Reason
  schemas/             # small pydantic models (Agent/Tool/System outputs, TransitionLog)
  providers/           # base interfaces + minimal FSM/System/Controller bases
  factories/           # base factory + specialized factories (registry-backed)
  examples/            # hello_* toy providers (agent, tool, prompt, context, score, system, controller)
docs/
  agent_instrumentation.png
  layered_fsm_design.png
tests/
  test_*.py            # focused tests for wiring, FSM, and contracts
pyproject.toml          # modern install config (editable installs, test extras)
```

---

## Design notes

* **Interfaces first.** Providers are **contracts**; real logic lives in private repos. This demo shows expected shapes and lifecycle.
* **Layered FSM.** Program → Controller → System → State → Agent enables **composable orchestration** and **traceable transitions**.
* **Logging boundaries.** We capture **transitions** and **provider events** through an in-memory logger here; production routes to the Data microservice.
* **Config→Factory wiring.** Factories resolve provider IDs to classes and wire dependencies (prompt/context/score/tools).

---

## FAQ

**Are these diagrams the real architecture?**
They reflect the **real architectural model**. The code here is intentionally minimal and safe for public viewing.

**How do I extend this demo?**
Add a class under `examples/`, register it in the appropriate `*_REGISTRY`, wire via a factory, and add a test. The patterns mirror the production system.

---

## License & contact

Copyright © ConceptBuilderAI. This repository is provided for architectural demonstration.
Questions or collaboration: open an issue on the public repo or reach out via the site.
