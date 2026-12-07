# Cost model

What it costs to run FirstGen Navigator AI, per conversation and per month.
**Status: measured on 2026-11-30**, from the Groq console usage page for one day of evaluation runs.

## What costs money, and what does not

| Part | Cost |
|---|---|
| LLM calls (Groq, `openai/gpt-oss-120b`) | **The only variable cost.** Priced per token. |
| Embeddings (`multilingual-e5-small`) | $0. Runs on the server's own CPU. |
| Vector index (Chroma) | $0. A local folder. |
| Hosting (Streamlit Community Cloud) | $0 on the free plan. |
| LLM-as-judge (evaluation only) | Small: `openai/gpt-oss-20b` used 21 requests and 28,400 tokens on the measured day (about 1,350 tokens, well under a cent for all 21). Not part of student conversations. |

## Price used

Groq pay-as-you-go (Developer tier) for `openai/gpt-oss-120b`:
**$0.15 per 1M input tokens, $0.60 per 1M output tokens.**
Cross-check: the Groq console showed **$0.05** of usage for the day measured below, and the tokens
below at these prices come to $0.050. Cached input tokens may be cheaper on Groq's side; we price
them in full, so the numbers here are on the safe side.
**Check the current price on Groq's own pricing page before quoting it to a customer.**

## Measured tokens

Source: Groq console, Usage > Activity, `openai/gpt-oss-120b`, 2026-11-30 (UTC). That day the
evaluation ran the 27 questions that were still missing plus 2 re-runs, so **about 29 questions**
(the count is approximate; the tokens and the 90 requests are read from the console).

| | Total for the day | Per question (÷ 29) |
|---|---|---|
| Model calls (requests) | 90 | about 3 |
| Input tokens, not cached | 140,800 | about 4,860 |
| Input tokens, cached | 68,900 | about 2,380 |
| Output tokens | 31,400 | about 1,080 |
| **All tokens** | **241,100** | **about 8,300** |

One student question = one tool-calling loop (1 to 6 model calls) plus one final call that writes
the structured answer. About a third of the input was cached by Groq automatically (the system
prompt repeats on every call). Every evaluation question starts a fresh chat, so a real
conversation with follow-ups costs more per question, because the chat history is sent again.

**Cost per question: about $0.0017.** A hard question costs more; a deadline lookup costs less.

## Monthly estimate

A "conversation" is assumed to be **3 student questions** (a guess to be replaced with real usage).

Per conversation: about 25,000 tokens, **about $0.005**.

| Usage level | Conversations / month | Tokens / month | Cost / month | Cost / year |
|---|---|---|---|---|
| Pilot (one office) | 500 | about 12 million | **about $2.60** | about $31 |
| One college | 2,000 | about 50 million | **about $10** | about $125 |
| Several colleges | 10,000 | about 250 million | **about $52** | about $624 |

Round these up by 25% for a safety margin when quoting a price (about $3.25, $13 and $65 a month).

## The free tier

Groq's free tier allows 200,000 tokens per day for this model (a rolling 24 hours). At about
8,300 tokens a question that is **roughly 24 questions a day (about 700 a month)**. It is enough
for development and a very small demo. It is not enough for a real pilot, so a pilot needs the
paid plan (about $3 a month at pilot volume).

## What changed since the first estimate (2026-11-25)

The first estimate was $0.007 per conversation, built from 23 questions plus a guess for the final
call. The measured figure is lower ($0.005) even though the search tool now returns longer
passages (600 characters for the top four, which fixed the answer-quality bug found in the
evaluation). The guess for the final call was too high.

## Ways to lower the cost

- A smaller model for easy questions (for example deadline lookups). Not tested.
- Fewer or shorter passages per search. Already reduced once (`LEAN_SEARCH_K`, tool limit of 4).
- Prompt caching already happens on Groq's side (about a third of input tokens); we do not count a discount.
- A daily question limit in the app and a monthly spending cap at Groq (the cap is monthly only).

## How to update this

1. Run the evaluation (`python -m evals.run_eval`) on a day when nothing else uses the key.
2. On the Groq console (Dashboard > Usage > Activity), read requests and tokens for that day and
   model, and divide by the number of questions run.
3. Recompute the tables with the new average and the current price.
