# EXPMETA-ADR-002: Publish v1 as a Dictionary with Optional Implementation Guidance

**Date:** 2025-11-03 | **Status:** Accepted

**Description:** v1 is a checklist (dictionary) of properties with guidance, not a mandatory schema; any schema is offered as implementation guidance and projects map their own models to it.
**Deciders:** David Bujold, Peter Woollard (co-leads), with the Experiments Metadata group
**Keywords:** dictionary, checklist, schema, implementation-guidance, conformance
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v1 (data model / dictionary)

---

## Context

Adopters such as ENA, IHEC, PCGL and HCA already had their own data models. During v1 the group chose to agree on content first and leave formats to DaMaSC (now TASC). PRC reviewers then asked how implementation would be checked (issues #6, #18).

**The Problem:**
- The group needed to decide whether ExpMeta prescribes a format that implementers must validate against, or defines shared properties that implementers map to.

**Alternatives Considered:**

1. **Normative schema that all implementers must validate against**
   - ✅ Testable conformance
   - ❌ Blocks adoption by archives with existing models
   - ❌ Format choice was not settled in GA4GH at the time
2. **Let INSDC or GSC own implementation**
   - ✅ Less work for the group
   - ❌ Loses GA4GH guidance and context
3. **Dictionary plus guidance; schema optional (chosen)**
   - ✅ Existing resources map rather than rebuild
   - ✅ Interoperability through shared definitions

---

## Decision

ExpMeta v1 is published as a dictionary of properties (Core and Identifiers), each with a definition, expected data type, requirement level, "How to fill" guidance and examples. Any schema the group provides is implementation guidance that projects may adopt, not a strict compliance requirement.

**Key Points:**
- Interoperability comes from shared property definitions; existing resources publish mappings (mappings/).
- Mandatory fields are those the group agreed are critical for FAIRness; "missing" or "not applicable" are accepted values.
- The README states the schema is optional: "without making its use mandatory".

---

## Consequences

### Positive

✅ ENA, IHEC and PCGL implemented v1 by mapping  
✅ Approved under PDAP v2  

### Negative

❌ No machine-readable artefact to validate against  
❌ PDAP v3 requirements written for computable products (conformance suite, starter kit) are hard to apply  

### Risks & Mitigations

**Risk:** TASC requirements for Data Model products assume a published schema.  
- **Mitigation:** Agree with TASC how requirements apply to a Dictionary product (issue N3); LinkML schema in EXPMETA-ADR-015.

---

## References

- **Related ADRs:** EXPMETA-ADR-008, EXPMETA-ADR-015, EXPMETA-ADR-016
- **Examples:** issues #6, #18; mappings/README.md

---

## Notes

Back-filled from the 8 Sep 2025 meeting (consensus: keep the checklist and guidance central, let external groups tailor implementation), the 3 Nov 2025 meeting (the schema should serve as an implementation guideline rather than a strict compliance requirement), and David Bujold's comments on 7 Dec 2026. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
