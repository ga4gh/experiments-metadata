# EXPMETA-ADR-007: Use OBI for Instruments and Experiment Types, with GENEPIO as Interim Source

**Date:** 2024-08-16 | **Status:** Accepted

**Description:** Recommend OBI terms for instrument and experiment type; where an instrument is missing, request it in GENEPIO as a fast interim source until it is added to OBI.
**Deciders:** David Bujold, Peter Woollard (co-leads), with the Experiments Metadata group; ontology work led by Charlie Barclay
**Keywords:** ontology, OBI, GENEPIO, instrument
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v1 (data model / dictionary)

---

## Context

Several ontologies list sequencing instruments (EFO, GENEPIO, OBI) and INSDC keeps a controlled list in its XSD. OBI is the most widely used by IHEC and PHA4GE, but it is slow to add terms.

**The Problem:**
- The group needed one recommended source, and a way to fill gaps quickly.

**Alternatives Considered:**

1. **EFO**
   - ✅ Aggregates many ontologies; may be more complete
   - ❌ Less cleanly structured
2. **INSDC controlled list**
   - ✅ Always current
   - ❌ Not an ontology
3. **OBI first, GENEPIO for gaps (chosen)**
   - ✅ Widely used
   - ✅ GENEPIO reacts quickly and feeds OBI

---

## Decision

For `instrument` and `experiment type`, ExpMeta recommends OBI terms. Where an instrument is missing from OBI, the group requests it in GENEPIO as a temporary measure, and then in OBI.

**Key Points:**
- Instrument models were added to GENEPIO by April 2026 (e.g. GENEPIO_0001921); the OBI PR is pending (issue #29).
- Peter Woollard is checking whether EFO is also suitable (March 2026).

---

## Consequences

### Positive

✅ Gaps filled in weeks rather than months  

### Negative

❌ Two sources to track until OBI catches up  

### Risks & Mitigations

**Risk:** Terms change ID when moving from GENEPIO to OBI.  
- **Mitigation:** Track in #29 and keep mappings.

---

## References

- **Related ADRs:** EXPMETA-ADR-006, EXPMETA-ADR-008
- **Examples:** issue #29

---

## Notes

Back-filled from the Working Document past decisions (16 Aug 2024) and the current plan noted in March 2025. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
