# EXPMETA-ADR-001: Limit Scope to Library Preparation and Instrument Run

**Date:** 2023-07-04 | **Status:** Accepted

**Description:** ExpMeta covers only how a sequencing library is prepared and run on an instrument; clinical data, sample descriptors and downstream analysis are out of scope.
**Deciders:** David Bujold, Peter Woollard (co-leads), with the Experiments Metadata group
**Keywords:** scope, non-goals, sequencing
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v1 (data model / dictionary)

---

## Context

The word "metadata" covers anything that describes data. Other GA4GH products already describe participants (Phenopackets), samples (Beacon biosamples) and consent (DUO). Without a narrow scope the group would duplicate them and never reach consensus.

**The Problem:**
- Researchers who download CRAM or VCF files get little information on the experiment that produced them.
- The group needed a boundary that avoided overlap with other GA4GH Work Streams.

**Alternatives Considered:**

1. **Describe the whole study: participants, samples, experiment and analysis**
   - ✅ Single checklist for users
   - ❌ Duplicates Clin/Pheno and Beacon work
   - ❌ Too large to agree
2. **Experiment plus processing and analysis provenance**
   - ✅ Useful for reanalysis
   - ❌ Overlaps workflow and provenance standards
   - ❌ Pushes scope past the instrument
3. **Library preparation and instrument run only (chosen)**
   - ✅ Small, distinct scope no other GA4GH product covers
   - ✅ Fits with other products by reference (identifiers)

---

## Decision

ExpMeta specifies the minimum information needed to characterise a genomic experiment: the preparation of biological samples into libraries and the instrument run that sequences them. Its scope ends when the instrument finishes producing raw results.

**Key Points:**
- In scope: library preparation, instrument run and the identifiers that link them to samples and files.
- Out of scope, and staying so: clinical data, biological sample descriptors, downstream data processing and analysis.
- The first phase covers high-throughput sequencing instruments that generate reads (e.g. WGS, RNA-Seq, Methyl-Seq). Arrays, proteomics, metabolomics and QC metrics may be considered later.

---

## Consequences

### Positive

✅ Clear boundary with Beacon, Phenopackets and Clin/Pheno products  
✅ A short core list that the group could agree  

### Negative

❌ Pathogen and wastewater communities asked for analysis and pipeline context that the checklist doesn't give (Feb 2026)  

### Risks & Mitigations

**Risk:** Category extensions (e.g. long-read) pull in run and QC metrics.  
- **Mitigation:** Decide QC scope explicitly (issue on QC scope) and record it as a new ADR.

---

## References

- **Full Policy:** [Experiments Metadata Scope Statement](https://www.ga4gh.org/document/experiments-metadata-standards-scope-statement/); README "Scope"
- **Related ADRs:** EXPMETA-ADR-003, EXPMETA-ADR-011

---

## Notes

Back-filled from the Scope Statement, the README and the 4 Jul 2023 Driver Project scoping meeting, where the group confirmed it would keep scope small and leave biosample annotation to other Work Streams. The "instrument finishes producing raw results" boundary was restated in the 4 Aug 2025 meeting. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
