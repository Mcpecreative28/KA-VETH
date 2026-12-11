---
name: kaveth-svg-and-visual-assets
description: Create, optimize, inspect, and secure SVG, icons, illustrations, raster, and motion assets for web products.
---

# KAVETH SVG & Visual Asset Engineering

## Asset choice
Use SVG for logos, icons, diagrams, and geometry when scale/editability matter. Use WebP/AVIF or appropriate raster for photos/textures. Keep editable source masters; avoid repeated lossy conversion. Do not convert every SVG to raster.

## SVG geometry and structure
Set correct viewBox and intrinsic dimensions; understand preserveAspectRatio and coordinate transforms. Use path, rect, circle, defs, gradients, patterns, masks, clipPaths, markers, symbols, and use only when they improve clarity/reuse. Keep path data and node count reasonable. Validate transforms, paint order, stroke scaling, filters, masks, clipping, and gradients at target sizes and themes. Avoid giant filters and embedded raster bloat.

## Accessibility
Decorative SVG should be hidden from assistive technology. Meaningful SVG needs an accessible title/description. Icon-only buttons need an accessible name on the control itself. Maintain contrast and visible focus on interactive wrappers.

## Security
Treat SVG as active XML content. Untrusted SVG requires maintained allowlist-based sanitization. Reject scripts, event-handler attributes, foreignObject, unsafe external references, javascript: URLs, and unexpected data URLs. Never inject raw user SVG through innerHTML. Use safe content types, CSP, and isolated download handling. Validate dimensions, complexity, file size, and embedded resources. File extension/MIME alone is not sanitization.

## Optimization and delivery
Run an SVG optimizer with reviewed settings; preserve viewBox, IDs referenced by CSS/ARIA, gradients, masks, and animation semantics. Check current SVGO release notes before pinning versions. Use sprites only when caching and accessibility remain correct. Rasterize at intended density and keep source master. Include dimensions/aspect ratio to prevent layout shift. Test multiple engines when browser-specific behavior matters.

## Motion and QA
Honor prefers-reduced-motion and provide pause controls where needed. Avoid expensive perpetual repaint and motion that obscures content. Inspect at 1x/high-density, small/large sizes, light/dark surfaces, keyboard/screen reader, payload size, and sanitization boundary.
