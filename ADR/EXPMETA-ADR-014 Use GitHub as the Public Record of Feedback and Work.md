# EXPMETA-ADR-014: Use GitHub as the Public Record of Feedback and Work

**Date:** 2026-11-02 | **Status:** Accepted

**Description:** Feedback, tasks and decisions are tracked publicly on GitHub (issues, project board 48) rather than in spreadsheets and minutes.
**Deciders:** David Bujold, Peter Woollard (co-leads), with the Experiments Metadata group, Beatrice Amos
**Keywords:** governance, transparency, tracking
**Work Streams Impacted:** Discovery
**Products Affected:** Experiments Metadata (all versions)

---

## Context

Feedback was scattered across spreadsheets, emails and minutes, and items were lost over summer 2026.

**The Problem:**
- Keep a single, public, versioned record of work and feedback.

**Alternatives Considered:**

1. **Spreadsheet tracker**
   - ✅ Familiar
   - ❌ Not versioned; not public
2. **GitHub issues and Projects board (chosen)**
   - ✅ Versioned, public, linkable to PRs

---

## Decision

The dictionary moved from Google Sheets to the GitHub repository, all feedback is consolidated into GitHub issues, and the GitHub project board (ga4gh projects/48) is the backbone of meetings: special topics first, then a board review.

**Key Points:**
- Move to GitHub agreed in 2025 for versioning and comment collection.
- Board adopted Sep to Nov 2026; issue descriptions are kept tidy as part of the decision record.

---

## Consequences

### Positive

✅ One place to see status  

### Negative

❌ Members without GitHub access or org visibility can't see the board  

### Risks & Mitigations

**Risk:** Board views were saved locally and disappeared (Dec 2026).  
- **Mitigation:** Save shared views; fix org visibility (issue N25).

---

## References

- **Related ADRs:** this ADR set replaces the Google Doc "Record of past decisions" (issue #48)
- **Examples:** https://github.com/orgs/ga4gh/projects/48

---

## Notes

Back-filled from the 2025 minutes, the 14 Sep 2026 action and decision 4 of the 2 Nov 2026 meeting. Recorded as an ADR in December 2026 under PDAP v3, which asks technical products to keep ADRs in their repository. Drafted with the assistance of Claude (Anthropic); review by the Product Leads before acceptance into `adr/`.
