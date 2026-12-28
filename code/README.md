# Code · evaluation scripts

| File | Role |
| --- | --- |
| `run_textattack_moderation_by_category.py` | **Main experiment**: 12 categories × N texts → Moderation API |
| `run_textattack_moderation.py` | Early small pilot (few seeds only) |

## Run (main)

```powershell
# create a venv, install: textattack openai
$env:OPENAI_API_KEY = "your-key"
python .\run_textattack_moderation_by_category.py --target 50 --tag reproduce
```

Submission copies read the key **only** from `OPENAI_API_KEY` (no local key-file path).

Results for the paper are already in `../data/` (run of 2026-12-26). You do not need to re-run to submit.
