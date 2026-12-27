# Make the slides feel connected

## Plan the handoff

Treat an adjacent pair as two settled views of the same visual idea. For each edge record the story reason, start and end slide IDs, shared object IDs, geometry or camera pose, what exits and enters, layer order, duration and click trigger, the motion-off destination, and what back or jump does. Store bounds, crop and focal point with each persistent object. When an object truly changes identity, give the new object its own ID.

Build both finished slides first. Put one recognizable anchor in a position the eye can follow. Define position, size, pivot, rotation, crop, stroke, opacity, mask and layer order at both endpoints where they matter. Match objects by meaning. For charts, match the real category rather than its on-screen order. Keep meaningful axis scales and labels.

At the first transition frame the outgoing slide should still look settled. At the last frame the next slide should already be readable in its final position. If two shapes have incompatible topology, use a matched mask or occluded handoff. For an image, preserve its aspect and follow the same focal point while scaling or moving the crop. Use a single timeline to bring in the new detail once the movement makes room. Check start, 25%, midpoint, 75% and end at delivery size. Look for a frame that flashes, a border that jumps a pixel, a duplicate title, or an asset that changes crop when the next slide takes over.

## Choose a move that explains the change

| Move | How to build it |
| --- | --- |
| Persistent frame | Hold the border, rail and section label at the same coordinates. Cut or dissolve content inside its own pane. |
| Motif to title | Separate the emblem from its container. Expand the container into a background plane and move the emblem into its next anchor. Reveal the title after the right region is clear. |
| Border to divider | Give frame segments separate IDs. Move compatible endpoints toward the divider and keep the remaining frame steady. Clip decoration clear of content. |
| Agenda to chapter | Keep the divider and marker. Move identified agenda labels along a fixed path so the active item lands at the same focal point. Swap detail inside a clipped pane. Keep labels upright and readable. |
| Card to detail | Put the actual detail inside the original card. Move its clip and crop together as the card grows. Bring in annotations when the enlarged view is ready. |
| Camera pan or push | Position adjacent scenes on one world canvas. Animate one viewport pose between them. For center c and zoom s, render world point q at viewportCenter + s × (q − c). A logarithmic zoom can help large scale changes. Prepare images for the largest displayed size. Place a fixed frame outside the world transform. |
| Pull back into a frame | Design the wider scene first and embed the old composition at its exact aspect ratio. Start with the camera filling the viewport with that composition. Pull back to expose the frame, then hand focus to the new content. If a poster replaces live media, match its pose and crop at the handoff. |
| Diagram reflow | Keep node IDs and attached connector endpoints while the layout changes. Show actual relationships. |
| Chart evidence | Reveal bars from the real baseline, hold exact values, and keep labels readable. Highlight a category before moving to its detail. |
| Shared image reframe | Use the same source image and focal point as the mask shifts from hero image to crop. |
| Headline to label | Keep the same words, baseline and type family while the heading takes its place in a section rail. |
| Node to mechanism | Expand the selected node and keep a few neighboring nodes visible for context. |
| Route progression | Hold the route path steady and move its active marker to the next real step. |
| Category to detail | Keep the highlighted category visible across the handoff and clearly label scale changes. |
| Ring build | Reveal sectors from a fixed start angle and hold the true ratios with labels. |
| Draw on | Reveal a vector line along its path while the endpoints and labels stay attached. |
| Geometric wipe | Move a diagonal or wave so its edge reveals the next pane and settles as its boundary. |
| Masked reveal | Reveal copy or imagery within the pane it will occupy. Preserve the initial and final clip. |
| Parallax | Move layers at different speeds to indicate depth. Keep navigation and reading text steady. |
| Prop rotation | Fix the pivot and inspect both faces and the final viewing angle. |
| Page or layer reveal | Surface the next panel behind a meaningful hinged or sliding layer. Keep the destination visible at the end. |
| Match cut | Align a recognizable silhouette or focal point before cutting to a related composition. |
| Evidence to decision | Carry the relevant evidence into a threshold or recommendation label. Preserve units and context. |
| Ambient motion | Move waves or accents subtly and test the loop seam. Pause hidden media. |
| Quiet reset | Use a cut or short fade when chapters are unrelated or the audience needs a rest. |
| Closing callback | Bring back a recognizable element from the opener in a position or role that resolves the story. |

The bundled [HTML motion studies](../assets/motion-studies.html) demonstrate a motif moving into a chapter scaffold and a camera moving into a panel before pulling back into a wider scene. Reuse the logic with original subject-specific art. Show the user a playable proof of the hardest adjacent pair before scaling. Check the same transition in its real target player.

For rough timing try 250–450 ms for small moves, 450–750 ms for structural changes, and 750–1250 ms for camera moves. Adjust against speaking time. Give the reader a stable interval. Quiet changes can use a cut with a persistent anchor. Keep ambient motion subordinate, keep the data labels still, and pause hidden media.

## Build in the format they will present in

**HTML.** Use one responsive stage. For small matches, keep the same native element mounted or measure both bounds and animate the inverse transform to its final value. For a larger world, drive camera center and scale on a shared wrapper and clip to the viewport. Use masks or compatible vector paths for geometry. Prioritize transform and opacity. Decode the destination assets before retiring the outgoing frame. Cancel or settle running motion before handling a new navigation action. Canonical states handle direct jumps, motion off, and missing assets. Test next, previous, replay and rapid input. Start from the OS preference and let the user explicitly override it unless they require reduced motion.

**PowerPoint.** Start with editable slides. Duplicate the actual composition to preserve object relationships. Use unique Selection Pane names such as `!!frame.left` on compatible objects across the pair, then apply Morph to the destination. Try matched groups for simulated camera travel and check the result in Slide Show. If precise motion needs a short rendered bridge, match its first and last frames to the actual slides and keep meaningful endpoint content editable. Check the actual version, fonts, media, remote click sequence and presenter controls. Only report a native result after observing it.

**Google Slides.** Keep editable settled states with consistent framing, anchors and image crops. Apply the supported transitions and object builds in the Motion panel when available. Evaluate a short rendered bridge only if the user accepts the tradeoff and it works with permissions, replay and click order. Check the real presentation mode. Report exactly what lost motion in handoff or import.

For a fallback, preserve the narrative and readable final state. Check posters, starting frame, last frame, static state and any playback delay. If the test environment cannot run the intended player, report the gap before delivery.

[PowerPoint Morph](https://support.microsoft.com/en-us/powerpoint/training/use-the-morph-transition-in-powerpoint) · [Matching Morph objects](https://support.microsoft.com/en-us/powerpoint/morph-transition-tips-and-tricks) · [Google Slides Motion](https://support.google.com/docs/answer/1689475)
