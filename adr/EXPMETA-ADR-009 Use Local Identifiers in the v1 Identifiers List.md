# EXPMETA-ADR-009: Use Local Identifiers in the v1 Identifiers List

**Date:** 2025-09-23 | **Status:** Accepted

**Description:** The v1 Identifiers list uses local identifiers (sample_id, library_id, template_id); archive accessions and global identifiers are left for a later version.
**Deciders:** David Bujold, Peter Woollard
**Keywords:** identifiers, FAIR
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v1 (data model / dictionary)

---

## Context

Reviewers asked for globally unique accessions (FAIR F1) and external-ID fields (issues #3, #8, #11). The group's focus was findability within a resource, and accession formats differ across archives.

**The Problem:**
- Which identifiers should v1 specify, and in what form?

**Alternatives Considered:**

1. **Require archive accessions**
   - ✅ Globally unique
   - ❌ Not available before deposition; formats vary
2. **Local identifiers now; accessions later (chosen)**
   - ✅ Usable by any resource
   - ✅ Complementary to later accession fields

---

## Decision

The v1 Identifiers list describes local identifiers that link an experiment to its sample, library and template.

**Key Points:**
- `library_id` (renamed from `library_name`, moved from Core) is mandatory (Nov to Dec 2024).
- `biosample_id` / `sample_accession` renamed `sample_id`; `checklist_id` renamed `template_id`; `experiment_name` and checklist name, group and version fields removed (Nov 2024).
- Mention of accession numbers removed from definitions (Sep 2025).

---

## Consequences

### Positive

✅ Simple and applicable before deposition  

### Negative

❌ Not globally unique; cross-resource linking needs more work  

### Risks & Mitigations

**Risk:** Gaps for pooled samples and sequencing runs (HCA feedback, issue #1, June 2026).  
- **Mitigation:** Revisit in v2 with the identifiers alignment issue (N14).

---

## References

- **Examples:** issues #1, #3, #8, #11

---

## Notes

Back-filled from the 4 Nov and 2 Dec 2024 decisions and responses on issue #3 (18 and 23 Sep 2025). Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
