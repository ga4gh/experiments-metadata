# EXPMETA-ADR-003: Keep Properties at Discovery-Level Detail

**Date:** 2025-09-08 | **Status:** Accepted

**Description:** ExpMeta captures what is needed to find and understand an experiment, not validation-level detail such as reagent lot numbers.
**Deciders:** David Bujold, Peter Woollard (co-leads), with the Experiments Metadata group
**Keywords:** scope, granularity, discovery
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v1 (data model / dictionary)

---

## Context

Contributors proposed detailed fields (antibody lots, PCR primers, extraction kits). Each is useful to someone, but a long list makes the checklist harder to adopt.

**The Problem:**
- The group needed a test for whether a proposed property belongs in the checklist.

**Alternatives Considered:**

1. **Capture full protocol detail**
   - ✅ Complete record
   - ❌ Hard to adopt; overlaps repository-specific checklists
2. **Discovery-level detail, with free-text fields for context (chosen)**
   - ✅ Short list focused on search and reuse
   - ✅ Free text keeps room for detail

---

## Decision

A property belongs in ExpMeta if it helps users find an experiment or understand its results. Validation-level detail (e.g. antibody lot numbers) is out of scope.

**Key Points:**
- Each property is marked "Is it for discovery?" (added 16 Aug 2024).
- Free-text fields (`design description`, `library description`, `instrument metadata`) are kept but marked "not for discovery" (issue #4).
- Decisions are guided by real user needs rather than theoretical possibilities.

---

## Consequences

### Positive

✅ Simple v1 that reached consensus  

### Negative

❌ Some community requests (pathogen pipelines, primer sequences) are left to extensions or other standards  

### Risks & Mitigations

**Risk:** Category extensions grow back towards protocol detail.  
- **Mitigation:** Apply this test in each extension review; see the QC scope issue.

---

## References

- **Related ADRs:** EXPMETA-ADR-001
- **Examples:** issue #4

---

## Notes

Back-filled from the Working Document past decisions (16 Aug 2024) and the 8 Sep 2025 meeting consensus to stick to discovery scope. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
