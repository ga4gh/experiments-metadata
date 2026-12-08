# EXPMETA-ADR-008: Recommend Ontology Terms but Accept Controlled Vocabularies

**Date:** 2025-09-18 | **Status:** Accepted

**Description:** Ontology terms are recommended, not mandatory; a controlled vocabulary, including NOT_APPLICABLE, is accepted, and mandatory fields accept missing or not applicable.
**Deciders:** David Bujold, Peter Woollard
**Keywords:** ontology, controlled-vocabulary, requirement-levels
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v1 (data model / dictionary)

---

## Context

Reviewers asked for stricter ontology use (issues #12, #21, #22) while others, including HCA, warned that strict ontology requirements hinder compliance.

**The Problem:**
- How strict should value requirements be in a checklist meant for broad adoption?

**Alternatives Considered:**

1. **Mandatory ontology terms**
   - ✅ Machine-actionable values
   - ❌ Hinders adoption; many implementers use free text
2. **Ontology recommended; controlled vocabulary accepted (chosen)**
   - ✅ Pragmatic for adopters
   - ✅ Still points to the preferred terms

---

## Decision

ExpMeta recommends ontology terms (OBI, SO, GENEPIO) for coded fields and gives a controlled vocabulary as an alternative. `library layout` accepts SINGLE, PAIRED or NOT_APPLICABLE.

**Key Points:**
- "Missing" and "not applicable" are accepted for mandatory fields (issue #6).
- CURIE or URI format is deferred to TASC guidance (issue #22).

---

## Consequences

### Positive

✅ Lower adoption barrier  

### Negative

❌ Values are less consistent across implementers  

### Risks & Mitigations

**Risk:** Recommended subsets aren't machine-checkable.  
- **Mitigation:** Express them as LinkML dynamic enums with warnings, not errors (issue N15).

---

## References

- **Related ADRs:** EXPMETA-ADR-002, EXPMETA-ADR-007
- **Examples:** issues #6, #15, #21, #22

---

## Notes

Back-filled from responses on issues #6 (16 Sep 2025) and #15 (18 Sep 2025), and HCA feedback in 2025. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
