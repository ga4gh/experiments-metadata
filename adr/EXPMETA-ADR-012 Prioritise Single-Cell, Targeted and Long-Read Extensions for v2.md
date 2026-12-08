# EXPMETA-ADR-012: Prioritise Single-Cell, Targeted and Long-Read Extensions for v2

**Date:** 2026-11-02 | **Status:** Accepted

**Description:** v2 extensions focus on single-cell, targeted sequencing and long-read sequencing; transcriptomics, arrays and methylation stay in Backlog until someone leads them.
**Deciders:** David Bujold, Peter Woollard (co-leads), with the Experiments Metadata group
**Keywords:** roadmap, priorities, extensions
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v2 and later (data model / dictionary)

---

## Context

The group has limited capacity and many requested categories. Progress depends on community experts committing time.

**The Problem:**
- Which extensions to develop for v2.

**Alternatives Considered:**

1. **Develop all requested categories**
   - ✅ Broad coverage
   - ❌ Spreads the group too thin
2. **Three categories with available expertise (chosen)**
   - ✅ HCA, ENA/biodiversity and McGill/GenFS experts engaged

---

## Decision

v2 develops three extensions: single-cell (with HCA), targeted sequencing (led by Peter Woollard) and long-read sequencing (with McGill and GenFS). Transcriptomics, arrays and methylation stay in Backlog until v3 planning or until someone volunteers to lead.

**Key Points:**
- Agreed in the Nov 2025 leads meeting and the 2 Feb 2026 call; reconfirmed as a decision on 2 Nov 2026.
- Single-cell is the lowest-hanging fruit (14 Sep 2026).
- Methylation looks light (one or two fields) and may be revisited.

---

## Consequences

### Positive

✅ Focus; drafts of all three were ready by Dec 2026  

### Negative

❌ EGA's transcriptomics and array needs wait  

### Risks & Mitigations

**Risk:** Drafts stall between Connect meetings.  
- **Mitigation:** Hands-on session at Connect Hinxton (April 2027) and target dates on the project board.

---

## References

- **Related ADRs:** EXPMETA-ADR-011
- **Examples:** issues #38 to #42, #45

---

## Notes

Back-filled from the Nov 2025 and Jan 2026 leads meetings, the 2 Feb 2026 minutes and decision 5 of the 2 Nov 2026 meeting. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
