# Sub-Agent Protocol

Use sub-agents as a correction layer when cloning a real site.

## Mandatory rule

For any non-trivial clone, do not rely on a single pass of your own judgment. Run at least one sub-agent review before final delivery.

## Recommended pattern

1. Finish the local implementation or the current parity slice.
2. Spawn a sub-agent with the raw evidence:
   - source screenshots
   - local screenshots
   - relevant URLs or file paths
   - the exact question to answer
3. Ask the sub-agent to look for:
   - visual mismatches
   - missing states
   - wrong assumptions
   - better implementation choices
4. If a decision is still uncertain, spawn a second sub-agent to challenge the first decision.
5. Integrate the review before finalizing.

## Prompt shape

Keep the prompt narrow and evidence-driven:

- "Compare these screenshots and list the biggest mismatches."
- "Which interaction state is still missing?"
- "Does this spacing system match the source better than the current one?"
- "Find any place where the clone is following a guess instead of the source."

## Guardrails

- Do not preload your conclusion into the sub-agent.
- Do not ask for approval of your own answer.
- Treat disagreement as a cue to re-check the source.
- Use evidence over confidence, every time.
