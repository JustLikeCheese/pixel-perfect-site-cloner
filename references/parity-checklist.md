# Parity Checklist

Use this before telling the user a clone is complete.

## View and State

- Same route, viewport, zoom, theme, locale, and auth state.
- Same sidebar expansion/collapse state and remembered app preferences.
- Same visible data density, message contents, empty state, and post-action state.
- Same scroll position and clipping.

## Visual Match

- Background colors and surface colors match sampled source values.
- Text color, font family, weight, size, line height, and letter spacing match.
- Controls have matching x/y position, width, height, padding, radius, border, icon size, and gap.
- Illustrations/images use the same crop, scale, anchor point, and opacity.
- Shadows, dividers, focus rings, hover colors, and active states match.
- No text overlaps, wraps differently, or uses a substituted font without adjustment.

## Interaction Match

- Hover, focus, active, disabled, loading, selected, and error states match.
- Menus, popovers, modals, tooltips, sidebars, and drawers open from the same control and in the same position.
- Chat/AI or generated-result flows match the source behavior after submitting input.
- Animations match duration, easing, transform direction, opacity, and final resting position.

## Diff Discipline

- Prefer pixel diff plus side-by-side visual inspection.
- Investigate large difference regions first: layout offsets, missing media, wrong fonts, browser extension overlays, and scroll/state mismatch.
- Do not count browser chrome, extension widgets, cursor, or unrelated overlays as part of the target page.
- If exact parity is impossible because of private assets or dynamic remote data, state the blocker and the closest measured substitution.
