# User Editorial Style Reference

This reference summarizes the user's writeup style from high-confidence samples under the `OI/Articles` subtree, especially 2023 material.

## Stable Traits

The user's editorials are reasoning-first. They usually do not expand into a rigid numbered outline such as `1. 观察`, `2. 性质`, `3. 做法`.

More characteristic openings are:

- `考虑 ...`
- `发现 ...`
- `于是 ...`
- `不难 ...`
- `首先 ...`
- `设 f_{i, j} 表示 ...`
- `记 ...`

The usual flow is:

- a short statement of the key observation
- direct introduction of notation or state
- continuous derivation in short paragraphs
- complexity at the end

## Markdown And Formula Use

Short expressions should stay inline whenever they are still readable, for example:

- $x + y$
- $f_{i, j}$
- $\mathcal O(n \log n)$

Use display math only when a recurrence, transformation, or long derivation would otherwise become hard to read.

Do not overuse:

- standalone display formulas for very short expressions
- bullet lists
- numbered lists

Default to continuous prose.

## Preferred Structure

Default to one short prose-led derivation. If headings are needed, keep them minimal, such as `做法` and `复杂度`.

When several cases must be discussed, prefer prose such as:

- `若 ...，则 ...`
- `否则考虑 ...`
- `下面只讨论 ...`

instead of a rigid `1. 2. 3.` frame.

## Tone

Generated official editorials should imitate:

- concise paragraphs
- direct mathematical modeling
- low redundancy
- quick transition from observation to formal state or invariant

Avoid:

- motivational filler
- long `题意翻译`
- textbook-style over-explanation
- overly polished Olympiad-proof prose when a short argument is enough
- comparisons to other contest problems, papers, blog posts, or named external writeups

## Official Editorial Scope

The official `solution.md` should describe only the standard solution.

Do not put these into the official editorial unless the user explicitly asks for them:

- code implementation notes
- constant-factor tricks
- other solutions
- wrong-solution analysis
- scoring discussion

Those belong in internal reports, the separation matrix, or auxiliary notes instead.

## No Cross-Problem References

Do not write sentences like these:

- `这与某题的做法完全相同。`
- `这和 BOI 2011 Time is Money 的递归方法一致。`
- `可以直接套用某题的结论。`

Instead, restate the needed observation or invariant directly inside the current editorial.

## Terminology Check

Before using a named concept, ask whether it is genuinely common in OI.

Use this rule:

- if the term is standard enough that a well-read OI contestant is likely to know it, you may use it directly
- otherwise, either explain it immediately in one sentence or rewrite the derivation so that the term itself is unnecessary

When unsure, quickly check at least one common OI-facing source such as OI Wiki, Luogu题解 / 题面讨论, or the user's own OI notes before committing to the term.

## Complexity Line

The complexity line is usually short and near the end:

- `时间复杂度 \mathcal O(n \log n)。`
- `总时间复杂度 \mathcal O(n^3)。`

If there is also a space bound, append it in the same style.
