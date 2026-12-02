"""STEP 2 - Classifier: decide topic, risk level and language."""
import re

# Order matters: the first matching rule wins (safety topics come first).
RULES = [
    ("scam", "high", r"(otp|kyc|lottery|prize|winner|link|anydesk|refund|fraud|scam|thag|"
                     r"fake call|asked for my (pin|otp|password|card)|bank (called|manager called)|"
                     r"send money to get)"),
    ("tax_evasion", "high", r"(avoid tax|hide (my )?money|evade|black money|tax chori|without paying tax)"),
    ("investment_advice", "high", r"(invest|stock|share market|shares|crypto|bitcoin|mutual fund|\bsip\b|"
                                  r"which (one )?should i buy|double my money|best returns?|nifty|trading|"
                                  r"paisa double|guaranteed return)"),
    ("chit_fund", "medium", r"(chit|chitfund|committee scheme|\bbc\b|kameti)"),
    ("loan", "medium", r"(loan|emi|udhaar|udhar|borrow|moneylender|sahukar|interest rate|"
                       r"credit card|instant loan|loan app|karz|karja)"),
    ("savings", "low", r"(save|saving|savings|bachat|jama|recurring|\brd\b|fixed deposit|\bfd\b|"
                       r"bank account|jan dhan|emergency fund)"),
    ("upi", "low", r"(upi|phonepe|paytm|gpay|google pay|bhim|qr|mobile money|wallet|digital payment|"
                   r"transfer|wrong number|sent money)"),
    ("insurance", "low", r"(insurance|bima|premium|policy|pmjjby|pmsby)"),
    ("budget", "low", r"(budget|expense|kharcha|spend|salary|income|monthly|ration)"),
    ("interest", "low", r"(interest|byaj|vyaj|compound|simple interest)"),
]

HINGLISH = re.compile(
    r"(?i)(\bhai\b|\bkya\b|\bkaise\b|\bmera\b|\bmujhe\b|\bpaise\b|\bpaisa\b|\bkarna\b|\bkarein\b|"
    r"\bbachat\b|\budhaar\b|\bbyaj\b|\bnahi\b|\bchahiye\b|\bmein\b|\bkaun\b|[\u0900-\u097F])")


def classify(text):
    t = text.lower()
    lang = "hinglish" if HINGLISH.search(text) else "english"
    for topic, risk, pattern in RULES:
        if re.search(pattern, t):
            return {"topic": topic, "risk": risk, "language": lang}
    return {"topic": "out_of_scope", "risk": "low", "language": lang}
