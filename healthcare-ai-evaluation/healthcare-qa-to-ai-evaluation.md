# From healthcare QA to AI evaluation leadership

By [Ravin Elango](https://ravinelango.com/) · December 19, 2026 · [Original article](https://ravinelango.com/writing/healthcare-qa-to-ai-evaluation/)

When I led user acceptance testing for a utilization management system at Ascension, we covered 98% of the system’s functions before sign-off. The question behind that number was more interesting. Could someone point from a requirement to the test that proved it worked?

That’s the question I bring to AI evaluation. My healthcare roles involved software quality and acceptance testing. The AI exercises on this site are independent work built from fictional examples.

## What carries over from user acceptance testing?

During a [clinical workflow rollout](https://ravinelango.com/work/clinical-uat/), I coordinated clinicians and testers across locations. A reviewer needed to see which part of the workflow had been tested and how the result related to a requirement.

For a summary generator I’d ask the reviewer to complete a similar exercise. Underline the words “request approved,” point to the exact field supporting those words, and say what should happen if the field is empty. If two reviewers disagree, I want to see their reasons before counting either verdict as the reference.

## What does automation buy you?

At McKesson I built a [shared test automation framework](https://ravinelango.com/work/healthcare-automation/) and introduced consistent API and performance checks. That experience shapes where I’d start automating an AI workflow.

An identifier is a good first candidate. I can compare a request ID with the source exactly. Whether a letter addresses the actual denial reason takes a different kind of judgment. I’d use examples of acceptable paraphrases and close misses to train reviewers on that distinction.

## What I’d ask at a release review

I’d bring the last accepted version, the proposed version and a short list of cases where their decisions differ. I’d ask the team to walk through the most consequential new error first.

Suppose the new version fixed two formatting mistakes and invented a booking. Who owns the decision to pause the rollout? What would count as evidence that the problem has been fixed? Who will check the next run?

Those questions shape my [AI agent acceptance testing playbook](https://github.com/ravinelango/agent-uat-playbook). It gives reviewers a way to record expected actions, flag actions an agent should never take and explain a release decision. I want the person signing off to be able to reconstruct that decision later.

Try the exercise  ·  [Review a change between two versions](https://ravinelango.com/healthcare-ai-evaluation/#regression)
