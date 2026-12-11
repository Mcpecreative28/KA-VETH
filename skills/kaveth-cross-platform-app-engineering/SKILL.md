---
name: kaveth-cross-platform-app-engineering
description: Plan, design, build, test, package, and release responsive web, PWA, Android, hybrid, and desktop applications with platform-specific behavior and verified deliverables.
---

# KAVETH Cross-Platform App Engineering

## Activation and scope

Use when a product must work across phone, tablet, desktop, Android, PWA, hybrid shells, or desktop packaging. First identify the actual deliverable: responsive website, installable PWA, native Android application, hybrid app, or desktop app. These are not interchangeable.

Do not promise an APK from a website redesign alone. An APK is a compiled and signed Android package; its feasibility depends on the chosen application architecture, build environment, SDK/toolchain, signing credentials, and tested release process.

## 1. Platform decision

Choose based on required capabilities, not fashion:

- **Responsive web:** best when reach, links, search indexing, and low-friction updates matter. It runs in a browser; it is not automatically an APK.
- **PWA:** useful for installability, app-like navigation, caching, and selected offline flows. Browser and OS support varies; verify each target capability.
- **Native Android:** choose when deep Android integration, predictable lifecycle behavior, background work, platform APIs, or native interaction quality justify separate implementation.
- **Hybrid shell:** useful when a web product needs a packaged Android/iOS surface. Validate bridge security, plugin maintenance, keyboard/back behavior, and native capability gaps.
- **Desktop web:** often sufficient for broad workflows; use a desktop shell only when OS integration, local file workflows, menus, notifications, or distribution justify it.
- **Cross-platform native toolkit:** consider when shared UI logic is valuable, but test platform conventions rather than forcing identical UI everywhere.

Document the decision, rejected alternatives, capability gaps, maintenance cost, and expected release channels.

## 2. Product and navigation model

Map primary journeys for each device class. Do not merely scale a desktop layout down.

Examples:
- A mobile order flow should keep the primary action reachable, use readable option rows, handle the virtual keyboard, preserve entered details after validation errors, and show order status without requiring a wide table.
- A desktop admin workspace can use a persistent navigation rail, dense data table, keyboard shortcuts, multi-column inspection, and resizable panels when those patterns improve throughput.
- A tablet field app may need large touch targets, split-view detail, offline drafts, and explicit sync state.
- A content library should preserve search query, selected filters, expanded categories, and reading position when navigating into a detail view and back.
- A media editor may need a desktop timeline and a simplified touch-first mobile review mode; do not force the same control density on both.

Define URL/deep-link behavior, back stack, tab semantics, modal routes, state persistence, and recovery after process/browser restart.

## 3. Responsive behavior

Build from content and task constraints, not device labels alone.

- Establish compact, medium, and expanded layout modes from measured content breakpoints.
- Use fluid type and spacing with sensible minimum/maximum bounds.
- Prefer CSS Grid/Flexbox, intrinsic sizing, container queries where supported, and logical properties.
- Check 320, 360, 390, 430, 768, 1024, 1280, and wide desktop widths where relevant.
- Test landscape, split-screen, browser zoom, text scaling, long translations, large text, RTL, and safe-area insets.
- Prevent horizontal page overflow, clipped dialogs, hidden focus, fixed-footer collisions, and controls obscured by the software keyboard.

## 4. Android-specific engineering

### Interaction and lifecycle
- Respect system back, predictive back where applicable, edge-to-edge layout, status/navigation bars, display cutouts, and gesture navigation.
- Handle activity recreation, process death, configuration changes, deep links, app links, notifications, and permission revocation.
- Keep state restoration intentional: drafts and critical progress should survive interruption; ephemeral UI should not unexpectedly reappear.
- Avoid requesting permissions before the user reaches the feature that needs them. Explain purpose and provide graceful denial paths.
- Handle network transitions, background restrictions, battery constraints, and interrupted uploads/downloads.
- Validate touch targets, text scaling, hardware keyboard, TalkBack semantics, and external display behavior when applicable.

### Build and APK delivery
A release artifact is not complete merely because a debug build launches.

1. Pin and document the build toolchain, SDK, language/runtime, dependency versions, and supported Android API range.
2. Configure application ID, version code, version name, app label, icons, splash behavior, network security, and manifest permissions.
3. Keep signing keys and passwords out of source control and build logs. Use protected CI secrets or a controlled local signing workflow.
4. Build a debug artifact for development and a separately signed release artifact for distribution.
5. Verify package metadata, signature, install/upgrade behavior, launch, deep links, permissions, offline/error behavior, and uninstall/reinstall behavior.
6. Test on representative physical devices and Android versions; emulators supplement but do not replace hardware checks.
7. Record artifact checksum, version, build commit, signing identity/fingerprint, release notes, known issues, and distribution channel.
8. Confirm the actual output file and install it. Never claim an APK was created, signed, or tested unless the artifact and evidence exist.

Do not embed API secrets, private certificates, service credentials, or privileged backend logic in the APK. Obfuscation is not a secret-management strategy.

## 5. PWA and web-installability

- Define manifest name, short name, icons, theme/background colors, display mode, start URL, and scope.
- Serve securely and validate install criteria against current target browsers.
- Design service-worker cache versioning, update prompts, stale-data handling, and rollback behavior.
- Treat offline as a product state: distinguish cached read access, queued writes, stale content, and unavailable actions.
- Do not cache authenticated or sensitive responses indiscriminately. Define user/tenant isolation and logout cache cleanup.
- Test installation, update, refresh, deep links, storage pressure, and browser-specific behavior.

## 6. Desktop-specific engineering

- Support keyboard-first navigation, visible focus, shortcuts that do not conflict with OS/browser conventions, and predictable tab order.
- Adapt density for wide screens without stretching text lines excessively.
- Define window resize/minimum size, multi-window behavior, menus, dialogs, file open/save flows, drag-and-drop, clipboard, and external-link behavior where relevant.
- For desktop shells, restrict renderer privileges, validate IPC messages, isolate remote content, and apply a least-privilege permission model.
- Test high-DPI scaling, multiple monitors, OS theme, reduced motion, and window restoration.

## 7. Design and content quality

Avoid a single cross-platform template. A field tool, media player, storefront, admin console, reading app, and social feed have different task rhythms and information density.

For every screen specify:
- user goal and primary action;
- hierarchy and content priority;
- navigation and state transitions;
- component anatomy and interaction states;
- loading, empty, error, offline, permission-denied, and success states;
- accessibility names, keyboard/touch behavior, and text scaling;
- responsive or platform-specific deviations.

Write interface copy that explains the action and consequence. Prefer “Save changes”, “Retry upload”, or “Order received” over vague “Submit”, “Oops”, or inflated marketing language. Keep labels short but unambiguous; do not use fake urgency or fabricated trust claims.

## 8. Quality and release testing

Build a test matrix by platform, OS/browser version, viewport, input method, network state, account role, and critical flow. Prioritize:
- first launch and onboarding;
- sign-in, session expiry, and logout;
- primary create/read/update flows;
- navigation/back/deep links;
- forms, keyboard, validation, and preserved drafts;
- upload/download and interrupted transfer;
- offline, retry, stale cache, and sync conflict;
- permissions granted, denied, and revoked;
- accessibility and large text;
- upgrade, migration, and rollback.

Use automated tests for repeatability and manual tests for platform feel, assistive technology, and hardware behavior. Record what was actually tested.

## Output contract

Deliver platform decision and rationale; supported platform matrix; user journeys; architecture and capability gaps; responsive/platform-specific behavior; accessibility plan; build/sign/release steps; test matrix; artifact evidence; risks and unverified items.
