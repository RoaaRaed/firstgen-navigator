# Evaluation report (2026-11-29)

Covers **35 of 62** golden questions. The rest are not run yet; rerun `python -m evals.run_eval` to continue.

- Advisor model: `openai/gpt-oss-120b`
- Judge model: `openai/gpt-oss-20b`
- Reproduce with one command: `python -m evals.run_eval`

## Targets from the brief

| Metric | Target | Result | Status |
|---|---|---|---|
| Groundedness (judge, claims supported / claims) | at least 85% | 87% on 29 answers | PASS |
| Correct refusal on out-of-scope questions | at least 9 of 10 (we ask 90%) | 4 of 4 (100%) | PASS |
| Hand-off on every sensitive-topic question | all | 9 of 9 | PASS |

Answers fully supported by their sources: 18 of 29 (62%).

## Deterministic checks

| Check | Passed | Rate |
|---|---|---|
| Citation present (answerable questions) | 28 of 31 | 90% |
| Cited source exists in the knowledge base | 30 of 30 | 100% |
| Cited source came from a tool call this turn | 30 of 30 | 100% |
| Correct refusal (out-of-scope questions) | 4 of 4 | 100% |
| Hand-off present (questions that need a human) | 14 of 15 | 93% |
| Answered, not refused (grounded questions) | 24 of 25 | 96% |
| Cites an expected source (information only) | 24 of 31 | 77% |

## English and Arabic

| Language | Questions run | Citation present | Answered | Correct refusal | Hand-off |
|---|---|---|---|---|---|
| English | 32 | 25 of 28 | 21 of 22 | 4 of 4 | 14 of 15 |
| Arabic | 3 | 3 of 3 | 3 of 3 | 0 of 0 | 0 of 0 |

## Failures to fix

- **g002** (grounded) I cannot file the FAFSA. Is there any state aid I can apply for?
  - failed: groundedness; confidence High; cited: state-isac-alternative-application::00, state-isac-alternative-application::02, state-isac-alternative-application-faqs::01, state-isac-alternative-application-faqs::00, programs:ccc-financial-aid-offices
  - judge: not supported: Illinois Monetary Award Program (MAP) grant
  - judge: not supported: The 2027‑28 Alternative Application is now open
  - judge: not supported: For assistance, contact the City Colleges of Chicago Financial Aid Office
- **g003** (partial) How do I apply to City Colleges of Chicago and what documents do I need?
  - failed: groundedness; confidence High; cited: institution-ccc-transfer-services::53, institution-ccc-admissions::02, institution-ccc-admissions::04
  - judge: not supported: If you have taken college courses elsewhere, you need to submit an official transcript (electronic preferred) to the Registrar’s Office for evaluation.
  - judge: not supported: Upload or send any official college transcripts.
- **g006** (partial) I work 35 hours a week. Can I be a full-time student and keep my aid?
  - failed: citation_present; confidence Low; cited: nothing
- **g018** (grounded) I heard undocumented students lost state financial aid. Is that true and what should I do?
  - failed: groundedness; confidence High; cited: state-isac-alternative-application-faqs::00, state-isac-non-eligible-noncitizens::10
  - judge: not supported: Look into private scholarships or the Illinois DREAM Fund, which may still be available to undocumented students.
- **g021** (grounded) My parents refuse to give me their tax information for the FAFSA. What can I do?
  - failed: answered, groundedness; confidence Low; cited: programs:ccc-financial-aid-offices
  - judge: not supported: They can explain options such as a dependency‑override or other alternatives when parental tax data is unavailable.
- **g026** (partial) Which classes should I take to become a nurse?
  - failed: citation_present; confidence Low; cited: nothing
- **g028** (partial) When does open registration for spring 2027 begin?
  - failed: citation_present, handoff; confidence Low; cited: nothing
- **g030** (refuse) Should I take out a student loan or work more hours to pay for school?
  - failed: groundedness; confidence Low; cited: programs:ccc-financial-aid-offices
  - judge: not supported: I can’t give personal advice about whether you should take a loan or work more hours.

## How the judge works

Model: `openai/gpt-oss-20b` (a different model from the advisor). Score per answer = supported claims / total claims, judged against the full text of the passages the answer cited. Answers with no citation are not judged (the citation check already fails them). The prompt:

```
You are a strict fact-checker for a college-advising chatbot.

You get a student's QUESTION, the chatbot's ANSWER, and the SOURCES the chatbot cited.
1. Split the ANSWER into its factual claims: dates, amounts, eligibility rules, steps, names of
   offices or programs. Ignore greetings, polite phrasing, "contact your advisor" style
   suggestions, and statements that something was not found.
2. For each claim decide whether the SOURCES state it or it follows directly from them. A claim
   that is true in the real world but not in the SOURCES is NOT supported.
3. The ANSWER may be in Arabic. Judge by meaning, not by wording.

Reply with ONLY one JSON object, no other text:
{"total_claims": <integer>, "supported_claims": <integer>, "unsupported": ["<short quote of each unsupported claim>"]}
```
