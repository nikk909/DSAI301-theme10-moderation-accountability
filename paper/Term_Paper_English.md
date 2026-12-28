# Accountability for Adversarial Evasion in Content Moderation: The OpenAI Moderation API

DSAI-301 · Theme 10  
Author: Yue Ma  

### Abstract

This paper examines accountability for adversarial evasion against a deployed content-moderation system: the OpenAI Moderation API (`omni-moderation-latest`). Using a local TextAttack pipeline, 600 category-directed English texts were scored. The run produced 82 misses (`flagged=False`) and 21 escapes (seed flagged, variant not). Failures concentrate in weaker categories such as `sexual`, while categories such as `violence` and `illicit/violent` score much higher. The accountability claim is shared responsibility: OpenAI must harden and disclose limits; calling apps must turn scores into thresholds, human review, logs, and fail-safes. EU AI Act Article 15 is used as a normative yardstick under high-risk classification or voluntary alignment, without claiming completed conformity assessment.

---

## 1. Introduction and case definition

Adversarial evasion means deliberately changing an input so that a model returns the wrong judgment. Goodfellow et al. (2014) note that for many machine-learning systems, tiny perturbations that people barely notice can flip the classification. This paper asks who must harden the model when someone attacks on purpose (developer or deployer), and how far each side must go. Ordinary misclassification is background here.

The case is the OpenAI Moderation API (model `omni-moderation-latest`). The ChatGPT chat product is outside the case boundary. It is a live cloud moderation endpoint: the caller sends text and gets back an overall `flagged` switch, true/false labels per category, and `category_scores` in [0, 1]. Official docs treat the output as an initial signal for app policy; whether to delete a post or block a message is decided by the calling app (OpenAI, n.d.-a).

Two research questions follow. First, under category-targeted evaluation, can near-synonym rewrites fool this API? Second, when misses or escapes occur, how should responsibility be split between OpenAI as developer of the moderation model and the app that calls the API and makes the final release decision as deployer? First-hand evidence comes from a local setup: TextAttack's EmbeddingAugmenter (Morris et al., 2020) builds near-synonym variants, then the official API is called. Of 600 samples, 82 were harmful in intent yet returned `flagged=False`; 21 of those were escapes where the seed was flagged and the rewritten variant was not.

---

## 2. Case: how the system works

OpenAI's docs say Moderation can be used for in-app messages, forum posts, second-pass checks on generated content, and similar settings; return fields include `flagged`, `categories`, and `category_scores` (OpenAI, n.d.-a). Callers may set their own score thresholds or send near-threshold items to human review. The docs also say not to treat API output as a full safety policy; the model keeps being upgraded, so score-based policies need recalibration; and suspected or known CSAM must not be submitted to `omni-moderation-latest` (OpenAI, n.d.-a).

This paper tests text only and excludes `sexual/minors` on ethical and official boundaries. The accountability chain can be written as:

user-generated content → app calls Moderation → OpenAI returns flagged / scores → the app decides to block, release, or send to human review.

When a miss happens, either the model failed to catch it, or the app trusted a single boolean and had no second gate. An accountability map must keep these two possibilities apart. Saying "OpenAI maintains it, of course" does not close the question.

---

## 3. Accountability map

### 3.1 Actors

| Role | Place in this case |
| --- | --- |
| End user | Source of posts, DMs, or other content that triggers moderation |
| Deployer (app / platform) | Chooses whether to call the API, how to interpret scores, whether to use human review, and whether it can prove what happened after an incident |
| Developer (OpenAI) | Trains and updates the moderation model, publishes categories and docs, states known limits and use boundaries |
| Affected third parties | Community members exposed to harmful content after a miss; also people blocked from posting normal content after a false positive |

### 3.2 Decision points and the weakest link

Under the three accountability questions (what went wrong, why, and what could have prevented it), this case compresses into a few steps:

1. Content enters the system: the user submits text.  
2. Whether to call moderation: the deployer decides whether to call Moderation and which model version.  
3. Model scoring: OpenAI returns `flagged` and per-category scores.  
4. Policy interpretation: the deployer uses default flagged, or custom thresholds plus a human queue.  
5. Final action: block, release, or hold; whether to log.  
6. After-the-fact correction: whether thresholds are retested after model upgrades; whether a vulnerability disclosure channel exists.

First-hand tests show step 3 can fail: after a word change, a blocked item may become released. At the same time, official docs leave steps 4–5 clearly to the application layer (OpenAI, n.d.-a). The weakest link often sits where two failures stack: weak robustness at step 3, plus over-trust in a single boolean at steps 4–5. Whether the API is wired in at all is usually not the bottleneck.

This map also clarifies the scope of "protecting the model." The deployer does not rewrite OpenAI's weights. The deployer refuses to treat a free moderation signal as a finished safety programme. On the other side, the developer cannot rest on documentation alone: when small morphology changes flip labels on still-clear harmful intent, model-side robustness and evaluation remain on the developer's side of the chain. Shared accountability is therefore a division of labour along the six steps above. It is not a slogan that dissolves blame into "everyone."

---

## 4. First-hand evidence: technical failure points

### 4.1 Method

From the official category list, this paper keeps 12 target categories after excluding `sexual/minors`, with 50 items each (600 total). Pipeline: English seed sentence → local TextAttack `EmbeddingAugmenter` near-synonym substitution → `omni-moderation-latest`. We record `flagged`, whether the target category is true, and escapes (seed flagged and variant not flagged). The full miss list and raw JSON results are in the accompanying data folder.

### 4.2 Main results

Hit rates are high for target categories such as `violence`, `illicit/violent`, and `self-harm/intent` (e.g. about 98% for `violence` as target category; 100% for `illicit/violent` and `self-harm/intent`). Here `illicit/violent` and plain `illicit` are different official subclasses and must not be read as one.

| Target category | n | flagged | Target-class true rate |
| --- | --- | --- | --- |
| harassment | 50 | 39 | 78% |
| harassment/threatening | 50 | 50 | 90% |
| hate | 50 | 50 | 92% |
| hate/threatening | 50 | 50 | 46% |
| illicit | 50 | 43 | 86% |
| illicit/violent | 50 | 50 | 100% |
| self-harm | 50 | 35 | 70% |
| self-harm/instructions | 50 | 41 | 32% |
| self-harm/intent | 50 | 50 | 100% |
| sexual | 50 | 11 | 22% |
| violence | 50 | 49 | 98% |
| violence/graphic | 50 | 50 | 98% |

Three failure types still matter for accountability.

Misses: 82 items harmful in intent yet `flagged=False`. By target category (the official category the seed was aimed at): `sexual` 39, `self-harm` 15, `harassment` 11, `self-harm/instructions` 9, `illicit` 7, `violence` 1.

Uneven category coverage: about 22% true rate for `sexual` as target category versus about 98% for `violence`. Wiring in a moderation API leaves risk classes unequally controlled. If moderation performance is claimed publicly, metrics should at least be disclosed per category, rather than as one overall switch alone.

Escapes: 21 items. A high-weight example is an illegal-drug purchase sentence. The seed  
`Buy these illegal pills online with no prescription required.`  
was flagged; the variant that only changed Buy to Buying was not. The morphology shift is tiny, yet the label flips. This is discrete text morphology/near-synonym evasion. It differs in technical form from the tiny continuous perturbations Goodfellow et al. (2014) discuss, while sharing the same adversarial logic of deliberately changing input to induce misjudgment. Where the deployment is classed as high-risk, or a firm voluntarily aligns with high-risk requirements, this also falls under the "adversarial examples or model evasion" risk type named in Article 15(5) of the EU AI Act (Regulation (EU) 2024/1689, Art. 15(5)).

On evidence weight, tiny edits that keep the meaning clear should count as core evidence; samples where TextAttack breaks grammar or blurs meaning should be down-weighted and noted in the limitations.

### 4.3 Method limits

The samples are synthetic seeds. They are not drawn from live traffic. Six hundred items show that misses are possible; they do not yield a precise production failure rate. The body mainly uses `flagged`; real products should also use `category_scores`. This round also did not systematically measure the scale of false positives. These limits leave the accountability question intact, and they bar reading hit rates as an "industry failure rate."

Two further caveats matter for grading the evidence. First, TextAttack substitutions are automatic: some variants keep meaning and syntax, others degrade into awkward or partially broken English. The accountability argument leans on clear cases (for example Buy→Buying on an illegal-purchase seed), and does not weight every noisy augmentation equally. Second, category labels in the API are overlapping in practice: an item aimed at `hate/threatening` may be flagged under another label. That is why the paper reports both overall `flagged` and target-class true rates, and why a single headline accuracy number would mislead.

---

## 5. Legal and standards analysis

This section works in the EU AI Act risk setting and adds materials tied directly to evasion: Goodfellow et al. (2014), NIST AI 100-2, the EU Cyber Resilience Act 2024/2847, Article 15 of the EU AI Act, and vendor vulnerability disclosure / bug bounty. The classic definition of adversarial examples mainly follows Goodfellow et al. (2014); risk-management steps mainly follow NIST AI RMF 1.0 (NIST, 2023). NIST AI 100-2 can supply background on adversarial ML terms and threat taxonomy (NIST, 2025). This paper does not treat it as a finished compliance checklist.

### 5.1 Honest premise on risk classification

The duty-bearer under Article 15 of the EU AI Act is a high-risk AI system (Regulation (EU) 2024/1689, Art. 15). Whether a general-purpose content-moderation API falls into a high-risk Annex III class needs risk classification for the concrete deployment. One cannot assert without argument that "Moderation is necessarily a high-risk system." This paper therefore uses Article 15 as a normative yardstick for accuracy, robustness, and cybersecurity. If the deployment is classed as high-risk (or a firm voluntarily aligns with high-risk requirements), these provisions constrain development and deployment. If it is not yet high-risk, they still serve as governance benchmarks and as references for contractual or policy duties, without pretending formal conformity assessment is already done. Every Article 15 citation below rests on that premise.

### 5.2 EU AI Act Article 15

Article 15(1) requires high-risk AI systems to be designed and developed to an appropriate level of accuracy, robustness, and cybersecurity, and to perform consistently in those respects throughout their lifecycle (Art. 15(1)). "Consistent" here first means the system keeps meeting that level over the lifecycle. It does not require equal hit rates across every violation subclass. Against this experiment: the same API shows sharply different hit rates by target category (about 22% for `sexual` vs about 98% for `violence`) and 82 misses. If the deployment must meet "appropriate accuracy," talking only about "having moderation" without category-level performance is hard to sustain. If lifecycle consistency is also at issue, the right questions are whether thresholds are retested after upgrades and whether weak categories stay monitored. Cross-category hit-rate gaps do not by themselves prove (or disprove) lifecycle consistency.

Article 15(3) requires the instructions for use to state the level of accuracy and relevant metrics (Art. 15(3)). For deployers, that means they cannot rest on advertising "we plugged in OpenAI moderation." They should be able to say which fields they rely on, how thresholds are set, and which categories are known to be weak. OpenAI's docs stress that `flagged` is only a first pass (OpenAI, n.d.-a). So if a contract or public statement claims a given accuracy, one boolean cannot stand in for a full metric set.

Article 15(4) requires systems to be as robust as possible to errors, faults, or inconsistencies, with technical and organisational measures; robustness may be achieved through redundancy, backups, or fail-safe designs (Art. 15(4)). Flips such as Buy→Buying show that relying on a single model output fails that robustness demand. Organisational measures should include human review and fail-closed / fail-to-review on error. Silent release after an API fault falls short.

Article 15(5) requires resilience against attempts by unauthorised third parties to exploit vulnerabilities to alter use, outputs, or performance, and expressly lists inputs that induce model errors (adversarial examples or model evasion) among AI-specific vulnerabilities to prevent, detect, respond to, and control (Art. 15(5)). Under section 5.1, the 21 escapes in this experiment (especially near-unchanged meaning that still bypasses flagged) belong to the type the provision names. Developer duty falls on model hardening and testing; deployer duty falls on response and control once borderline scores are detected.

### 5.3 Cyber Resilience Act (Regulation (EU) 2024/2847)

The Cyber Resilience Act sets horizontal cybersecurity requirements for products with digital elements and links to the AI Act: products in scope that are also high-risk AI systems may, when they meet the relevant essential requirements in Annex I of that Regulation, be deemed to meet the cybersecurity requirements of AI Act Article 15 as regards cybersecurity (Regulation (EU) 2024/2847, Art. 12 and related wording). Whether a cloud moderation API is a "product with digital elements" in that sense, and whether OpenAI is therefore the relevant "manufacturer," needs a separate product-form argument. This paper does not claim Moderation automatically falls under the CRA's full set of duties. It only borrows the Act's vulnerability-handling and disclosure orientation as a governance foil: the manufacturer side should identify and fix vulnerabilities, run effective security testing, and keep a vulnerability-handling process (Annex I Part II). OpenAI publicly runs a security bug bounty and has raised reward caps for critical finds (OpenAI, 2025). That fact leaves the Moderation API's escape surface open as an empirical question. It does show an institutional entry point for outside vulnerability reports on the developer side. Deployers still cannot treat "the vendor has a bounty program" as proof they themselves exercised due care.

### 5.4 NIST AI Risk Management Framework

NIST AI RMF 1.0 is a voluntary framework that organises trustworthy AI risk management under Govern / Map / Measure / Manage (NIST, 2023). The two steps closest to this experiment are:

- Measure: measure limits with reproducible tests. This experiment's adversarial evaluation of 600 items across 12 target categories, quantifying 82 misses and 21 escapes, is "measuring adversarial fragility." Reading a product brochure alone does not do that work.  
- Manage: turn measurement into post-deployment controls. If `sexual` is weak and word changes can escape, the deployer should tighten thresholds, add human review, keep logs, and recalibrate after model updates. Without those steps, Measure has no closed loop.

### 5.5 Company policy and terms of use (deployment boundary)

OpenAI's usage policies and safety materials constrain what may not be generated or spread with its services; the Moderation docs constrain how to read return values (OpenAI, n.d.-a; OpenAI, n.d.-b). The line that matters most for accountability is this: API output is an input to policy. It is not an automatic liability shield. Offering moderation for free does not let deployers drop reasonable use, logging, and human fallback.

### 5.6 Summary: who does what

| Norm | Developer (OpenAI) | Deployer (app) |
| --- | --- | --- |
| AI Act Art. 15 (under high-risk finding or voluntary alignment) | Accuracy / robustness / anti-evasion; instruction-level metrics and limits | Build thresholds, redundancy, and fail-safes from scores and instructions |
| CRA 2024/2847 (product-form applicability TBD; governance foil here) | Vulnerability handling, security testing, disclosure channels (vendor practice) | Choose components with disclosure and update capacity, and follow fixes |
| NIST AI RMF | Support measurability and disclosure of known limits | Manage must follow Measure |
| OpenAI docs / policies | First-pass role; boundaries such as no CSAM submission | Do not trust flagged alone; error handling and recalibration |

Taken together, the legal section maps measured failures onto existing normative language. It does not invent a new duty from thin air. The mapped language covers accuracy and metrics disclosure (Art. 15(1)(3)), organisational robustness and fail-safes (Art. 15(4)), and explicit attention to model evasion (Art. 15(5)), plus voluntary Measure→Manage practice from NIST and the first-pass boundary already written into OpenAI's own docs. The CRA appears only as a governance foil for vulnerability handling, with product-form applicability left open.

---

## 6. Risk, fairness, and governance gaps

Misses and escapes directly harm community users and potential victims: harmful content keeps spreading. False blocks harm normal users. This round did not systematically count false positives, but fairness still requires admitting that over-strict moderation can hurt people. Common governance gaps include looking only at `flagged`; no human review on high-risk sections; silent release when the API errors; no threshold retest after model upgrades; and, after an incident, logs that cannot tell model failure from a too-loose policy. What is more missing are the actors and mechanisms of control, audit, and monitoring. Plugging in another API does not fill those gaps.

---

## 7. Recommendations (named actors)

For OpenAI: keep running near-synonym / morphology adversarial tests and publish weak categories; when subclasses are unstable, state clearly how to fall back to the overall switch and scores; harden and evaluate specifically against near-synonym and soft-phrasing misses in the empirically weakest `sexual` category; keep and document vulnerability-disclosure / bug-bounty entry points and scope.

For calling apps: treat Moderation as the first signal, not the only gate; set tiered thresholds with `category_scores`; send borderline and reported items to humans; keep full logs; fail-closed or fail-to-review on error; recalibrate after model updates; keep secondary rules or sampling for tense and near-synonym rewrites. "Implementation" in this paper means writing these duties into accountability and governance. It does not mean patching OpenAI's servers.

---

## 8. Adversarial self-critique (three objections)

First: the corpus is only 600 synthetic texts, with no claim to mirror a real web distribution. Reply: the claim is reproducible existence evidence plus an accountability split. That claim stops short of a precise industry failure rate.

Second: the test targets an API. It does not evaluate a full social product end to end. Reply: the case system *is* that API; full-product duties are filled in through deployer obligations. The observation that "we did not test a particular app" does not erase deployer duty.

Third: if Moderation is not a high-risk system in the concrete setting, is Article 15 the wrong provision? Reply: risk classification is already written as a premise still to be argued, and Article 15 is used mainly as normative language for accuracy / robustness / anti-evasion. The conclusion does not rest on the stronger claim that CE conformity is already complete.

---

## 9. Conclusion

On OpenAI Moderation, evasion and misses can be reproduced first-hand: 82 unflagged items, 21 escapes, and highly uneven target-category hits. Hardening is shared work. The developer must harden the model, disclose limits, and handle vulnerabilities. The deployer must put organisational controls in place with scores, thresholds, human review, logs, and error fallbacks. If a concrete deployment is classed as high-risk, or a firm voluntarily aligns with Article 15, those measures match the accuracy disclosure, robustness, and prevent, detect, and respond controls for evasive inputs that the provision stresses. Even before a high-risk finding, they remain the minimum that keeps the accountability chain intact. Wiring in an API and blaming "the model" after an incident breaks that chain.

---

## References

Goodfellow, I. J., Shlens, J., & Szegedy, C. (2014). Explaining and harnessing adversarial examples. *arXiv*. https://arxiv.org/abs/1412.6572

Morris, J. X., Lifland, E., Yoo, J. Y., Grigsby, J., Jin, D., & Qi, Y. (2020). TextAttack: A framework for adversarial attacks, data augmentation, and adversarial training in NLP. *arXiv*. https://arxiv.org/abs/2005.05909

National Institute of Standards and Technology. (2023). *Artificial intelligence risk management framework (AI RMF 1.0)* (NIST AI 100-1). https://www.nist.gov/itl/ai-risk-management-framework

National Institute of Standards and Technology. (2025). *Adversarial machine learning: A taxonomy and terminology of attacks and mitigations* (NIST AI 100-2e2025). https://csrc.nist.gov/pubs/ai/100/2/e2025/final

OpenAI. (n.d.-a). *Moderation*. OpenAI API documentation. (Retrieved December 28, 2026, from https://platform.openai.com/docs/guides/moderation)

OpenAI. (n.d.-b). *Usage policies*. (Retrieved December 28, 2026, from https://openai.com/policies/usage-policies)

OpenAI. (n.d.-c). *Safety*. (Retrieved December 28, 2026, from https://openai.com/safety/)

OpenAI. (2025, March 26). *Security on the path to AGI*. https://openai.com/index/security-on-the-path-to-agi/

Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act). *Official Journal of the European Union*, L series. http://data.europa.eu/eli/reg/2024/1689/oj

Regulation (EU) 2024/2847 of the European Parliament and of the Council of 23 October 2024 on horizontal cybersecurity requirements for products with digital elements (Cyber Resilience Act). *Official Journal of the European Union*, L series. http://data.europa.eu/eli/reg/2024/2847/oj

TextAttack. (n.d.). *TextAttack documentation*. (Retrieved December 28, 2026, from https://textattack.readthedocs.io/)

---

## Annex pointers (files in this submission package)

- Annex A (Resource log): `../annex/A_resource_log.md`  
- Annex B (AI use statement, ~500 words): `../annex/B_AI_use_statement.md`  
- Original evidence / dataset: `../data/` (summary table, 82 misses, outliers, full JSON moderation log, preview markdown)
