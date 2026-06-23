# 源码长文标准

Use this before writing substantial project learning notes, architecture notes, Agent design notes, call-flow notes, execution-loop notes, or source-code deep dives.

## Core Goal

Write an original Chinese source-code explanation that reads like a real article, not a project report. The article should carry the reader through a chain of questions, show why naive ideas fail, use source evidence sparingly but decisively, and use diagrams as part of the explanation.

Do not imitate or impersonate any specific author. Extract only reusable article mechanics: question-driven structure, short paragraph rhythm, source-backed reasoning, and dense diagrams.

## Minimum Bar For Substantial Notes

When the topic is broad enough for a saved note:

| Dimension | Target |
| --- | --- |
| H2 sections | 7-10, with a mix of reader questions and concise mechanism/topic headings |
| H3 sections | 18+ when explaining multi-part mechanisms |
| H3/H2 density | When calibrated against reference long-form notes, broad H2 sections should often be split into smaller H3 mechanism questions rather than leaving many H2 sections as uninterrupted prose |
| H3 section coverage | When calibrated against reference articles, avoid giving nearly every H2 a nested H3 block; some opening, closing, or short argument sections should remain natural prose when local mechanism depth does not justify subheadings |
| H3 concentration | When calibrated against reference articles, avoid putting too many H3 subsections under one H2; if one major section becomes a role inventory or heading stack, move secondary questions back into prose or split the reasoning more naturally |
| H2 lead-ins | When calibrated against reference articles, avoid starting a major H2 section directly with an H3 or a hollow bridge such as "next"; add a short prose lead-in that explains why the local subsections matter |
| H2 visual closure | When calibrated against reference articles, avoid ending a major H2 section directly on an image; add a short prose close after the visual that explains what the diagram proves and how it leads to the next question |
| Adjacent visual runs | When calibrated against reference articles, avoid stacking multiple images back-to-back; separate focused visuals with mechanism prose that explains what changed from one diagram to the next |
| H3 numbering rhythm | Use numbered H3 headings sparingly; if reference profiles mostly use natural H3 questions or mechanism claims, avoid turning many subsections into `5.1/6.2` report-outline labels |
| Question heading rhythm | When calibrated against reference articles, avoid making almost every H2/H3 a `为什么/怎么/谁/是否` question; mix in mechanism, principle, boundary, and topic headings |
| Two-part heading rhythm | When calibrated against reference articles, avoid leaving too many H2/H3 headings as flat labels; use some `topic: mechanism/question/boundary` headings where the local section needs both a scan label and a reason to read on |
| Paragraphs | 100-280 paragraphs for long-form notes; avoid one-sentence-per-line fragmentation |
| Paragraph rhythm | Median paragraph length should usually be 35-75 Chinese characters; average should usually be 40-80 |
| Long paragraph ratio | When calibrated against reference articles, avoid a higher ratio of 180+ character paragraphs; shorten dense report-like blocks before splitting them into extra paragraphs |
| Short paragraph turn ratio | When calibrated against reference articles, keep enough sub-25-character complete-turn paragraphs to create article rhythm; tighten real transition, boundary, or takeaway paragraphs rather than splitting sentences mechanically |
| Compact paragraph turn ratio | When calibrated against reference articles, keep enough sub-35-character compact paragraphs so prose does not become evenly weighted report text; tighten real bridge, boundary, or takeaway paragraphs in the 35-50 character range rather than adding slogan fragments |
| Diagrams | 5+ focused diagrams for complex systems |
| Visual tool mix | For image-dense saved notes, include a deliberate mix of image2 raster concept visuals and baoyu diagram assets; use image2 raster for original opening/problem/analogy/tradeoff scenes and baoyu diagram for exact architecture, call flow, state machine, and source-derived collaboration maps. Image2 visuals should look like hand-drawn teaching illustrations with concrete metaphors and scene props, not tidy PPT card decks |
| Global visual density | When calibrated against image-dense references, keep paragraphs per image within the reference rhythm by adding mechanism-bearing visuals or tightening prose; do not add decorative filler |
| Code snippets | 4-12 short snippets, usually under 15 lines each |
| Code explanation proximity | When calibrated against source-code articles, most code snippets should be followed immediately or very nearby by prose that translates the snippet into mechanism, state change, boundary, or design payoff |
| Source depth cluster | When calibrated against source-code articles, at least one key H2 should often contain a sustained source walk-through with several short snippets; avoid spreading one snippet per section so evenly that no mechanism is proven deeply |
| Code snippet locator | When a topic-nearest reference uses first-line file/path comments inside snippets, consider the same pattern for important snippets so code evidence remains scannable without forcing readers to backtrack to the previous paragraph; when references rarely use them, avoid adding locator comments to every code block like a generated report |
| Lists/tables | Use only when they clarify comparison; prose should dominate |
| Structured pauses | For long notes, include enough article-body list items or compact steps to give readers scanning anchors; avoid zero-list pure prose when exemplar articles use recurring question, step, or principle lists |
| Visual emphasis | Use bold emphasis for decisive concepts, step names, boundaries, and takeaways; compare both total count and per-paragraph density so long notes do not become visually flat; avoid completely un-emphasized long prose when exemplar articles use strong emphasis as scanning anchors; do not wrap a whole chain of adjacent questions in one bold span |
| Opening visual | When the reference set uses article images before the first H2, consider an original opening overview diagram that frames the whole question before the source walkthrough |
| Opening visual position | When reference profiles place opening visuals early, do not bury the first overview image after a long prose or list setup; let it frame the question before the opening becomes a mini article by itself |
| Opening paragraph count | When calibrated against reference articles, avoid letting the opening prose become a full mini article before the first H2; merge, tighten, or move redundant opening paragraphs while preserving reader tension |
| Opening link density | Keep dense source and table-of-contents links out of the opening; establish the reader problem before turning the article into navigable source evidence |
| Thematic breaks | When calibrated against exemplar articles that use horizontal rules, add occasional Markdown `---` between major article phases; do not use them as delivery, source-index, audit, or report separators |
| Evidence | Woven into sections, not only dumped at the end |
| Heading quality | 65%+ of H2/H3 headings should be questions or mechanism claims |
| Image explanation | 80%+ of images should have nearby explanatory prose |
| Image follow-up rhythm | When calibrated against reference articles, avoid letting most images be followed immediately by long caption-like paragraphs; after the mechanism has been introduced before the visual, let some diagrams land with a short takeaway or bridge before longer explanation continues |
| Image-reference phrasing | Explain visuals through surrounding mechanism prose; avoid every image explanation starting with explicit phrases such as `这张图` or `上图` when reference profiles use diagrams more naturally |
| Image alt text | Use direct visual descriptions in Markdown alt text; avoid every image alt starting with fixed prefixes such as `图：` or `图片：` |
| Image section coverage | When calibrated against exemplar articles, diagrams should cover most major H2 sections, not cluster only in the first half |
| Image-rich sections | When calibrated against image-dense exemplar articles, complex H2 sections should often contain multiple focused visuals, while short closing, recap, interview-answer, or single-argument sections may need only one strong visual |
| Visual rhythm distribution | When calibrated against exemplar articles, avoid giving most H2 sections the same image count, especially a formulaic two diagrams per section; let local mechanism depth determine image count |
| Section closure | 70%+ of H2 sections should end with a takeaway, transition, or design principle |
| Opening tension | Opening should contain 3+ concrete questions and at least one clear confusion/tension signal |
| Opening question density | When calibrated against reference articles, avoid turning the opening into a questionnaire; once the curiosity is established, convert redundant questions into claims, contrasts, or promises |
| Body question rhythm | When calibrated against reference articles, keep concrete mechanism questions alive after the opening; avoid a body that settles into uninterrupted report-style explanation |
| Example and analogy rhythm | When calibrated against reference articles, keep enough project-specific examples, scenarios, or analogies to make abstract mechanisms concrete; do not copy exemplar stories, persona markers, or author-specific phrasing |
| Comparison density | 55%+ of H2 sections should contrast naive intuition, common design, or expected behavior with project reality |
| Reader guidance | When calibrated against exemplar articles, keep enough reader-facing turns such as `注意看`, `真正关键的是`, `到这里`, and `换句话说` to guide the reasoning chain without copying any author's voice |
| Direct reader address | When calibrated against exemplar articles, keep enough natural `你`/`我们`/`读者` turns to pull the reader through source decisions; avoid a detached project-report voice, but do not force pronouns into every paragraph |
| Reader-address opener rhythm | When calibrated against exemplar articles, avoid starting too many prose paragraphs with `你`/`我们`/`读者`; reader orientation should come from varied mechanism prose, not a repeated paragraph-opening habit |
| Explicit transition phrase density | Reader guidance should come from concrete mechanism prose, not heavy repetition of fixed phrases such as `注意看`, `真正关键`, `到这里`, or `换句话说`; reduce these when reference profiles show much lower explicit-transition density |
| Generic causal-marker rhythm | When calibrated against reference articles, avoid letting too many prose paragraphs lean on repeated `因为`/`所以`/`因此`/`关键是`-style connectors; turn some into specific mechanism claims, state transitions, or source-backed consequences |
| Inline code density | When calibrated against exemplar articles, avoid wrapping every class, field, and file name in backticks; reserve inline code for decisive source anchors |
| Source identifier load | When calibrated against exemplar articles, avoid packing too many raw file, function, event, or field identifiers into prose paragraphs; after the first decisive source anchor, turn secondary names into natural Chinese mechanism labels where the context is clear |
| Source/link anchors | When calibrated against exemplar articles or web-published notes, avoid leaving every decisive file path as inert text; link key local files, section anchors, or supporting references where they help evidence navigation; also avoid concentrating too many source links in one H2 so a mechanism section does not become a local source index |
| Artifact meta signals | Keep delivery/audit metadata out of the article body; saved notes should not end with `自检`, `源码索引`, rubric notes, or imitation-safety disclaimers |

If the user asks a small question, scale down naturally. Do not inflate a tiny answer.

## Article Shape

1. Hook with a concrete reader confusion.
2. Explain why the obvious answer is incomplete.
3. Name the real design found in the project.
4. Show the first source-backed mechanism.
5. Repeat the mechanism chain for each major subsystem.
6. Add comparison sections: common design vs project design.
7. Add failure/safety sections when the project has permissions, state, retries, errors, or fallbacks.
8. End with an interview-ready answer or reusable design principle.

The opening should make the reader want to continue. It should usually contain multiple concrete questions, a common-but-incomplete intuition, and a promise that the source code changes the answer. Do not start with a table, role list, or final conclusion.

When `profile_source_note.py compare` flags high `opening_paragraphs_before_h2`, inspect `opening_paragraph_contexts`. Fix by merging adjacent paragraphs that say the same thing, moving detailed roadmap prose into the first H2, or converting redundant prose into a compact question list. Do not remove the core wrong intuition, source-reading promise, or first visual frame just to lower the count.

The opening may include one or two useful navigation anchors, but it should not start as a dense source index. If most opening blocks contain source-file links, move those links into the later sections where each file is actually explained. Keep the opening focused on reader tension, wrong intuition, and the question chain.

The ending should also read like an article. Put mechanical audit results, rubric score, assumptions, uncertainty, source index, and safety notes in the final assistant report or a separate audit record, not as `自检` or delivery metadata inside `note.md`.

## Question-Driven Headings

Prefer headings that either sound like the reader's next question or name the mechanism being unpacked:

- `一、先搞明白：这个模块到底解决什么问题？`
- `二、为什么不能只用一个万能 Agent？`
- `三、请求进来以后，第一棒是谁接？`
- `四、状态是怎么在几个模块之间流动的？`
- `五、出错以后，系统凭什么还能继续？`
- `六、回到原题：这个设计到底赢在哪里？`
- `三、六个 Agent 的运行时装配机制`
- `四、共享状态黑板：协作机制不靠聊天`
- `七、DataAnalyst 和 CodeWizard 的图表边界`

Avoid headings that are only inventory labels:

- `模块职责`
- `代码分析`
- `实现细节`
- `总结`

For long notes, the mechanical audit checks that most H2/H3 headings are either reader questions or mechanism claims. A heading such as `模块职责` usually fails because it does not create a reason to keep reading. But do not over-correct by turning almost every H2/H3 into a question; a natural source article mixes questions with concise mechanism, principle, boundary, and topic headings.

When a reference-profile comparison flags low `h3_per_h2`, inspect H2 sections with few or zero H3 headings first. Add H3 headings only where they reveal real mechanism turns, ownership boundaries, failure branches, or tradeoff pivots. Do not add decorative subheadings just to raise the count; each new H3 should help a reader predict the next question.

When `profile_source_note.py compare` flags high `h3_section_ratio`, inspect whether the article has become too uniformly nested. Reference-like source notes often let short openings, closings, bridge sections, or single-argument sections remain as prose. Do not add or keep H3 headings just because every H2 feels like it should have a local outline; fold weak one-off H3 headings back into the surrounding explanation.

When `profile_source_note.py compare` flags high `max_h3_per_h2`, inspect `h3_dense_sections` first. A single H2 with too many H3 headings often reads like a role inventory or generated outline even when the total H3 count is reasonable. Keep the most important mechanism questions as H3 headings, and fold secondary prompts such as "where is the boundary" or "what is the difference" back into prose when the surrounding paragraphs already answer them.

When `profile_source_note.py compare` flags high `h2_direct_h3_ratio`, inspect the listed H2 sections. A major section that opens immediately with an H3 often feels like a report outline: the reader sees a nested table of contents before understanding the local problem. Add one short prose lead-in after the H2 that reconnects the section to the previous question, names the tension, and explains why the following H3 breakdown is needed.

When `profile_source_note.py compare` flags high `thin_h2_lead_ratio`, inspect `thin_h2_lead_contexts`. This is different from direct H3 jumping: the section technically has prose, but the prose may be too empty to carry the reader, such as "继续往下走" or "现在看入口". Fix by turning the bridge into one concrete sentence that links the previous section to the next mechanism. Do not pad every H2 with long filler; the point is to remove hollow transition stubs.

When `profile_source_note.py compare` flags high `h2_image_tail_ratio`, inspect `h2_image_tail_contexts`. A section ending directly with an image often feels like the generated asset is doing the closing work. Fix by adding one concrete sentence after the image that states the mechanism takeaway, boundary, or next question. Do not add a caption-like filler sentence; the closing prose should make the section's argument land.

When `profile_source_note.py compare` flags high `adjacent_image_pair_ratio`, inspect `adjacent_image_run_contexts`. Back-to-back images often make the reader consume several diagrams as one asset bundle instead of understanding the mechanism turn each diagram proves. Fix by adding one short explanatory paragraph between adjacent visuals, or by removing/merging the weaker visual when the two diagrams prove the same point. Do not insert filler captions; the prose between images should name the state change, ownership shift, failure branch, or design tradeoff that distinguishes the next visual.

When `profile_source_note.py compare` flags high `numbered_h3_ratio`, keep the H3 count but remove mechanical subsection numbering where it makes the article read like a report outline. Prefer natural H3 questions or mechanism claims, such as `为什么字段比聊天可靠？` or `CodeWizard 为什么必须隔离代码执行？`. Keep numbering only when it helps a local sequence that the reader must follow.

When `profile_source_note.py compare` flags high `question_heading_ratio`, keep the reader-facing logic but rewrite some H2/H3 headings into mechanism or boundary claims. Do not delete useful subsections; change titles such as `为什么 X？` into `X 的运行机制`, `X 的责任边界`, `X 到 Y 的路径`, or `X 的工程取舍` when the surrounding prose already asks the question.

When `profile_source_note.py compare` flags low `heading_colon_ratio`, inspect `non_colon_headings`. This does not mean every heading needs a colon. It means the article may have too many flat inventory labels and too few two-part headings that bind a scan label to the actual mechanism turn, such as `请求入口：普通问答怎么变成长任务`, `失败边界：谁负责接住`, or `状态字段：为什么比聊天可靠`. Revise only headings where the second half makes the local question, path, boundary, or tradeoff clearer.

When `profile_source_note.py compare` flags low `body_question_paragraph_ratio`, inspect `body_question_section_hits`. The opening may already ask enough questions, but the body can still drift into report voice if later sections only explain. Add or revise a few paragraphs into real mechanism questions where a reader would naturally pause: `入口层到底做不做研究？`, `字段为什么比聊天可靠？`, `失败以后用户到底看见什么？`. Do not sprinkle empty question marks or convert every paragraph into a question; use questions only when they move the local reasoning forward.

When `profile_source_note.py compare` flags low `example_paragraph_ratio`, inspect `example_section_hits`. The body may be logically correct but too abstract if mechanisms are explained only as responsibilities, fields, or calls. Add project-specific examples, scenarios, or analogies where they reduce cognitive load: a state field can be understood as an Agent handoff sheet, a chart failure can be treated as a boundary case owned by the chart path, or a retry branch can be shown as a user-visible recovery scene. Do not copy reference article examples, jokes, or persona markers; the example must come from the current project.

## Mechanism Chain

For every important mechanism, preserve this order:

1. Reader misconception or naive plan.
2. Why it fails in this project.
3. The actual code path or abstraction.
4. One compact source snippet or exact symbol/file reference.
5. What state changes or side effects happen.
6. Why this is a good tradeoff.
7. A short takeaway.

If a section only lists fields or responsibilities, rewrite it into a mechanism chain.

For broad notes, most H2 sections should contain some contrast: what a reader might assume, what a simpler design would do, and what the project actually does. This contrast is what turns a project summary into an explanatory source-code article.

Use lists as reading pauses, not as a replacement for explanation. Good list moments are opening question maps, step-by-step execution paths, boundary checklists, failure owner summaries, and interview-ready recap points. If reference-profile comparison flags `list_items`, add real structured pauses near mechanisms that already need scanning support; do not convert whole sections into bullet-heavy reports.

Use bold emphasis to create a second scanning layer. Good emphasis targets are mechanism names, phase transitions, responsibility boundaries, failure owners, and design conclusions. Do not bold whole paragraphs, decorative adjectives, borrowed phrasing, or a multi-question chain that should remain readable prose. If reference-profile comparison flags low `strong_emphasis_density`, add emphasis where it helps the reader find the article's real pivots across a long note. If it flags `strong_question_chain_count`, keep the questions in prose and emphasize only the mechanism anchor, such as the state boundary, failure route, or responsibility split.

When a decisive term is also a source link, put emphasis inside the link label, such as `[**BaseAgent.add_message()**](path)`, or let link styling carry the anchor. Do not wrap the full Markdown link in `**...**`; source-level emphasis samples should expose the rendered term, not delivery syntax.

If `median_drift_warnings` flags high `strong_emphasis_count`, revise in the opposite direction: remove decorative bold spans while keeping the few anchors that carry real mechanism, boundary, or takeaway meaning. Use `top_strong_emphasis_spans` to find repeated or habit-like bolding first. Do not reduce emphasis mechanically below the project truth needs; the goal is an article-like scanning layer, not a flat report.

Use thematic breaks only as article rhythm. In a long source note, a Markdown `---` can mark a real phase shift, such as from opening tension to source walkthrough, from normal flow to failure boundary, or from mechanism analysis to final design judgment. Do not add horizontal rules around source indexes, self-audits, rubric notes, or delivery metadata inside `note.md`.

## Diagram Plan

For complex notes, create multiple focused visuals instead of one overloaded architecture chart. Good diagram set:

- Overall architecture or responsibility map.
- Request/call-flow sequence.
- Shared state or data model ownership map.
- Execution-loop or state-machine flowchart.
- Before/after or naive-vs-project comparison.
- Safety, error recovery, permission, or fallback boundary diagram.
- Failure/boundary matrix that names failure type, owner, recovery path, and user-visible/front-end effect when the project has multi-step orchestration.

Each diagram must answer a specific reader question. Put it near the paragraph that introduces that question.

After every important diagram, add nearby prose that tells the reader what to look at: left/right sides, arrows, ownership, state changes, risk boundaries, or why the diagram changes the interpretation.

For image-dense source notes, also check the first paragraph after each visual. If every image is followed by a long caption-like explanation, the note can feel like a delivery deck even when `explained_image_ratio` passes. A good pattern is: introduce the mechanism before the diagram, place the visual, then land the diagram with one compact takeaway or bridge before continuing the longer source explanation. Do not add slogan fragments; the short follow-up should name a real mechanism, boundary, state change, or tradeoff.

Do not make every diagram paragraph start with a fixed pointer such as `这张图...`. If `profile_source_note.py compare` flags high `explicit_image_reference_ratio`, rewrite those paragraphs as normal mechanism prose: lead with the concept, boundary, state change, or risk split, and let the image sit inside that reasoning instead of being announced as a deliverable artifact.

Do not make every Markdown image alt text start with `图：`. Alt text should name the visual directly, such as `六个 Agent 的运行时协作循环`, because the Markdown syntax already tells readers and tools that this is an image. If `profile_source_note.py compare` flags `image_alt_prefix_ratio`, remove repetitive figure prefixes while keeping descriptive, accessible alt text.

For long reference-calibrated notes, also check distribution. A note with enough total diagrams can still feel text-heavy if diagrams only appear in early architecture sections. If `profile_source_note.py compare` flags low `image_section_coverage`, add focused diagrams to the uncovered H2 sections where a visual would clarify flow, ownership, boundary, or tradeoff.

## Failure Boundary Matrix

For orchestrated systems, Agent systems, workflow engines, tool runners, permissioned operations, retries, or streaming frontends, do not stop at "there is error handling". Add a compact failure/boundary matrix in prose, diagram, or a small table.

The matrix should answer four questions:

1. Failure type: what can go wrong, such as missing sources, unsafe code, bad JSON, exhausted retries, stale state, or UI stream errors.
2. Owner: which Agent, module, route, worker, or frontend component is responsible for detecting or containing it.
3. Recovery path: what the code does next, such as retry, fallback, route back to search, revise text, skip a chart, emit an error event, or complete with caveats.
4. User-visible effect: what the user or frontend sees, such as `critic_feedback`, `chart`, `report_draft`, `error`, partial output, or a changed phase.

This section turns vague "robustness" into source-backed engineering judgment. If the project has no meaningful failure boundary, say so explicitly instead of fabricating one.

## Source Snippets

Use snippets as proof, not decoration.

- Keep snippets short, usually under 15 lines.
- Prefer the smallest code that proves the mechanism: dispatcher, state transition, registry, branch condition, error fallback, interface boundary.
- Immediately explain the design meaning after the snippet.
- If a snippet is followed by another heading, image, or snippet before any explanatory prose, it usually reads like dumped evidence. Move or add a short interpretation paragraph right after it unless the code block is intentionally self-contained in a local sequence.
- In a broad source note, do not only distribute snippets evenly across H2 sections. Pick the mechanism that most needs proof, then trace it through several short snippets in the same H2 so the reader sees a real code path rather than isolated samples.
- Do not paste long generated files, whole prompts, vendored code, lockfiles, or giant functions.
- Use inline code spans sparingly. Backticks should mark source anchors the reader may want to search for, not every repeated Agent name, phase name, or prose concept. If `profile_source_note.py compare` flags high `inline_code_density`, remove decorative backticks before changing the substance. If `inline_code_repeat_extra_ratio` is high, inspect `repeated_inline_code_spans`: keep repeated backticks only when the later mention is still an exact searchable symbol, otherwise let prose carry the second and third mention.
- Keep source identifiers from becoming the prose itself. A paragraph that strings together several file names, function names, event names, or field names often reads like a source index even when it is technically correct. If `profile_source_note.py compare` flags high `ascii_identifier_density`, inspect `ascii_identifier_contexts`: keep the first source anchor that proves the mechanism, then rewrite repeated or secondary identifiers into Chinese mechanism labels such as "状态黑板", "图表生成三步", "前端事件流", or "返工分支" where precision is not lost.
- When saving a Markdown note inside the same workspace, turn decisive source file paths into relative Markdown links near the paragraph where they are used. Prefer links woven into the explanation over a tail `源码索引`; the reader should be able to jump from a claim to the backing file without the article becoming a generated report.
- If a topic-nearest source article puts compact source locators on the first line of code blocks, use the same mechanic for important snippets: start the block with a short comment such as `# backend/app/router.py` or `// src/tools/AgentTool.tsx:72`. Keep the nearby prose link when it is useful, but make the snippet itself scannable. Do not add locator comments to prompt text, YAML examples, or conceptual pseudocode where a file path would be false precision. If reference comparison flags high `code_locator_comment_ratio`, remove mechanical locator comments from snippets that already have nearby source links or whose file context is clear from the prose.

## Rhythm

Use short paragraphs. A long-form source note should feel like a guided walkthrough:

- Mix short questions, direct claims, source evidence, and analogies.
- Break paragraphs when the reader's mental state changes.
- Do not split every sentence into its own paragraph. Short-paragraph rhythm still needs complete thought units.
- After drafting, check median and average paragraph length. If the median is below 35 Chinese characters, merge adjacent lines that belong to the same thought.
- If `profile_source_note.py compare` flags `long_paragraph_gt180_ratio`, inspect `long_paragraph_contexts` first. Rewrite the dense paragraph into a shorter causal claim, remove duplicated explanation, or split only when the split creates a real reasoning turn. Do not add extra paragraphs blindly if the candidate is already near the reference paragraph-count ceiling.
- If `profile_source_note.py compare` flags low `short_paragraph_lt25_ratio`, inspect `short_paragraph_contexts` and nearby 25-40 character transition paragraphs. Tighten a few real bridge, boundary, or takeaway paragraphs into short complete thoughts. Do not create fragments, slogan lines, or extra paragraph count just to raise the metric.
- If `profile_source_note.py compare` flags low `compact_paragraph_lt35_ratio`, inspect `compact_paragraph_contexts` and `near_compact_paragraph_contexts`. Tighten a few real 35-50 character bridge, boundary, or takeaway paragraphs into compact complete turns. Do not split one sentence into multiple fragments or add empty slogan lines.
- Avoid long bullet runs. If a list grows beyond 6 items, ask whether it should become prose, a table, or a diagram.
- Use reader-guidance transitions such as `注意看`, `真正关键的是`, `到这里答案就清楚了`, `你可能会问`, `换句话说`, or `你会发现`, but only when they fit naturally. If reference-profile comparison flags low `reader_guidance_density`, revise by adding real reasoning turns, not by sprinkling empty catchphrases.
- If `profile_source_note.py compare` flags low `reader_address_density`, inspect `low_reader_address_sections` and add natural reader turns such as `你看`, `我们回到源码`, or `读者真正要抓住的是` where a mechanism changes. Do not add pronouns mechanically, and do not copy any specific author's verbal habits.
- If `profile_source_note.py compare` flags low `example_paragraph_ratio`, inspect `example_section_hits` and add examples only to sections where an abstraction needs a concrete project scene. Good candidates are runtime handoff, shared state, failure recovery, frontend event flow, and tradeoff sections; avoid unrelated analogies or borrowed exemplar stories.
- If `profile_source_note.py compare` flags high `causal_marker_paragraph_ratio`, inspect `causal_marker_contexts`. Rewrite repeated `关键是`, `因为`, `所以`, `因此`, or `这也是` paragraphs into concrete mechanism claims or source-backed consequences where the causal relation is already clear. Do not remove causal connectors that carry a real logical turn; reduce only formulaic scaffolding.

End most H2 sections with a real closure sentence. Good closure either states the design principle, explains why the next section follows, or gives an interview-ready takeaway. Do not let a section end immediately after a code block, asset list, or isolated implementation detail.

## Mechanical Audit

When a saved note is substantial, run:

```bash
python <project-assistant>/scripts/audit_source_note.py <note.md> --json
```

Use the result as a floor, not a substitute for judgment. Passing the audit does not prove article quality; failing it means revise before final delivery unless the note is intentionally small.

The audit includes both mechanical and qualitative proxies:

- Structure density: headings, paragraphs, diagrams, snippets.
- Paragraph rhythm: median and average paragraph length.
- Question/mechanism heading ratio.
- Image explanation proximity.
- H2 section closure ratio.
- Opening question/tension count.
- Example and analogy paragraph rhythm.
- Naive-vs-project comparison density.
- Failure/boundary matrix coverage for orchestration-heavy notes.

## Reference-Calibrated Comparison

When the user provides reference articles or exemplar notes, also run a profile comparison:

```bash
python <project-assistant>/scripts/profile_source_note.py compare --candidate <note.md> --reference <url-or-md> --reference <url-or-md>
```

This comparison extracts structure only: heading counts, paragraph rhythm, image/code density, image-section coverage, inline-code density, opening questions, body question rhythm, example/analogy rhythm, section closure, comparison density, reader-guidance density, and direct reader-address density. Use it to detect structural drift, not to copy vocabulary, jokes, examples, image assets, or author identity.

If the reference set is much longer or more visual than the current project note, allow project-size floors for diagrams, code blocks, and paragraphs, but keep rhythm and mechanism-chain ratios close enough to the reference range.

The `reader_guidance_density` metric is not a license to imitate a named author. It measures whether the note contains enough reader-facing turns to connect mechanisms into a guided article: questions, `注意看`, `真正关键的是`, `到这里`, `换句话说`, and similar transitions. A low score means the note may still read like a polished report instead of a live explanation.

The `reader_address_density` metric is a narrower report-voice check. It measures direct reader-address turns such as `你`, `我们`, and `读者` in prose paragraphs. A low score means the note may explain correct facts while keeping the reader outside the source walk-through. Fix it with natural orientation sentences at mechanism turns, not by stuffing pronouns into otherwise complete paragraphs or imitating a specific author.

The `reader_address_starter_ratio` metric catches the opposite over-correction. A note may have enough direct reader address but start too many paragraphs with `你`, `我们`, or `读者`, which makes the guidance feel mechanical. Use `reader_address_starter_contexts` to rewrite some paragraph openings into concrete mechanism claims such as "源码显示", "关键约束是", "先看入口", or "这段代码证明", while keeping natural reader address inside the paragraph when it still helps orientation.

The `explicit_transition_density` metric catches the opposite failure: a note may have enough reader guidance but rely too heavily on a small set of visible transition phrases. A high score usually means the article is being held together by repeated `注意看`, `真正关键`, `到这里`, or `换句话说` markers. Use `top_explicit_transition_phrases` and `explicit_transition_contexts` to find the repeated local patterns. Fix by rewriting those sentences into specific mechanism claims, causal links, or source-backed transitions; do not remove useful reasoning turns just to lower the count.

The `causal_marker_paragraph_ratio` metric catches a subtler generated-report rhythm. It counts prose paragraphs that contain generic causal or conclusion markers such as `因为`, `所以`, `于是`, `因此`, `这就`, `这也是`, `关键是`, or `真正`. These words are useful, but when too many paragraphs rely on them, the article can feel like every sentence is being mechanically justified. Use `causal_marker_contexts` to find repeated scaffolding, then rewrite some paragraphs so the mechanism itself carries the logic: name the state transition, ownership boundary, or source-backed consequence directly.

The `inline_code_density` metric catches the opposite failure: a note may be source-backed but visually overloaded with backticked identifiers. High-quality source articles usually let prose carry the reasoning and reserve inline code for the few symbols that truly anchor a mechanism.

The `inline_code_repeat_extra_ratio` metric catches a narrower version of the same problem: the article may correctly introduce a source symbol once, then keep wrapping later mentions in backticks after the reader already has the anchor. Use `repeated_inline_code_spans` to decide case by case. Repeated inline code is fine for exact event names, commands, or fields that remain the subject of the sentence; it is decorative when a later phrase can become "the hand-written streaming path", "the phase field", or another natural project-specific name.

The `ascii_identifier_density` metric catches raw source-token load in prose paragraphs. It ignores fenced code blocks and uses a compact boundary scan so natural embedded terms are less important than file paths, dotted calls, snake_case fields, event names, and identifier lists. A high score usually means the note fixed inline-code overuse by leaving too many bare source names in the sentence. Use `top_ascii_identifiers` and `ascii_identifier_contexts` to decide what should remain as a source anchor and what can become a Chinese mechanism label after the first mention.

The `code_explanation_ratio` metric catches orphaned code blocks. It asks whether each fenced code snippet is followed by nearby paragraph or list prose before the next heading, image, or code block interrupts the flow. A low value means snippets may be proving that code exists without telling the reader what the code changes about the design. Fix by adding immediate interpretation after the snippet: branch meaning, state mutation, responsibility boundary, side effect, or tradeoff. Do not add filler such as "the code is shown above".

The `max_code_blocks_per_h2` metric catches shallow source distribution. A note can have enough total snippets but still read like a polished architecture report if every major section receives only one isolated proof point. If this warning appears, inspect `code_dense_sections` and `code_section_counts`; deepen one key mechanism with several short, consecutive snippets only when that local code path truly needs a closer walk-through. Do not add decorative snippets or paste long functions just to raise the number.

The `code_locator_comment_ratio` metric catches both missing and excessive source-locator comments. It counts code blocks whose first content line contains a compact file/path locator such as `# backend/app/state.py` or `// src/tools/AgentTool.tsx:72`. Treat this as a topic-nearest-reference signal, not a universal style law: if the provided reference set has a high median, inspect `missing_code_locator_blocks` and add locators only to real source snippets; if the reference median is low and the candidate is high, inspect `code_locator_comments` and remove mechanical locator comments from snippets that are already introduced by source-linked prose.

The `link_density` metric catches inert evidence anchors. A note may name many files, classes, or sections but leave them as plain text, which makes source-backed reading harder than web-style source notes with navigable anchors. Fix by linking decisive local source files, local section anchors, or real supporting references near the relevant claim. Do not add decorative links, duplicate a source index, or link every repeated symbol.

The `max_links_per_h2` metric catches source-anchor concentration. A note can have a healthy global `link_density` but still overload one H2 with many repeated file, symbol, or event links, making that section feel like a local source index. Use `link_dense_sections` and `section_link_counts` to find the overloaded H2. Fix by keeping the first decisive source anchor and removing repeated or decorative links from later mentions; do not unlink the evidence that proves a new mechanism.

The `image_section_coverage` metric catches clustered visuals. It asks whether diagrams are distributed across the article's major questions. Use it to add original, project-specific diagrams where they clarify a mechanism; do not reuse reference-article images or add decorative filler.

The `image_rich_section_ratio` metric catches both formulaic "one H2, one diagram" drafts and over-produced "every H2 gets multiple diagrams" drafts. It counts H2 sections with at least two images. A low score against image-dense references means complex sections may need multiple small, focused visuals that explain separate mechanism turns. A high median-drift warning means even short closing, recap, interview-answer, or single-argument sections are receiving default visual pairs. Fix low scores by adding original project-specific diagrams next to real reasoning pivots; fix high warnings by removing or merging the weaker visual in short sections. Do not duplicate a diagram or add decorative covers just to raise the count.

The `image_section_counts` detail shows the image count for each H2 section. Use it when a visual budget adjustment remains after comparison: inspect zero-image or one-image sections first, then add diagrams only where a real mechanism, ownership boundary, state transition, or tradeoff becomes clearer. Do not add decorative diagrams just to approach a reference article's raw image count.

The `dominant_image_count_section_ratio` and `two_image_section_ratio` metrics catch template-like visual allocation. A note can have enough images and enough image-rich sections while still feeling generated if most H2 sections contain exactly the same number of diagrams. Use `image_section_counts` and `dominant_image_count_sections` to move, merge, or remove diagrams only when the section's local mechanism no longer justifies the repeated image count. Preserve image explanation quality; do not shuffle visuals randomly just to satisfy the metric.

The `image_section_load` detail ranks H2 sections by paragraph count per image and includes H3 count. Use it after `image_section_counts`: a section can have two diagrams and still be visually thin if it contains many paragraphs or many nested mechanisms. Revise the highest-load sections first with focused diagrams that split dense mechanism runs into smaller visual claims.

The `paragraphs_per_image` metric catches global visual density. A note may cover every H2 section and still feel text-heavy if each image has to carry too many paragraphs. Fix this by adding original visuals only where they split a real mechanism, state transition, ownership boundary, failure route, or design tradeoff. Do not add decorative diagrams just to lower the ratio. When this metric appears as a `median_drift_warnings` item rather than a hard miss, use the attached `image_section_load` list to revise the densest H2 sections first.

The `long_paragraph_gt180_ratio` metric catches dense prose blocks that survive average and median paragraph checks. It strips Markdown link targets before counting, then records paragraphs whose readable text exceeds 180 characters. Use `long_paragraph_contexts` to shorten repeated explanations, move secondary details into nearby prose, or split only where the paragraph contains two real reasoning turns. This is not a call to create one-sentence fragments.

The `short_paragraph_lt25_ratio` metric catches the opposite rhythm failure: a long note can pass average and median paragraph checks while still lacking short, complete transition or takeaway beats. It strips Markdown link targets before counting, then records short paragraphs in `short_paragraph_contexts`. A low value means the note may read like evenly weighted report prose. Fix by tightening a few real bridge, boundary, or conclusion paragraphs; do not split sentences mechanically or add empty slogan lines.

The `compact_paragraph_lt35_ratio` metric catches a broader version of the same rhythm issue. A note can have enough sub-25 turns but still keep too many paragraphs in the same medium-length band, which makes the article feel uniformly paced. It strips Markdown link targets before counting, records existing compact turns in `compact_paragraph_contexts`, and records 35-50 character candidates in `near_compact_paragraph_contexts`. Fix by tightening real bridge, boundary, or takeaway paragraphs; do not fragment reasoning just to raise the ratio.

The `opening_image_count` metric catches whether the article gives readers an early visual frame before the first H2. Some reference sets put a concept image or overview diagram in the opening, while others start with text only, so treat this as a profile signal rather than a universal hard rule. If the candidate is below the reference median and the topic is broad, add one original overview diagram that explains the article's core mechanism instead of a decorative cover.

The `opening_questions` metric has two sides. Too few concrete questions usually means the opening lacks reader tension; too many can make the opening feel like a questionnaire. If it is above the reference median, inspect whether several adjacent questions are asking the same thing. Keep the strongest questions as scanning anchors, and turn redundant ones into claims, contrasts, or promises about what the source walkthrough will prove.

The `opening_text_blocks_before_first_image` metric catches a subtler issue: the note may technically have opening images, but the first visual appears only after many paragraphs or list items. A high value usually means the opening overview is acting like a delayed recap instead of an early frame. Fix by moving or adding an original, mechanism-bearing overview visual near the first stable statement of the article's problem, while keeping enough prose before it for tension.

The `opening_paragraphs_before_h2` metric catches openings that keep adding prose after the reader tension is already established. It counts only paragraph blocks after H1 and before the first H2, not images, lists, or code. A high score means the article may start with a whole mini essay before the source walkthrough begins. Fix by merging adjacent setup paragraphs, moving roadmap details into the first H2, or turning repeated questions into a compact list.

The `opening_link_density` metric catches source-index openings. It measures how many opening text/list blocks contain Markdown or HTML links before the first H2. A high score usually means the article starts with file navigation or a linked table of contents before the reader tension is established. Fix by keeping only one or two useful anchors in the opening and moving source links to the mechanism sections where the linked file proves a claim.

The `explicit_image_reference_ratio` metric catches formulaic diagram narration. It counts images whose nearby prose repeatedly uses explicit image pointers such as `这张图`, `上图`, or `图中`. A high score usually means the article is explaining assets like a delivery report. Fix by rewriting the surrounding paragraphs into natural mechanism claims while keeping enough context for the reader to understand the visual.

The `image_alt_prefix_ratio` metric catches template-like Markdown image labels. It counts image alt texts that begin with fixed prefixes such as `图：` or `图片：`. A high score usually means the note source was generated from a uniform asset template. Fix by using direct visual descriptions in alt text while leaving explanatory prose in the surrounding paragraphs.

The `short_image_followup_ratio` metric catches heavy diagram pacing. It counts images whose first following paragraph or list item, before the next heading, image, or code block, is a compact sub-35-character takeaway. A low score usually means visuals are consistently followed by long caption-like explanation. Use `long_image_followup_contexts` to find candidates, then add or tighten real mechanism landings after selected diagrams; do not insert empty captions or break a coherent paragraph only for the metric.

The `artifact_meta_signal_count` metric catches delivery residue: headings or paragraphs such as `源码索引`, `自检`, `这版笔记`, `source-note-standard`, or imitation-safety commentary. These may belong in the assistant's final report or audit files, but they make the saved note read like a generated deliverable instead of a standalone article.

The `list_items` metric catches the opposite rhythm failure: a long note may pass paragraph and heading checks but still feel like uninterrupted prose. The HTML profiler ignores list items before the first H1 so site navigation does not pollute the comparison; use this metric to add article-body question lists, execution steps, boundary bullets, or recap points when the candidate has no structured pauses.

The `strong_emphasis_count` metric catches raw emphasis volume. It counts HTML `<strong>/<b>` after the first H1 and Markdown `**...**` outside fenced code. The `strong_emphasis_density` metric normalizes that count by paragraph count. This matters for long notes: a candidate can have a reference-like raw count but still be visually flat because it has many more paragraphs. A low density means key concepts, step names, and design conclusions are hard to scan. Fix by emphasizing project-specific pivots, not by imitating anyone's phrasing.

The `strong_question_chain_count` metric catches bold spans that contain two or more question marks. This is different from long emphasis length: exemplar articles may emphasize long claims, but a full adjacent question chain often reads like decorative shouting. Use `strong_question_chain_spans` to find the exact spans, then move the question sequence back into normal prose while keeping a short bold anchor for the mechanism being introduced.

The `horizontal_rule_count` metric catches missing article-level visual pauses. It counts HTML `<hr>` after the first H1 and Markdown horizontal rules after the first H1, outside fenced code. A low score means the draft may have enough headings and diagrams but still lacks the broad phase breaks seen in the reference set. Fix by adding real thematic breaks between major parts of the article, not by inserting separators around generated-report metadata.

The `h3_per_h2` metric catches coarse sectioning. A note may have enough H2 headings and enough total paragraphs but still leave complex H2 sections as long uninterrupted runs. Low `h3_per_h2` drift means the article likely needs more local mechanism questions, not more top-level sections. Use `low_subsection_sections` to find H2 sections where H3 headings would make the reasoning chain easier to scan.

The `h3_section_ratio` metric catches overly uniform nesting. A note can have a healthy total H3 count but still look generated if almost every H2 receives a nested H3 section, including openings, closings, or short bridge arguments. Use `h3_section_counts` and `zero_h3_sections` to decide which one-off H3 headings should be folded back into prose. Do not remove useful mechanism headings from dense sections just to lower the ratio.

The `h2_direct_h3_ratio` metric catches the opposite outline problem: a note may have enough H3 headings, but some H2 sections start with a subsection heading before giving the reader a prose bridge. Use `h2_direct_h3_sections` to add real lead-in paragraphs only where the section currently jumps from top-level question to nested outline.

The `thin_h2_lead_ratio` metric catches hollow bridges after H2 headings. It counts H2 sections whose first prose block is missing or shorter than 10 characters. A very short lead-in can be fine once in a while, but when the reference median is near zero it usually means the article is using outline glue instead of real reasoning transitions. Use `thin_h2_lead_contexts` to rewrite only those sections.

The `h2_image_tail_ratio` metric catches sections whose last non-empty block is an image. This is different from image explanation proximity: a diagram can have nearby explanation and still leave the section without a prose close. Use `h2_image_tail_contexts` to add a short mechanism takeaway after the visual, or move the image earlier if the following prose already belongs to the next section.

The `adjacent_image_pair_ratio` metric catches stacked visuals. It counts image blocks that immediately follow another image block, normalized by total image count. Use `adjacent_image_run_contexts` to add real mechanism prose between the listed images, or merge/remove visuals that are only repeating the same claim. This is different from image-section richness: a complex section may need several diagrams, but each diagram should still have its own explanatory turn.

The `numbered_h3_ratio` metric catches report-outline rhythm inside the article body. A few numbered H3 headings can be useful for local sequences, but a high ratio means the note may look like a generated outline rather than a naturally flowing source article. Use `numbered_h3_headings` to rewrite those headings into project-specific questions or mechanism claims without changing the underlying evidence.

The `question_heading_ratio` metric catches an over-template heading rhythm. A note may pass heading-quality checks while still making nearly every H2/H3 a question. Use `question_headings` to decide which prompts should remain as reader questions and which should become mechanism, path, boundary, principle, or tradeoff headings.

The `heading_colon_ratio` metric catches the opposite flat-heading problem. Some reference-like source notes use many two-part H2/H3 headings where the first part gives a scan label and the second part names the mechanism, question, boundary, or tradeoff. A low value usually means many headings are correct but bland, such as `状态边界` or `图表流程`, and could be sharpened into `状态边界：字段怎么接力` or `图表流程：事实怎么变成前端资产`. Use `non_colon_headings` as candidates, but keep headings natural; do not turn every title into the same template.

The `body_question_paragraph_ratio` metric catches whether the article keeps a question chain alive after the first H2. It counts prose paragraphs in the body that contain a concrete question mark. A low value usually means the opening has tension, but later sections become a polished explanation report. Use `body_question_section_hits` to find H2 sections with no body questions, then revise only natural pause points into local mechanism questions. This metric complements `opening_questions` and `question_heading_ratio`: it should not be fixed by overloading the opening or turning more headings into questions.

The `example_paragraph_ratio` metric catches whether abstract mechanisms are grounded in concrete project scenes. It counts prose paragraphs that use generic example, scenario, or analogy markers such as `比如`, `举个`, `假设`, `可以把`, or `理解成`. A low value means the note may be accurate but mentally expensive: readers see responsibilities and state fields without a concrete situation to hold them. Use `example_section_hits` to find H2 sections with thin example coverage, then add original examples tied to the current project. Do not import reference-article stories or voice; this metric measures teaching shape, not phrasing.

The `median_drift_warnings` output catches pass-but-still-drifting articles. A note may have zero hard `misses` while still sitting far from the reference median on opening visual depth, opening prose length, opening questions, body example rhythm, subsection density, question-heading rhythm, H2 lead-in depth, H2 visual closure, adjacent visual runs, long paragraph ratio, short complete-turn paragraph ratio, compact paragraph ratio, reader-facing transitions, inline-code density, repeated inline-code anchors, global visual density, bold emphasis density, multi-question bold spans, or source-locator comments inside code snippets. Treat these warnings as revision leads, not failure proof: inspect the article manually, then add real overview visuals, tighten or move redundant opening prose, sharpen the opening question chain, add project-specific examples where mechanisms are too abstract, split broad H2 sections into genuine H3 mechanism questions, replace hollow H2 bridge stubs with concrete lead-ins, add prose lead-ins before H3 blocks, add a mechanism takeaway after section-ending images, add mechanism prose between back-to-back visuals, shorten dense paragraphs without creating filler fragments, tighten real transition or takeaway paragraphs into short complete turns, tighten 35-50 character bridge or takeaway paragraphs into compact complete turns, mix question headings with mechanism/topic headings, add genuine reasoning turns, add focused visuals to dense mechanism sections, remove decorative backticks, reduce repeated links that turn one H2 into a source-index block, add emphasis anchors where long sections are visually flat, reduce decorative bold spans where total count is too high, break multi-question bold spans back into prose, or add first-line source locators to important snippets only where doing so improves the project explanation. When available, use `low_subsection_sections` to find H2 sections that need local mechanism headings, `h2_direct_h3_sections` to find H2 sections that need a lead-in before subsections, `thin_h2_lead_contexts` to find H2 sections whose lead-in is only a hollow transition stub, `h2_image_tail_contexts` to find H2 sections ending directly on a visual, `adjacent_image_run_contexts` to find stacked diagrams that need a prose turn between them, `long_paragraph_contexts` to find dense prose blocks, `short_paragraph_contexts` to inspect existing short turns before adding more, `compact_paragraph_contexts` and `near_compact_paragraph_contexts` to find compact-rhythm revisions, `body_question_section_hits` to find H2 sections that lost the question chain, `example_section_hits` to find abstract sections that need concrete project examples, `opening_paragraph_contexts` to find setup prose that can merge or move into the first H2, `question_headings` to find overused interrogative H2/H3 titles, `low_guidance_sections` to find H2 sections that need real transition logic, `image_section_load` to find long sections where existing visuals are carrying too much prose, `section_link_counts` and `link_dense_sections` to find overloaded source-link sections, `top_inline_code_spans` to identify frequent inline-code anchors, `repeated_inline_code_spans` to identify later repeated backticks that may be decorative, `top_strong_emphasis_spans` to identify where the current scanning anchors are concentrated or repeated, `strong_question_chain_spans` to identify adjacent questions that should not all share one emphasis span, and `missing_code_locator_blocks` to find source snippets that need a compact path comment.

When `profile_source_note.py compare` emits `budget_adjustments`, report the adjustment explicitly. Prefer the script's `budget_adjustment_summary` when present. This explains why raw artifact volume such as image count or code-block count may use the project-size floor while paragraph rhythm, mechanism quality, image explanation, and comparison density still stay close to the reference profile.

## Human Rubric

After the mechanical audit and reference-profile comparison, score the note with `references/source-note-rubric.md`. This catches qualities that structural metrics only approximate: whether the opening creates real reader tension, whether diagrams change understanding, whether source evidence is decisive, and whether the design tradeoffs are explained rather than listed.

For substantial saved notes, target 16/20 or higher with no zero in `Originality and safety` or `Project truth`. A passing script result is not enough if the rubric exposes weak source evidence, decorative diagrams, copied phrasing, or unsupported claims.

## Self-Audit Before Finalizing

Before finishing a substantial saved note, check:

- Does the opening create tension before giving the answer?
- Does the opening contain concrete questions rather than only summary claims?
- Does the opening avoid question overload by turning redundant questions into claims, contrasts, or source-walkthrough promises?
- Does the body continue the追问链 with concrete local mechanism questions, rather than asking everything in the opening and then switching to report voice?
- Does the body ground abstract mechanisms with enough project-specific examples, scenarios, or analogies, without borrowing reference-article stories or persona markers?
- Does the opening avoid becoming a dense source index or fully linked table of contents before the first H2?
- Are most H2/H3 headings questions or mechanism claims?
- If reference articles were provided, does the note avoid making almost every H2/H3 a question-style heading?
- Does each H2 section begin with a useful prose bridge before any H3, unless the reference profile and local context justify a direct jump, and do those bridges say more than "next"?
- Does the H3 distribution follow local mechanism depth, rather than giving almost every H2 a nested subsection block by default?
- Is any single H2 overloaded with too many H3 headings, making the section feel like a role inventory instead of an article argument?
- Does each major section follow the mechanism chain?
- Do most H2 sections contrast a naive/common approach with the project's actual design?
- Are diagrams numerous enough and close to the explanation they support?
- Does the visual plan mix image2 raster concept visuals with baoyu diagram assets, instead of letting exact flowcharts crowd out opening scenes, analogies, tradeoff visuals, and reader mental models?
- Do image2 raster visuals look like hand-drawn teaching diagrams with a Chinese title, concrete visual metaphor, scene props, numbered panels/lanes or central-scene callouts, short project-specific labels, arrows/callouts, and source anchors, rather than generic 3D robots, sci-fi dashboards, floating documents, unlabeled AI scenes, or clean PPT-style cards with empty panels and bullets?
- Is the global paragraphs-per-image ratio close to the reference rhythm without adding decorative filler?
- Do complex H2 sections use multiple focused visuals where needed, rather than exactly one token diagram per section?
- Do short closing, recap, interview-answer, or single-argument sections avoid receiving multiple diagrams by default?
- Does the image count vary with local mechanism depth instead of mechanically giving most H2 sections the same number of diagrams?
- If reference articles use opening visuals, does the note have an original first-screen overview diagram when it would help frame the reader's question?
- If the note has opening visuals, does the first one appear early enough to frame the article rather than arriving after a long prose/list setup?
- If reference articles were provided, is `opening_paragraphs_before_h2` in range, and were any reductions made by merging or moving redundant opening prose rather than deleting reader tension?
- Does each diagram have nearby prose explaining how to read it?
- If reference articles use compact image landings, does `short_image_followup_ratio` stay in range, and were any short follow-ups created as real mechanism, boundary, state-change, or tradeoff takeaways rather than empty captions?
- If a major H2 section ends with a diagram, is there a short prose close after it that states the mechanism takeaway before the next section starts?
- Do Markdown image alt texts describe the visual directly instead of repeating a fixed `图：` prefix on every image?
- Are code snippets short and followed by design interpretation?
- Does each code snippet have nearby explanation before the next heading, image, or snippet interrupts the reader?
- Does at least one key mechanism receive a sustained source walk-through when reference profiles show deeper code clusters, rather than spreading snippets too evenly?
- Is evidence distributed through the article rather than only in the appendix?
- For orchestration-heavy systems, is there a failure/boundary matrix covering failure type, owner, recovery path, and user-visible effect?
- Does paragraph rhythm avoid both dense report blocks and over-fragmented one-line notes?
- If reference articles were provided, is `long_paragraph_gt180_ratio` in range, and were `long_paragraph_contexts` shortened by removing duplication or clarifying reasoning turns rather than adding filler fragments?
- If reference articles were provided, is `short_paragraph_lt25_ratio` in range, and were any short-turn revisions created by tightening real bridge, boundary, or takeaway paragraphs rather than fragmenting prose?
- If reference articles were provided, is `compact_paragraph_lt35_ratio` in range, and were any compact-turn revisions created by tightening real 35-50 character bridge, boundary, or takeaway paragraphs rather than adding slogan fragments?
- Does the note include enough structured pauses such as question lists, execution steps, boundary bullets, or recap points without letting lists dominate prose?
- If reference articles were provided, is `max_links_per_h2` in range, and were dense source-link sections fixed by removing repeated or decorative anchors rather than unlinking decisive evidence?
- Does the note use bold emphasis to mark real mechanisms, boundaries, and takeaways at a healthy per-paragraph density without turning whole paragraphs into highlighted text?
- Does reader guidance rely on varied, concrete mechanism prose rather than repeating a small set of explicit transition phrases?
- If direct reader address was added, does `reader_address_starter_ratio` stay in range so `你`/`我们`/`读者` are not becoming a repeated paragraph-opening habit?
- Does prose keep raw source identifiers under control, using `ascii_identifier_contexts` to replace secondary file/function/field/event lists with natural mechanism names after the decisive source anchor is established?
- If reference articles use horizontal rules, does the note include a few article-body thematic breaks between major phases?
- Do most H2 sections end with a takeaway, transition, or design principle?
- Does `scripts/audit_source_note.py` pass, or is there a documented reason it should not apply?
- If reference articles were provided, does `scripts/profile_source_note.py compare` pass or clearly explain remaining structural drift, including `reader_guidance_density`, `reader_address_density`, `explicit_transition_density`, `causal_marker_paragraph_ratio`, `inline_code_density`, `inline_code_repeat_extra_ratio`, `link_density`, `max_links_per_h2`, `paragraphs_per_image`, `long_paragraph_gt180_ratio`, `short_paragraph_lt25_ratio`, `compact_paragraph_lt35_ratio`, `body_question_paragraph_ratio`, `example_paragraph_ratio`, `h3_section_ratio`, `max_h3_per_h2`, `code_locator_comment_ratio`, `image_section_coverage`, `image_rich_section_ratio`, `dominant_image_count_section_ratio`, `two_image_section_ratio`, `opening_image_count`, `opening_text_blocks_before_first_image`, `opening_paragraphs_before_h2`, `opening_link_density`, `h2_direct_h3_ratio`, `thin_h2_lead_ratio`, `h2_image_tail_ratio`, `adjacent_image_pair_ratio`, `explicit_image_reference_ratio`, `image_alt_prefix_ratio`, `numbered_h3_ratio`, `question_heading_ratio`, `heading_colon_ratio`, `strong_emphasis_density`, `strong_question_chain_count`, `horizontal_rule_count`, and `artifact_meta_signal_count`, with both low and high code-locator drift handled according to the reference set?
- If `median_drift_warnings` is non-empty, did you inspect each warning and either revise the note or explain why the warning is not appropriate for this project, including `low_subsection_sections`, `h2_direct_h3_sections`, `thin_h2_lead_contexts`, `h2_image_tail_contexts`, `adjacent_image_run_contexts`, `long_paragraph_contexts`, `short_paragraph_contexts`, `compact_paragraph_contexts`, `near_compact_paragraph_contexts`, `long_image_followup_contexts`, `body_question_section_hits`, `example_section_hits`, `section_link_counts`, `link_dense_sections`, `opening_paragraph_contexts`, `numbered_h3_headings`, `question_headings`, `non_colon_headings`, `low_reader_address_sections`, `explicit_transition_contexts`, `causal_marker_contexts`, `explicit_image_reference_contexts`, `top_inline_code_spans`, `repeated_inline_code_spans`, `top_strong_emphasis_spans`, `strong_question_chain_spans`, and `missing_code_locator_blocks` when present?
- Does the saved `note.md` end as an article rather than a delivery report? Move source index, self-audit, rubric score, and safety boundary notes to the final response or separate audit record.
- Does `references/source-note-rubric.md` score 16/20 or higher with no zero in originality/safety or project truth?
- Does the piece avoid copying or impersonating any external author's wording/persona?
- Would a reader learn reusable engineering judgment, not just file locations?
