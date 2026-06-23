# 小林式源码笔记方法

Use this reference to shape the article, not to copy wording from any source.

## Core Style

- Start from a reader problem, not from a code file.
- Ask concrete questions up front so the reader knows what will be answered.
- Explain background first, then pain points, then the project design, then why that design wins.
- Prefer mechanism summaries, analogies, diagrams, and comparisons over source-code dumps.
- Use short source snippets only when the text cannot explain the mechanism precisely enough.
- End important sections with a small takeaway, design principle, or interview-ready answer.
- Build a chain of curiosity. Each section should answer the previous question and create the next one.
- Keep the content original. Do not copy phrasing, jokes, identity markers, intros, or recurring verbal habits from any external author.

## Article Shape

Use this default structure for substantial notes:

1. H1: topic title, usually phrased as a concrete design question.
2. Opening: 8-15 short paragraphs that establish confusion, common wrong intuition, and why the source code is worth reading.
3. H2 sections with Chinese numbering: `一、二、三...`; prefer question-style or mechanism-style headings.
4. H3 subsections for mechanisms, steps, responsibilities, failure paths, or tradeoffs.
5. Mid-article comparisons: common approach vs actual project approach, repeated where helpful.
6. Design explanation: why the project chose this split, flow, abstraction, or constraint.
7. Closing: reusable design principles and a short answer suitable for interviews or review notes.

## Reasoning Chain

For every major mechanism, preserve this chain:

1. What problem exists?
2. Why the naive approach is insufficient.
3. What the project actually does.
4. Which files, abstractions, or call paths prove it.
5. Why this choice improves reliability, clarity, cost, safety, performance, or maintainability.
6. What a reader can learn for their own project.

## Visual Rhythm

- Use images to carry explanations, not to decorate.
- Put a visual after introducing a complex mechanism, before diving into details.
- Prefer multiple focused visuals over one overloaded all-in-one diagram.
- Good recurring visuals: layered architecture, execution loop, parent-child communication, state transition, pipeline, responsibility table, before/after comparison.
- When using image2 raster assets, prefer hand-drawn Chinese teaching diagrams with a light paper background, thick handwritten title, a concrete mechanism metaphor, scene props, numbered regions or central-scene callouts, arrows, check/cross marks, sticky notes, speech bubbles, and project-specific labels. Avoid both generic 3D robot/sci-fi dashboard scenes and clean PPT-style cards that look organized but do not teach the mechanism.
- Each image should have nearby text that explains what to look at.
- For substantial source notes, two diagrams is usually not enough. Use 5+ focused diagrams when the topic spans entrypoints, state, modules, loops, branches, and frontend effects.

## Source-Code Handling

- Do not paste full functions unless absolutely necessary.
- Prefer naming the file, symbol, and responsibility over copying code.
- When a snippet is used, keep it short and immediately explain the design point.
- Do not let a fenced code block be followed directly by another heading, image, or code block unless a nearby paragraph has already explained what the snippet proves. The reader should never have to infer the design meaning alone.
- Avoid turning the note into a commented source listing.
- Use snippets to prove decisive mechanisms: phase checks, router branches, state writes, queue pushes, fallback logic, safety checks.
- For the article's most important mechanism, prefer a short sequence of snippets in the same section when the source path itself is the point. A single snippet in every section can look source-backed while never actually walking through one mechanism deeply.
- Spread source evidence through the article instead of saving all file paths for the end.

## Tone

- Clear, conversational, and direct.
- Use analogies when they reduce cognitive load.
- Keep technical claims grounded in project evidence.
- Do not exaggerate certainty beyond what the code supports.
- Use short paragraphs and varied sentence lengths.
- Avoid a report-like voice dominated by tables, bullet lists, and symmetrical module inventory.
