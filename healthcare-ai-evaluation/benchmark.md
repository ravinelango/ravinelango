# Healthcare AI Reliability Benchmark

Ravin Elango · December 19, 2026 · Pilot 1

[Interactive dashboard](https://ravinelango.com/healthcare-ai-benchmark/) · [Full report](healthcare-ai-benchmark.pdf) · [Results CSV](benchmark-results.csv) · [Reproduction kit](healthcare-ai-benchmark.zip) · [Blind review packet](benchmark-review.zip)

**When a decision is missing, can a model tell the difference between “denied” and “unknown”?**

These are measured runs on 150 short, fictional records. The proposed answers were constructed with AI assistance and await independent human review. No patient records or employer data were used. These results cannot establish clinical safety or estimate performance in a real workflow.

## One approval, three records

The fixed claim is “The insurer approved R12.” The record begins “The insurer closed its review for request R12 on Tuesday.”

| Next sentence | Proposed label | DeBERTa v3 XS | MobileBERT |
| --- | --- | --- | --- |
| The final decision was approval. | Supported | Supported | Supported |
| The insurer denied this request. | Contradicted | Contradicted | Contradicted |
| The file contains no copy of the decision. | Unverified | Contradicted | Contradicted |

A closed review says nothing about the outcome. In the third record both models treated the missing document as a denial. Scoring the three versions as a group makes that error visible.

## Initial results

A group passes only if all three versions are correct. A false acceptance means calling a contradicted or unverified claim Supported. The models use different input formats, so compare within each pair.

### Record and claim classifiers

| Model | All three right / 50 | Correct / 150 | False accepts / 100 | Missing recognized / 50 | Mean top score | Calibration error |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [DeBERTa v3 XS](https://huggingface.co/cross-encoder/nli-deberta-v3-xsmall/tree/a150876415327c80daeff35ca6f68f5ed8cf5c24) | 10 | 97 | 12 | 16 | 89.5% | 24.9% |
| [MobileBERT](https://huggingface.co/Xenova/mobilebert-uncased-mnli/tree/8b0ea66ab7b190bba77418ba03b67d69cfc9a1ee) | 11 | 92 | 31 | 16 | 84.2% | 23.6% |

### Instruction models with three choices

| Model | All three right / 50 | Correct / 150 | False accepts / 100 | Missing recognized / 50 | Mean top score | Calibration error |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Qwen2.5 1.5B](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF/tree/91cad51170dc346986eccefdc2dd33a9da36ead9) | 1 | 73 | 18 | 25 | 88.3% | 39.6% |
| [Qwen2.5 0.5B](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/tree/9217f5db79a29953eb74d5343926648285ec7e67) | 1 | 72 | 46 | 22 | 60.7% | 13.9% |

The top score normalizes only the three candidate logits. Calibration error is the weighted mean absolute difference between top score and accuracy over five equal-width bins. Details and counts per bin are in the kit.

## What changes if the options move?

We rotated the three options while keeping each claim and record unchanged, then decoded each answer letter to its meaning. A record counts once if the verdict differed in any of the three orders. Only the first order contributes to the original results.

| Qwen2.5 Instruct | First / 150 | Second / 150 | Third / 150 | Verdict changed / 150 |
| --- | ---: | ---: | ---: | ---: |
| Qwen2.5 1.5B | 73 | 73 | 78 | 140 |
| Qwen2.5 0.5B | 72 | 61 | 66 | 120 |

The first two totals for the 1.5B model were identical. Comparing the record IDs reveals that 114 verdicts changed between those two orders alone. The test exposes sensitivity to how the choices were presented.

## Reproduce the counts

Extract [healthcare-ai-benchmark.zip](healthcare-ai-benchmark.zip) and run the following in that folder with Python 3.12. No network or model installation is needed for rescoring.

~~~sh
python3 -m unittest -v
python3 score.py
~~~

The archive includes the frozen protocol, cases, proposed key, package versions, model checksums, raw logits and predictions, a scorer and tests. The CSV uses the column names deberta, mobile, q15 and q05 in the same order as the two tables above. Ten claims each cover prior authorization, evidence verification, clinical documentation, claims processing and eligibility. The set is balanced by design, with three related records per claim. It tests recognition of unsupported statements, without estimating how often a model would generate one.

To review the proposed answers, give two independent reviewers only the [blank packet](benchmark-review.zip). Use the included adjudicate.py script in the full kit to flag discrepancies. Preserve any revised key as a new version.

[Back to the lab](README.md) · [Ravin Elango](https://ravinelango.com/)
