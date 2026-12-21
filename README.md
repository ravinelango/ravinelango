# Ravin Elango

**Healthcare AI Evaluation & Quality Engineering** · Chicago, Illinois

[Portfolio](https://ravinelango.com/) · [Interactive lab](https://ravinelango.com/healthcare-ai-evaluation/) · [Writing](https://ravinelango.com/writing/) · [LinkedIn](https://www.linkedin.com/in/ravinelango/)

I have more than 20 years in software quality assurance. I led user acceptance testing at Ascension and built test automation at McKesson. My independent work explores how to evaluate large language models in healthcare workflows.

## Healthcare AI Evaluation Lab

**A review is marked complete. Can an AI summary say the insurer approved the request?**

Only if the record confirms approval. A denial would contradict the summary. If the decision is missing, the claim is unverified. Treating those two failures separately changes what a reviewer should do next.

[Try the lab](https://ravinelango.com/healthcare-ai-evaluation/) · [Explore the code and five guides](https://github.com/ravinelango/ravinelango/tree/main/healthcare-ai-evaluation) · [Download the evaluation kit](https://ravinelango.com/samples/healthcare-ai-lab.zip)

The lab has 18 synthetic tests across prior authorization, duplicate claims, clinical documentation, eligibility, regression testing and confidence calibration. Change one field and see how the verdict changes. The offline Python scorer reports which unsupported claims were accepted and how often missing evidence was recognized.

I use fictional records and hand-written claims to demonstrate the method. The examples contain no patient or employer data.

## Selected projects

| Project | What it checks |
| --- | --- |
| [Prior authorization appeals](https://github.com/ravinelango/prior-auth-appeal-eval) | Does a draft address the actual denial reason, preserve identifiers and stay within the evidence? |
| [AI judge calibration](https://github.com/ravinelango/judge-calibration-kit) | Where do human reviewers and an automated judge disagree? The kit reports Cohen’s kappa, confidence intervals and individual disagreements. |
| [User acceptance testing for AI agents](https://github.com/ravinelango/agent-uat-playbook) | Which actions should an agent take, which are forbidden and what evidence does a reviewer need before release? |
| [Evaluation evidence](https://github.com/ravinelango/part11-eval-evidence) | Can a reviewer trace a test run to a requirement and reconstruct the decision? This synthetic example makes no claim of regulatory compliance. |
| [LLM quality engineering](https://github.com/ravinelango/ai-qa-eval) | How can a team track runs and costs before adding retrieval tests, agent checks and release comparisons? |

## Healthcare QA exercises

- [Prior authorization UAT toolkit](https://ravinelango.com/healthcare-uat-toolkit/) — Trace 12 fictional requests through a release decision using the worked example or blank workbook.
- [Claims processing UAT test cases](https://ravinelango.com/writing/healthcare-claims-processing-uat-test-cases/) — Compare two simulated builds and reconcile payments and reversals.
- [Tosca API testing for healthcare](https://ravinelango.com/writing/tricentis-tosca-healthcare-api-testing/) — Check ten synthetic responses in the browser or with Python. The Tosca configuration is proposed.
- [AI appeal letter evaluation](https://ravinelango.com/writing/ai-prior-authorization-appeal-letter-evaluation/) — Move one unsupported claim between sections and replay the checks across 61 cases.

## Quality engineering experience

- **Ascension** · I led [clinical workflow acceptance testing](https://ravinelango.com/work/clinical-uat/) covering 98% of system functions before sign-off.
- **McKesson** · I built a [shared Tricentis Tosca framework](https://ravinelango.com/work/healthcare-automation/). Test coverage increased by 88% and release cycles accelerated by 45%.
- **BMW** · I led mobile app testing for iOS and Android. The crash rate fell from 2.0% to 0.7%.
- **Penguin Random House** · As Senior Manager, Ebook Testing, I focus on release readiness and how defects affect readers.

## Field guides and notes

- [How I evaluate LLMs in healthcare](https://ravinelango.com/writing/evaluating-healthcare-llms/)
- [Why 95% accuracy can hide a healthcare AI regression](https://ravinelango.com/writing/healthcare-ai-accuracy/)
- [How to test AI summaries and appeals in prior authorization](https://ravinelango.com/writing/prior-authorization-ai-testing/)
- [A practical framework for healthcare AI hallucination testing](https://ravinelango.com/writing/healthcare-ai-hallucination-testing/)
- [From healthcare QA to AI evaluation leadership](https://ravinelango.com/writing/healthcare-qa-to-ai-evaluation/)
- [Validate the validator](https://github.com/ravinelango/ravinelango/blob/main/notes/validate-the-validator.md)

**Tools** · Python, pytest, Playwright, Selenium, Tricentis Tosca, SQL, GitHub Actions, DeepEval, Ragas and promptfoo.

**Education** · M.S. in Information Technology and Management, Illinois Institute of Technology.
