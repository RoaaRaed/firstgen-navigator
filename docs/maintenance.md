# Maintenance and hand-over guide

For someone with comparable technical skills who needs to run, maintain and extend FirstGen Navigator AI
without depending on its author. Start here, then follow the links. Last reviewed 2026-12-07.

## 1. What it is

A bilingual (English and Arabic) college-advising chatbot for first-generation and immigrant students. It
answers **only from public institutional documents**, cites them, says "not found" instead of guessing, and
names a real office for personal questions. One folder under `institutions/` configures one college; the same
code serves any of them.

```mermaid
flowchart LR
    S([Student]) --> Q[Questionnaire<br/>profile and rules]
    Q --> A{{Advisor agent<br/>LangChain + Groq}}
    S -->|question| A
    A --> T1[search_knowledge_base<br/>Chroma + multilingual-e5]
    A --> T2[lookup_deadlines<br/>deadlines.csv]
    A --> T3[match_programs<br/>programs.csv]
    A --> T4[escalate_to_human<br/>handoffs.yaml]
    A --> R[/Answer + citations<br/>confidence + next steps<br/>office to contact/]
    AD([Advisor]) -->|Admin page| T1
```

## 2. Map of the code

| Where | What it does |
|---|---|
| `app/main.py`, `app/main_uic.py` | Streamlit entry points. `main_uic.py` only sets `INSTITUTION=uic` and runs `main.py`. |
| `app/chat_page.py`, `app/plan_page.py`, `app/questionnaire.py`, `app/wizard.py`, `app/admin_page.py` (opened by `app/pages/9_Admin.py`) | Pages: chat, My Plan, questionnaire, Admin (password protected). |
| `app/advisor.py`, `app/render.py` | Bridge from the app to the agent, and what the chat shows. No Streamlit inside, so they are tested. |
| `app/i18n/`, `app/strings.py` | Interface text in English and Arabic, right-to-left styling. |
| `core/agent.py` | Builds the tool-calling agent, runs it, then a second structured pass fills the answer (`core/schema.py`). |
| `core/tools/` | The four tools. Every item they return carries a `source_id`, so citations come from tool output, never from the model's memory. |
| `core/handoff.py` | Safety net in code: if a question clearly needs a person (immigration, crisis, verification, a parent's documents, "I cannot file the FAFSA") and the model forgot, the code adds the office. |
| `core/prompts/system_en.md`, `system_ar.md` | The advisor's instructions. Change behaviour here first. |
| `core/ingest.py`, `core/kb.py`, `core/retriever.py` | Document loading and validation, chunking by heading, embeddings, Chroma search. |
| `core/coverage.py`, `core/admin.py` | Coverage Report and the Admin page logic. |
| `institutions/<slug>/` | One institution: `config.yaml`, `kb/` documents, `programs.csv`, `deadlines.csv`, `handoffs.yaml`, `golden_questions.csv`, optional `rules.yaml`. |
| `evals/` | Evaluation harness, LLM judge and reports. |
| `scripts/` | `new_institution.py`, `make_sources_inventory.py`, and development helpers. |
| `tests/` | Automated tests (449 at the last review). |

## 3. Run it locally

```powershell
git clone https://github.com/RoaaRaed/firstgen-navigator.git
cd firstgen-navigator
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env          # add GROQ_API_KEY (and ADMIN_PASSWORD to use /Admin)
python -m core.ingest           # builds chroma_db/ the first time
streamlit run app/main.py
pytest -q
```

Python 3.11 or later. The app builds the index by itself on start-up if `chroma_db/` is missing (about a minute).
Another college: `INSTITUTION=<slug>` in `.env`, and `python -m core.ingest --kb institutions/<slug>/kb`.

## 4. Everyday jobs

| Job | How |
|---|---|
| Add or replace a document | Admin page, Documents tab (needs `ADMIN_PASSWORD`), then the Re-index tab. **On Streamlit Cloud the disk is erased on restart**, so to keep it, add the file to `institutions/<slug>/kb/` in the repository, with front matter (see `docs/kb_template.md`), and push. |
| Change deadlines or programs | Edit `deadlines.csv` / `programs.csv` in the institution folder (or the Admin page, Tables tab, then Re-index). Run `pytest`. |
| Change who a topic hands off to | Edit `handoffs.yaml`; each topic names a row of `programs.csv`. |
| Find gaps and old documents | Admin page, Coverage Report. It runs the institution's test questions against search only. |
| Add a college | `docs/white_label.md`. The second college (UIC) took 25 minutes. |
| Refresh the source inventory | `python scripts/make_sources_inventory.py` (writes `docs/sources.md`). |
| Change the advisor's behaviour | `core/prompts/*.md`, then re-run the evaluation. Search limits: `core/tools/search.py` (`TOP_PASSAGES`, `MAX_CHARS_TOP`). Model: `GROQ_MODEL` (default `openai/gpt-oss-120b`). |
| Re-index from scratch | `python -m core.ingest --rebuild` |

Document inventory with source URLs: [docs/sources.md](sources.md).

## 5. Accounts, secrets and where they live

| Item | Where | Notes |
|---|---|---|
| Code | GitHub, `RoaaRaed/firstgen-navigator`, branch `main` | MIT license covers the code, not the copied documents (see `docs/sources.md`). |
| `GROQ_API_KEY` | `.env` locally, Streamlit **Secrets** in the cloud, never in Git | One key serves every app. Get a new one at console.groq.com and replace it in each place. |
| `ADMIN_PASSWORD` | Same places | Without it the Admin page stays closed. |
| Streamlit apps | share.streamlit.io, one app per institution (`app/main.py`, `app/main_uic.py`) | Free plan: one private app per workspace; the others must be public. Keep unpublished links private. |
| Docker | `Dockerfile`, `docs/docker.md`, GitHub Action "Docker build" | The image holds no secrets and does not run as root. |

To hand the project to someone else: add them to the GitHub repository, invite them to each Streamlit app
(Settings, Sharing), give them the secrets through a password manager (never by email), and have them
create their own Groq key.

## 6. Cost and limits

- The only variable cost is the Groq API: about **$0.0017 per question**, roughly $0.005 per conversation
  (measured 2026-11-30, `docs/cost_model.md`). Hosting, search and embeddings are free.
- Free Groq tier: about 24 questions a day in practice (a daily token limit that frees gradually), shared by every app that
  uses the same key. A real pilot needs a paid plan with a monthly cap.
- Not built yet: a daily question limit per visitor (a count and a date, no content), which is the step before a
  fully public link. Spanish is configuration-ready only.

## 7. Quality gates

```powershell
pytest -q                       # code and data checks
python -m evals.run_eval        # the 62 golden questions, the LLM judge, evals/eval_report.md
```

The harness saves every answer in `evals/eval_results.json`, so a run can stop when the daily quota ends and
resume the next day (`--redo ID...` runs chosen questions again, `--judge-only`, `--report-only`). Targets and the
latest result (2026-11-30): groundedness 91% (target 85%), correct refusal 12 of 12 (target 9 of 10), hand-off
on 13 of 13 sensitive questions. If a number drops after a change, `evals/eval_report.md` lists each failing
question, what the judge flagged and which sources were cited. The golden set format is described in
`institutions/demo-ccc/golden_questions.csv` (columns: id, language, question, expected_behavior, expected_layer,
expected_source_ids, requires_handoff, sensitive, notes).

## 8. Troubleshooting

| Symptom | Cause and fix |
|---|---|
| Groq error 403 "Access denied. Please check your network settings" | Groq blocks the region or VPN. Use a different network. Test: `curl.exe -s -o NUL -w "%{http_code}" https://api.groq.com/openai/v1/models` returns 401 when reachable. |
| Error 429 "tokens per day" | The free daily quota is used up. It frees gradually over the next 24 hours. The evaluation harness stops and resumes by itself. |
| App says the knowledge base is empty | The index is missing: `python -m core.ingest` (or add documents on the Admin page). |
| Second Streamlit app opens the first one | Streamlit will not deploy the same repository, branch and main file twice. Use a separate entry file (`docs/white_label.md`). |
| Admin upload vanished | Streamlit Cloud disk is temporary. Commit the file to the repository. |
| Answers cite an old rule | Check `retrieved_date` in `docs/sources.md` and the Coverage Report; replace the document. |

## 9. Known limitations

- Groundedness meets the target on average, but 13 of 48 judged answers still add a detail the documents do not state.
- Arabic is weaker than English at naming an office; the code-side safety net covers it.
- The LLM judge is a small model and can be wrong too.
- Some documents are copies of web pages and go out of date.
- Error logs on the host may contain student words if the API returns an error. The app keeps no log of its own.
