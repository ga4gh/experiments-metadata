# EXPMETA-ADR-004: Rename Core Fields for Clarity Outside INSDC

**Date:** 2024-08-16 | **Status:** Accepted

**Description:** INSDC-derived core fields are renamed: library_strategy becomes assay_type and library_source becomes molecule_type; duplicated and out-of-scope fields are removed.
**Deciders:** David Bujold, Peter Woollard (co-leads), with the Experiments Metadata group (after the GSC Hackathon)
**Keywords:** dictionary, naming, core
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v1 (data model / dictionary)

---

## Context

The Core list started from the ENA experiment checklist, whose INSDC names (`library_strategy`, `library_source`) confuse users outside the archives.

**The Problem:**
- Field names needed to be understandable to non-archive users while staying mappable to INSDC.

**Alternatives Considered:**

1. **Keep INSDC names**
   - ✅ Direct match to SRA XML
   - ❌ Hard to understand for other communities
2. **Rename, and keep the mapping to INSDC (chosen)**
   - ✅ Clearer names
   - ✅ Mapping table keeps INSDC alignment

---

## Decision

Core field names describe the concept rather than the INSDC structure.

**Key Points:**
- `library_strategy` → `assay_type`; `library_source` → `molecule_type`.
- Removed `experiment_type_ontology_id` (duplicates `experiment_type`) and `experiment_category` (categories come later).
- Moved `study_id` and `sample_accession` out of Core (they don't describe the experiment).
- `instrument_model` made mandatory (later merged, EXPMETA-ADR-006).

---

## Consequences

### Positive

✅ Easier for non-archive users  

### Negative

❌ Adopters using INSDC terms need the mapping (mappings/INSDC_ENA.md)  

### Risks & Mitigations

None recorded.

---

## References

- **Related ADRs:** EXPMETA-ADR-005, EXPMETA-ADR-006
- **Examples:** mappings/INSDC_ENA.md

---

## Notes

Back-filled from the Working Document past decisions of 16 Aug 2024, compiled after the GSC Hackathon. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
