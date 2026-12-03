# Akim AI Roadmap

Akim AI is an analytical decision-support layer. This roadmap lists planned work; items are
not commitments and nothing below the "Done" section is implemented yet.

## Phase 1: Working baseline prototype (done, v0.1.0)
- [x] Synthetic Bronze data generator
- [x] Bronze → Silver cleaning and deduplication
- [x] Priority ranking by independent authors and distinct sources
- [x] TF-IDF + Logistic Regression classifier with confidence and human-review threshold
- [x] Streamlit dashboard, tests, CI, Dependabot, open-source governance files

## Phase 2: Usable demo
- [ ] Public hosted demo and recorded walkthrough
- [ ] Map view that works without an external basemap
- [ ] Export of Gold data (CSV/JSON)

## Phase 3: Real public data
- [ ] Connect at least one real open data source, respecting its terms of use
- [ ] Data validation and source traceability for every record
- [ ] Privacy and legal review (Kazakhstan personal-data requirements)

## Phase 4: Model validation
- [ ] Label a sample of real-world reports
- [ ] Measure precision and recall per category
- [ ] Compare the baseline with other approaches (including LLM-based)

## Phase 5: Pilot
- [ ] Pilot with civic organisations or municipal analysts
- [ ] Collect feedback and iterate

## How we will measure progress
Data validation rate, classification precision and recall, duplicate reduction,
human review rate, time to identify recurring issues.

Want to help? See [CONTRIBUTING.md](CONTRIBUTING.md).
