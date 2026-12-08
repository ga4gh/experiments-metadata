# EXPMETA-ADR-018: Number the Next Release v2.0

**Date:** 2026-04-27 | **Status:** Accepted

**Description:** The release adding the experiment-type extensions is called v2.0, even though the planned changes are non-breaking.
**Deciders:** David Bujold, Peter Woollard (co-leads), with the Experiments Metadata group
**Keywords:** versioning, release, pdap
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata Checklist v2 and later (data model / dictionary)

---

## Context

After Connect Montreal (April 2026) the group asked whether the extensions make v1.1 (non-breaking) or v2.0.

**The Problem:**
- Choose the version number for the release that adds category extensions.

**Alternatives Considered:**

1. **v1.1**
   - ✅ Matches semver for additive changes
   - ❌ Undersells a large step
2. **v2.0 (chosen)**
   - ✅ Signals a significant new version
   - ❌ Semver and PDAP v3 treat 2.0.0 as breaking

---

## Decision

The group calls the next release v2.0, and the GitHub milestone is named `v2`.

**Key Points:**
- Agreed at the 27 Apr 2026 call.

---

## Consequences

### Positive

✅ Clear message to the community  

### Negative

❌ Under PDAP v3 §6.3, a major release re-enters the lifecycle at Stage 0; a minor release only needs IRP approval (§6.2)  

### Risks & Mitigations

**Risk:** The number may commit the group to the heavier PDAP v3 route.  
- **Mitigation:** Classify each planned change against PDAP v3 §6 and confirm with GA4GH staff and TASC (issue N1); supersede this ADR if the number changes.

---

## References

- **Related ADRs:** EXPMETA-ADR-013

---

## Notes

Back-filled from the 27 Apr 2026 pre-meeting notes. PDAP v3 was presented to the group on 6 Jul 2026, after this decision. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
