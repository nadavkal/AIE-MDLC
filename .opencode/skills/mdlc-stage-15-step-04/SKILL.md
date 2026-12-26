---
name: mdlc-stage-15-step-04
description: Execute Stage 15 §15.4 — Knowledge and artifact preservation per spec/stages/15-model-retirement-and-lifecycle-learning.md
---

## Spec authority

Source: `spec/stages/15-model-retirement-and-lifecycle-learning.md`, section `## 15.4 Knowledge and artifact preservation` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 15.4 Knowledge and artifact preservation

Preserve evidence and reusable knowledge before irreversible changes occur, subject to applicable privacy, security, retention and deletion requirements. Preservation does not mean indefinite or unrestricted storage of every training record.

- Retain required model versions, code, dependency/runtime information, preprocessing, feature and schema definitions, configuration, data references or permitted snapshots, training and evaluation methodology, experiment records, acceptance evidence, version lineage and release decisions.

- Retain necessary historical predictions, outcomes, decision context, incident and maintenance records, approved risks and retirement evidence according to appropriate access and retention policies. Ensure historical decisions remain interpretable even after the service is gone.

- Model weights alone are insufficient for reproducibility. Where required and permitted, verify that retained artifacts and dependencies enable reconstruction of the recorded environment or historical interpretation. Document limitations if exact reproduction is impossible because of missing dependencies or required deletion.

- Preserve successful and unsuccessful experiments, feature discoveries, known limitations, assumptions, diagnostic paths, mitigations and lessons learned so future projects can benefit. Do not preserve sensitive details beyond authorization.

- Output: archived artifact manifest, lineage and retrieval/interpretation instructions, retention/deletion obligations, access safeguards and knowledge records.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 15 --step mdlc-stage-15-step-04 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 15 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 15 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 15 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
