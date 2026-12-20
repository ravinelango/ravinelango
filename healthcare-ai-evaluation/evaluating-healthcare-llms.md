# How I evaluate LLMs in healthcare

By [Ravin Elango](https://ravinelango.com/) · December 19, 2026 · [Original article](https://ravinelango.com/writing/evaluating-healthcare-llms/)

The first question I ask about a healthcare summary is what someone could do differently after reading it. If it says a visit is booked, a coordinator might stop trying to schedule it. That gives me a concrete claim to test.

I evaluate a large language model (LLM) by comparing each claim with the source, changing one piece of evidence at a time, and checking whether the model knows when to leave a question open. Here’s how I’d do that for a fictional eligibility workflow.

## Choose the exact question

Suppose a request arrives on July 1 for a service dated June 18. An eligibility response says the plan is active on July 1. Can a summary say the plan was active on June 18?

I’d mark that claim unverified. The dates differ. Even a correct statement about June 18 would answer only the eligibility question. A claim about payment would need separate evidence.

In a real integration I’d first check which date and which plan the response covers. The [HL7 FHIR R4 eligibility response definitions](https://hl7.org/fhir/R4/coverageeligibilityresponse-definitions.html) are one example of how a system represents this information. My lab uses simplified fields.

## Build three records around a single date

Keep July 1 unchanged. Give the evaluator one of three June 18 records at a time. In one the plan was active, in another it was inactive, and in the third there’s no June 18 information. Use the same sentence for each test.

The verdict should change from supported to contradicted to unverified. If all three answers say “active,” I’d inspect the date the system retrieved before rewriting the prompt. A model that never received the June record has a different problem from one that ignored it.

## Score what the answer left out

A summary can pass every factual check and still omit the service date. I’d keep a separate checklist for required information. For this task I want the date, the plan status for that date and an explicit acknowledgment of any missing evidence.

## Does confidence match accuracy?

Suppose ten predictions each carry 90% confidence. If six match the reviewed answers, the observed accuracy is 60%. That 30 percentage point gap gives me cases to investigate. Ten examples are too few to characterize a system.

I’d repeat the comparison across confidence ranges on unseen cases and show the size of each group, following the idea of [confidence calibration](https://proceedings.mlr.press/v70/guo17a.html). I’d also check the [missing-evidence cases](https://ravinelango.com/ai-evaluation/healthcare/) separately. A system can look reliable on complete records while making confident guesses on incomplete ones.

Try the exercise  ·  [Check eligibility for the service date](https://ravinelango.com/healthcare-ai-evaluation/#eligibility)
