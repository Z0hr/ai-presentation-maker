# V5.0.0 test build

The skill directs an assistant through research, design, native production and verification. The studio previews a design. It does not generate a finished deck by itself.

## Capability audit

| PRD IDs | What carries forward | Evidence and remaining checks |
| --- | --- | --- |
| C01–C05 | Brief, references, original art direction, storyboard, prototypes | Compared the V1, early and late V2, V3 and V4 workflow and entry points. V1 and early V2 have matching source. Test automatic and conflicting briefs. |
| C06–C10 | HTML controls, Google Slides handoff, targeted edits, five-part critique, PowerPoint | Instructions retained. Structural PowerPoint fixtures detect timing-related differences and changed stacking order. Real player checks remain open. |
| C11–C12 | Presentation-size checks, frames, media, chart holds and template transfer | V4 full workflow retained unchanged. Test uploaded loops and shared permissions. |
| C13–C14 | B00–B16, C00–C08, T01–T12, G01–G16 and selection export | Original preset definitions retained. Use notes for custom combinations. Re-create older unversioned choices before importing. |
| C15–C16 | Continuity and both playable sequences | Original files unchanged. Verify the two chains in the target player. |
| C17–C18 | Four controls, added geometry and motion families | Motion settings guide production. The separate motion studio runs the previews. Some fine-grained layer and section choices remain written instructions. |
| C19–C20 | Crop math, media guidance and project records | Test asset permissions and actual clip quality separately. Record validation cannot prove the observations. |
| C21–C22 | Package checks and resource use guidance | Installation, installation and model benchmarking remain open. |

## Reproduce the checks

Run from the repository root with Python 3.9+ and Node 18+.

```sh
S=plugins/presentation-design/skills/presentation-design
python -m unittest discover -s "$S/tests" -v
python "$S/scripts/design_studio.py" board.html --title "HIGH PERFORMANCE"
node "$S/tests/interaction_probe.cjs" board.html "$S/assets/motion-studio.html"
python package.py
```

The Node probe uses a simulated DOM and estimated text widths. Open the generated board in the intended browser to check actual text metrics and interaction. A snapshot time is a sample. Only authored animation states are keyframes.

## Acceptance session

1. Try one delegated brief and one conflicting format request. Check that only the latter needs clarification. T01.
2. Compare two subjects with approved images and long labels. Reopen a custom palette receipt and check it against the original. T02–T03.
3. Test the two connected sequences, ambient motion, data labels, holds and GIF seams. Try both system motion preferences, the override, replay, fast navigation and offline use. T04–T08.
4. Verify native transitions, fonts, media, access and editable objects. Change one border and compare neighboring slides. T09–T10.
5. Inspect the weakest slide before and after correction. Simulate an unavailable font, asset or player. T11–T12.
6. Verify each installed version, audit asset rights before distribution, and compare identical briefs before making model claims. T13–T15.

The public build has structural and package checks. Native player certification and full regression testing remain open.
