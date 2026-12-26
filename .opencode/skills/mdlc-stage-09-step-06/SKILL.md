---
name: mdlc-stage-09-step-06
description: Execute Stage 09 Execution 6 — Route free text separately from categorical strings per spec/stages/09-automated-preprocessing-and-pipeline-construction.md
---

## Spec authority

Source: `spec/stages/09-automated-preprocessing-and-pipeline-construction.md`, section `**6. Route free text separately from categorical strings.** Consider text cleaning appropriate to language and semantics, language detection if beneficial, word and character n-grams, TF-IDF and suitable pretrained or domain-specific embeddings. Choose candidate pipelines by text length, language, semantic complexity, sample size, model compatibility, compute and footprint. Preserve meaningful tokens and avoid indiscriminate cleaning. Vocabulary, IDF weights, learned embeddings and text-specific selection must obey training boundaries. Frozen pretrained representation generation can be cached when independent of fold data and otherwise authorized.` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

**6. Route free text separately from categorical strings.** Consider text cleaning appropriate to language and semantics, language detection if beneficial, word and character n-grams, TF-IDF and suitable pretrained or domain-specific embeddings. Choose candidate pipelines by text length, language, semantic complexity, sample size, model compatibility, compute and footprint. Preserve meaningful tokens and avoid indiscriminate cleaning. Vocabulary, IDF weights, learned embeddings and text-specific selection must obey training boundaries. Frozen pretrained representation generation can be cached when independent of fold data and otherwise authorized.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 9 --step mdlc-stage-09-step-06 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 9 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 9 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 9 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
