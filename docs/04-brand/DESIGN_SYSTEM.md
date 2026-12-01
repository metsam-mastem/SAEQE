# SAEQE Design System — Foundation Specification

**Status:** PROPOSED / exploratory  
**Version:** 0.1.0

## Design intent

Represent continuity, cognition, controlled energy, and human agency. The interface should feel dependable and precise rather than noisy, mystical, or aggressively futuristic.

## Exploratory visual seed

See [saeqe-mark-concept.svg](../../assets/brand/saeqe-mark-concept.svg). This is a draft vector concept only. It is not an approved logo, trademark, production-ready asset, or complete identity system.

## Preliminary tokens

These are starting values for prototyping and require contrast/accessibility validation.

| Token | Value | Intended role |
|---|---|---|
| color.canvas | #101827 | Dark canvas |
| color.surface | #172235 | Raised surface |
| color.text.primary | #F4F7FB | Primary text |
| color.text.secondary | #AAB8C8 | Secondary text |
| color.accent.primary | #62E6D0 | Signal / action accent |
| color.status.success | #55C98A | Success |
| color.status.warning | #F2B84B | Warning |
| color.status.danger | #F07178 | Error / destructive |

## Typography

Select a bilingual family that supports Persian/Arabic shaping and Latin clearly. Candidate families must be tested for legibility, licensing, variable font support, and consistent metrics. Do not hard-code a font choice before validation.

## Layout and interaction principles

- Content hierarchy before decoration.
- Clear separation between source material, AI synthesis, and user-authored decisions.
- Visible provenance and status labels.
- Keyboard, touch, screen-reader, and reduced-motion support.
- RTL and LTR layouts designed as first-class modes.
- Never rely on color alone to convey status.
- Confirm destructive or externally consequential actions.

## Required component inventory

Application shell, project switcher, navigation, workspace, conversation thread, context source card, memory record, decision record, task card, approval gate, audit timeline, search, filter, empty state, loading state, error state, settings, export/delete controls.

## Brand asset production pipeline

1. Approve positioning and brand attributes.
2. Select and test a visual territory.
3. Produce primary/secondary logo and responsive variants.
4. Deliver editable source (SVG/Figma) and documented exports.
5. Validate monochrome, small-size, contrast, RTL/LTR, and accessibility behavior.
6. Record ownership, licenses, and version metadata.

## Approval checklist

- [ ] Name and pronunciation approved.
- [ ] Positioning and tagline approved.
- [ ] Logo concept approved.
- [ ] Persian and Latin typography approved.
- [ ] Light and dark themes tested.
- [ ] WCAG contrast and keyboard interaction reviewed.
- [ ] Functional UI roles and interaction states specified and tested.
