---
name: kaveth-web-performance
description: Measure and improve web performance, Core Web Vitals, rendering, asset delivery, caching, and runtime efficiency.
---

# KAVETH Web Performance

## Measurement
Record device, browser, network, cache, route, repetitions, and whether data is field or lab. Current CWV good thresholds: LCP <= 2.5 s, INP <= 200 ms, CLS <= 0.1 at the 75th percentile. TTFB is diagnostic, not a Core Web Vital.

## Diagnose
- LCP: server response, critical path, render-blocking CSS/JS, fonts, hero image priority/size.
- INP: long tasks, expensive handlers, hydration, main-thread work, large DOM, third-party scripts.
- CLS: media dimensions, font swaps, injected banners, async content, reserved space.
- Network: compression, caching, CDN, waterfalls, duplicate assets, API latency.
- Runtime: memory growth, repeated renders, listeners, observers, large collections, inefficient loops.

## Optimize and verify
Prioritize root cause and user impact. Use responsive images, dimensions, font subsets, caching, code splitting, streaming, and preloading only when measurements justify them. Compare under equivalent conditions and repeat tests. Report raw measurements, uncertainty, and regressions in accessibility or interaction.
