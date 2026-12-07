# KAVETH Studio — product architecture

## Product boundary

The existing repository is an open-source instruction library and developer CLI. KAVETH Studio is the proposed local-first application layer. Keep the CLI useful on its own; do not describe Studio features as implemented until their runtime and acceptance tests exist.

## Product principles

- No KAVETH account, telemetry account, API key, paid API, hosted database, or proprietary cloud is required for local development.
- Local model inference is the default. Remote model providers are opt-in and credentials remain on the user's machine.
- User projects stay on the user's filesystem unless the user explicitly exports or shares them.
- Every agent action is inspectable, cancellable, scoped to a project, and recorded in a local event log.
- Preview, build, package, and share are distinct states. A successful preview is not a successful release build.
- No fake progress, fake terminal output, or simulated thinking. Stream provider events and actual tool results; label unavailable telemetry.
- The visual language should be editorial and product-led: expressive typography, controlled color systems, tactile surfaces, selective blur, purposeful motion, and strong responsive composition. Avoid generic neon gradients, excessive glass cards, arbitrary icon grids, and decorative metrics.

## Target experience

### Workspace

- Project switcher, file tree, editor, terminal/task log, agent activity rail, and preview canvas.
- Responsive viewport controls: phone presets, tablet, desktop, custom width/height, orientation, zoom, and device pixel ratio.
- Preview refresh is driven by the actual dev server / build watcher. Browser errors, console output, network failures, and screenshot snapshots are surfaced as evidence.
- Diff-first changes: agents propose patches; users can inspect, accept, reject, or revert each change.

### Agent model

Use a coordinator with bounded specialist workers:
- Product planner: requirements, scope, acceptance criteria.
- UI designer: design tokens, hierarchy, responsive layout, accessibility.
- Frontend engineer: components, routes, interactions, state.
- Backend engineer: APIs, data model, auth, integrations.
- Android engineer: Gradle, Android SDK, manifest, permissions, signing configuration.
- QA engineer: unit, integration, browser, device, regression checks.
- Security reviewer: trust boundaries, dependency and secret checks.
- Release engineer: packaging, versioning, artifacts, rollback.

A worker receives a task envelope: objective, allowed files, allowed tools, permission level, context budget, acceptance tests, and stop condition. Agents do not get unrestricted shell or network access by default.

### AI provider model

- Provider registry: Ollama local, OpenAI-compatible endpoints, Anthropic, Google Gemini, and adapter contributions.
- User can select provider, endpoint, model, vision capability, and reasoning settings.
- API keys are optional and are only needed for remote services that require them.
- Keyless mode uses a local runtime and locally downloaded model weights.
- Provider-specific streaming adapters must preserve partial text, tool events, cancellation, usage metadata when exposed, and explicit unsupported states.
- "All providers" means an extensible adapter interface, not a promise that every vendor protocol is identical.

### Web and Android builds

Web:
- Detect project framework and package manager.
- Start the project's real dev server with explicit port and process lifecycle.
- Preview desktop and mobile dimensions.
- Capture real browser console, page errors, accessibility signals, and screenshot evidence.

Android:
- Support native Gradle projects and web-to-APK via Capacitor as separate workflows.
- Detect JDK, Android SDK, Gradle, platform targets, and signing setup before build.
- Build debug APK locally; release signing stays user-controlled and secrets never enter agent prompts.
- Show actual Gradle output, build variants, artifact paths, and failure diagnostics.
- Do not claim an APK can be built if the Android toolchain is absent.

## Sharing without buying a domain or hosting

1. Local preview is always available on localhost.
2. LAN share can expose the preview on the user's local network with a QR code; this is not public internet access.
3. Optional ephemeral public tunnel can create a temporary share URL. It depends on an installed tunnel client and a third-party relay; it is not permanent hosting and must show the relay provider.
4. Peer-to-peer sharing can be explored for supported browser environments, but requires signaling and NAT traversal; do not claim universal connectivity.
5. Project export as ZIP is the durable, provider-independent sharing path.

Every share session needs explicit consent, expiry, random access token, read-only default, and a stop button. Never expose local files or terminal endpoints through the preview server.

## Real-time activity and thinking

Show concise, observable activity events:
- task received, plan produced, tool invoked, file diff proposed, test started, test passed/failed, preview refreshed, artifact built.
- Stream model output only when the provider exposes it.
- Do not reveal hidden chain-of-thought. Provide short rationale, plan, decisions, and evidence summaries instead.

## Accessibility and design quality

- Keyboard-first navigation, semantic landmarks, visible focus, reduced-motion support, contrast checks, and responsive layouts.
- Design tokens for color, typography, spacing, radius, shadow, blur, motion, and density.
- Theme presets must be coherent token sets, not random color swaps.
- Visual audit compares actual screenshots across viewports and reports findings with coordinates/evidence.
- Human review remains required for subjective design decisions.

## Delivery gates

1. **Foundation:** license, provider adapters, local config, secure credential handling, event model, project workspace boundaries.
2. **CLI reliability:** provider streaming, cancellation, local model selection, provider capability checks, unit/contract tests.
3. **Studio shell:** responsive workspace UI, project picker, editor integration, terminal panel, agent event rail.
4. **Web preview:** managed dev server, desktop/mobile viewport controls, browser console, screenshot audit.
5. **Project agents:** bounded tools, patch proposals, diff review, rollback, tests.
6. **Android:** toolchain detection, Gradle debug build, Capacitor workflow, artifact manager.
7. **Sharing:** LAN QR, ZIP export, optional ephemeral tunnel, access token and expiry.
8. **Release:** signed builds, reproducible packaging, security review, accessibility and performance gates.

## Non-goals for the first Studio release

- Free unlimited hosted inference.
- A proprietary account system or mandatory cloud database.
- Guaranteed support for every AI provider without a protocol adapter.
- Remote Android build farms.
- Permanent public hosting or custom domains.
- Unrestricted autonomous code execution.
