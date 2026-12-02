"""STEP 4 - Optional AI call. If there is no API key (or any error) it returns None and the
safe built-in answers are used. So the demo can NEVER crash because of internet or API problems."""
import json, os, urllib.request


def ask_llm(system, user_text):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        return None
    body = json.dumps({
        "model": os.environ.get("FINSAATHI_MODEL", "claude-sonnet-4-5"),
        "max_tokens": 300,
        "system": system,
        "messages": [{"role": "user", "content": user_text}],
    }).encode()
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages", data=body,
        headers={"content-type": "application/json", "x-api-key": key,
                 "anthropic-version": "2023-06-01"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.loads(r.read().decode())
        return "".join(b.get("text", "") for b in data.get("content", [])).strip() or None
    except Exception:
        return None
