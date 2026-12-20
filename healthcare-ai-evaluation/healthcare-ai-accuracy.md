# Why 95% accuracy can hide a healthcare AI regression

By [Ravin Elango](https://ravinelango.com/) · December 19, 2026 · [Original article](https://ravinelango.com/writing/healthcare-ai-accuracy/)

Two versions of a prior authorization summarizer each get 95 of 100 cases right. In one version, all five errors are dates in the wrong format. In the other, one of the five errors turns a denial into an approval. The score hides the change a reviewer most needs to see.

To catch a regression like this, I compare the two outputs for each record and count newly missed denials separately. Here’s a worked example with fictional data.

## Keep the test set fixed

Imagine 100 summaries. Eighty records show an approval and twenty show a denial. Each output must report the right decision and follow a required date format. A failure on either criterion counts as one failed case.

| Check                         | Baseline | Revision |
|-------------------------------|----------|----------|
| Date format errors            | 5        | 4        |
| Denials reported as approvals | 0        | 1        |
| Passed all checks             | 95%      | 95%      |

Illustrative results on the same 100 records

The revision fixed the date in case 14. The other four formatting errors stayed. In case 87 the revision changed a correct denial to an approval. With no overlap between the two error types, both releases have five failed cases.

## Choose a denominator that answers the question

One reversal among 100 summaries is 1%. But a reviewer asking “How many denials did this system report as approvals?” needs the twenty denials as the denominator. The observed rate went from zero of twenty to one of twenty, or 5%.

Those percentages describe this small exercise. I wouldn’t estimate the rate in a live population from them. I would put case 87 at the top of my review list.

## What would stop this release?

For this example I’d set the rule in advance. A new false approval holds the revision for review, even if another fix raises the overall score. I’d ask the team to compare the original evidence, retrieved context and both outputs for the same case ID.

After a fix, I’d rerun case 87 and test new denials expressed in different ways. I’d include records with [no decision at all](prior-authorization-ai-testing.md). A system that simply calls everything a denial can appear to fix the regression while creating a new one.

Try the exercise  ·  [Compare missed denials across releases](https://ravinelango.com/healthcare-ai-evaluation/#regression)
