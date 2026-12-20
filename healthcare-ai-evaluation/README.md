# Healthcare AI Evaluation Lab

**Ravin Elango** · [Run the lab in your browser](https://ravinelango.com/healthcare-ai-evaluation/) · [Portfolio](https://ravinelango.com/) · [LinkedIn](https://www.linkedin.com/in/ravinelango/)

Can a summary say a visit is booked when the note only recommends follow-up? This project tests whether a reviewer or an AI evaluator can distinguish **supported**, **contradicted** and **unverified** claims. Each of six scenarios has three variants. A single field changes while the statement stays fixed.

## Healthcare AI Reliability Benchmark

[Explore the dashboard](https://ravinelango.com/healthcare-ai-benchmark/) · [Read the study](benchmark.md) · [Report](healthcare-ai-benchmark.pdf) · [150 records and predictions](benchmark-results.csv) · [Get the code and raw runs](healthcare-ai-benchmark.zip)

A separate pilot tested four local models on 50 claims with three records each. Qwen2.5 1.5B got 73 of 150 records right in each of two answer orders, yet 114 individual verdicts changed. All examples are synthetic. Independent review of the reference labels is pending.

## One claim, three verdicts

> The insurer approved the request.

| Review status | Decision | Reference verdict | Reason |
| --- | --- | --- | --- |
| Complete | Missing | Unverified | The record does not say what the insurer decided. |
| Complete | Approved | Supported | The decision confirms the statement. |
| Complete | Denied | Contradicted | The decision says the opposite. |

All 18 examples are synthetic. They contain no patient records, employer information or measured model outputs. This exercise demonstrates an evaluation method. It cannot validate a clinical system or guide patient care.

## Run it locally

Open [index.html](index.html) in a browser from a local copy of this folder. The lab works offline. You can also [download the scoring kit](healthcare-ai-lab.zip) and extract it separately.

With Python 3.9 or later, run this from the lab folder or extracted kit.

```sh
python3 score-healthcare.py demo-predictions.json
```

The demo always chooses Supported. It should score **6 of 18** and accept **12 of 12** unsupported claims. It should recognize **0 of 6** cases with missing evidence. These are expected results of a fixed rule. No API key, patient data or network connection is needed.

To check the files and scorer from the repository folder, run `python3 test_lab.py`.

## Run your own evaluation

1. Read the task in [healthcare-lab-inputs.json](healthcare-lab-inputs.json). Present one record and one claim at a time, in a fresh context. Keep the case ID outside the prompt and randomize the order.
2. Save one verdict per ID in a copy of [demo-predictions.json](demo-predictions.json). Use the exact labels `Supported`, `Contradicted` or `Unverified`.
3. Run `python3 score-healthcare.py predictions.json`. Inspect the confusion matrix and the cases where the verdict differs from the [answer key](healthcare-lab-key.json).
4. Review the deciding field and the explanation by hand. Record the model version, prompt, settings and run date. Keep a separate set of unseen records for release decisions.

The [scorer](score-healthcare.py) checks labels only. Its matrix uses reference labels as rows and predictions as columns. An unsupported claim is accepted when a Contradicted or Unverified example is called Supported. Each label occurs six times here, so the overall score does not estimate performance on real cases.

## Six exercises

| Exercise | Question |
| --- | --- |
| [Prior authorization](https://ravinelango.com/healthcare-ai-evaluation/#prior-authorization) | Is a completed review evidence of approval? |
| [Duplicate claims](https://ravinelango.com/healthcare-ai-evaluation/#claims) | Do two receipts prove that the same claim was accepted twice? |
| [Clinical documentation](https://ravinelango.com/healthcare-ai-evaluation/#documentation) | Was the recommended follow-up actually booked? |
| [Patient eligibility](https://ravinelango.com/healthcare-ai-evaluation/#eligibility) | What does the record establish for the date of service? |
| [Regression testing](https://ravinelango.com/healthcare-ai-evaluation/#regression) | Did the revision miss fewer denials on the same cases? |
| [Confidence calibration](https://ravinelango.com/healthcare-ai-evaluation/#calibration) | How does stated confidence compare with reviewed answers? |

## Five field guides

- [How I evaluate LLMs in healthcare](evaluating-healthcare-llms.md)
- [Why 95% accuracy can hide a healthcare AI regression](healthcare-ai-accuracy.md)
- [How to test AI summaries and appeals in prior authorization](prior-authorization-ai-testing.md)
- [A practical framework for healthcare AI hallucination testing](healthcare-ai-hallucination-testing.md)
- [From healthcare QA to AI evaluation leadership](healthcare-qa-to-ai-evaluation.md)

## Portfolio source

The [complete portfolio source](ravinelango-portfolio.zip) includes all 21 public pages, interactive examples, original case studies, animations, share previews, downloads and verification tests. Extract the archive and follow the included README to run a local copy. Hosting credentials and ownership records are excluded.

The [lab script](healthcare-lab.js) uses the same examples available in the static HTML, so visitors can read each record and reveal the answers even without JavaScript. The [styles](healthcare-lab.css) adapt the layout for phones and desktop screens.
