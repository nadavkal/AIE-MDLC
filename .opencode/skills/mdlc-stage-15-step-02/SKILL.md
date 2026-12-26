---
name: mdlc-stage-15-step-02
description: Execute Stage 15 §15.2 — Dependency and impact assessment per spec/stages/15-model-retirement-and-lifecycle-learning.md
---

## Spec authority

Source: `spec/stages/15-model-retirement-and-lifecycle-learning.md`, section `## 15.2 Dependency and impact assessment` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 15.2 Dependency and impact assessment

Discover consumers and dependencies before withdrawing the model. Include documented and potentially undocumented ones. Inspect service calls, job schedules, data lineage, configurations, feature references, consumers, access records and stakeholder evidence as feasible; absence of recent activity does not establish absence of a dependency.

- Identify direct and indirect systems, customers, business workflows, scheduled jobs, APIs, external integrations, embedded or edge model copies, cached scores, downstream datasets, reports and decision policies. Map what each consumes, volume and criticality, owner, compatibility and replacement or removal plan.

- Identify stored or accumulated state, feedback histories, feature and customer-specific configurations, pending or delayed decisions, queued jobs and derived data. Determine how they must be retained, transferred or invalidated.

- Identify shared infrastructure, pipelines, features, storage, access roles, credentials, monitoring and dependencies that other models use. Distinguish exclusively owned resources from shared ones.

- Identify residual consequences: prior predictions and actions may continue affecting customers or processes after shutdown. Preserve the ability to investigate delayed labels, disputes, audit needs and applicable retention or deletion obligations. Assign responsibilities and expiry/review dates where appropriate.

- Assess whether a proposed successor behaves compatibly with existing interfaces and business decision semantics, not just whether its primary metric is better.

- Output: dependency and ownership inventory, continuity/compatibility assessment, state and historical impact plan, shared-resource register, known and unknown risks.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 15 --step mdlc-stage-15-step-02 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 15 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 15 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 15 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
