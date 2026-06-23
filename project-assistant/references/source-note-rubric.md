# 源码长文人工评分表

Use this after `source-note-standard.md`, `audit_source_note.py`, and any reference-profile comparison. The rubric is a judgment layer: it checks whether the note is actually useful, source-backed, and readable.

Do not score whether the note sounds like a specific living author. Score only original article mechanics: question chain, source evidence, diagram reasoning, paragraph rhythm, design tradeoffs, and project truth.

## Scoring

Score each dimension from 0 to 2.

| Dimension | 0 | 1 | 2 |
| --- | --- | --- | --- |
| Reader tension | Starts like a report or role list | Has a generic hook | Opens with concrete questions, wrong intuition, and a reason to read code |
| Mechanism chain | Lists facts without causal order | Explains some mechanisms but skips state or payoff | Repeats misconception -> source path -> state/side effect -> design payoff |
| Source evidence | Vague file names or unsupported claims | References files but evidence is thin | Uses decisive symbols/snippets and explains their design meaning |
| Diagram reasoning | Diagrams are decorative, generic, far from prose, or look like empty PPT cards | Diagrams match the topic but need interpretation or lack a concrete teaching metaphor | Each major diagram changes how the reader understands ownership, flow, state, or tradeoff; image2 assets have a hand-drawn teaching feel, title, metaphor, scene props, panels/callouts, labels, and arrows instead of generic 3D AI scenes or tidy card decks |
| Comparison density | No contrast with alternatives | Occasional naive-vs-real contrast | Most major sections compare common intuition with the project's actual design |
| Front-to-back flow | Sections feel independent | Order is reasonable but transitions are weak | Each section answers one question and naturally creates the next |
| Failure and boundary coverage | Ignores errors, fallbacks, permissions, or safety | Mentions boundaries without explaining owner, recovery path, or user-visible effect | Includes a failure/boundary matrix: failure type, owner, recovery path, user-visible effect, and remaining tradeoff |
| Closing usefulness | Ends with generic summary | Recaps the article | Ends with an interview-ready answer or reusable engineering principle |
| Originality and safety | Copies, paraphrases, impersonates, or reuses external assets | Safe but too dependent on exemplar phrasing | Original wording and project-specific explanation; only general article mechanics are reused |
| Project truth | Unverified or speculative claims | Mostly supported, with some vague areas | Claims are source-backed, uncertainties are marked, and preserved code paths are distinguished from active paths |

## Passing Bar

For a substantial saved note, target:

- Total score: 16/20 or higher.
- No `0` in `Originality and safety`.
- No `0` in `Project truth`.
- If the note is below target, revise the draft before delivery unless the user explicitly asked for a rough draft.

## How To Use

1. Run the mechanical audit first.
2. Run the reference-profile comparison if exemplar articles were provided.
3. Read the note once as a target reader, not as its author.
4. Fill the 10 rubric dimensions with short evidence notes.
5. Revise weak dimensions before final delivery.

The final response may report the rubric compactly, such as `Rubric: 18/20, no safety/project-truth zeroes`.
