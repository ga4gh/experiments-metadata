# EXPMETA-ADR-006: Merge Instrument Platform and Model into a Single Instrument Field

**Date:** 2024-12-02 | **Status:** Accepted

**Description:** instrument_platform and instrument_model are merged into one instrument field; users give the most specific term they have, or the maker if the model is unknown.
**Deciders:** David Bujold, Peter Woollard (co-leads), with the Experiments Metadata group
**Keywords:** dictionary, instrument, ontology
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v1 (data model / dictionary)

---

## Context

Platform and model are conceptually different, but legacy data often lacks the model, and ontologies organise instruments hierarchically (maker > model).

**The Problem:**
- Two fields meant one was often empty or inconsistent with the other.

**Alternatives Considered:**

1. **Keep two fields**
   - ✅ Matches INSDC
   - ❌ Redundant with a hierarchical ontology
   - ❌ Legacy data leaves model empty
2. **Single field, most specific term (chosen)**
   - ✅ One ontology term carries maker and model

---

## Decision

Core has one `instrument` field. Its description asks users to be as specific as possible (e.g. "Illumina NovaSeq X" rather than "Illumina"), and to give the ontology term for the maker if the model is unknown.

**Key Points:**
- Applies to Core v1.
- `instrument metadata` (free text) was added in Nov 2024 for run parameters that have no other home.

---

## Consequences

### Positive

✅ Simpler; aligned with ontology hierarchies  

### Negative

❌ Mapping back to INSDC's two fields needs the ontology hierarchy  

### Risks & Mitigations

None recorded.

---

## References

- **Related ADRs:** EXPMETA-ADR-007

---

## Notes

Back-filled from the 2 Dec 2024 meeting decision and the Working Document past decisions. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
