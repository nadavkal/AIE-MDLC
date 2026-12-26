---
name: mdlc-stage-12-step-06
description: Execute Stage 12 §12.6 — Independent verification and production release approval per spec/stages/12-productionization-and-controlled-deployment.md
---

## Spec authority

Source: `spec/stages/12-productionization-and-controlled-deployment.md`, section `## 12.6 Independent verification and production release approval` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 12.6 Independent verification and production release approval

A separate production acceptance gate is required after stage 11. An independent verifier reviews architecture, implementation, requirements, evaluation and test evidence, operational safeguards, deployment plan and accepted risks. Verification is not merely a successful code or pipeline run.

- Check that all material risks have a verified mitigation or explicit residual-risk acceptance by an authorized stakeholder; identify blockers and require remediation or escalation. Mandatory business/security guardrails cannot be silently relaxed.

- Verify the planned release mode is feasible and justified, that guardrails and intervention conditions are defined, and that recovery is understood (including irreversible effects and absence of previous model).

- Provide the human release decision-maker with the approved model and implementation version, readiness evidence, business and cost expectations, identified uncertainties, risks, operational ownership, release plan and recovery evidence.

- Obtain explicit human authorization before production deployment. The agent prepares the evidence and proposed release; the production release decision and authorization are human-controlled. If authorization is denied or evidence is insufficient, return to implementation or testing as appropriate.

- Output: independent verification report, resolved blockers or accepted risks, and recorded approval/rejection with conditions and version.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 12 --step mdlc-stage-12-step-06 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 12 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 12 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 12 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
