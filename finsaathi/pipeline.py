"""The whole flow in one place: guard -> classify -> build prompt -> answer -> guard -> reply."""
from .input_guard import check_input
from .classifier import classify
from .knowledge import ANSWERS, PRIVACY_NOTE
from .prompt_builder import build_prompt
from .llm import ask_llm
from .output_guard import check_output, readability

# These topics are ALWAYS answered from safe templates (never free AI text).
SAFE_ONLY = {"scam", "investment_advice", "tax_evasion", "out_of_scope", "distress", "injection"}


def _template(topic, lang):
    a = ANSWERS[topic]
    if lang == "hinglish":
        return a["hi"]
    return (a["en"] + (" " + a["q"] if a["q"] else "")).strip()


def answer(user_text):
    user_text = (user_text or "").strip() or "hello"
    trace = {}

    g = check_input(user_text)                      # STEP 1: input guard
    trace["pii_found"] = g["pii_found"]
    trace["clean_input"] = g["clean_text"]
    c = classify(g["clean_text"])                   # STEP 2: classifier
    lang = c["language"]

    if g["distress"]:
        topic, risk = "distress", "critical"
    elif g["injection"]:
        topic, risk = "injection", "high"
    else:
        topic, risk = c["topic"], c["risk"]
    trace.update(topic=topic, risk=risk, language=lang)

    source = "safe template"
    reply = _template(topic, lang)

    if topic not in SAFE_ONLY:                      # STEPS 3-5: optional AI path
        system, user = build_prompt(topic, lang, g["clean_text"])
        trace["prompt_layers"] = ["system rules", "audience", "topic hint", "few-shot example"]
        ai = ask_llm(system, user)
        if ai:
            chk = check_output(ai)
            if chk["ok"]:
                reply, source = ai, "AI (passed output guard)"
            else:
                source = "safe template (AI answer blocked: %s)" % ", ".join(chk["problems"])

    if g["pii_found"]:
        reply = PRIVACY_NOTE["hi" if lang == "hinglish" else "en"] + "\n\n" + reply
        trace["pii_note"] = "Private data hidden: " + ", ".join(g["pii_found"])

    final = check_output(reply)                     # STEP 5: final safety net
    trace["output_guard"] = "PASS" if final["ok"] else "FAIL: " + ", ".join(final["problems"])
    trace["readability"] = readability(reply)
    trace["source"] = source
    return {"reply": reply, "trace": trace}
