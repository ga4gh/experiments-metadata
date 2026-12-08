# EXPMETA-ADR-010: Keep Protocol and Description Fields as Guided Free Text

**Date:** 2024-12-02 | **Status:** Accepted

**Description:** sequencing_protocol is one mandatory string where a URL is strongly encouraged; design_description and library_description stay separate free-text fields; insert_size stays.
**Deciders:** David Bujold, Peter Woollard (co-leads), with the Experiments Metadata group
**Keywords:** dictionary, protocol, free-text
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v1 (data model / dictionary)

---

## Context

Several Core fields come from INSDC and were questioned during finalisation: whether to split protocol into URL and text, merge the two description fields, or drop insert size.

**The Problem:**
- Settle the shape of these fields before the PRC review.

**Alternatives Considered:**

1. **Separate URL and free-text protocol fields**
   - ✅ Clean URL validation
   - ❌ Two fields, one usually empty
2. **One protocol string, URL encouraged (chosen)**
   - ✅ Simple; works for legacy data

---

## Decision

`sequencing protocol` is a single mandatory string; its description strongly encourages a URL but allows free text. `design description` and `library description` remain separate, with clearer definitions. `insert size` stays.

**Key Points:**
- `sequencing protocol` made mandatory on 4 Nov 2024.
- A "Type of data expected" column was added to Core and Identifiers on 2 Dec 2024.

---

## Consequences

### Positive

✅ Fits both new and legacy data  

### Negative

❌ Protocol values can't be validated as URLs  

### Risks & Mitigations

**Risk:** The `insert size` pattern in core.md rejects multi-digit values.  
- **Mitigation:** Fix as a patch (issue N16).

---

## References

- **Related ADRs:** EXPMETA-ADR-003

---

## Notes

Back-filled from the 4 Nov and 2 Dec 2024 meeting decisions. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
