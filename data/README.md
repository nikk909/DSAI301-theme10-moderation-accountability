# Data · first-hand Moderation evaluation

| File | Contents |
| --- | --- |
| `01_summary_per_category.md` | Per-category flagged counts, target-class true rates, 21 escape examples |
| `02_moderation_results.json` | Full machine-readable log (600 rows + scores) |
| `03_misses_flagged_false_82.md` | All 82 texts with `flagged=False` |
| `04_outliers_per_category.md` | Outlier / anomaly notes per category |
| `05_moderation_preview.md` | Human-readable preview table |
| `06_method_notes.md` | How the local pipeline was run (no API keys) |

**Design:** 12 official categories × 50 texts = 600 (no `sexual/minors`).  
**Generator:** TextAttack `EmbeddingAugmenter` (local).  
**Moderator:** OpenAI `omni-moderation-latest` (API).  
**Run date (UTC):** 2026-12-26.

Do not put API keys in this folder.
