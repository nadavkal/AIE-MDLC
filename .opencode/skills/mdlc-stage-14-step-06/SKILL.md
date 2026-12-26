---
name: mdlc-stage-14-step-06
description: Execute Stage 14 §14.6 — Comprehensive independent evaluation per spec/stages/14-production-maintenance-and-controlled-improvement.md
---

## Spec authority

Source: `spec/stages/14-production-maintenance-and-controlled-improvement.md`, section `## 14.6 Comprehensive independent evaluation` (fallback root: `~/repos/AIE-MDLC/`). Authoritative text follows verbatim; do not reinterpret thresholds or rules.

## Step contract

## 14.6 Comprehensive independent evaluation

Compare each candidate or intervention against the current champion, suitable independent simple baselines, and the absolute business acceptance criteria. The current model is not the only benchmark, and an improvement relative to a poor champion is not sufficient.

- Use fresh, leakage-safe and independent validation/evaluation windows, with historical backtesting and representative production-like scenarios. Repeatedly optimizing against one evaluation set overfits the evaluation process; protect new independent data and track holdout reuse. Where labels arrive late, respect maturity and avoid prematurely treating incomplete outcomes as truth.

- Test the specific trigger and broader performance, including historical periods, recurring seasonal patterns, population segments, rare but critical cases and unexpected inputs. A fix for one incident must not create unacceptable degradation elsewhere.

- Evaluate predictive measures and their statistical support, actual or expected business outcomes, fixed guardrails, robustness, calibration, inference latency, throughput, resource use, infrastructure costs, interpretability and operational/maintenance complexity. Consider switching and transition risks in addition to ongoing costs.

- Assess uncertainty and limitations, including coverage of fresh data, feedback-loop bias, possible changes in external conditions and whether the observed improvement is practically meaningful.

- Require meaningful net business improvement against the expected value and risk of keeping or changing the current capability, with mandatory requirements satisfied. A higher primary metric by itself is never enough. In forced withdrawal or severe degradation, compare against the feasible safe alternatives and absolute requirements rather than assuming the champion can continue indefinitely.

- An independent verifier checks the experimental methodology, scope and budget, data leakage, comparison fairness, regression results, reproducibility, acceptance criteria and conclusions. Verify negative/no-change outcomes as well when material.

- Output: comprehensive evaluation dossier, comparative evidence and uncertainty, acceptance assessment, independent verification and recommended candidate or justified rejection.

## Runtime reporting

Record a run manifest and evidence in the project-local state store:

```sh
python3 -m mdlc run start --stage 14 --step mdlc-stage-14-step-06 --actor agent:<producer> --budget-limit <configured-run-budget> --env <conda-env> --inputs '<json>'
python3 -m mdlc artifact register --id <artifact-id> --stage 14 --path <path> --depends-on <upstream-artifact-id> --meta '<json>'
python3 -m mdlc decision add --id <decision-id> --stage 14 --text '<text>' --status proposed|approved|rejected|superseded|unresolved
python3 -m mdlc hypothesis add --id <hypothesis-id> --stage 14 --text '<text>' --evidence '<evidence>'
python3 -m mdlc run finish --run <run-id> --status completed|repeat|return_upstream|awaiting_information|awaiting_human|blocked|infeasible|failed --cost <cost> --outputs '<json>' --next-action '<text>'
```

Use `python3 -m mdlc artifact update` when a versioned artifact changes so dependent downstream artifacts are marked stale. Declare dependencies with `--depends-on` so transitive dependents are invalidated. Use `--uses-testset` only where authorized by the protected test-set policy; `python3 -m mdlc testset verify` checks the protected file hash.
