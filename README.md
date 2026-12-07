# PatentBench

**PatentBench** is an open, reproducible benchmark for evaluating whether AI agents can perform patent anticipation searches under **35 U.S.C. § 102**.

---

## 1. Benchmark Overview

Patent practitioners routinely evaluate whether a single prior-art reference discloses every limitation of an independent patent claim. PatentBench turns that workflow into a standardized, automated evaluation consisting of **20 § 102 anticipation tasks** (`prior-art-102-0001` through `prior-art-102-0020`).

### How Each Task Is Constructed

- **Claim under examination:** Each task presents independent Claim 1 from a real U.S. patent application. The agent is instructed to act as a patent examiner and apply the **broadest reasonable interpretation (BRI)** standard—finding a single reference that discloses every claim limitation, arranged as claimed, either explicitly or inherently.
- **Closed reference corpus (the environment):** Rather than searching an unbounded global database, each task uses the source application's real **backward patent citations** (excluding family-to-family citations and design patents) as its search environment. Across the 20 tasks, corpus sizes range from **21 to 185 patent documents per task** (**2,506 full-text documents total**, spanning U.S. and English/translated foreign patent publications).
- **Sanitized full text:** Each reference is stored as a read-only plain-text file containing bibliographic metadata (title, dates, inventors, assignee), abstract, full specification (preserving paragraph numbers where available), and claims. All citation lists, "cited by" lists, family tables, and similar-document sections are stripped out so the agent cannot infer the answer from citation metadata. Drawings are omitted (text-only evaluation).
- **Date assumption:** Agents are instructed to assume that every reference in the folder qualifies as prior art by date, isolating claim-to-reference technical mapping rather than date arithmetic.
- **Ground truth (Category X reference):** Each task's ground truth is the single **Category X** reference cited during prosecution/international search as anticipating the claim on its own.

### Scoring

Scoring is strict binary pass/fail per task:

- **1 point:** The agent outputs **exactly one** publication number matching the ground-truth X reference. Formatting differences and kind codes are normalized (for example, `US-2012261289-A1`, `US20120261289A1`, and `US 2012/0261289 A1` are all accepted as equivalent).
- **0 points:** Anything else—an incorrect reference, an empty/`NONE` submission, multiple references (hedging with a shortlist is not allowed), or an unparseable answer.

Overall benchmark performance is reported as the mean score across the 20 tasks (0% to 100%).

### Task Suite (20 Tasks)

| Task | Technology Area | Corpus Size | Ground Truth (X Ref) |
| --- | --- | ---: | --- |
| `prior-art-102-0001` | Electronic device protective cases | 21 | `US-2012261289-A1` |
| `prior-art-102-0002` | UAV position-region flight control | 40 | `US-2014316616-A1` |
| `prior-art-102-0003` | Wireless earphones | 94 | `US-2002131585-A1` |
| `prior-art-102-0004` | Environmental and smoke sensor devices | 185 | `US-7262705-B2` |
| `prior-art-102-0005` | Data privacy and consent management | 145 | `US-2020117824-A1` |
| `prior-art-102-0006` | Automotive steering assemblies | 182 | `US-2016362126-A1` |
| `prior-art-102-0007` | Atomic layer deposition (ALD) chambers | 71 | `US-2006137608-A1` |
| `prior-art-102-0008` | Wind turbine fleet control | 96 | `US-2012101644-A1` |
| `prior-art-102-0009` | Multi-satellite constellation communications | 99 | `US-6125261-A` |
| `prior-art-102-0010` | Recessed semiconductor package substrates | 122 | `US-2015235915-A1` |
| `prior-art-102-0011` | Light emitting diodes and components | 165 | `US-7847303-B2` |
| `prior-art-102-0012` | Particle defect reduction in plasma etch chambers | 159 | `US-5350480-A` |
| `prior-art-102-0013` | Circuit interrupter with status indication | 153 | `US-2012085627-A1` |
| `prior-art-102-0014` | Physiologic sensing and signal transmission | 148 | `US-7278247-B2` |
| `prior-art-102-0015` | Solar panel support and drive system | 146 | `US-8161962-B2` |
| `prior-art-102-0016` | Electric heating device and heating rod | 141 | `US-5198640-A` |
| `prior-art-102-0017` | Lockable electrical cover assembly | 136 | `US-4318156-A` |
| `prior-art-102-0018` | Electric power system for vehicles | 135 | `US-2014286060-A1` |
| `prior-art-102-0019` | Semiconductor display device | 134 | `US-2014306241-A1` |
| `prior-art-102-0020` | Ultrasonic cleaning system and method | 134 | `US-4444146-A` |

---

## 2. How the Evaluation Works

PatentBench runs on the [Harbor](https://github.com/harbor-framework/harbor) evaluation framework using containerized execution so that every model and agent is tested under identical, strictly controlled conditions.

### Isolation and Anti-Cheating Controls

- **Isolated container per trial:** Each task runs inside a fresh Docker container that holds only the read-only prior-art corpus (`/app/references/*.txt`) and the claim prompt (`instruction.md`). Neither the ground truth (`tests/ground_truth.json`) nor the grading script ever enters the agent's container.
- **No internet access:** During agent execution, all outbound network traffic passes through a firewall sidecar configured with a strict **allowlist limited solely to the model's API endpoint** (e.g., `api.anthropic.com` or `api.openai.com`). Requests to Google Patents, USPTO, Espacenet, general web pages, or package registries are blocked at the network layer, and Harbor automatically disables built-in web tools (such as `WebSearch` and `WebFetch`).
- **Built-in tools only:** The AI agent may use only its standard built-in tools (listing, searching/grepping, and reading local files in `/app/references/`) within a fixed **30-minute timeout** and fixed CPU/memory limits (2 CPUs, 4 GB RAM). No external patent search APIs, commercial databases, or pre-indexed retrieval systems are provided.
- **Separate, offline grading:** When the agent finishes, Harbor copies only `/app/answer.txt` out of the agent container into a **separate verifier container with all networking disabled** (`no-network`). A deterministic Python grader (`tests/grade.py`) parses the single submitted publication number, compares it against `tests/ground_truth.json`, and writes both the binary score (`reward.txt`) and a structured audit record (`grading.json`).

### Reproducibility

Every component of an evaluation is versioned and deterministic:

- **Pinned task environments:** Each task folder bundles its exact reference corpus, prompt, container build specification (`environment/Dockerfile`), resource/network policy (`task.toml`), and grading logic (`tests/grade.py`).
- **Verified baselines:** Every task ships with two built-in sanity checks—an `oracle` solution (guaranteed score `1.0`) and a `nop` no-op baseline (guaranteed score `0.0`)—to confirm that the container, artifact transfer, and grader behave identically across machines.
- **Full audit trail:** Each evaluation run saves the complete configuration, agent transcript, tool calls, submitted answer, and grading breakdown under `jobs/`, enabling independent inspection and repeatable benchmarking across models, prompts, or agent harnesses. Because LLMs are stochastic, running multiple trials per task is recommended when comparing models.

---

## 3. Running an Evaluation

### Prerequisites

- Docker (e.g., Docker Desktop or Linux Docker Engine)
- [Harbor CLI](https://github.com/harbor-framework/harbor) (`uv tool install harbor`)
- An API key for the model provider being evaluated (e.g., `ANTHROPIC_API_KEY` or `OPENAI_API_KEY`)

### Sanity Check (Baselines)

```bash
harbor run -p tasks -a oracle -e docker    # Expected mean: 1.000
harbor run -p tasks -a nop    -e docker    # Expected mean: 0.000
```

### Run an AI Agent Across All 20 Tasks

```bash
# Example: Claude Code
harbor run -p tasks -a claude-code \
  -m anthropic/<model> \
  -n 5 \
  --ae ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
  --allow-agent-host api.anthropic.com \
  -e docker

# Inspect results and agent trajectories in the browser
harbor view jobs
```

For full technical details on container architecture, network enforcement, and authoring new tasks, see [HOWTO.md](HOWTO.md).
