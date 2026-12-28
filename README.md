# DSAI-301 Theme 10 — Submission package

**Title:** Accountability for Adversarial Evasion in Content Moderation: The OpenAI Moderation API  

**Course:** AI Ethics, Law and Governance (DSAI-301)  
**Student:** Yue Ma  
**GitHub:** https://github.com/nikk909/DSAI301-theme10-moderation-accountability  

**Deadline:** 6 January 2027, 17:00 CET (Teams; late submissions are not accepted).

## Contents

| Path | Description |
| --- | --- |
| `paper/Term_Paper_English.docx` | English term paper (Word). A PDF copy may also be present. |
| `paper/Term_Paper_English.md` | Same paper as Markdown source |
| `annex/A_resource_log.docx` | Annex A — resource / retrieval log |
| `annex/B_AI_use_statement_SIGN_HERE.docx` | Annex B — AI declaration (**please sign**: Date + Signature) |
| `data/` | First-hand evaluation outputs (summary, 82 misses, JSON log, method notes) |
| `code/` | Reproducibility scripts (TextAttack → Moderation API; no API keys stored) |

Prefer Word or PDF for formal upload. Markdown files are sources.

## How to read this package

1. Open the term paper under `paper/`.  
2. Open Annex A and Annex B under `annex/`.  
3. Use `data/` for the measured evidence behind Section 4 of the paper.  
4. Use `code/` only if you want to inspect or re-run the local pipeline (set `OPENAI_API_KEY` in the environment).

## Notes

- Theme 10 case system: OpenAI Moderation API (`omni-moderation-latest`).  
- `sexual/minors` content was not generated or submitted.  
- Body length target: about 10–15 pages excluding references and annexes (verify in Word).
