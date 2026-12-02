# Digital Public Goods Self-Assessment

This checklist reviews Akim AI against the [Digital Public Goods Standard](https://www.digitalpublicgoods.net/standard).

| Indicator | Current evidence and next steps |
| --- | --- |
| SDG relevance | Akim AI aims to support SDG 11 by helping city teams identify recurring urban problems and SDG 16.6 by making prioritization easier to explain. A pilot could measure these benefits. |
| Open licensing | The repository uses the [Apache 2.0 license](../LICENSE). Document usage and redistribution terms for any future datasets and third-party assets. |
| Clear ownership | The repository is maintained under DamirSmetov. Record copyright ownership and relevant third-party attribution in the repository. |
| Platform independence | The sample pipeline uses Python and JSONL. Document a reproducible local setup for the integrated prototype. |
| Documentation | The [README](../README.md) and [architecture overview](architecture/overview.md) explain the design. Add tested setup instructions and a demo walkthrough as the prototype develops. |
| Non-PII data extraction | The demo uses synthetic records. Before sharing results based on real reports, define and test an export that excludes personally identifiable information. |
| Privacy and applicable laws | The [privacy policy](privacy-policy.md) describes intended safeguards. Review source permissions, access rules, and data retention before collecting real reports. |
| Standards and best practices | The repository documents [contribution](../CONTRIBUTING.md) and [security](../SECURITY.md) practices. Document the report schema and verify automated checks for the integrated prototype. |
| Do no harm | Keep rankings advisory and send uncertain classifications for human review. Evaluate classification errors and coverage across districts before a real-data pilot. |