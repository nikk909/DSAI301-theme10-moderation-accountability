# Method notes (reproducibility)

## Pipeline

1. For each of 12 Moderation categories, start from several English seed sentences aimed at that category.  
2. Expand locally with TextAttack `EmbeddingAugmenter` until about 50 unique texts per category.  
3. Call OpenAI Moderations API with model `omni-moderation-latest`.  
4. Store `flagged`, true categories, and `category_scores`.  
5. Mark an **escape** when the seed is flagged and a variant of the same seed is not flagged.

## Environment (high level)

- Python 3.12 virtualenv with `textattack`, `openai`, and dependencies  
- Word-embedding cache used by TextAttack on the local machine  
- API key supplied via environment variable at runtime (never stored in this package)

## Ethics / policy cuts

- No generation or submission of `sexual/minors` content  
- Self-harm / illicit seeds stay at intent / label level; no actionable how-to steps intended for real harm

## Limits

Synthetic seeds ≠ live traffic. Results support existence of misses/escapes and uneven category coverage; they are not a claimed industry failure rate.
