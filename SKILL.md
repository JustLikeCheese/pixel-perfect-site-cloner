---
name: pixel-perfect-site-cloner
description: Pixel-perfect website cloning workflow for recreating an existing site or app from real browser evidence. Use when the user asks for 1:1 website restoration, site cloning, high-fidelity recreation, screenshot parity, matching Claude or other SaaS UIs exactly, exploring hover/click states, or fixing a clone whose colors, typography, layout, illustrations, or interactions do not match the source.
---

# Pixel Perfect Site Cloner

## Operating Standard

Treat the source site as the specification. Do not rely on memory, brand vibes, or approximate visual similarity when the real page is reachable.

Lock the source before building:
- record palette, font families, type scale, line height, letter spacing, spacing rhythm, radii, borders, shadows, imagery style, motion, and copy tone
- classify the surface as brand or product before choosing what to prioritize
- capture screenshots at identical viewport sizes and zoom levels for the source and the clone

Always produce evidence:
- Source screenshots for every relevant viewport and interaction state.
- Local screenshots with the same viewport, zoom, theme, route, sidebar state, and data state.
- Side-by-side screenshots and pixel diffs when the user says the clone is still off or when visual judgment starts cycling.
- Notes on excluded overlays such as browser extensions, translators, password managers, or Codex UI chrome.
- A short parity report naming remaining visual differences before calling work complete.
- For responsive issues, produce a screenshot set per viewport: `source`, `local`, `side-by-side`, and `diff`. Geometry tables alone are not enough when the user is judging visual parity.

Use the `chrome:Chrome` skill for authenticated remote sites, existing cookies, extensions, or real user sessions. Use the `browser:browser` skill for local localhost/file verification.

For brand surfaces, weight first-viewport composition, imagery, typography, pacing, and overall impression more heavily. For product surfaces, weight component vocabulary, state coverage, density, and exact control geometry more heavily.

## Workflow

1. **Stabilize the target**
   - Record URL, viewport size, browser zoom, theme, language, logged-in state, and any persistent UI memory.
   - Treat the user's currently visible browser viewport as a required test viewport. Do not optimize only for a convenient desktop size if the user is judging another size.
   - When testing responsive behavior, record the exact content viewport, not just the outer browser window. Browser chrome, scrollbars, device scale factor, and extension UI can shift the usable viewport.
   - Ask only when needed for permission-sensitive actions. If the user explicitly permits delete, paid upgrade, public share, or similar flows, document that permission and proceed carefully.
   - Identify and exclude non-site UI from the clone, especially extension widgets and translation overlays.

2. **Capture source evidence**
   - Take full-page and viewport screenshots for desktop and mobile breakpoints requested by the user or implied by the app.
   - Use screenshots as visual truth. DOM text, hidden nodes, accessibility names, inactive routes, and offscreen content can inform investigation but must not override what the source screenshot visibly shows.
   - If a source route shows a bot check, security interstitial, login redirect, wrong language, wrong account, or cached local clone, discard that capture. Never use a Cloudflare/security verification page as layout evidence for the target page.
   - For sites that require a real user session, prefer an already-authenticated Chrome/extension tab. If page-level screenshot APIs time out, use a system/window screenshot fallback such as OS window capture or `PrintWindow`, then crop out browser chrome to the exact viewport before comparing.
   - When using system/window screenshots, validate the captured pixels show the correct window. A screen capture can be contaminated by overlapping apps; a window-content capture is safer when available.
   - Capture default, expanded/collapsed navigation, empty, loading, populated, error, modal, menu, hover, focus, active, disabled, and post-submit states when present.
   - Send real messages or inputs to the source app when needed to observe AI/chat/post-action behavior and the user has authorized that exploration.

3. **Enumerate interactions**
   - Move the pointer over every visible image, button, input, menu, tab, sidebar item, icon button, tooltip target, and card.
   - Click each safe control, then recursively inspect any new UI that appears.
   - For animation discovery, sweep the pointer in a grid across the page and capture frames whenever the screenshot changes. A practical sweep is row-by-row from top-left to bottom-right.
   - Avoid destructive actions unless the user has explicitly allowed them for this target.

4. **Extract implementation facts**
   - Use DevTools/computed styles when available for colors, fonts, spacing, dimensions, border radii, shadows, transitions, and media assets.
   - Measure both absolute geometry and relative rhythm: `x/y/w/h`, centerlines, gaps between title/subtitle/card/buttons, line-height, padding, icon/text gap, and text baseline. Misalignment often comes from relative spacing, not just element coordinates.
   - For responsive layouts, infer the source rules from both screenshots and computed styles/classes: max container width, viewport gutters, grid tracks, breakpoints, fixed component widths, and height-dependent vertical offsets.
   - Distinguish fixed component geometry from responsive placement. Example: a card may stay `388px` wide while its parent grid, shell gutters, and vertical offset change with the viewport.
   - Prefer actual image assets from the source when legal and accessible for a local/private clone. Otherwise recreate them only after measuring their size, position, crop, and visual role.
   - For icons inside buttons, inspect the real source DOM/SVG and child bounding boxes. Do not substitute approximate symbols when the source uses a specific icon path.
   - Match font families, weights, line heights, letter spacing, and fallback behavior. If the exact font is unavailable, document the substitution and tune metrics by screenshot.

5. **Implement locally**
   - Preserve the source information architecture and interaction model before polishing.
   - Use measured tokens from the source instead of invented palettes or generic design-system defaults.
   - Scope fixes to the named mismatch. If the user says a preview panel background is wrong, do not change the entire page background unless screenshots show the page itself is wrong.
   - Keep extension overlays, browser chrome, and unrelated user plugins out of the implementation.
   - Keep the source's information density intact. Do not add decorative filler, fabricated metrics, or fake imagery to "balance" the layout.
   - When cloning only a visible slice of a larger source page, do not copy hidden, overlapped, offscreen, or DOM-only controls unless they are visibly part of the target screenshot.

6. **Verify by screenshot parity**
   - Run the local app and capture the same states with the same viewport and zoom.
   - Compare source/local screenshots side by side and with a pixel diff when possible. Use `scripts/compare_screenshots.py` if Python Pillow is available.
   - For responsive bugs, test every disputed breakpoint before finalizing. At minimum, include the user's current viewport plus nearby breakpoints on both sides of any layout switch.
   - Name responsive artifacts with the viewport and state, for example `source-real-1366x768-viewport.png`, `local-1366x768.png`, `side-by-side-real-1366x768.png`, and `diff-real-1366x768.png`.
   - If the source screenshot includes browser chrome because it came from a real user window, crop it to the content viewport before comparing. Record the crop rectangle or the resulting viewport size.
   - Separate dynamic media noise from layout mismatches. Mask or crop animated/video regions when measuring login forms, navigation, or other static layout, but keep an unmasked comparison for visual review.
   - If the user says "still wrong", "not aligned", or similar, stop guessing and produce a same-viewport source screenshot, local screenshot, side-by-side image, and diff before more CSS changes.
   - If the first source capture accidentally points at the local clone, cached route, wrong browser, or wrong tab, discard it and recapture. Never use a fake source screenshot for parity decisions.
   - Use cache-busting or hard reloads after CSS/HTML edits; verify the served HTML/CSS contains the new rules before trusting browser measurements.
   - If a CSS change improves one viewport but regresses another, do not keep tuning from a single screenshot. Build a small matrix of `source/local/diff` per viewport and fit the breakpoint or height rule to the matrix.
   - Iterate until layout, color, typography, icon placement, illustration position, and interaction states match the evidence.
   - Do not mark complete while large controls, illustrations, AI responses, sidebars, menus, or post-click states are visibly different.
   - Patch mismatches in this order: layout, typography, color/assets, motion/state, polish.

7. **Run the final audit**
   - Check the browser console for errors, warnings, missing fonts, or broken assets.
   - Recheck responsive breakpoints where the source changes behavior.
   - Verify hover, focus, active, disabled, loading, empty, and error states when relevant.
   - Confirm no text overflow, accidental wrapping, or overlap.
   - Reject AI-default artifacts unless the source actually uses them.

8. **Run the sub-agent review gate**
   - For every non-trivial clone, use at least one sub-agent to review the evidence and implementation before final delivery.
   - Use a sub-agent when visual tuning stalls, the user says the clone is still misaligned, or a decision could be biased by your own guess, especially layout, typography, animation, interaction, or source-vs-local parity calls.
   - Give sub-agents raw artifacts and the specific question to answer. For responsive bugs, give them the full screenshot matrix rather than a single favored viewport. Do not hand them your conclusion first.
   - Ask sub-agents for concrete deltas: element `x/y/w/h`, `dx/dy/dw/dh`, largest visible mismatches, and specific CSS recommendations. Make clear whether hidden DOM should be ignored.
   - If sub-agents cannot capture source screenshots because of Cloudflare, redirects, or browser limitations, require them to say so explicitly and exclude those captures from evidence.
   - Treat sub-agent disagreement as a signal to re-check the source, not as noise to ignore.
   - Do not finalize until review feedback has been integrated or explicitly ruled out with evidence.

## Evidence Naming

Use names that preserve sequence and state:

```text
source-001-desktop-default.png
source-002-desktop-sidebar-collapsed.png
source-003-desktop-after-send.png
local-001-desktop-default.png
local-003-desktop-after-send.png
diff-003-desktop-after-send.png
source-real-1366x768-viewport.png
local-real-1366x768.png
side-by-side-real-1366x768.png
diff-real-1366x768.png
```

Store exploratory screenshots in a clearly named folder and ignore bulk captures in git unless the user wants them committed.

## References

- Read `references/exploration-protocol.md` before exploring a complex source site with many hover/click states.
- Read `references/parity-checklist.md` before final verification or when the user says the clone is still not 1:1.
- Read `references/brand-product-split.md` if you need a compact reminder of how to prioritize brand vs product surfaces.
- Read `references/subagent-protocol.md` before final review on any non-trivial clone.
