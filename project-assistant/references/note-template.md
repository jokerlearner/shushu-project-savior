# 笔记产物模板

Use this when saving a full note.

## Save Location

Default to Markdown plus local assets.

1. If an outputs directory is available for the current Codex workspace, save to:
   `outputs/project-assistant/<topic-slug>/note.md`
2. Otherwise save to:
   `project-assistant-notes/<topic-slug>/note.md`
3. Save visuals to:
   `assets/`

Use a short lowercase slug based on the topic, such as `six-agents-design` or `query-loop`.

## Markdown Skeleton

```markdown
# <主题标题>

<开篇：用短段落讲清读者为什么会困惑、常见直觉为什么不够、源码里真正值得看的点是什么。不要一上来列职责表。>

<如果是长文，可在开篇或第一节加入 3-6 个真正要回答的问题，作为读者扫描锚点。正文里也可以穿插执行步骤、边界清单、复盘要点等短列表，但不要把文章写成项目清单。>

<开篇问题要形成追问链，不要堆成问卷。已经建立的好奇心，可以用陈述、对比或“后文会证明什么”继续推进。>

<用 **加粗强调** 标出关键机制名、阶段名、责任边界和结论句里的核心词。不要整段加粗，不要把相邻的两个以上疑问句包进同一个加粗 span，也不要把强调当成语气模仿。>

<如果参考文章在开篇就有概念图或总览图，而当前主题也足够复杂，可在第一个 H2 前放一张原创开篇图，先给读者建立整体问题框架。不要复用参考文章图片，也不要放纯装饰封面。>

<如果开篇总览图承担“建立问题框架”的作用，不要把第一张图埋在很长的问题清单或铺陈之后；先给足最低限度的读者张力，再尽早用视觉把主问题压住。>

<如果参考文章图文密度很高，检查全局 paragraphs-per-image；优先在文字最厚的机制段补原创机制图，而不是把图集中塞进开头或结尾。>

<如果参考文章几乎不堆叠图片，避免连续放两张以上图片；每张图之间要有一小段机制解释，说明下一张图相对上一张图推进了什么状态、责任、失败路径或设计权衡。>

<如果参考文章很少出现 180 字以上的长段落，先压缩重复解释和报告式并列信息；只有当段落里确实有两个推理转折时才拆段，不要为了指标制造碎片。>

## 一、先把问题摆清楚

<背景、读者困惑、常见误解。把 naive 方案讲出来。>

## 二、项目里真实的设计到底是什么

<基于项目证据总结设计。先讲机制，再放图。>

<每个 H2 后先用一小段承接上一个问题、说明本节为什么需要拆开看，再进入 H3 小节；不要让 H2 直接跳到 H3，除非参考 profile 和局部语境都支持这种跳法。>

![核心结构](assets/core-structure.png)

## 三、请求进来以后，第一圈是怎么跑起来的

<调用链、数据流、状态变化。>

![调用链路](assets/call-flow.png)

## 四、状态到底怎么在模块之间流动

<共享状态、字段读写、生命周期。>

![状态流转](assets/state-flow.png)

## 五、为什么要这样拆

<替代方案、取舍、收益。>

![常见方案 vs 项目方案](assets/design-comparison.png)

## 六、出错、返工或安全边界怎么处理

<错误恢复、权限、安全、兜底、审核分支。对于编排型系统，写清失败类型、责任模块、恢复路径、前端表现。>

![异常与返工路径](assets/failure-path.png)

## 七、如果面试或复盘，该怎么讲

<短答案、设计原则、可复用启发。这里适合放 3-6 条复盘要点或判断原则，作为最后的结构化停顿。>

<用自然收束结束正文。不要在 note.md 末尾追加 `源码索引`、`自检`、rubric、审计结果或安全边界说明；这些放到最终回复或单独审计记录。>
```

## Thematic Breaks

For long reference-calibrated notes, use occasional Markdown `---` between major article phases when exemplar articles use horizontal rules. Keep them inside the article body as visual pauses, not as source-index, audit, or delivery-report separators.

## Required Final Report

After saving a note, report:

- Note path.
- Asset directory.
- Key project files read.
- Visuals generated and which tool generated them.
- `visual mix audit` result from `scripts/audit_visual_mix.py`, including `image2_raster / baoyu_diagram / unknown_or_external` counts and any `image2_raster_ratio_below_target` warning.
- `image2 brief audit` result from `scripts/audit_image2_briefs.py` when image2 raster assets are present, including whether `assets/image2-briefs.json` exists and whether any image2 prompt still contains generic 3D/robot/sci-fi decoration, empty PPT-card composition, or lacks title/metaphor/scene props/teaching elements/panels/labels/arrows/source anchors.
- Mechanical audit result from `scripts/audit_source_note.py` for substantial saved notes.
- Reference-profile comparison result from `scripts/profile_source_note.py compare` when reference articles were provided.
- Any reference-profile misses such as low `reader_guidance_density`, low `reader_address_density`, high `inline_code_density`, high `inline_code_repeat_extra_ratio`, low `strong_emphasis_density`, low `link_density`, low `image_section_coverage`, or nonzero `artifact_meta_signal_count`, with the planned or completed revision.
- Any low `reader_address_density` miss or median-drift warning, including `low_reader_address_sections`, and whether detached report-like passages were revised into natural reader-facing source-walkthrough turns without imitating a specific author's voice.
- Any high `reader_address_starter_ratio` miss or median-drift warning, including `reader_address_starter_contexts`, and whether repeated `你`/`我们`/`读者` paragraph openings were rewritten into varied mechanism claims while preserving natural reader orientation.
- Any high `explicit_transition_density` miss or warning, including `top_explicit_transition_phrases` and `explicit_transition_contexts`, and whether repeated reader-guidance phrases were rewritten into concrete mechanism prose rather than simply deleted.
- Any high `causal_marker_paragraph_ratio` miss or warning, including `causal_marker_contexts`, and whether repeated `因为`/`所以`/`因此`/`关键是` scaffolding was rewritten into specific mechanism claims, state transitions, or source-backed consequences.
- Any high `paragraphs_per_image` miss or median-drift warning, including `image_section_load`, and whether new visuals split real mechanisms, state transitions, ownership boundaries, failure routes, or design tradeoffs rather than acting as decorative filler.
- Any high `long_paragraph_gt180_ratio` miss or warning, including `long_paragraph_contexts`, and whether dense paragraphs were shortened or split into real reasoning turns without inflating filler paragraphs.
- Any low `short_paragraph_lt25_ratio` miss or median-drift warning, including `short_paragraph_contexts`, and whether short turns were created by tightening real bridge, boundary, or takeaway paragraphs rather than fragmenting prose.
- Any low `compact_paragraph_lt35_ratio` miss or median-drift warning, including `compact_paragraph_contexts` and `near_compact_paragraph_contexts`, and whether compact turns were created by tightening real 35-50 character bridge, boundary, or takeaway paragraphs rather than adding slogan fragments.
- Any low `body_question_paragraph_ratio` miss or median-drift warning, including `body_question_section_hits`, and whether later body sections received real local mechanism questions instead of concentrating all reader tension in the opening or headings.
- Any low `example_paragraph_ratio` miss or median-drift warning, including `example_section_hits`, and whether abstract mechanism sections received project-specific examples, scenarios, or analogies without copying reference-article examples or persona markers.
- Any low `link_density` miss or median-drift warning, and whether decisive source file paths, local section anchors, or supporting references were linked near the relevant explanation instead of adding a tail source index or decorative links.
- Any high `max_links_per_h2` miss, including `section_link_counts` and `link_dense_sections`, and whether repeated or decorative links were removed from overloaded H2 sections while preserving the first decisive source anchors.
- Any low `code_explanation_ratio` miss or median-drift warning, including `unexplained_code_blocks` and `unexplained_code_contexts`, and whether snippets were followed by immediate mechanism/state/boundary/payoff explanation rather than left as dumped evidence.
- Any low `max_code_blocks_per_h2` median-drift warning, including `code_dense_sections` and `code_section_counts`, and whether one key mechanism was deepened with several short source-backed steps rather than sprinkling isolated snippets evenly across sections.
- Any low `code_locator_comment_ratio` median-drift warning, including `missing_code_locator_blocks`, and whether important source snippets received first-line file/path comments rather than forcing readers to backtrack to surrounding prose.
- Any high `code_locator_comment_ratio` miss or median-drift warning, including `code_locator_comments`, and whether mechanical first-line path comments were removed from snippets already introduced by source-linked prose.
- Any low `h3_per_h2` median-drift warning, including `low_subsection_sections`, and whether broad H2 sections were split into real H3 mechanism questions rather than decorative subheadings.
- Any high `h3_section_ratio` miss, including `h3_section_counts` and `zero_h3_sections`, and whether unnecessary one-off H3 headings were folded back into prose so subsectioning follows local mechanism depth rather than a uniform template.
- Any high `max_h3_per_h2` miss, including `h3_dense_sections`, and whether overloaded H2 sections were revised by folding secondary subheadings back into prose rather than deleting useful evidence.
- Any high `h2_direct_h3_ratio` miss or warning, including `h2_direct_h3_sections`, and whether H2 sections received real prose lead-ins before their H3 breakdown.
- Any high `thin_h2_lead_ratio` warning, including `thin_h2_lead_contexts`, and whether hollow H2 bridge stubs were rewritten into concrete transitions that name the local tension.
- Any high `h2_image_tail_ratio` warning, including `h2_image_tail_contexts`, and whether sections ending directly on images received a real mechanism takeaway after the visual.
- Any high `adjacent_image_pair_ratio` miss or warning, including `adjacent_image_run_contexts`, and whether back-to-back visuals received real mechanism prose between them or weaker duplicate visuals were merged/removed.
- Any high `numbered_h3_ratio` warning, including `numbered_h3_headings`, and whether mechanical `5.1/6.2`-style H3 labels were rewritten into natural mechanism questions or claims.
- Any high `question_heading_ratio` warning, including `question_headings`, and whether some `为什么/怎么/谁/是否` headings were rewritten into mechanism, path, boundary, principle, or tradeoff headings without deleting useful reader-facing logic.
- Any low `heading_colon_ratio` miss or median-drift warning, including `non_colon_headings`, and whether flat H2/H3 labels were sharpened into natural two-part headings only where the second half clarifies a mechanism, path, boundary, question, or tradeoff.
- Any high `inline_code_repeat_extra_ratio` warning, including `repeated_inline_code_spans`, and whether later repeated backticks were kept only for exact searchable symbols or rewritten into natural prose names.
- Any high `ascii_identifier_density` miss or warning, including `top_ascii_identifiers` and `ascii_identifier_contexts`, and whether raw file/function/field/event lists were reduced by keeping decisive source anchors while rewriting secondary mentions into natural mechanism labels.
- Any low `image_rich_section_ratio` miss or high median-drift warning, including `image_section_counts`, and whether the revision added multiple focused visuals to complex H2 sections or removed weaker duplicate visuals from short closing, recap, interview-answer, or single-argument sections.
- Any high `dominant_image_count_section_ratio` or `two_image_section_ratio` miss, including `image_section_counts` and `dominant_image_count_sections`, and whether diagrams were moved, merged, or removed for real mechanism reasons rather than random metric tuning.
- Any notable `image_section_counts` imbalance when a visual budget adjustment remains, and whether zero-image or one-image sections were revised with mechanism-bearing diagrams.
- Any high `image_section_load` sections when a long section remains text-heavy despite having images, and whether the revision split dense mechanism runs with focused diagrams.
- Any high `explicit_image_reference_ratio` warning, including `explicit_image_reference_contexts`, and whether repeated `这张图`/`上图`-style paragraphs were rewritten into natural mechanism prose rather than deleting useful image explanation.
- Any low `short_image_followup_ratio` miss or median-drift warning, including `long_image_followup_contexts`, and whether selected diagrams received compact mechanism, boundary, state-change, or tradeoff takeaways rather than empty caption fragments.
- Any high `image_alt_prefix_ratio` miss or warning, and whether repeated `图：`/`图片：` alt prefixes were rewritten into direct visual descriptions.
- Any `list_items` miss, and whether the revision added real article-body structured pauses rather than navigation/list noise or report-style bullet dumps.
- Any `strong_emphasis_count` miss, and whether the revision added real mechanism/boundary/takeaway emphasis rather than decorative highlighting.
- Any low `strong_emphasis_density` median-drift warning, including `top_strong_emphasis_spans`, and whether new emphasis was added to real mechanism, boundary, state-transition, or takeaway anchors rather than decorative adjectives.
- Any high `strong_emphasis_count` median-drift warning, including `top_strong_emphasis_spans`, and whether decorative or repeated bold spans were reduced while preserving decisive mechanism/boundary/takeaway anchors.
- Any high `strong_question_chain_count` median-drift warning, including `strong_question_chain_spans`, and whether adjacent questions were moved back into prose while a short mechanism/boundary/takeaway anchor stayed emphasized.
- Any `opening_image_count` miss or notable below-median drift, and whether the revision added a real opening overview visual rather than a decorative cover.
- Any high `opening_text_blocks_before_first_image` miss or warning, and whether the first opening visual was moved or added early enough to frame the article rather than arriving after a long prose/list setup.
- Any high `opening_paragraphs_before_h2` miss or warning, including `opening_paragraph_contexts`, and whether redundant opening prose was merged, tightened, converted into a compact list, or moved into the first H2 without deleting reader tension.
- Any high `opening_questions` warning, and whether redundant adjacent questions were converted into claims, contrasts, or source-walkthrough promises while preserving reader tension.
- Any high `opening_link_density` miss or warning, and whether dense source links or table-of-contents links were moved out of the opening into the mechanism sections where they support a specific claim.
- Any `horizontal_rule_count` miss, and whether the revision added real article-body thematic breaks rather than source-index, audit, or delivery-report separators.
- Any `budget_adjustment_summary` or `budget_adjustments` from `profile_source_note.py compare`, especially visual/image budget adjustments.
- Any `median_drift_warnings`, including `low_subsection_sections`, `h2_direct_h3_sections`, `thin_h2_lead_contexts`, `h2_image_tail_contexts`, `adjacent_image_run_contexts`, `long_paragraph_contexts`, `short_paragraph_contexts`, `compact_paragraph_contexts`, `near_compact_paragraph_contexts`, `long_image_followup_contexts`, `body_question_section_hits`, `example_section_hits`, `section_link_counts`, `link_dense_sections`, `opening_paragraph_contexts`, `numbered_h3_headings`, `question_headings`, `image_section_counts`, `code_dense_sections`, `code_section_counts`, `missing_code_locator_blocks`, `low_guidance_sections`, `low_reader_address_sections`, `reader_address_starter_contexts`, `explicit_transition_contexts`, `causal_marker_contexts`, `explicit_image_reference_contexts`, `top_inline_code_spans`, `repeated_inline_code_spans`, `top_ascii_identifiers`, `ascii_identifier_contexts`, `unexplained_code_contexts`, `top_strong_emphasis_spans`, or `strong_question_chain_spans` details when present, and whether each warning led to a revision or a documented project-specific reason to leave the article as-is.
- Rubric score from `references/source-note-rubric.md` for substantial saved notes.
- Self-audit result against `source-note-standard.md`.
- Any assumptions or uncertain claims.

## Chat-Only Variant

If the user wants chat-only output:

- Keep the same logic chain.
- Include diagrams only if they can be rendered or linked locally in the conversation.
- Do not create files unless explicitly requested.
