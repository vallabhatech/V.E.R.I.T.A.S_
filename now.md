# Manuscript Readiness and Revision Review

## Executive assessment

### Editorial verdict: Desk Reject Risk

The manuscript is not ready for submission to a peer-reviewed journal or conference. In its current form, it reads as a proposal for experiments rather than a completed research paper. The draft states that the trained model configuration, implementation details, dataset splits, and numerical results are unavailable. The results section reports no measurements, and the conclusion says that no claims can yet be made about accuracy, the benefit of CBAM, generalization, or robustness.

This is a decisive submission blocker. Additional citations, formatting changes, or paraphrasing will not address the central problem: the paper does not yet provide experimental evidence.

The proposed components—pretrained XceptionNet, CBAM, frame-score averaging, and Grad-CAM—are established methods. Combining them does not, by itself, demonstrate a contribution. The manuscript appropriately describes the work as an evaluation plan rather than a novel method, but that also makes clear that there is not yet a research result for reviewers to evaluate.

## Phase 1 — Eligibility and venue fit

### Acceptance assessment

An editor is likely to reject the current draft before external review because it does not establish a completed experiment or a clear research advance. Even broad applied venues such as IEEE Access expect technically sound, sufficiently described experiments and conclusions supported by data, as well as a clear advance over the state of the art.

### Potential venues after substantial revision

The following are possible venues to investigate after completing and documenting the experiments. They are not endorsements of the current draft or guarantees of acceptance. Verify each venue's current scope, indexing, requirements, and fees before submission.

- **Signal, Image and Video Processing (Springer):** A plausible applied image/video-processing target if the work becomes a reproducible study with a defensible contribution. Verify current indexing and scope at submission time.
- **IET Image Processing:** Its scope includes image/video processing, analysis, implementations, and security applications. The supplied review notes that its publisher lists SCIE and Scopus indexing. The current draft is still below the evidence level it would need.
- **IEEE Access:** A broad applied-engineering venue, but it still requires technically sound, fully described experiments and a clear advance. It is fully open access and charges an article processing charge (APC); check the current fee before choosing it.
- **Pattern Recognition Letters (Elsevier):** Consider only if the work becomes a concise, technically solid study with a distinct finding. A routine “backbone plus attention” comparison may be a weak fit; the journal describes itself as publishing concise articles of broad interest in pattern recognition.
- **IEEE ICIP:** A conference option if the technical contribution and experimental evidence are substantially strengthened. The present draft does not meet that bar. Topic fit is not a substitute for novelty.

Do not submit this version to CVPR, ICCV, or ACM Multimedia. Those venues expect a stronger methodological contribution, rigorous comparisons, and broader evidence than the draft currently provides.

## Phase 2 — Technical and structural gaps

### Abstract and introduction

- The abstract is transparent about missing results, but that also makes it unsuitable as an empirical-paper abstract. It should report the experimental setting, the main measured results, and the limits of those results.
- The research problem is understandable, but the research gap remains broad. Saying that cross-dataset generalization is difficult does not explain what existing methods fail to do or what this study will establish.
- The contribution bullets currently describe a pipeline and an evaluation plan. They do not yet state a finding or a novel method.
- Sharpen the comparison with recent deepfake-detection work. Explain what the paper adds beyond a matched XceptionNet/CBAM ablation and a two-dataset evaluation.
- Support claims such as “subtle manipulation traces may be concentrated” in specific facial areas with sources, or phrase them as motivation rather than as an established universal property.

### Method and reproducibility

The manuscript includes useful equations for preprocessing, CBAM, binary cross-entropy, frame-score aggregation, and Grad-CAM. Equations alone do not make an experiment reproducible when the actual settings are missing.

Specify at least the following:

- The exact XceptionNet variant, pretrained checkpoint and its source, input resolution, classifier head, and CBAM insertion point or points.
- The face detector, alignment method, crop expansion, face-selection rule for videos with multiple faces, and handling of frames with no detected face.
- The frame-sampling rate or selection policy, maximum frames per video, video-decoder settings, and treatment of variable frame counts.
- Pixel-normalization values; augmentation probabilities and ranges; optimizer; learning-rate schedule; batch size; number of epochs; class weighting; random seeds; and checkpoint-selection rule.
- The training-loss implementation and whether frame predictions are aggregated from logits or probabilities.
- The threshold-selection procedure, using validation data only. Do not use the test set to choose a threshold.
- Parameter count, FLOPs or another compute measure, inference latency, hardware, and memory use if efficiency or deployment is part of the contribution.
- Reproducible pseudocode or an algorithm connecting video decoding, face processing, frame inference, aggregation, and output generation.

There is also a mismatch between the carefully caveated prose and the figure: the figure presents a definite end-to-end pipeline, while the text says important implementation choices and application behavior remain unverified. Label the diagram as the implemented system only if it matches the code and has actually been run.

### Dataset, splits, baselines, and evaluation

This is the largest technical gap.

- Report dataset versions, compression settings, manipulation categories, sample counts, filtering, label mapping, and split counts.
- The paper warns about leakage but does not show that leakage was prevented. Split by source video before extracting frames, keep related original and manipulated videos together, explain identity handling, and describe how dataset overlap is ruled out.
- “Train on FaceForensics++, test on Celeb-DF” is insufficient detail. State the exact FaceForensics++ subset and compression level, and the Celeb-DF version and partition.
- Include an **in-domain test set** and a clearly separated **cross-dataset test**. Do not tune on Celeb-DF if it is presented as a held-out generalization test.
- A no-CBAM XceptionNet control is necessary but insufficient. Include credible detector baselines under the same data and preprocessing protocol. A simple comparison against MesoNet and XceptionNet alone would be dated and weak.
- Consider a controlled evaluation across multiple manipulation types or a broader benchmark. DF40 covers 40 techniques and discusses limitations of narrower benchmark protocols; DeepfakeBench provides a unified evaluation framework.
- Report video-level metrics with confidence intervals and multiple training seeds, including variation across runs. Add paired analysis for model comparisons where appropriate.
- Report ROC-AUC from continuous scores. State the decision threshold and how it was selected. Include per-class precision and recall, confusion matrices, and false-positive/false-negative analysis.
- Define compression and reduced resolution numerically: codec, bitrate or quality setting, resolution, and where transformations occur in the pipeline.
- Add ablations that isolate the effect of CBAM placement, aggregation rule, frame count, and potentially face preprocessing. Without these, a measured gain cannot be attributed clearly.
- The paper currently has no result table. Table I is only a confusion-matrix schematic.

The supplied review also notes that the literature makes a narrow evaluation especially risky: DF40 is a NeurIPS 2024 benchmark with 40 manipulation techniques; Deepfake-Eval-2024 reports a real-world benchmark collected from media circulated in 2024; and a 2026 WACV paper evaluates cross-benchmark generalization across 14 benchmarks. A two-dataset protocol using older benchmarks alone is therefore a weak basis for broad claims.

### Limitations, ethics, and deployment

- The limitations section is a good start and avoids presenting missing results as real. Keep that candor.
- Add an explicit ethics and responsible-use discussion covering dataset consent and license, privacy and biometric implications, demographic representation, false accusations and false reassurance, and limits on using scores in consequential decisions.
- State whether videos are uploaded to a server, stored, logged, or deleted; who can access them; and whether the demo is local or deployed.
- Describe Grad-CAM cautiously. A heatmap is not proof of a manipulation artifact and should not be presented as forensic evidence.
- Add data/code availability, conflict-of-interest, and funding statements where applicable, plus an AI-use disclosure if the target venue requires one. Check the venue's current policy.

## Phase 3 — Literature and reference audit

### Literature update

The seven references are mostly foundational papers from 2016–2020. That is acceptable for foundational concepts, but it is not sufficient for a 2026 literature review.

Add and discuss work relevant to the actual claims:

- **DeepfakeBench** (NeurIPS 2023 Datasets and Benchmarks): standardized data handling, detectors, and evaluation protocols.
- **DF40: Toward Next-Generation Deepfake Detection** (NeurIPS 2024 Datasets and Benchmarks): broad manipulation diversity and evaluation protocols.
- **Deepfake-Eval-2024** (2025 preprint): an in-the-wild benchmark of contemporary video, audio, and image deepfakes. Treat it as a preprint unless a peer-reviewed version is verified.
- **Deepfake Detection that Generalizes Across Benchmarks** (WACV 2026): particularly relevant to the paper's generalization motivation.
- Recent method baselines, with an explanation of why each is comparable. Do not merely append citations; use the literature to define the gap, select baselines, and delimit claims.

### Claims and references

- The draft makes no numerical performance claims, so there are no benchmark numbers to cross-check. Do not add numbers until each can be traced to a specific protocol and source.
- The supplied review found no obvious bibliographic inconsistency among the seven listed references from the PDF text. However, the references omit DOIs and complete venue metadata in places. Check each reference against the publisher or proceedings record and format them consistently for the target venue.
- Cite dataset versions and licenses in the experimental section, not only the dataset papers.
- “Attention-Based” in the title may suggest methodological novelty. If CBAM is simply inserted into a known backbone, make the title and claims accurately reflect an empirical evaluation unless a genuinely new method is added.

## Phase 4 — Similarity report and passage remediation

### What the supplied report shows

The PDF reports **2% similarity**, **98% original content**, and **one source found**. The visible source snippet is a web result describing Celeb-DF. The PDF does not show a useful match-by-match breakdown, a per-source percentage, or highlighted manuscript passages. Most of its 20 pages appear to be printed DupliChecker website content rather than a detailed similarity report.

Therefore:

- The displayed 2% is low as a screening signal, but it is not a publisher decision.
- The report cannot establish that every match is harmless or identify the exact extent of overlap with the single source.
- There is no universal “under 15% overall / under 1–2% per source” rule that reliably predicts acceptance across IEEE, Springer, and Elsevier. Editors examine matched text and its context. Elsevier explicitly notes that a similarity score is not itself a plagiarism finding and must be interpreted by an editor.
- IEEE and Elsevier screen submissions and prohibit unattributed use of another author's words, ideas, results, or methods.

### Candidate wording to review

Because the report hides its highlighted manuscript passage, the match cannot be identified with certainty. The likely candidate is the sentence in the related-work section describing Celeb-DF as a higher-quality dataset. A possible rewrite, with the dataset paper cited, is:

> Celeb-DF provides a separate benchmark of synthesized celebrity videos and is used here to examine performance under a distribution different from the training data [2].

Use that sentence only if it accurately describes the actual protocol. Keep the citation: paraphrasing does not remove the need to credit the dataset source. Do not use paraphrasing to disguise copied text.

For a proper audit, obtain a report that exposes the matched passage, source URL or publication, and per-source overlap. Compare each substantive match with the original source, then quote or paraphrase with attribution as appropriate.

## Phase 5 — Prioritized revision checklist

### Critical — must fix before submission

1. **Run the experiments.** At minimum, complete the in-domain test, matched no-CBAM ablation, cross-dataset test, and stated robustness tests.
2. **Freeze and document the protocol before evaluating.** Define data versions, splits, preprocessing, training configuration, threshold selection, and aggregation.
3. **Demonstrate leakage control.** Split videos before frame extraction and document how related videos and identities are handled.
4. **Add credible baselines and results.** Use consistent data and evaluation settings; include video-level metrics, confidence intervals, and multiple seeds.
5. **Reframe the contribution.** Do not claim novelty from combining existing components. State a specific, testable contribution supported by results, or position the paper honestly as a controlled empirical study.
6. **Rewrite the abstract, results, and conclusion after the experiments.** Replace planned work with measured evidence. Until then, do not submit the work as a completed research article.

### High-value improvements

1. Update related work through 2026 and use it to justify the research gap, baselines, and dataset choices.
2. Add ablations for CBAM placement, frame count, aggregation, and preprocessing.
3. Report compute cost, inference latency, and failure cases if application or deployment claims remain in scope.
4. Add a full ethics, privacy, data-governance, and limitations discussion.
5. Release code, configuration files, split manifests where licensing permits, and model weights or checkpoints.
6. Align the figure and application description with the software that has actually been implemented and tested.

### Minor polish

1. Standardize reference formatting and add verified DOI or proceedings metadata where required.
2. Define all symbols consistently and ensure the equations match the actual implementation.
3. Use one consistent name for the model and its variants throughout.
4. Check the target venue's template only after selecting a venue; formatting cannot compensate for missing experiments.

## Bottom line

The honest next milestone is not camera-ready formatting. It is a reproducible experimental result.
