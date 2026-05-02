---
name: oi-problem-author
description: Generate full Chinese OI problem packages in formal NOIP / 联合省选 / NOI style from an idea, statement, or solution sketch. Use this when an agent should write a background-free Markdown statement, produce a C++ standard solution in the active user's configured style, design alternative and wrong solutions, build at least 20 equal-weight test points, prepare distributed sample and helper files under down/, and fail closed unless the generated statement, editorial, and standard solution all match the locked input semantics and complexity.
---

# OI Problem Author

This skill turns an idea, statement, or solution sketch into a complete Chinese OI problem package. The public statement must be formal and background-free.

## Load These References

- Always read `references/user-configuration.md` first. If a local style config exists, apply it as the highest-priority style/configuration layer after the current conversation.
- Always read `references/problem-style.md` before drafting the statement or the data plan.
- Always read `references/samples-and-interaction.md` before writing samples, attached sample files, distributed files, or any interactive / communication statement.
- Read `references/layout.md` before creating a fresh package directory.
- Read `references/formatting-examples.md` before drafting `problem.md` or `solution.md`.
- Read `references/code-style.md` before writing the standard solution or any auxiliary solution in the active user's configured style.
- Read `references/editorial-style.md` before writing `solution.md`.
- Read `references/validation.md` before finalizing the standard solution, constraints, or validation summary.

## User Configuration And Default Output Root

This public skill is configurable. Before creating files, check for a local YAML config in the order documented by `references/user-configuration.md`:

1. `OPA_STYLE_CONFIG`
2. `.oi-problem-author.yaml` in the current workspace
3. `~/.config/oi-problem-author/style.yaml`

If a config exists, use it for `output.root`, `code_style`, `editorial_style`, `statement_style`, `scoring`, and `validation` preferences. If no config exists, use the generic defaults in this repository and mention that no personalized style config was found.

If the user does not specify an output path and no config overrides it, create the package under:

`~/oi-problem-packages/`

Use `scripts/init_problem_package.py` to scaffold the package unless the target directory already exists and clearly follows the expected layout. The script also honors `OPA_OUTPUT_ROOT` as an output-root override.

## Default Positioning

- If the user says `NOIP / NOI 风格` without choosing one contest, default to a static task with NOIP or 联合省选 presentation style.
- Do not choose an interactive or communication task unless the user explicitly wants it or the idea fundamentally requires it.
- Keep the public statement background-free even when the original source idea has a story shell.

## Required Deliverables

Produce all applicable artifacts. If the workspace already has naming conventions, follow them; otherwise use simple conventional names.

- Formal statement in Markdown. If the input is only an idea, write a full `problem.md`.
- Official editorial in Markdown. Default file name: `solution.md`.
- Standard C++ solution.
- Multiple non-standard solutions:
  - weaker but correct solutions
  - special-case solutions
  - near-miss solutions
  - intentionally wrong or hacky solutions that look plausible
- A scoring and test-point plan.
- A detailed internal report for non-standard solutions and why each one should fail or pass.
- A dedicated audit for public distributed samples and the ranges they claim to represent.
- Public distributed files under `down/`, including attached sample files and any contestant-visible checker / grader / template files.
- Data generators and helper scripts needed to build the full data set.
- `spj.cpp`, `checker.cpp`, `grader.cpp`, headers, or interaction libraries when required.
- An input-lock report describing which parts of the user's supplied statement or editorial are fixed and what may still be completed.
- A validation summary showing which solution should pass which test-point groups.
- A short audit note showing that the standard solution really implements the same algorithm and asymptotic complexity promised in the editorial.

Use this default layout unless the user explicitly wants another one:

- `problem.md`
- `solution.md`
- `solutions/std.cpp`
- `solutions/alt/*.cpp`
- `data/*.in`
- `data/*.out`
- `data/gen/*`
- `reports/input-lock.md`
- `reports/design-brief.md`
- `reports/sample-audit.md`
- `reports/nonstd-solutions.md`
- `reports/score-matrix.md`
- `reports/validation-summary.md`
- `reports/std-audit.md`
- `down/*` when attached sample files or public helper files are needed

Do not create `data/input/` or `data/output/`.
Do not write the official editorial to `reports/editorial.md`.
Do not use `files/` for contestant-visible distributed files; use `down/`.

## Workflow

### 1. Classify The Input

Determine which case applies:

- only an idea
- a rough statement
- a complete statement
- a solution sketch or editorial
- a partial package that needs completion

If key details are missing, make the minimum reasonable assumptions needed to proceed and state them explicitly before implementing.

### 2. Write A Design Brief First

Before coding, pin down:

- target contest flavor: `NOIP`, `联合省选`, or `NOI`
- which local configuration file, if any, was loaded; record `none` if using generic defaults
- problem type: static, construction, witness, optimization, SPJ, interactive, communication
- exact mathematical model
- English task short name used as the official data-file prefix
- intended standard algorithm and target complexity
- the locked target algorithm and complexity from the user's supplied statement or editorial, if any
- candidate weaker / alternative / wrong approaches
- the parameters and public properties that can separate those approaches

Reject or reshape ideas whose constraints cannot cleanly separate intended algorithms.
If the user has supplied a solution sketch or editorial, treat its main algorithm and target complexity as locked. Do not silently weaken them.
If the user has supplied a statement, editorial, or partial package, create `reports/input-lock.md` before drafting the public files and record which items are locked, which items may be completed, and whether any new assumption has been introduced.

If you are creating a fresh package directory, call:

`scripts/init_problem_package.py <package-name>`

### 3. Draft The Statement

When writing the statement:

- remove any story shell and define objects directly
- use precise quantified conditions and consistent notation
- use proper Markdown math syntax; reserve backticks for code, file names, and literal tokens only
- prefer inline math for short formulas such as $x + y$, $f_{i, j}$, or $\mathcal O(n \log n)$
- use display math only when a recurrence, transformation, or long formula would otherwise become hard to read
- do not put Chinese characters inside Markdown math formulas
- avoid Markdown list syntax unless the content is genuinely list-shaped; default to continuous prose
- operation or query type definitions are genuinely list-shaped content, so using a short list there is acceptable
- never write mathematical symbols with backticks; for example, write `$n,m$`, `$a_i$`, `$(i,j)$`, `$H^2+W^2$`, not `` `n,m` ``, `` `a_i` ``, `` `(i,j)` ``, or `` `H^2+W^2` ``
- when denoting literal string contents, single characters, or fixed output tokens, use `\texttt` style inside math, such as `$\texttt{abc}$`, `$\texttt{a}$`, or `$\texttt{Yes}$`
- do not write string contents or characters with plain quotes or backticks when the public statement is presenting their literal value
- declare every primary symbol before first use
- the first paragraph of `题目描述` must introduce the main objects and parameters explicitly, for example the sizes, sequences, graphs, operations, or query counts
- do not let a variable, sequence, function, or index notation appear first in a later sentence without an earlier declarative sentence
- when writing a formal statement, prefer `给定 ...` or `你需要构造 ...` style openings that make the symbol table complete from the contestant's first read
- keep structure close to Chinese finals:
  - `题目描述`
  - `输入格式`
  - `输出格式`
  - `样例`
  - `样例解释`
  - `数据范围`
  - `下发文件说明` or `交互说明` when needed
- imitate finals-style public samples:
  - keep one small inline sample that can be explained by hand
  - also prepare the corresponding distributed file for that same sample under `down/`
  - prepare all public sample groups under `down/`
  - use one common sample-file prefix derived from the task short name, such as `down/query1.in`, `down/query1.ans`, `down/query2.in`, `down/query2.ans`
  - number public sample groups consecutively from `1`
  - for static / construction / SPJ tasks, default to at least three public sample groups in total
  - for denser tasks, multi-test tasks, or tasks whose format is not well represented by one tiny sample, prefer even more attached sample groups
  - within one statement, use one consistent attached-sample description pattern rather than mixing several wording styles
  - if an attached sample says it satisfies some public test-point range or property, the sample itself must genuinely have that strength; do not attach a toy instance and describe it as a much stronger regime
  - when using `满足测试点 ... 的限制` wording, generate the sample with the same generator family and the same public row, but use fresh parameters or seeds rather than copying an official data file
  - if the statement explicitly says the sample contains many internal cases, build that sample from the same generator family and the same public row only
  - do not let a public distributed sample under `down/` be byte-identical to an official file under `data/`
  - record every distributed sample in `reports/sample-audit.md`, including the claimed public regime, the generator used, the generation parameters, and why the sample is not weak relative to that claim

For the public `数据范围` section:

- put the test-point table first
- then write the global guarantees
- then explain the public special properties mathematically
- if a property column is needed, its header must be exactly `特殊性质`
- if no public property is needed, omit the `特殊性质` column entirely
- do not use a catch-all column such as `其他约束`
- if files are placed under `down/`, add a `下发文件说明` section and explain the role of every distributed file explicitly
- if `down/` contains only public sample files, do not add a `下发文件说明` section
- add a `下发文件说明` section only when `down/` also contains other public helper files such as `checker.cpp`, `grader.cpp`, headers, templates, or similar files that contestants need to use explicitly
- inside `下发文件说明`, explain only the non-sample helper files; do not repeat the distributed sample files there
- when helper files need a local usage explanation, prefer a concrete command format such as a compile command, not a shipped executable file

### 4. Write The Standard Solution

- Default to C++17 unless the target environment or local config clearly requires something else.
- Follow the active user's local `code_style` config when available; otherwise follow only the generic stable traits from `references/code-style.md`.
- Write the clean contest solution, not a debug version.
- If the user supplied a solution sketch or editorial, preserve its main algorithm and asymptotic target unless the user explicitly allows a redesign.
- The standard solution must be the editorial algorithm itself.
- If the editorial says the main complexity is $\mathcal O(f(n))$, the code must not secretly become $\mathcal O(f(n) g(n))$ for a non-constant factor $g(n)$.
- If the current idea cannot be implemented with the same asymptotic complexity as the editorial, rewrite the editorial, lower the constraints, or redesign the problem. Do not ship a mismatched pair.
- The validation summary must name the independent checker used for each validated regime. A sentence like `只做了小随机对拍` is never sufficient.
- Record the locked target complexity in `reports/design-brief.md`, the editorial-promised complexity in `reports/std-audit.md`, and the implementation's actual complexity in `reports/std-audit.md`. If these do not all match, stop and rewrite before continuing.
- If the user supplied a statement or editorial, the generated `problem.md` and `solution.md` must preserve their public semantics. Do not silently add constraints, alter object definitions, change the answer meaning, or replace the main proof idea.

### 5. Design Alternative Solutions

Include solutions from several categories whenever they are meaningful:

- brute force
- small-parameter or special-structure correct solutions
- partially optimized correct solutions
- solutions that rely on stronger hidden assumptions than the statement allows
- greedy or randomized heuristics
- solutions with a subtle complexity bug
- solutions with a correctness gap on corner cases

For each solution, record:

- what it tries to do
- how it differs from the standard solution
- which key observation it misses, which assumption it strengthens, or which bug it contains
- asymptotic complexity
- expected score
- which point groups should pass
- which point groups should kill it
- the exact reason it fails

Write these notes in an internal report such as `reports/nonstd-solutions.md`, not in the official editorial.
Do not describe a non-standard solution only as `暴力` or `假做法`; explain the actual missing idea or failure mode.

### 6. Scoring And Test-Point Design

The default scoring style is not subtask-based unless the active user config or current request says otherwise. Follow these rules:

- scoring is by test points only
- use equal score per test point internally
- generate at least $20$ test points; prefer $20$ or $25$
- the total number of tests must divide $100$
- the group design must separate intended solution families rather than merely scale $n$
- do not present point groups as narrative subtasks
- treat each public test-point row as a universal promise: if a program cannot pass every legal instance satisfying that row, then that row must contain data that hacks it
- if several official files share the same public row, they are all reinforcing the same regime rather than granting different partial solutions room to survive
- do not plan row-internal compromises such as `这一行里的前两个点放过做法 A，后两个点再卡掉做法 A`

Separate algorithms by combinations of:

- input size
- number of operations or queries
- value range or alphabet size
- graph or tree shape
- online versus offline pressure
- answer form: exact, witness, lexicographic minimum, construction, legality
- adversarial ordering and corner cases

Before inventing additional public special properties, first ask whether a finer size gradient already separates the intended algorithms.
Prefer a smaller number of meaningful properties over many decorative properties.
Do not add a public property unless it separates at least one real solution family that would otherwise be hard to separate.

### 7. SPJ / Checker / Interaction

Only introduce special judging when it is justified by the task.

- For witness or construction tasks, provide a checker or SPJ that validates legality before optimality.
- For interactive or communication tasks, define the interface exactly and ship the minimum helper files required to use it.
- Any contestant-visible checker, grader, header, template, or public sample file must be placed under `down/`.
- Never let helper files leak hidden answers or allow filesystem, environment, or side-channel abuse.
- Do not depend on implementation details of a sample grader; treat the real grader as potentially adaptive unless the task definition forbids that.
- For SPJ and checkers, explicitly validate format, legality, duplication, and correctness.

### 8. Data Generation

Implement generators around point-group intent, not around random noise.

- Every test point must have a documented role.
- Every generated input must satisfy the published constraints exactly.
- Official data files under `data/` must use one common English-name prefix such as `query1.in`, `query1.out`, `query2.in`, `query2.out`.
- Use fixed seeds or a clearly documented seed schedule.
- Mix constructive adversarial data with random data.
- Include boundary cases and degenerate cases.
- Generate public attached sample files when the official-style statement would benefit from them.
- Put public attached sample files under `down/`.
- When attached sample files are used, state their role explicitly: medium scale, special property, bundled multi-test sample, or near-final-scale format check.
- Do not let an attached sample claim a larger or looser public regime than its real strength supports.
- Do not generate public samples by directly copying official hidden data files.
- If the task has many intended wrong solutions, add dedicated anti-hack cases for them.

### 9. Validation Loop

Do not stop after writing files. Validate the package end to end when the environment allows it.

- compile the standard solution and every alternative solution
- generate the full data set
- produce answers using the standard solution or the official judge flow
- run every solution on every official test file
- compare actual scores with intended scores
- record the per-test-file status of every solution in `reports/score-matrix.md`
- do not stop at tiny random brute force
- build a second, independently derived correct checker on the largest regime where that checker is feasible
- cross-check the standard solution against that checker on structured and random data
- if full-constraint exact cross-check is impossible, verify each exposed public regime with an exact or slower independent algorithm and explain the coverage explicitly
- audit the standard solution against the editorial: list the expensive routines, how many times they are called, and why the total complexity matches the editorial with no hidden extra factor
- run at least one near-limit benchmark or profile when complexity tightness matters
- compare the locked target complexity, the complexity line in `solution.md`, and the implementation complexity recorded in `reports/std-audit.md`; if any mismatch appears or the implementation is weaker, reject the package and rewrite it
- compare `problem.md` and `solution.md` against `reports/input-lock.md`; if any locked item has changed, any new assumption was introduced without explicit permission, or the generated files no longer match the user's supplied semantics, reject the package and rewrite it
- compare the measured scores of every non-standard solution against `reports/score-matrix.md`; if any non-standard solution receives a score larger than its intended score, reject the package and rewrite it
- do not short-circuit a non-standard solution after concluding that it is already beyond its claimed ability; still run it on all official test files so weak data is visible
- compare every distributed sample in `down/` against `reports/sample-audit.md`; if a sample claims a public test-point range but is generated from a weaker or unrelated regime, or is identical to an official hidden file, reject the package and rewrite it
- compare the public special properties in `problem.md` against the special-property audit in `reports/design-brief.md`; if a property has no concrete separation purpose, duplicates a size bound, or is recorded as invalid, reject the package and rewrite it
- if a wrong solution over-scores, redesign either the data or the claimed score
- if a partial solution under-scores for reasons unrelated to its intended weakness, fix the package
- for SPJ or interaction, fuzz malformed outputs and protocol violations

The package is not finished until the score matrix matches the design closely enough and the standard-solution audit is convincing.

### 10. Official Editorial Rules

When the generated package includes `solution.md`, it should match the active user's configured `editorial_style` when available, otherwise `references/editorial-style.md`:

- default to short prose-led derivation rather than rigid `1. 2. 3.` sections
- introduce notation directly with phrases like "设", "记", "考虑", "发现", "于是"
- describe only the standard solution in the official editorial
- do not append code-implementation notes, other-solution notes, or scoring discussion to `solution.md`
- do not compare the argument with other problems, contests, papers, or named external writeups
- if a named concept is not clearly common in OI usage, either explain it locally in one sentence or rewrite the derivation so that the term itself is unnecessary
- keep complexity discussion short and place it near the end

Use this fail-closed rule:

- if `solution.md` still contains large bullet lists, numbered outlines, code-implementation notes, or other-solution notes after drafting, rewrite it
- if `solution.md` still contains references such as `这与某题相同`, contest names plus years, or other explicit cross-problem comparisons after drafting, rewrite it
- if `problem.md` still contains many bullet lists or backticked mathematics after drafting, rewrite it
- if the symbol-declaration audit is not convincing, rewrite `problem.md`
- if `reports/input-lock.md` says there was no new assumption, but the draft still introduces one, rewrite it

### 11. Final Output Format

When reporting back to the user, keep the summary concise, but include:

- what was created
- what assumptions were made
- the standard algorithm and main weaker algorithms
- the point-group design
- validation status
- residual risks, especially around SPJ, interaction, or hard-to-separate wrong solutions

## Strong Preferences

- Prefer local user configuration over repository defaults for style choices, while preserving the validation and correctness rules.
- Prefer formal, symbolic statements over narrative wrapping.
- Prefer recent Chinese OI conventions over generic CP boilerplate.
- Prefer more intentional wrong solutions rather than fewer.
- Prefer explicit verification over intuition.
- Prefer redesigning a task over shipping a standard-solution / editorial mismatch.

## Things To Avoid

- committing private local paths, personal archive names, credentials, or user-specific style samples into the public skill repository
- background-heavy statements
- subtask-first design
- vague constraints that do not justify the intended algorithm
- property columns with names other than `特殊性质`
- too many unnecessary display formulas
- rigid numbered or bulleted editorial prose
- package layouts that use `data/input`, `data/output`, or `reports/editorial.md`
- checker or grader code that can be attacked through leaked state or undefined behavior
- solutions written in a style clearly unlike the active user's configured code style
- claiming correctness or a score split without verification

## Mandatory Final Checks

Before reporting completion, always run:

- `scripts/check_package.py <package-root>`

If the package checker reports layout, formatting, or artifact failures, do not report completion until they are fixed.
