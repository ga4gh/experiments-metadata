# EXPMETA-ADR-013: Use Semantic Versioning with Core at Trial Use

**Date:** 2025-11-03 | **Status:** Accepted

**Description:** ExpMeta follows semantic versioning and GA4GH feature maturity levels; v1.0.0 has one feature, the Core checklist, at Trial Use.
**Deciders:** David Bujold, Peter Woollard (co-leads), with the Experiments Metadata group
**Keywords:** versioning, maturity-model
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v1 (data model / dictionary)

---

## Context

GA4GH-REC-04 requires semantic versioning and maturity labels per feature.

**The Problem:**
- Set the version and maturity of the first approved release.

**Alternatives Considered:**

1. **Mark Core Normative**
   - ✅ Signals stability
   - ❌ Too early: few independent implementations
2. **Core at Trial Use (chosen)**
   - ✅ Allows change with implementer input

---

## Decision

ExpMeta uses MAJOR.MINOR.PATCH versioning. The first approved release is v1.0.0, with the Core checklist at Trial Use.

**Key Points:**
- v1.0.0 was approved under PDAP v2 (product register release date 29 Oct 2025; announced to the group on 3 Nov 2025; GitHub release 1 Dec 2025).
- The Identifiers list's maturity is not yet stated.

---

## Consequences

### Positive

✅ Room to change Core in minor releases (PDAP v3 §6.2 allows breaking changes to Trial Use features)  

### Negative

❌ None recorded

### Risks & Mitigations

**Risk:** Identifiers has no maturity label.  
- **Mitigation:** Annotate maturity per feature (issue N11).

---

## References

- **Full Policy:** [GA4GH-REC-04 Technical Specification Development](https://www.ga4gh.org/document/tasc-technical-specification-development/)
- **Related ADRs:** EXPMETA-ADR-018

---

## Notes

Back-filled from the README "GA4GH Product Maturity Level" section and the v1.0.0 release. Confirm the approval date to cite with GA4GH staff. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
