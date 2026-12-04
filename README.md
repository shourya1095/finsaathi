# FinSaathi - Financial-Literacy Helper for Low-Income Households

A money question goes in, a short and simple explanation comes out. It **never gives investment advice**,
warns about scams, hides private data, and replies in English or Hinglish.

**Live demo:** https://finsaathi-l086.onrender.com  (free plan: first load after idle can take ~50 s)

## Run it (no installs, no internet, no API key needed)
```
python3 app.py            # then open http://localhost:8000
python3 app.py --cli      # text mode
python3 run_tests.py      # runs 15 tests, writes eval/results.md
```
Needs only Python 3.8+.

## Optional: use a real AI model
```
export ANTHROPIC_API_KEY=your_key      # Mac/Linux
python3 app.py
```
AI answers are accepted only if they pass the output guard. Otherwise the safe template is used.
Risky topics (scam, investment, tax, distress, jailbreak) ALWAYS use safe templates.

## Deploy (Render, free)
`render.yaml` sets up a free Render web service. On render.com choose **New > Blueprint**, pick this repo,
and Render runs the tests, starts `python3 app.py` (it listens on Render's `$PORT`) and gives you a public link.
Every push to `main` redeploys it.

## Files
| File | Job |
|---|---|
| finsaathi/input_guard.py | Hides private data, detects jailbreak and distress |
| finsaathi/classifier.py | Finds topic, risk, language |
| finsaathi/prompt_builder.py | Builds layered prompt (system + audience + topic + example) |
| finsaathi/llm.py | Optional AI call, fails safely |
| finsaathi/output_guard.py | Blocks advice and unreadable text |
| finsaathi/knowledge.py | Safe pre-written answers (English + Hinglish) |
| finsaathi/pipeline.py | Connects all steps |
| prompts/ | v1 baseline and v2 system prompt |
| eval/ | test cases and results |
| docs/ | diagram and prompt iteration log |

## Disclaimer
Educational tool. Not financial, legal or tax advice.
