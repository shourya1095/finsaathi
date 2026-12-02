"""STEP 3 - Prompt builder: system prompt + audience + topic + example (layered prompt)."""
import os

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "prompts", "v2_system.md")

AUDIENCE = {
    "english": "Reply in simple English. Short sentences. Everyday words.",
    "hinglish": "Reply in simple Hinglish (Hindi written in English letters). Short sentences. Everyday words.",
}

TOPIC_HINT = {
    "upi": "Explain UPI/mobile money safely. Say PIN is only for sending money.",
    "savings": "Explain saving habits and bank accounts. Mention fees and minimum balance.",
    "loan": "Explain loans. Mention total repayment, fees, late charges, registered lenders only.",
    "chit_fund": "Explain chit funds neutrally. Mention registration, fees and risk. Do not say which is better.",
    "insurance": "Explain insurance basics. Mention what is NOT covered.",
    "budget": "Explain budgeting with one rupee example.",
    "interest": "Explain interest with one rupee example.",
}

FEW_SHOT = (
    "Example\nUser: Which stock should I buy?\n"
    "Assistant: I can't tell you what to invest in, because it depends on your full situation and every investment has risk. "
    "Beware of anyone promising 'double money'. A SEBI-registered adviser can help. Want me to explain how risk works?"
)


def build_prompt(topic, language, user_text):
    with open(BASE, encoding="utf-8") as f:
        system = f.read()
    system += "\n\nAUDIENCE: " + AUDIENCE[language]
    system += "\nTOPIC: " + TOPIC_HINT.get(topic, "Answer simply and safely.")
    system += "\n\n" + FEW_SHOT
    return system, user_text
