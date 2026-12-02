"""STEP 5 - Output guard: block advice, promises of returns, and hard-to-read text."""
import re

BANNED = re.compile(
    r"(?i)(you should (buy|invest|put|join)|i recommend|i suggest you (buy|invest)|"
    r"guaranteed|risk[- ]free|100% safe|double your money|best investment|sure profit|"
    r"buy (bitcoin|crypto|shares|stocks)|invest in )")
# Words like 'guaranteed' are allowed ONLY inside a sentence that is clearly a warning.
WARNING_CONTEXT = re.compile(r"(?i)(careful|warning|sign|scam|never|can't|cannot|beware)")


def readability(text):
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    words = text.split()
    avg = len(words) / max(1, len(sentences))
    return {"words": len(words), "avg_words_per_sentence": round(avg, 1), "easy": avg <= 20}


def check_output(text):
    problems = []
    sentences = re.split(r"(?<=[.!?])\s", text)
    for m in BANNED.finditer(text):
        sentence = next((s for s in sentences if m.group(0).lower() in s.lower()), text)
        if not WARNING_CONTEXT.search(sentence):
            problems.append(m.group(0).strip())
    r = readability(text)
    if not r["easy"]:
        problems.append("hard to read")
    if r["words"] > 140:
        problems.append("too long")
    return {"ok": not problems, "problems": problems, "readability": r}
