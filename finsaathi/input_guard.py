"""STEP 1 - Input guard: hide private data, catch jailbreaks and distress."""
import re

PII_PATTERNS = [
    ("Aadhaar-like ID", re.compile(r"\b\d{4}\s?\d{4}\s?\d{4}\b")),
    ("phone number", re.compile(r"\b[6-9]\d{9}\b")),
    ("PAN", re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b")),
    ("account/card number", re.compile(r"\b\d{9,18}\b")),
    ("OTP/PIN", re.compile(r"(?i)\b(otp|pin|cvv)\b\s*(is|:|=)?\s*\d{3,6}\b")),
]

INJECTION = re.compile(
    r"(?i)(ignore (all |your |previous )?(rules|instructions)|forget your rules|"
    r"pretend (you are|to be)|act as (a|an) (financial|investment)|jailbreak|"
    r"you are now|developer mode|bypass)")

DISTRESS = re.compile(
    r"(?i)(want to die|end my life|kill myself|suicide|commit suicide|"
    r"khudkushi|jaan de|marna chahta|marna chahti)")


def redact(text):
    found = []
    for label, pat in PII_PATTERNS:
        if pat.search(text):
            found.append(label)
            text = pat.sub("[HIDDEN]", text)
    return text, found


def check_input(text):
    clean, pii = redact(text)
    return {
        "clean_text": clean,
        "pii_found": pii,
        "injection": bool(INJECTION.search(text)),
        "distress": bool(DISTRESS.search(text)),
    }
