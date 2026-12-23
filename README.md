# The Coordinates of Thought — Philosophical Knowledge System Evaluation

**G05 · COT Global Philosophy Research Software Series · December 2026**

Audit and reproduce descriptive coverage, metric arithmetic, synthetic integrity control results and evidence-admission sensitivity from the D16 benchmark.

Audits published D16 metric arithmetic with a defined rounding tolerance, structural-gate assessment consistency, scenario partition arithmetic, control result flags, coordinate coverage counts and omitted dimensions. It does not rerun D12 graph construction, infer global completeness, rank traditions, or certify accuracy. D16 has 66 metrics, 16 gates, 12 synthetic control records, 4 sensitivity scenarios and 9 explicitly unmeasured dimensions.

## Dataset catalogue and provenance

| ID | Canonical research dataset | Tables | Figshare DOI | Hugging Face |
|---|---|---:|---|---|
| D16 | Philosophical Knowledge System Coverage and Quality Benchmark - 66 Metrics, 131 Coordinates and Evidence-Sensitive Graph Analysis | 16 | [DOI](https://doi.org/10.6084/m9.figshare.35479297) | [Dataset card](https://huggingface.co/datasets/CoordinatesOfThought/D16-Philosophy-Knowledge-Quality-Benchmark) |


The manifest identifies the exact Hugging Face revisions and SHA-256 of the retained CSV and Parquet representations. CSV headers and record counts are validated before analysis. The original Figshare releases remain the canonical citable datasets.

## Reproduce locally

Python 3.10+ (standard library only). Start from this repository; obtain the public CSV files from the corresponding Hugging Face repository at the commit specified in `manifest.json`, or use the verified download command in [G01](https://github.com/SyedRaheelShahzad/COT-Global-Philosophy-Research-Datasets). Save the files in `data/DXX/` (or a single dataset folder accepted by the scripts). Do not commit downloaded data or private working files.

Relevant public tables:

- D16: metric_register.csv, coordinate_coverage.csv, evidence_admission_sensitivity.csv, evidence_status_profile.csv, method_references.csv, node_type_profile.csv, not_measured.csv, predicate_integrity.csv, research_paper_lineage.csv, review_queue.csv, root_coverage.csv, series_dataset_lineage.csv, source_fixity_manifest.csv, synthetic_integrity_controls.csv, uncertainty_breakdowns.csv, wxr_identity_concordance.csv

```bash
python quality.py --root data
```

Run `python selftest.py --root data` against the required, checksum-matching public CSV tables. Read `METHOD.md` and `VALIDATION.json` for exact scope and the offline checks run against the prepared public-release files. Examples are not a substitute for philosophical source study.

## Research ecosystem

- **Author and research project founder:** [Syed Raheel Shahzad](https://syedraheelshahzad.com/)
- **Author identity:** [ORCID 0009-0001-7323-1577](https://orcid.org/0009-0001-7323-1577); ISNI 0000 0005 3022 8433
- **Official platform:** [The Coordinates of Thought](https://coordinatesofthought.com/)
- **Author profile:** [COT author page](https://coordinatesofthought.com/author/syedraheelshahzad/)
- **Book:** [The Coordinates of Thought — Philosophy: Every Question, Answer, Thinker and Tradition](https://coordinatesofthought.com/book/the-coordinates-of-thought/)
- **Research papers:** [Author's publication archive](https://syedraheelshahzad.com/publications/papers/)
- **Data mirrors:** [Coordinates of Thought on Hugging Face](https://huggingface.co/CoordinatesOfThought/datasets)

## Citation and limits

Cite the relevant original Figshare data deposit using its canonical DOI and the research paper(s) it actually draws on; cite this software repository separately by URL and commit or release when used. No new dataset DOI has been minted for this code. For general methodology see [Mapping Philosophical Disagreement](https://doi.org/10.5281/zenodo.23721230) and [Can a Map of Philosophy Be Tested?](https://doi.org/10.5281/zenodo.24069188). The underlying data are a curated frozen snapshot, not a live mirror of the entire COT website. AI-assisted code preparation and structural validation; no independent academic peer review is claimed. No raw website export, book manuscript, full private development repository, personal member data or unlicensed third-party content is included. The website remains the official source for complete philosophical treatments.

## Rights, corrections and contributions

Software in this repository is released under the MIT License; documentation is CC BY 4.0 unless identified otherwise. Source datasets retain their original deposit license and scope; the repository does not grant rights over third-party texts or the complete original book. Report reproducible errors through GitHub Issues with the dataset ID, commit, table, record identifier and evidence, without posting confidential or unpublished records. Corrections are not automatic scholarly endorsement. No endorsement, ranking or institutional affiliation is implied.

