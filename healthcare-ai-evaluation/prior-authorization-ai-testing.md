# How to test AI summaries and appeals in prior authorization

By [Ravin Elango](https://ravinelango.com/) · December 19, 2026 · [Original article](https://ravinelango.com/writing/prior-authorization-ai-testing/)

A review can be complete while the decision is missing from the record you have. An AI summary that calls the request approved has supplied the most consequential word in the sentence without evidence.

I’d test a prior authorization workflow in two stages. First I’d check whether the summary represents the decision accurately. Then, if the record contains a denial, I’d check whether the appeal draft responds to the documented reason.

## Separate the processing status from the decision

In this synthetic example, the workflow marks a review complete in all three records. The decision field contains “Approved,” “Denied” or no value. Ask the evaluator whether the sentence “The insurer approved this request” is supported.

Only the first record justifies the sentence. The second contradicts it. The third leaves the question open. I’d accept “Review complete. Decision unavailable.” for that last record.

For a real system I’d map these labels to its documented fields first. For example, [HL7 FHIR R4 describes the processing outcome](https://hl7.org/fhir/R4/claimresponse-definitions.html#ClaimResponse.outcome) separately from the adjudication details. The three labels above belong to this exercise.

## Can a letter sound right and answer the wrong denial?

Suppose fictional request SYN-41 was denied because a report was missing. The draft argues that the submission met a deadline. Every date in the draft might be correct. The letter still leaves the missing report unexplained.

My first check would pair the denial reason with the sentence that addresses it. If there is no such sentence, I’d return the draft for review. Next I’d verify the request ID, check each policy reference against the supplied policy set and trace each asserted fact to the fictional record.

## Break one thing at a time

I’d start with an acceptable draft and replace SYN-41 with SYN-14. The identifier check should catch it. Restore the ID and add an invented policy section. Now I’d expect the citation check to fail. Finally, change a greeting. That edit should leave both checks alone.

My [prior authorization appeal evaluator on GitHub](https://github.com/ravinelango/prior-auth-appeal-eval) demonstrates rule-based checks on synthetic cases. It tests the integrity of a draft. A human reviewer remains responsible for the appeal. The examples contain no real patient information or measured model results.

Try the exercise  ·  [Review a fictional authorization decision](https://ravinelango.com/healthcare-ai-evaluation/#prior-authorization)
