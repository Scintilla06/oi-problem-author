# Configurable Editorial Style Reference

This public reference defines portable defaults for official Chinese OI editorials. It should be overridden by the active user's local `editorial_style` configuration when available.

## Source Of Truth

Use this priority order:

1. explicit instructions in the current conversation
2. `editorial_style` in the local config file described by `references/user-configuration.md`
3. style already present in the target package
4. the generic fallback defaults in this file

Do not hard-code references to a private article archive or a specific user's historical writeups in this public repository.

## Generic Stable Traits

The default official editorial is reasoning-first and concise. It should usually avoid a rigid numbered outline such as `1. 观察`, `2. 性质`, `3. 做法` unless the local style config asks for it.

Useful prose openings include:

- `考虑 ...`
- `发现 ...`
- `于是 ...`
- `不难 ...`
- `首先 ...`
- `设 ... 表示 ...`
- `记 ...`

The usual flow is a short statement of the key observation, direct introduction of notation or state, continuous derivation in short paragraphs, and a compact complexity line near the end.

## Markdown And Formula Use

Short expressions should stay inline whenever they are readable, for example `$x + y$`, `$f_{i, j}$`, or `$\mathcal O(n \log n)$`.

Use display math only when a recurrence, transformation, or long derivation would otherwise become hard to read.

Avoid overusing:

- standalone display formulas for very short expressions
- bullet lists
- numbered lists

Default to continuous prose unless the configured editorial style says otherwise.

## Preferred Structure

Default to one short prose-led derivation. If headings are needed, keep them minimal, such as `做法` and `复杂度`.

When several cases must be discussed, prefer prose such as `若 ...，则 ...` or `否则考虑 ...` over a rigid outline, unless the local config explicitly requests outline-heavy editorials.

## Tone

Generic official editorials should use:

- concise paragraphs
- direct mathematical modeling
- low redundancy
- quick transition from observation to state, invariant, or algorithm

Avoid:

- motivational filler
- long `题意翻译`
- textbook-style over-explanation
- comparisons to unrelated problems, papers, or blog posts
- personal writing tics not provided by the active user

## Official Editorial Scope

The official `solution.md` should describe only the standard solution unless the user explicitly asks otherwise.

Do not put these into the official editorial by default:

- code implementation notes
- constant-factor tricks
- alternative solutions
- wrong-solution analysis
- scoring discussion

Those belong in internal reports, the separation matrix, or auxiliary notes instead.

## No Cross-Problem References

Do not write sentences like these:

- `这与某题的做法完全相同。`
- `这和某某比赛的某题一致。`
- `可以直接套用某题的结论。`

Instead, restate the needed observation or invariant directly inside the current editorial.

## Terminology Check

Before using a named concept, ask whether it is genuinely common in OI.

Use this rule:

- if the term is standard enough that a well-read OI contestant is likely to know it, you may use it directly
- otherwise, either explain it immediately in one sentence or rewrite the derivation so that the term itself is unnecessary

When unsure, check a common OI-facing source such as OI Wiki or the package owner's provided notes, if available.

## Complexity Line

The complexity line is usually short and near the end:

- `时间复杂度 $\mathcal O(n \log n)$。`
- `总时间复杂度 $\mathcal O(n^3)$。`

If there is also a space bound, append it in the same style.
