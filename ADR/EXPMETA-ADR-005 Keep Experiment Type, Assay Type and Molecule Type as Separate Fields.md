# EXPMETA-ADR-005: Keep Experiment Type, Assay Type and Molecule Type as Separate Fields

**Date:** 2025-09-16 | **Status:** Accepted

**Description:** experiment_type, assay_type and molecule_type stay separate fields in v1, so that users of free text or controlled vocabularies can filter at each level.
**Deciders:** David Bujold, Peter Woollard
**Keywords:** dictionary, core, assay
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v1 (data model / dictionary)

---

## Context

Reviewers (issues #5, #14) noted that `assay_type` is a specialisation of `experiment_type`, and that with ontology terms one can be inferred from the other.

**The Problem:**
- Should v1 merge these fields?

**Alternatives Considered:**

1. **Merge experiment type into assay type**
   - ✅ Fewer fields
   - ❌ Users without ontology terms lose the broad level
2. **Keep all three separate (chosen)**
   - ✅ Filtering at broad and fine levels with free text or controlled vocabularies
   - ✅ Molecule can't always be inferred from the assay (e.g. total RNA vs polyA RNA)

---

## Decision

v1 keeps `experiment type`, `assay type` and `molecule type` as separate Core fields.

**Key Points:**
- `molecule type` stays separate because the assay doesn't always imply the molecule.
- `experiment type` stays because many implementers use free text or controlled vocabularies, not ontology hierarchies.

---

## Consequences

### Positive

✅ Works for implementers without ontologies  

### Negative

❌ Some redundancy when ontology terms are used; RDA FAIRification WG may drop experiment type  

### Risks & Mitigations

**Risk:** Issue #14 asks to revisit this in v2.  
- **Mitigation:** A merge would be breaking for adopters; decide with the release-route issue and supersede this ADR if it changes.

---

## References

- **Examples:** issues #5, #14

---

## Notes

Back-filled from David Bujold's response on issue #5 (16 Sep 2025). Issue #14 remains open. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
