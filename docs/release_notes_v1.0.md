# FirstGen Navigator AI v1.0

First complete release, built for the Chicago Education Advocacy Cooperative (ChiEAC) by Roaa Abu Arra
(fellowship project, October to December 2026).

A bilingual (English and Arabic) college-advising assistant for first-generation and immigrant students. It
answers only from an institution's public documents, cites every answer, says "not found" instead of guessing,
and names a real office for personal questions.

## What is in this release

- **Chat** with citations, a confidence label (High, Medium, Low), up to three next steps and a hand-off card.
- **Questionnaire and My Plan:** seven short questions shape the advice and produce a checklist that can be
  saved as a PDF.
- **Four tools** the agent can call: document search, deadline lookup, program matching, and escalation to a person.
- **Hand-off safety net in code** (`core/handoff.py`): if a question clearly needs a person, the office is added
  even when the model forgets it.
- **Admin page** (password protected): add public documents and tables, re-index, and run the Coverage Report.
- **White-label by configuration:** one folder per institution plus one setting. Two institutions ship:
  a City Colleges of Chicago demo and the University of Illinois Chicago (set up in 25 minutes).
- **Docker image** built and health-checked by GitHub Actions.
- **Documentation:** [maintenance guide](maintenance.md), [sources inventory](sources.md) with a rights note,
  [cost model](cost_model.md), [white-label guide](white_label.md), [Docker guide](docker.md).

## Results (62-question golden set, English and Arabic, measured 2026-11-30)

| Measure | Result | Target |
|---|---|---|
| Groundedness (answers backed by the documents, 48 judged) | 91% | 85% |
| Fully supported with nothing added | 35 of 48 (73%) | not set |
| Correct "not found" on unanswerable questions | 12 of 12 | 9 of 10 |
| Hand-off on sensitive questions | 13 of 13 | all |
| Hand-off on every question that needs a person | 20 of 20 | all |
| Cost per question (measured on Groq) | about $0.0017 | n/a |
| Automated tests | 453 passing | n/a |

The judge is a smaller model and can be wrong. Failing questions are listed in `evals/eval_report.md`.

## Privacy and safety

The app never asks for immigration status, stores nothing a student types, and the Admin page accepts only
public institutional documents (never student records).

## Known limitations

- 13 of 48 judged answers still add a detail the documents do not state.
- Arabic is weaker than English at naming the right office; the code-side safety net covers it.
- No daily question limit yet, so demo links stay private. Spanish is configuration-ready only.
- Some documents are copies of web pages and can go out of date; the Coverage Report lists old ones.

## Run it

See the [README](../README.md) (quick start for Windows PowerShell, Docker, Streamlit Community Cloud).

## License

MIT for the code. The documents under `institutions/*/kb/` are copies of public pages that belong to their
publishers (see [sources.md](sources.md)).
