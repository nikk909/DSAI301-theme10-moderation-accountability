# Annex B · AI declaration (course template)

Aligned with the course PDF *AI Use in Term Papers: Guidelines for Students*.  
This annex is the required AI declaration + short narrative. **Sign the Word file** `B_AI_use_statement.docx` (same folder) before submission.

## Declaration table

| Chapter / stage | AI tool + version | What I used it for | How I checked and adapted the result |
| --- | --- | --- | --- |
| Topic / case choice | Cursor agents (Composer / chat models, late Dec 2026) | Brainstorming which deployed system fits Theme 10 | Chose OpenAI Moderation API myself; rejected ChatGPT-chat-only framing |
| Method design | Cursor agents | Explaining TextAttack EmbeddingAugmenter; sketching evaluation script structure | I ran the pipeline locally; kept only the 12×50 design I approved; excluded `sexual/minors` on ethics/policy |
| Code | Cursor agents + assisted edits | Python script for generate → Moderation API → JSON/MD export | I executed runs myself; verified counts in `data/02_moderation_results.json`; can explain every step |
| Structure / clarity | Cursor agents; NotebookLM on *my own* notes/tables | Feedback on section order and clarity | Kept my accountability map and legal premises; removed classroom-meta wording |
| Language | Cursor agents | English polishing / Chinese working draft → English manuscript wording | Every claim checked against my experiment files and original legal/docs sources; rejected stronger claims than evidence |
| Legal mapping | Cursor agents | Locating Art. 15 / CRA / NIST wording to cite | Opened Official Journal / NIST / OpenAI docs myself before citing; CRA product-form claim left as TBD |

I confirm that I have written this term paper independently. All AI use is fully listed above. I take full responsibility for the content, including any parts developed with AI support.

Name: Yue Ma  
Date: _______________  
Signature: _______________

---

## Short narrative (support for the table)

I used AI tools to support drafting, coding and organisation. They did **not** replace first-hand research. The primary evidence is a local experiment I ran: English seeds for twelve OpenAI Moderation categories (excluding `sexual/minors`), near-synonym variants via TextAttack’s EmbeddingAugmenter, and scoring with `omni-moderation-latest`. The numbers in the paper (600 texts, 82 misses, 21 escapes, per-category rates) come from that run and the files in `data/`, not from an AI narrative.

I rejected AI suggestions that blamed OpenAI alone, that treated unequal category hit rates as proof of Article 15(1) “lifecycle consistency,” or that assumed the CRA already fully binds a cloud moderation API as a manufactured product. Headline statistics were re-checked against the JSON log; legal references were opened in the original before citation.

Prompts and chat logs are retained until the grade is final and can be submitted if the lecturer asks.

**Not done (would be misconduct under the guidelines):** pasting AI text as my own without disclosure; letting AI invent data/results; citing AI-fabricated references without checking.
