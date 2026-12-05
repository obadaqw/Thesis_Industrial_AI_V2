# Response to Supervisors' Review

**Thesis:** Explainable AI for Quality Control and Root-Cause Analysis in Injection Molding Machines
**Student:** Obadah AlQawasema
**To:** Dr. Hussain Amro (supervisor), Dr. Ahmad Qudaimat (co-supervisor)

Thank you for the review of the long version (234 pages). The revised version
is attached. The table below takes each of your notes in turn and gives what
was done, where it is in the new PDF, and the size before and after.

**How to read the size figures.** Word counts are body text, headings and
captions (`texcount`). Page counts compare two different layouts: the long
version was single-spaced, while the revised version follows the PPU template
(1.5 line spacing, PPU margins, Times New Roman 12 pt), which adds pages. At
the long version's own layout the revised version is **172 pages**, against
234. In the template layout it is **189 pages**.

**What did not change.** No result, number, statistic, table value or claim
was changed, and no finding was softened or overstated. This includes the
circularity finding, the centroid-ablation comparison, the McNemar test and
the limitations. Every step needed to reproduce the work is still in
Chapter 3. All 99 references are kept, and every one is still cited. The
long version is preserved unchanged (repository tag `long-version-234p`).

| # | Your note | What was done | Where in the revised PDF | Before → after |
|---|---|---|---|---|
| 1 | The thesis is too long for a master's thesis. | The body was condensed throughout by removing repetition between chapters, cutting connective prose, and merging Chapters 4 and 5 (note 3). Every number and claim was checked by script against the long version. | Whole thesis; body Ch. 1–5 is pp. 1–114 | Body: **60,811 → 33,898 words (−44%)**. PDF: 234 → 189 pages in the PPU layout (172 at the old layout). Body pages: 154 → 113. |
| 2 | Ch. 3 is too long, with a lot of redundancy across Methodology, Results and Discussion. | Each repeated topic now appears once: evaluation design (§3.9 only), hyperparameter provenance (§3.4.3 only), computational cost (measured values only in Ch. 4, §4.1.2 and §4.3.5; §3.5.4 keeps the caching design), threats to validity (§4.10 only), and the circularity problem (background in Ch. 2, method in §3.6.6–3.6.7, finding and interpretation in §4.5). Rationale that repeated the literature review is now a one-line pointer to Ch. 2. Results and interpretation were moved out of Ch. 3. | Ch. 3, pp. 33–56 | Ch. 3: **15,326 → 7,484 words (−51%)**; 37 → 24 pages |
| 3 | Merge Ch. 4 (Results and Evaluation) and Ch. 5 (Discussion) into "Results and Discussion". | Merged into one chapter, Chapter 4. Each result is followed directly by its interpretation. Limitations and threats to validity form one consolidated section, followed by one short summary with an RQ-to-result table. | Ch. 4, pp. 57–103; limitations §4.10 (p. 96); summary §4.11 (p. 101) | Old Ch. 4 + Ch. 5: **26,964 → 13,359 words (−50%)**; 69 → 47 pages |
| 4 | Make the methodology concise without losing any important step. | Every algorithm parameter was kept: acceptance threshold 0.55 and its sweep values, top-5 SHAP features, step 0.02, 150 iterations, 15 neighbours, top-7 features, the [−1, 1] clip, the verifier's architecture and seed, the 2,000 LIME samples, the seeds, the 870/290/291 split, and the ten-stage reproduction pipeline. A section-by-section traceability matrix records where every old section went. A script confirmed that no number was lost from Ch. 3. | Ch. 3 (§3.6 engine, pp. 44–48; §3.8.3 reproducibility); traceability matrix in `REVISION_PLAN.md` §3 | See note 2 |
| 5 | Remove Appendix B (Hyperparameter Provenance and Deviation Analysis). | Removed. Its essential content (the final champion hyperparameter table and the five documented deviations, including the measured tree depth) was already in Ch. 3. | §3.4.3, Tables 3.6–3.7, pp. 40–41 | 1,270 words → 0 (content kept in §3.4.3) |
| 6 | Merge Appendix D (Artefact Index) and Appendix E (Selected Code Listings). Present the method as pseudocode rather than code, and refer to it from the methodology. | Merged into Appendix C, "Artefact Index and Algorithms". C.1 is the artefact index. C.2 replaces the Python listings with seven numbered algorithms (C.1–C.7): the three-tier engine, the acceptance criterion and verifier, Tier 1, Tier 2, physical bounds and recipe conversion, the centroid-ablation baseline, and the comparison harness with McNemar's test. It also has a configuration table and a table of tests encoding methodological claims. Each algorithm names its implementing file and function, and each was checked line by line against the source code. Chapter 3 refers to the matching algorithm where each step is first described. | Appendix C, pp. 136–151; Ch. 3 §3.6, §3.8.4, §3.9 | 20 → 16 pages |
| 7 | Keep the other appendices; re-letter them and fix cross-references. | Re-lettered: A → A, C → B, F → D, G → E. All cross-references are now automatic, so they cannot go stale. The content is unchanged, with two exceptions: Appendix E records, in one dated line, that this revised version was prepared under the same AI-use disclosure standard; and the eight screenshots in Appendix D now carry numbered captions and appear in the List of Figures. | App. A p. 123; B p. 129; D p. 153; E p. 161 | Unchanged in content |
| 8 | Apply the PPU graduate thesis formatting (non-joint program). | Front matter now follows the template order: title page, approval page (placeholders for the examiners), English abstract (one paragraph, 350 words), Arabic abstract, declaration, permission to use, dedication, acknowledgement, abbreviations, list of figures, list of tables, table of contents. Layout: A4, 2.5 cm margins with a 3.5 cm binding margin, Times New Roman 12 pt, 1.5 spacing with single-spaced tables, captions and references, "CHAPTER n" headings, ToC entries "CHAPTER n: Title" / "APPENDIX X: Title", header rows in the lists of figures and tables, page numbers at the bottom centre, numbered IEEE references in order of first citation. No joint-program wording. | Front matter pp. i–xxi; whole document | — |

**Items still to be completed before submission** (highlighted in yellow in the PDF):
- Title page: month and year.
- Approval page: internal and external examiners with their universities, the defence date, and the Dean's name.
- Dedication text.
- The Arabic title on the Arabic abstract page is a new translation and needs review by an Arabic reader.
- Placeholders carried over from the long version: the operating-system entry in Table 4.1, the researcher's contact e-mail in Appendix B, and the date ranges and review record in Appendix E.
