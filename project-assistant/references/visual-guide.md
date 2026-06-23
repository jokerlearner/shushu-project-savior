# 图解与生图指南

Use this when the note needs visuals.

## Tool Choice

| Need | Tool |
| --- | --- |
| Architecture layers, module relationships, Agent collaboration | `baoyu-diagram` |
| Flowchart, sequence diagram, state machine, data flow | `baoyu-diagram` |
| Concept metaphor, cover image, explanatory scene | `imagegen` as the image2 route |
| Precise source-derived diagram with labels | `baoyu-diagram` |
| Visual analogy that does not need exact topology | image2 |

Use baoyu for 真实架构、调用链、状态机, sequence diagrams, data flow, Agent collaboration maps, and other deterministic structures where labels and arrows must match source evidence.

## Visual Planning

Before generating, list:

- Reader question the visual answers.
- Nodes, actors, or concepts.
- Direction of flow.
- Labels that must appear.
- What should be omitted to keep the image readable.

Also plan the visual portfolio before asset generation:

- `image2 raster`: original raster concept scenes for opening tension, analogy, engineering tradeoff, risk/cost metaphor, reader mental model, and "why the naive idea fails" moments.
- `baoyu diagram`: exact architecture, call chain, state machine, failure routing, request lifecycle, SSE/event flow, and Agent collaboration maps.
- For long image-dense source notes with 5+ visuals, target at least 35% `image2 raster` unless the topic is mostly exact protocol/control-flow evidence and raster scenes would become decorative.
- Do not copy reference article images, remote URLs, logos, character/persona markers, or a living author's distinctive visual identity. Recreate only the useful visual rhythm: frequent original concept visuals mixed with deterministic diagrams.

## Baoyu Diagram Defaults

- Use dark professional SVG style.
- Prefer one diagram per mechanism.
- Use Chinese labels when the note is Chinese.
- Save outputs under the note `assets/` directory when producing a saved note.
- Include both SVG and PNG if the baoyu workflow produces both; embed the most readable one in Markdown.

Recommended diagram types:

- Layered architecture: for subsystem boundaries.
- Sequence diagram: for request/response, parent-child Agent communication, tool execution.
- Flowchart: for loops, decision branches, error recovery.
- Responsibility table: for Agent roles or module duties.
- State machine: for lifecycle or mode changes.

## Image2 Defaults

Use image2 for raster visuals when a conceptual mechanism needs a reader-facing mental model. In source-code notes calibrated against image-rich articles, image2 should usually be a hand-drawn teaching illustration plus mechanism diagram plus scene metaphor, not a decorative scene and not a flat PPT slide.

The target image2 shape is an original hand-drawn Chinese educational diagram:

- White or pale paper background, thick black hand-written Chinese title, sketchy outlines, mild line wobble, restrained yellow/blue/green/orange/purple highlights, and a marker underline or highlight stroke where it helps scanning.
- A concrete visual metaphor that a reader can remember: toolbox, three doors, permission matrix, context wall, workbench, task post office, production line, review gate, ledger, traffic light, ladder, crowded desk, handoff card, or failure routing sign.
- At least one scene prop or teaching role: a cute original helper/robot/engineer figure, code window, file tree, laptop, magnifier, sticky note, speech bubble, lock, warning sign, checklist, chart card, database cylinder, or tool box. Do not copy any reference character, watermark, persona marker, or layout.
- A clear Chinese title inside the image, plus either 2-4 numbered panels/lanes or one central scene with surrounding callout cards.
- Arrows, dashed lines, braces, highlighter strokes, check marks, red crosses, speech bubbles, or warning badges that show causality, ownership, state change, filtering, isolation, risk, or tradeoff.
- Short labels tied to the current project, such as Agent names, state fields, request phases, artifacts, file names, event names, render targets, or failure types.
- If exact topology, exact field names, or long labels must be reliable, use baoyu instead of image2.

Treat these as image2 failure modes and regenerate before delivery:

- The image is only a title plus three/four empty rounded rectangles and bullet lists.
- The composition looks like a clean presentation card deck, dashboard slide, or UI wireframe instead of hand-drawn teaching notes.
- There is no scene prop, teaching role, sticky note, speech bubble, magnifier, code window, door/wall/toolbox/workbench/matrix, or other concrete metaphor.
- The arrows do not prove anything beyond left-to-right reading order.
- The labels could fit any AI project and do not mention project-specific Agent/state/event/artifact/source anchors.
- The image is cinematic 3D, glossy robot team, generic robots, sci-fi control room, glowing dashboard, neon server rack, floating document clutter, abstract data stream, or stock-business presentation scene.
- The image copies remote article images, original layouts, logos, watermarks, living-author persona markers, or distinctive reference-article assets.

Good image2 narrative templates:

- Central helper scene: a main agent/helper at a desk, with surrounding cards showing responsibilities, tools, state, and output.
- Left/right isolation: parent context vs child context, or single-agent overload vs split ownership, separated by a wall, lock, or gate.
- Three/four doors: permissions, filters, review gates, or recovery routes shown as staged checkpoints.
- Matrix/table board: tool permissions, producer/consumer assets, state fields, or risk ownership shown as a hand-drawn board with check/cross marks.
- Workbench/toolbox: a task is decomposed into tools, artifacts, and handoff cards.
- Production line/post office: a user request becomes intermediate assets and final visible output.
- Crowded desk/problem scene: why a naive plan overloads context, risk, or responsibility.
- Failure routing map: broken steps return to the responsible owner rather than becoming one generic error.
- Tradeoff balance or traffic light: where a design becomes worth its orchestration cost.

Before writing the image prompt, create an image2 visual contract:

```text
file: assets/image2-xxx.png
reader_question: <the reader question this image answers>
title: <short Chinese title that should appear in the image>
visual_metaphor: <concrete metaphor such as toolbox, review gate, context wall, production line, ledger, or traffic light>
narrative_template: <central helper scene | left/right isolation | three doors | matrix board | workbench | production line | crowded desk | failure routing | tradeoff balance>
scene_props: <helper figure, sticky notes, speech bubbles, magnifier, code window, file tree, lock, warning sign, toolbox, etc.>
layout: <2x2 panels | before/after | loop | risk split | tradeoff board | ladder>
panels: <2-4 panel names or lanes>
labels: <3-8 short labels tied to project concepts>
arrows_or_callouts: <what the arrows, numbers, highlights, or callouts prove>
source_anchors: <files, symbols, state fields, or runtime facts that justify the image>
teaching_elements: <check marks, red crosses, sticky notes, speech bubbles, warning signs, magnifier, code window, hand-drawn highlights>
negative_prompt: cinematic 3D, glossy robot team, sci-fi dashboard, floating documents, empty PPT cards, copied article image, watermark
```

For saved notes, keep these contracts in `assets/image2-briefs.json` so the visual choices can be audited. The manifest is not article content; it is a production record for the note assets.

Prompt shape:

```text
Use case: scientific-educational
Asset type: project learning note illustration
Primary request: <concept to explain>
Style/medium: hand-drawn Chinese educational cartoon infographic, white or pale paper background, thick black handwritten title, sketchy rounded panels, soft pastel highlights, marker underline, classroom note style
Composition/framing: <narrative template from the visual contract>, <visual metaphor>, 2-4 numbered regions or central scene with surrounding callouts, hand-drawn arrows/dashed lines/highlight strokes, readable short Chinese labels
Scene props: <helper figure / sticky notes / speech bubbles / magnifier / code window / file tree / lock / warning sign / toolbox / door / wall / workbench / matrix>
Content contract: title=<title>; labels=<labels>; arrows_or_callouts=<arrows_or_callouts>; source anchors=<source_anchors>
Constraints: no cinematic 3D, no glossy robot team, no sci-fi dashboard, no generic AI poster, no empty PPT cards, no floating document clutter, no brand logos, no watermark, no copied source article imagery, keep Chinese labels short and readable
```

Good image2 opportunities:

- Opening frame: "what problem are we really trying to understand?"
- Pain point scene: why the naive single-module or single-agent idea breaks.
- Analogy scene: field handoff as a production line, checkpoint as a flight recorder, memory as a desk note system.
- Tradeoff scene: speed vs safety, autonomy vs control, cost vs cache hit rate.
- Failure scene: where a broken step becomes visible to the user and where recovery resumes.

After generating assets, run:

```bash
python <project-assistant>/scripts/audit_visual_mix.py <note.md> --json
```

If `image2_raster_ratio_below_target` appears, add or replace visuals with real image2 raster explanations before adding more baoyu diagrams.

When the note includes image2 raster assets, also run:

```bash
python <project-assistant>/scripts/audit_image2_briefs.py <note.md> --json
```

If this audit fails, fix the image2 contracts and regenerate weak assets before finalizing. A note can have the right number of image2 files and still fail the visual goal if those images are generic decoration.

## Markdown Embedding

Place visuals near the paragraph that introduces the mechanism:

```markdown
![模块协作流程](assets/module-flow.png)
```

Every image needs nearby text explaining:

- what each major part means
- how the arrows or grouping should be read
- which project files support the diagram
- Keep the alt text descriptive and direct; avoid a repeated `图：` prefix on every image.

## Quality Checks

- Text labels must be readable.
- A diagram must not contain unrelated project details.
- The visual should reduce explanation length, not add a second thing to explain.
- If the diagram is uncertain, label it as an inferred view.
