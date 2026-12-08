# EXPMETA-ADR-017: Develop within GA4GH, then Co-own with GSC

**Date:** 2026-11-02 | **Status:** Accepted

**Description:** ExpMeta is developed and owned within GA4GH; once finalised it goes to the Genomic Standards Consortium as a joint GA4GH/GSC product that keeps its GA4GH provenance.
**Deciders:** David Bujold, Peter Woollard, Charlie Barclay
**Keywords:** governance, ownership, GSC, MIxS
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v2 and later (data model / dictionary)

---

## Context

INSDC prefers to adopt standards owned by others. GSC (MIxS) is where archives and environmental communities look for checklists, and a GSC route would support a publication.

**The Problem:**
- Who owns the formal model: GA4GH or GSC?

**Alternatives Considered:**

1. **Develop within GSC**
   - ✅ Direct MIxS integration
   - ❌ Peter would have to drive it alone; loses GA4GH traction
2. **GA4GH only**
   - ✅ Simple
   - ❌ Misses GSC and archive adoption
3. **GA4GH-owned, then joint GA4GH/GSC product (chosen)**
   - ✅ Pattern that worked for FAIRe and MInAS
   - ✅ Keeps GA4GH provenance

---

## Decision

ExpMeta is developed and owned within GA4GH. Once finalised, it goes to GSC as a joint GA4GH/GSC product, keeping its GA4GH provenance (aliases where needed).

**Key Points:**
- GSC submission is on hold until the LinkML Core is ready; target a MIxS minor release (7.1 or later).

---

## Consequences

### Positive

✅ Wider adoption through archives  

### Negative

❌ Two governance bodies to coordinate later  

### Risks & Mitigations

**Risk:** Divergence between GA4GH and GSC versions.  
- **Mitigation:** Single LinkML source; agree joint-ownership terms with GSC (issue #46).

---

## References

- **Related ADRs:** EXPMETA-ADR-015
- **Examples:** issue #46

---

## Notes

Back-filled from decision 1 of the 2 Nov 2026 meeting. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
