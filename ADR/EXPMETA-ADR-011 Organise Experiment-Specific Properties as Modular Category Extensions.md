# EXPMETA-ADR-011: Organise Experiment-Specific Properties as Modular Category Extensions

**Date:** 2024-08-16 | **Status:** Accepted

**Description:** Properties specific to an experiment type go into broad category extensions on top of Core (e.g. targeted sequencing, single-cell, long-read), not into Core.
**Deciders:** David Bujold, Peter Woollard (co-leads), with the Experiments Metadata group
**Keywords:** extensions, categories, modularity
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v2 and later (data model / dictionary)

---

## Context

Many assays need properties that don't apply to all sequencing. The group tried narrow categories (metabarcoding, DNA barcoding, spatial transcriptomics) and found they duplicated each other.

**The Problem:**
- How to add assay-specific properties without bloating Core.

**Alternatives Considered:**

1. **Add everything to Core**
   - ✅ One list
   - ❌ Most fields irrelevant to most experiments
2. **Many narrow categories**
   - ✅ Precise
   - ❌ Duplication; hard to staff
3. **Few broad, modular categories (chosen)**
   - ✅ Reuse across assays; overlaps are expected

---

## Decision

Experiment-specific properties live in broad category extensions that sit on top of Core.

**Key Points:**
- "Exome sequencing" renamed "Targeted sequencing" and `library_selection` moved from Core into it (4 Mar 2023); metabarcoding is a form of targeted sequencing (4 Aug 2024).
- Genotyping removed (sequencing only) and Genomic folded into Core (29 May 2024).
- Epigenomics, spatial transcriptomics, metatranscriptomics and viral RNA genome removed as categories until specific properties are identified (16 Aug 2024).
- Categories overlap and a record may use several (Nov 2025, Apr 2026).

---

## Consequences

### Positive

✅ Core stays small and stable  

### Negative

❌ How modules attach to Core is not yet defined  

### Risks & Mitigations

**Risk:** A category that makes a Core field required forces a major release.  
- **Mitigation:** Design the extension mechanism with the rule that no category changes Core (issue N20).

---

## References

- **Related ADRs:** EXPMETA-ADR-012
- **Examples:** issue #25

---

## Notes

Back-filled from the Working Document past decisions (4 Mar 2023 to 16 Aug 2024) and the Nov 2025 leads meeting. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
