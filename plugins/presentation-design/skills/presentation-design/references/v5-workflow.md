# V5 production gates

Use this reference alongside the retained presentation workflow and continuity guide. V5.0.0 adds these gates. They take precedence over older instructions when they are stricter.

## 1. Intake and decision record

Read the prompt, attached material, relevant context, and authorized sources before asking. Classify each consequential field: provided, inferred with evidence, delegated, low-impact missing, high-impact missing, contradictory, or inaccessible. Record source and decision. Do not infer facts from delegation. Ask up to four grouped questions in the initial round, only for consequential gaps. If format is missing, offer HTML (custom motion), PowerPoint (native editable slides), Google Slides (collaboration), or help choosing. Default to 16:9 when unconstrained.

Automatic mode typically takes zero or one round; guided mode two or three; advanced mode three to five. Reference-driven and exact-scope revisions depend on unresolved choices. These are targets, not permission to guess. Combine design and motion choices; use up to three grouped follow-ups as needed. Research and production normally run autonomously. Skip the workshop for precise edits.

## 2. Research and art direction

Inspect the actual reference, including video frames if accessible. Separate observed appearance, inferred technique, factual evidence, and permitted assets. For an inaccessible essential source, stop or ask. Verify period, units, denominator, scale, geography, citation and comparability. Never invent a statistic or source.

Develop two genuinely distinct, topic-specific treatments when the direction is open. Compare the same real evidence in both. Reject a generic treatment if changing its subject title leaves the image and argument unchanged. In guided mode show two or three directions using labeled readable previews; in automatic mode choose and record why. A fixed brand or reference takes priority.

### Editorial craft

- Find the strongest visual argument, then select a signature motif derived from the subject rather than a decorative stock template.
- Establish a typographic hierarchy, optical alignment, controlled measure and leading, disciplined spacing, a compositional grid, and intentional contrast. Break the grid only for a clear focal point.
- Design a sequence of visual tempos: quiet, concentrated evidence, dramatic payoff, quiet recovery. A deck of identical layouts or constant spectacular effects exhausts attention.
- Compare alternate crops, compositions, art direction, and motion of the central beat. Choose a restrained solution when restraint makes the claim stronger. No arbitrary effects or fake precision.
- Consider editorial, product-film, scientific, architectural, typographic and photographic approaches. Derive original work from their techniques, not copies of branded sequences or protected designs.
- For a career portfolio, make the candidate's decisions, demonstrated skills, verified impact and ownership explicit; do not invent results. Design for a decision-maker who has little time.

## 3. Storyboard and representative proof

Assign stable slide and object IDs. For each slide record takeaway, evidence, role, hierarchy, layout, assets, locks, notes and intended motion. Plan opener, narrative development, evidence payoff, handoffs and close. Fit talk time. Use charts only when they clarify real relationships; label data and units.

Before scaling, render the opener, hardest evidence or longest headline, image-led slide where relevant, and handoff or closing frame. Combine roles when appropriate. Test the highest-risk adjacent motion pair or sequence. Compare real-content alternatives at the same resolution. If a prototype fails, correct it or record a discussed compromise before proceeding. Never use short placeholder content as proof of fit.

## 4. Build for the intended format

Use the existing workflow for native implementation. Preflight authoring access, player, media, typography, presentation device and editability. Do not treat HTML conversion as equivalent to native slides. For PowerPoint, identify matching editable objects and Morph naming where supported; verify in slideshow mode. For Google Slides, verify sharing, supported animation and access in presentation mode. If native tooling is missing, deliver an honest editable handoff. For HTML, use an offline-ready stage, actual navigation, fullscreen, reduced-motion preference and manual override, replay, cancellation and canonical settled states. Check rapid input, backwards, jump and re-entry. A requested rendered bridge is a tradeoff, not native editability.

## 5. Verification

For every output inspect overview and full-size renders; inspect complex motion at 0, 25, 50, 75 and 100 percent, and replay the actual player. Verify fonts, chart data, exact wording, clipping, contrast, crop, safe zones, z-order, motion timing, hidden media, source links, editability, and permissions. For PowerPoint, use scripts/pptx_inspect.py to compare native transition and timing XML, ordered shapes, text and available bounds. An XML transition proves presence, not actual playback; static images cannot prove animation. Identical wording manifests cannot prove text visibility. Inspect the actual rendered image.

Log each gate as passed, failed, pending, or not applicable with evidence and environment. Fix failures and repeat the same test. If required player access is absent, mark pending; never promote to passed. Identify three weakest substantive slides (or all if fewer), weakest transition, exact defects, and corrections. Use the retained five-part 0–2 rubric with evidence for each score; 9.5 is aspirational, not guaranteed. Functional failure overrides scores. For demanding work seek independent critique where available; otherwise conduct an explicit adversarial pass.

For exact edits compare last accepted version and final version: text, numeric values, object identity, bounds, stacking order, visibility, crop, media and motion. Lock unrelated elements. Patch neighboring shared endpoints only if needed; maintain continuous loops. Verify unchanged neighboring states and original wording.

## 6. Records and effort

Record schema version 1 and stable IDs in JSON: brief, design-system, storyboard, motion-plan, assets, verification. Use an economical subset for small edits. Run scripts/project_records.py on the record directory to detect malformed statuses, conflicting preset IDs, broken cross-record references, missing evidence and unresolved required gates. A structural check is not a visual or playback pass. Save accepted choices and reuse unchanged assets. Run deterministic checks instead of re-generating or re-reasoning. Use a balanced model for standard decks; escalate for subtle choreography, visual critique or failed hard gates. Do not claim cost savings or model suitability as benchmarked until comparable tasks have been run.

Deliver the requested file or verified link, agreed companion, credits, and material assumptions or compromises. State which player/checks were actually used.

### Record format

Use the studio export as design-system.json. Use schema_version 1 in every file. For a full production check run `python scripts/project_records.py DIRECTORY --release`. For a partial edit omit the flag and include relevant dependencies.

| File | JSON fields |
| --- | --- |
| brief.json | fields array with status, source and decision. required_gates lists the IDs that must pass. |
| storyboard.json | slides array with unique id, takeaway, locks and asset_ids. |
| assets.json | assets array with unique id, source, rights, credit, crop and placement. Use authorized, licensed, original or public domain for cleared rights. |
| motion-plan.json | edges array with from and to slide IDs, trigger, fallback, poses and timing. |
| verification.json | gates array with id, status, reason, environment and evidence. |

Use empty arrays for absent media and motion. Include content, layout, accessibility and target-player checks in the required list as applicable. Inspect the actual evidence. The script checks structure and declared requirements only.
