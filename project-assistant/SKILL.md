---
name: project-assistant
description: Use when the user wants Codex to read a software project and write Chinese learning notes, explain architecture, module responsibilities, Agent design, call flows, execution loops, source-code design tradeoffs, collaboration mechanisms, or diagram-rich project study notes.
---

# 项目助手

## Overview

阅读项目后，围绕用户的问题写一篇原创中文学习笔记。笔记要像高质量源码长文一样：从读者困惑切入，沿着追问链拆源码机制，少贴整段源码但保留关键短片段，用多张图解释结构和流程，并讲清楚“为什么这样设计”。

## Reference Map

- Always read `references/project-reading-workflow.md` before exploring a project.
- Always read `references/xiaolin-note-method.md` before writing the note.
- Always read `references/source-note-standard.md` before writing any substantial source-code note, architecture note, Agent design note, call-flow note, or project deep dive.
- Always read `references/source-note-rubric.md` before finalizing any substantial saved note.
- Read `references/visual-guide.md` when the answer needs diagrams, generated images, architecture maps, process flows, or saved visual assets.
- Read `references/note-template.md` when saving Markdown notes and assets to disk.

## Workflow

1. Clarify the target project from the current workspace unless the user names another path.
2. Explore first with read-only commands. Prefer `rg --files`, `rg`, manifests, configs, docs, tests, and likely entrypoints.
3. Convert the user request into a question tree: background, current implementation, responsibilities, collaboration path, design tradeoffs, failure modes, and takeaways.
4. Build an evidence map from files, symbols, call chains, configs, and tests. Do not write the note from intuition alone.
5. Before drafting, turn the evidence map into a reader-facing追问链：误区/痛点 -> naive 方案为什么不够 -> 项目真实机制 -> 源码证据 -> 设计收益。
6. Before generating visuals, create a 视觉组合规划: choose which sections need image2 raster concept infographics and which need baoyu diagrams. For each image2 asset, write an image2 visual contract with reader question, Chinese title, visual metaphor, narrative template, scene/role props, teaching elements, 2-4 panels/lanes, short project-specific labels, arrows/callouts, source anchors, and forbidden generic elements. Image2 should feel like a hand-drawn teaching illustration plus mechanism diagram plus scene metaphor; a clean PPT card layout with only three empty panels and bullets is a failed image even if it is light-colored. For image-dense reference notes, plan several image2 visuals for reader tension, metaphors, tradeoffs, risks, and mental models instead of filling the asset budget only with flowcharts.
7. Draft the note in Chinese using the method reference and `source-note-standard.md`. Explain concepts with summaries, analogies, focused diagrams, short snippets, and causal chains.
8. Use short source snippets when they materially clarify a mechanism. Translate code into design meaning immediately after the snippet.
9. For orchestration-heavy systems, include a failure/boundary matrix that names failure type, owner, recovery path, and user-visible/front-end effect.
10. For substantial notes, run a self-audit against `source-note-standard.md` before finalizing. Revise if the note still reads like a module inventory, bullet-heavy report, over-fragmented outline, or shallow summary.
11. If producing a saved note, create `note.md` plus an `assets/` directory and embed all visuals with relative paths.
12. For substantial saved notes, run `python <project-assistant>/scripts/audit_source_note.py <note.md> --json`. Revise until it passes, or document why the note is intentionally outside the audit scope.
13. For substantial saved notes with 5+ visuals, run `python <project-assistant>/scripts/audit_visual_mix.py <note.md> --json`. If `image2_raster_ratio_below_target` appears, add original image2 raster concept visuals or explain why the topic genuinely requires mostly deterministic baoyu diagrams.
14. If the saved note includes image2 raster assets, save `assets/image2-briefs.json` and run `python <project-assistant>/scripts/audit_image2_briefs.py <note.md> --json`. Revise prompts and regenerate weak image2 assets if the audit shows missing structure, missing project anchors, missing visual metaphor, missing teaching elements, empty PPT-card composition, or generic 3D/robot/sci-fi decoration.
15. If the user provides reference articles, run `python <project-assistant>/scripts/profile_source_note.py compare --candidate <note.md> --reference <url-or-md> ...`. Use it to find structural drift; do not use it to copy wording or impersonate an author.
16. Score substantial saved notes with `references/source-note-rubric.md`. Revise if the score is below 16/20 or if `Originality and safety` or `Project truth` scores 0.
17. Finish with a concise report: saved path if any, key files read, diagrams generated, mechanical audit result, visual mix audit result, image2 brief audit result if applicable, reference-profile comparison result if applicable, any median-drift warnings and how they were handled, rubric score, self-audit result, and any uncertainty.

## Output Rules

- Write in Chinese by default.
- Do not paste large source-code blocks.
- Do not copy or paraphrase long passages from 小林文章.
- Do not reuse 小林文章原图 or remote image URLs as note assets.
- Do not imitate, impersonate, or claim to be any specific living author. Recreate only the general explanation method, structure density, visual rhythm, and logic chain; keep the project content original.
- Prefer Markdown plus local assets for full notes. If the user explicitly asks for chat-only output, answer in chat without saving files.
- If the project evidence is incomplete, mark the uncertain part explicitly instead of filling gaps with guesses.

## Visual Tool Policy

- Use `baoyu-diagram` for deterministic technical visuals: architecture diagrams, module relationship diagrams, flowcharts, sequence diagrams, state machines, data flow, and Agent collaboration maps.
- Use `imagegen` as the image2 route for raster visuals: original hand-drawn Chinese teaching illustrations with a light paper background, a mechanism metaphor, readable Chinese title, numbered panels or a central scene with surrounding callouts, short project-specific labels, arrows/callouts, and clear visual logic.
- For complex mechanisms, include at least one visual unless the user asks for text only.
- Prefer baoyu for source-derived structure and image2 for conceptual explanation, but do not let baoyu dominate an image-dense source note by default. In long notes calibrated against image-rich references, image2 raster visuals should carry the opening problem, analogies, tradeoffs, risk/cost metaphors, and reader mental models while baoyu handles exact topology and flow. Do not satisfy the image2 quota with cinematic 3D robots, sci-fi dashboards, floating documents, unlabeled generic AI scenes, or tidy presentation cards that lack a scene, character/prop, visual metaphor, sticky note/callout, and mechanism-specific arrows.

## Common Mistakes

- Starting with a final answer before reading the project.
- Explaining what code does line by line instead of extracting the design.
- Making one huge architecture diagram instead of several focused diagrams.
- Treating images as decoration. Every visual must answer a concrete reader question.
- Using the original article style as a license to copy the original article wording.
- Calling a flat card deck "image2" just because it has a pale background. If the image has no hand-drawn teaching scene, no concrete metaphor such as a toolbox/door/wall/workbench/ledger, and no visual teaching props such as sticky notes, speech bubbles, magnifiers, check marks, red crosses, code windows, or warning signs, regenerate it before delivery.
