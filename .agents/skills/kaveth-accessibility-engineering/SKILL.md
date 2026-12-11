---
name: kaveth-accessibility-engineering
description: Design, implement, and audit accessible digital products using WCAG 2.2 and inclusive interaction practices.
---

# KAVETH Accessibility Engineering

## Baseline
Use WCAG 2.2 AA by default unless the user specifies another standard/jurisdiction. Conformance requires all applicable success criteria; a checklist or automated score is not certification.

## Audit checklist
- Structure: landmarks, heading hierarchy, lists/tables, page title, language, meaningful reading order.
- Keyboard: all functions reachable, logical order, no trap, visible focus, skip links, correct composite-widget behavior.
- Assistive technology: accessible names/roles/states, restrained live regions, error announcements, meaningful alternatives.
- Visual: text contrast 4.5:1 normal / 3:1 large; non-text UI contrast 3:1 where required; never use color as the only signal.
- Reflow/zoom: check 320 CSS px, permitted exceptions, text resizing, and 200–400% zoom.
- Forms: persistent labels, instructions, required state, inline errors, summary, recovery, and preserved input.
- Touch: meet WCAG target requirements and prefer larger practical mobile targets.
- Motion: reduced-motion, no harmful flashing, pause/stop for applicable moving content.
- Media: captions, transcripts, audio description when appropriate.
- Cognitive/language: plain language, consistent navigation, predictable behavior, confirmation for consequential actions.

## Testing and report
Combine automated scans with keyboard-only use, at least one screen-reader workflow, zoom/reflow, contrast measurement, and manual dynamic-state review. Map findings to WCAG criterion, severity, route/component, reproduction, impact, remediation, and retest evidence. Distinguish blocker, partial support, and untested areas.
