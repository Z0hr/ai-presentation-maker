# Presentation terminology

Use the production term when an everyday request admits several implementations. Rank the decisions by how much they affect delivery.

| Term and reference | Meaning and application | Example request |
| --- | --- | --- |
| [Slide transition](https://support.google.com/docs/answer/1689475?hl=en) | A change between slides. Use it for “move to the next scene.” | Specify the outgoing and incoming slides and test the advance. |
| [Object animation](https://support.google.com/docs/answer/1689475?hl=en) | A change to an element on a slide. Use it for “bring in the labels.” | Reveal the labels on click without advancing. |
| [Morph](https://support.microsoft.com/en-us/office/use-the-morph-transition-in-powerpoint-8dd1c7b2-b935-44f5-a74c-741d8d9244ea) | PowerPoint’s transition between related slides. Reserve the capitalized name for this native effect. | Match the same product across two slides and verify Morph in Slide Show. |
| [Reduced motion](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion) | A device preference to minimize nonessential movement. | Offer a settled view and test the manual override. |
| [Stacking context](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_context) | An HTML group whose descendants are layered together. For slide objects use stacking order or z-order. | Keep the frame behind the labels and check parent layers. |
| [Contrast ratio](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) | A luminance comparison between foreground and background. | Check ordinary text at 4.5:1 or better against the actual background. |
| [Cover](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/object-fit) | A fit mode that fills a frame and can crop the image. | Inspect the face at maximum zoom and check the remaining native pixels. |
| [Keyframe](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@keyframes) | An authored state at a point in an animation. A sampled preview frame can fall between keyframes. | Define the two end poses and inspect intermediate frames. |
| [Timing function](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timing-function) | A function that maps elapsed time to animation progress. | Change easing while holding duration constant. |

Film editing lends match cuts and visual continuity. A presenter can interrupt a sequence, so define the destination for a jump or reverse. Web animation lends keyframes and easing. Native presentation software may offer fewer controls. Print design lends hierarchy and negative space. A projector changes readable size and contrast.

For “extravagant transitions,” specify a shared object, a camera move, the action that triggers it, and the readable end state. For “high resolution,” specify the placed size and surviving detail after crop and zoom. Ask which constraint takes priority if a rendered sequence sacrifices required editability.
