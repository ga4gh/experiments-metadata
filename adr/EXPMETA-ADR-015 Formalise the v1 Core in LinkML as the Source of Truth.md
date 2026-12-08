# EXPMETA-ADR-015: Formalise the v1 Core in LinkML as the Source of Truth

**Date:** 2026-11-02 | **Status:** Accepted

**Description:** The v1 core dictionary is formalised as a LinkML schema, including conditional-mandatory rules, and becomes the single source from which all other formats are generated.
**Deciders:** David Bujold, Peter Woollard, Charlie Barclay, with the Experiments Metadata group
**Keywords:** schema, linkml, source-of-truth, conditional-mandatory
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v2 and later (data model / dictionary)

---

## Context

Beacon/RNAget asked for a versioned schema, GSC requires LinkML for MIxS, and TASC had not mandated one schema technology.

**The Problem:**
- Choose a format for a machine-readable version of the dictionary.

**Alternatives Considered:**

1. **JSON Schema only**
   - ✅ Used by most GA4GH products; good validation
   - ❌ One output format; weaker semantics
2. **JSON-LD / schema.org**
   - ✅ Linked data; identifier validation
   - ❌ Weaker validation of required fields
3. **LinkML as source, other formats generated (chosen)**
   - ✅ Converts to JSON Schema, JSON-LD, RDF and tables
   - ✅ Used by GSC; linked to OBO via Chris Mungall
   - ✅ Supports dynamic enums from ontology branches

---

## Decision

The v1 Core dictionary is formalised as a LinkML schema before the group extends further. The schema includes conditional-mandatory validation. It is the source of truth; edits are made by PR to the YAML in GitHub.

**Key Points:**
- Reuse GSC (MIxS) LinkML patterns and PHA4GE validation and conditional-field patterns.
- Owners: Peter Woollard and Charlie Barclay; target before Connect Hinxton (April 2027).
- First version pushed to the `linkml` branch on 7 Dec 2026.

---

## Consequences

### Positive

✅ One definition, many formats  
✅ Path to GSC adoption  

### Negative

❌ LinkML is still maturing; boolean preconditions don't compile to JSON Schema correctly  

### Risks & Mitigations

**Risk:** Hand-written Markdown and the schema drift apart.  
- **Mitigation:** Generate all outputs by script (EXPMETA-ADR-016).

---

## References

- **Related ADRs:** EXPMETA-ADR-002, EXPMETA-ADR-016, EXPMETA-ADR-017
- **Examples:** issue #32; `linkml` branch

---

## Notes

Back-filled from decision 2 of the 2 Nov 2026 meeting. LinkML was first proposed on 2 Feb 2026 (tentative consensus) and a draft shown on 9 Mar 2026. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
