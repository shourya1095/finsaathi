# Pipeline Diagram

```
User question
   |
[1] INPUT GUARD     hide phone/Aadhaar/account/OTP, catch jailbreak, catch distress
   |
[2] CLASSIFIER      topic + risk level + language (English / Hinglish)
   |
   +-- risky topic (scam, investment, tax, distress, jailbreak) --> SAFE TEMPLATE
   |
[3] PROMPT BUILDER  system rules + audience + topic hint + example
   |
[4] ANSWER          AI model if API key is set, otherwise safe built-in answer
   |
[5] OUTPUT GUARD    blocks advice / "guaranteed" / hard-to-read -> falls back to safe template
   |
Reply + "How it worked" panel
```

## Prompt layers
System rules (v2)  +  Audience (English/Hinglish)  +  Topic hint  +  Few-shot example
