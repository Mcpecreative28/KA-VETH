# Design and Platform Examples

These examples are starting points for reasoning, not reusable page templates. Keep the parts that fit the product and discard the rest. A design decision must answer a user or operational need.

## 1. Operations dashboard

**Context:** staff monitor jobs, failures, and account activity.

- Lead with exceptions and work requiring attention, not decorative KPI tiles.
- Keep time range, filters, and saved views visible but compact.
- Use a table when comparison across many records matters; use a detail drawer for inspection without losing list position.
- Show data freshness and distinguish zero from unavailable.
- Provide empty, partial, stale, loading, permission, and failed-query states.
- Desktop can use a navigation rail and dense table. Mobile should prioritize alert queue, search, and focused record detail rather than shrinking every column.

**Anti-pattern:** four oversized metric cards, a generic gradient hero, and a chart that does not change a decision.

## 2. Game-service storefront

**Context:** customers select a game service, compare packages, submit an order, and track progress.

- Make service name, eligibility, included work, price basis, estimated process, and exclusions explicit.
- Use compact package rows or a comparison table when options differ on concrete attributes.
- Keep the order action near the selected package and summarize the selection before confirmation.
- On mobile, use a single-column flow with persistent but non-obstructive total/action area; never cover form fields or the software keyboard.
- Show real order states with timestamps and clear next steps. Do not fabricate testimonials, completion counters, or scarcity.

**Anti-pattern:** a feature-card grid that hides what is actually being purchased.

## 3. Community and knowledge hub

**Context:** users browse many categories, open long entries, and return to previous searches.

- Put search and category discovery before decorative introductions.
- Preserve query, filters, sort, expanded tree nodes, active tab, and reading position when navigating to a detail page and back.
- Use progressive disclosure for advanced metadata; expose critical warnings inline.
- Provide keyboard-operable filters and a clear no-results recovery path.
- Use a side-by-side list/detail layout on wide screens only when it improves comparison; mobile uses a clear back path and preserves list state.

**Anti-pattern:** reset the entire page after every detail navigation, forcing users to rebuild their search.

## 4. Editorial portfolio

**Context:** visitors need to understand the creator's point of view and inspect selected work.

- Use editorial rhythm: varied section widths, purposeful image scale, captions, and restrained typography.
- Let projects carry visual weight; avoid identical cards for every item.
- Provide concise project context, role, constraints, outcome, and selected process evidence.
- Ensure motion never hides content or delays navigation. Honor reduced motion.
- Mobile may reorder media and text to preserve narrative rather than copy desktop columns.

**Anti-pattern:** a giant hero followed by a uniform grid of vague capability cards.

## 5. Mobile field application

**Context:** a worker records inspections in changing network conditions.

- Make the current task and progress obvious.
- Use large controls and concise labels suitable for outdoor use.
- Save drafts locally where appropriate, indicate sync status, and explain conflicts.
- Avoid destructive actions near primary controls; provide undo or confirmation where warranted.
- Test gloves/one-hand reach only when part of the actual use context, not as an unsupported assumption.

## 6. Android APK release

**Context:** a tested app is distributed as an installable Android package.

- A responsive web page is not itself an APK.
- Select native, hybrid, or web/PWA architecture based on required Android capabilities.
- Pin SDK/toolchain and dependency versions; configure application ID and versioning.
- Protect signing credentials; produce a signed release build.
- Verify install, upgrade, signature, permissions, deep links, offline behavior, and supported device range.
- Publish checksums, release notes, known issues, and the exact tested artifact.

## 7. Desktop creative tool

**Context:** users manipulate complex content with keyboard, mouse, and large displays.

- Optimize for repeat operations and precision: command search, shortcuts, contextual panels, undo/redo, and non-destructive editing.
- Let panels resize or collapse if they compete for canvas space.
- Use hover as an enhancement, never the only way to discover controls.
- Make keyboard focus and selection state visually distinct.
- On narrow screens, offer a focused review mode rather than squeezing the entire desktop workspace.

## 8. Content and microcopy examples

| Situation | Prefer | Avoid |
|---|---|---|
| Save form | “Save changes” | “Submit” when the result is unclear |
| Failed upload | “Upload failed. Your draft is still saved. Retry.” | “Oops!” |
| No search results | “No results for ‘…’. Clear filters or try another term.” | “Nothing here” |
| Destructive action | “Delete project” plus consequence | “Continue” |
| Offline state | “Offline. Showing the last saved version from 10:42.” | “Something went wrong” |
| Order state | “Payment confirmed · Waiting for review” | “Processing…” with no context |

Copy must match the actual system state. Do not claim a draft is saved unless persistence succeeded.

## 9. Anti-template review

Before approving a screen, ask:
1. What is the user's main task on this screen?
2. Which content deserves the strongest visual priority, and why?
3. Does the layout reflect this product's real information structure?
4. Are components repeated because they share behavior, or merely because a template made them convenient?
5. Does each animation, gradient, blur, icon, border, and card improve comprehension or feedback?
6. What happens with long text, empty data, failure, slow network, permission denial, and small screens?
7. Can a keyboard and assistive technology user complete the same task?
8. What evidence shows the design is better than the previous version?
