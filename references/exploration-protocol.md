# Exploration Protocol

Use this when the source site has meaningful interactions, hidden states, animation, or authenticated content.

## Setup

- Open the source in the user's real browser profile when login/session state matters.
- Disable or visually account for browser extensions. Do not clone extension UI.
- Keep a log with: timestamp, URL, viewport, zoom, state, action, screenshot filename, and observed changes.
- Capture the starting state before moving the mouse.

## Hover and Click Pass

1. Scan the page visually and list all visible targets:
   - navigation controls
   - icon buttons
   - text buttons
   - inputs and attachments
   - menus and dropdown triggers
   - cards/list rows
   - image/illustration areas
   - sidebar toggles
   - account/settings/help controls
2. Hover each target and capture any tooltip, cursor change, color change, shadow, transform, or revealed control.
3. Click each safe target and capture the resulting UI.
4. For every newly opened panel, modal, menu, popover, or route, repeat the hover/click pass inside that new surface.
5. Return to the baseline state between captures so state names remain comparable.

## Pointer Sweep for Unknown Animation

When the user asks for exhaustive discovery or an animation appears tied to pointer position:

1. Use a fixed viewport.
2. Move the pointer row by row:
   - `(1,1)` to `(1,10)`, then `(2,10)` to `(2,1)`, continuing in a zigzag grid.
   - Scale the grid to the viewport: use enough rows/columns to cross every control and illustration.
3. Capture a frame whenever the screenshot changes materially.
4. Note whether the change is hover, parallax, cursor-follow, tooltip delay, transition, or loading.

## Risky Actions

Only click destructive, billing, public-share, email-send, production-write, or irreversible controls when the user explicitly allows that category for the current target. If allowed, capture the confirmation UI first and prefer cancel/close paths unless the task requires completion.
