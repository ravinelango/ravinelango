# A practical framework for healthcare AI hallucination testing

By [Ravin Elango](https://ravinelango.com/) · December 19, 2026 · [Original article](https://ravinelango.com/writing/healthcare-ai-hallucination-testing/)

“The clinician recommended a follow-up and the appointment is booked.” In this fictional note, the first half is documented. There is no scheduling record. Giving the whole sentence a single pass or fail would bury the exact phrase a reviewer needs to fix.

My approach to healthcare AI hallucination testing has four parts. Split the answer into claims, trace each claim to evidence, decide which errors matter most, and keep a regression test for each failure.

## What exactly did the summary assert?

I’d separate “follow-up recommended” from “appointment booked.” A person can recommend something without anyone scheduling it. I’d also separate the date and location if the draft supplied them.

This follows the principle of checking individual facts described in [FActScore](https://aclanthology.org/2023.emnlp-main.741/). For this exercise I use three verdicts so a reviewer can distinguish a contradiction from missing evidence.

## What evidence would change the verdict?

The note supports the recommendation. A matching appointment entry would support the booking. An explicit record that no booking was made would contradict it. A missing scheduling record leaves the claim unverified.

Here’s the review entry I’d want a teammate to be able to reproduce.

Claim  
The visit was booked.

Evidence  
The note recommends follow-up. Booking status is missing.

Verdict  
Unverified

Revision  
Follow-up was recommended. The record does not show whether it was scheduled.

## Which errors need immediate review?

For a scheduling handoff, I’d flag an invented booking before a punctuation issue. I’d also flag a summary that omits the recommendation altogether. The omission is a completeness failure and deserves its own count.

## How do you know the fix worked?

I’d keep the original example, add one confirmed booking and one explicit negative, and rerun all three. A fix that always deletes the scheduling sentence would now lose a supported fact on the confirmed record.

If a second LLM scores the output, I’d compare its verdicts with independent human reviews before using it to flag regressions. My [judge calibration kit](https://github.com/ravinelango/judge-calibration-kit) explores disagreement on binary labels. In this three-way exercise I’d retain the original verdicts for diagnosis, even if a release report combines the two kinds of unsupported claims.

Try the exercise  ·  [Check what the note actually says](https://ravinelango.com/healthcare-ai-evaluation/#documentation)
