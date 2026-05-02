# OI Finals Problem Style Reference

This reference is for generating formal Chinese OI statements and data plans in the style of NOIP, 联合省选, and NOI finals. It uses finals material only, with emphasis on recent public mirrors.

## Scope And Sources

Representative finals mirrors checked for this reference:

- `P11362 [NOIP2024] 编辑字符串`: <https://www.luogu.com.cn/problem/P11362>
- `P11364 [NOIP2024] 树上查询`: <https://www.luogu.com.cn/problem/P11364>
- `P10222 [省选联考 2024] 约会`: <https://www.luogu.com.cn/problem/P10222>
- `P11830 [省选联考 2025] 幸运数字`: <https://www.luogu.com.cn/problem/P11830>
- `P10786 [NOI2024] 百万富翁`: <https://www.luogu.com.cn/problem/P10786>
- `P13271 [NOI2025] 机器人`: <https://www.luogu.com.cn/problem/P13271>

Use these as style signals, not as text to imitate closely.

## Cross-Contest Common Traits

Stable traits across recent finals:

- the mathematical core is formal even when the official statement has a story shell
- definitions are exact and usually front-loaded
- input and output formats are compact and standardized
- the `数据范围` section is deliberate and tied to intended algorithms
- samples often include one inline sample and additional public attached sample files, which in this skill should all be mirrored under `down/` with one common task-specific prefix
- good tasks separate several natural approach families instead of only "暴力" versus "正解"
- when a task has several operation or query types, official statements may use a short list to define those types precisely

## Formal-Without-Background Rewrite Rules

When converting an official-style task to the active format requested by the user or local config:

- replace story entities with mathematical objects directly
- replace actions with operations
- define every symbol before first use
- keep the same mathematical content while deleting decorative prose

Preferred openings:

- `给定一个长度为 n 的序列 ...`
- `给定一棵 n 个点的树 ...`
- `给定一个包含 m 次操作的过程 ...`
- `你需要构造 ...`

Statement-writing rule:

- every symbol that appears later in the statement should already have been declared in an earlier sentence
- the contestant should be able to read the first paragraph and know what each main object such as $n,m,q,a_i,G,T$ stands for
- do not let notation such as `$a_i$`, `$l_i,r_i$`, `$f(x)$`, or `第 i 次操作` appear before the sequence, function, or operation family itself has been introduced
- when the statement needs to display literal string contents, literal characters, or fixed output tokens, write them with `\texttt` typography, for example `$\texttt{abc}$`, `$\texttt{x}$`, `$\texttt{Yes}$`, `$\texttt{No}$`
- do not present those literal values with plain quotes or backticks
- do not put Chinese text inside `$...$` or `$$...$$`; keep Chinese outside the formula and leave only symbolic content inside math

Avoid:

- narrative setup
- personified verbs
- ornamental terminology that does not affect the rules

Markdown list guidance:

- default to continuous prose
- it is acceptable to use a short list when enumerating operation types, query types, or API calls, because that content is genuinely list-shaped
- do not expand ordinary paragraph explanations into lists without a real structural need

## Contest-Specific Positioning

### NOIP

Recent NOIP finals are best modeled as:

- static tasks
- relatively clean parameter systems
- public special properties that are simple and easy to scan
- no interactive or communication mechanics

When generating a NOIP-style task:

- keep the model concrete
- avoid helper files unless they are public samples
- keep the public test-point table very readable

### 联合省选

Recent 联合省选 finals are best modeled as:

- static tasks
- denser and more abstract than NOIP
- shorter, more compressed statements
- public properties that separate structural relaxations, not only small size

When generating a 联合省选-style task:

- allow a more abstract formal model
- keep the statement short but exact
- design point groups to separate several partially correct structural ideas

### NOI

Recent NOI finals are best modeled as:

- the widest model space
- tolerance for interaction, communication, SPJ, and helper files
- more granular point-group design
- stronger anti-overfitting language around graders and distributed files

When generating an NOI-style task:

- interaction or communication is allowed if justified
- helper files are acceptable
- the statement may need a dedicated `交互说明` or `下发文件说明`

## Data Range, Constraints, And Test-Point Writing

Design the data from intended algorithms backward.

### Public Scoring Model

Public finals statements normally do not write a `分值` column for each test point.

For this skill:

- do not write per-test-point scores in the public table
- choose a total number of test points that divides $100$
- use at least $20$ test points
- prefer $20$ or $25$
- treat each public test-point row as a universal regime rather than as a loose bucket of partly representative data

### Public Constraint Section: Required Shape

Write the public `数据范围` section in this order:

1. the test-point table
2. the global guarantees
3. the precise explanation of each special property

The table should list only the variables that actually separate algorithm families.

Recommended template without public properties:

| 测试点编号 | $n \le$ | $m \le$ | $q \le$ |
| --- | --- | --- | --- |
| $1 \sim 4$ | $200$ | $200$ | $200$ |
| $5 \sim 8$ | $5 \times 10^3$ | $5 \times 10^3$ | $5 \times 10^3$ |
| $9 \sim 20$ | $2 \times 10^5$ | $2 \times 10^5$ | $2 \times 10^5$ |

If a public property column is needed, its header must be exactly `特殊性质`:

| 测试点编号 | $n \le$ | $m \le$ | 特殊性质 |
| --- | --- | --- | --- |
| $1 \sim 4$ | $10$ | $10$ | 无 |
| $5 \sim 8$ | $10^3$ | $10^3$ | $A$ |
| $9 \sim 12$ | $2 \times 10^5$ | $2 \times 10^5$ | $AB$ |
| $13 \sim 20$ | $2 \times 10^5$ | $2 \times 10^5$ | 无 |

Rules:

- if no public property is needed, omit the `特殊性质` column entirely
- do not invent headers such as `其他约束`, `上界`, `性质 A`, or `性质 B`
- do not write vague phrases such as `规模较小` or `适用于暴力`
- write constraints directly as `$n \le$`, `$m \le$`, `$q \le$`, `$m = n - 1$`, and so on

After the table, list the global guarantees, then define each property mathematically, for example:

- 性质 $A$：给定的树是一条链，即存在一个排列 $v_1, v_2, \dots, v_n$，使得边集恰为 $\{(v_i, v_{i + 1}) \mid 1 \le i < n\}$。
- 性质 $B$：所有操作均为询问操作，不存在修改操作。
- 性质 $C$：序列 $a$ 是一个排列，即 $\{a_1, a_2, \dots, a_n\} = \{1, 2, \dots, n\}$。

If a point satisfies several properties, concatenate the letters, such as $AB$ or $ACD$.

### Universal Meaning Of A Public Row

For this skill, a public row such as `测试点 11 \sim 15: n \le 2 \times 10^5, q \le 2 \times 10^5, 性质 A` must be interpreted universally:

- a program deserves these test points only if it can pass every legal input satisfying that public row
- if a program fails on some legal input inside that row, at least one official file in that row should hack it
- several official files under the same public row are only for anti-hack reinforcement, coverage diversity, and redundancy; they are not an excuse to let different weak programs survive different files inside the same row

Do not design row-internal compromises such as:

- one file in the row is intentionally easy for a weaker algorithm
- another file in the same row is intentionally hard only for a different weaker algorithm
- the row is treated as `平均意义上` separating algorithms rather than `任意合法数据` separating algorithms

### Choosing The Table Columns

Common useful columns:

- $n$, $m$, $q$
- $\sum n$, $\sum m$, $\sum q$
- $\max a_i$
- number of colors, alphabet size, or number of modifications
- structural parameters that are truly public and meaningful

Do not create redundant columns. If a bound is identical for every test point, put it in the global guarantees instead of repeating it in the table.

### Property Design Discipline

Before adding a public property, first ask whether a finer scale split already separates the intended algorithms.

Prefer:

- finer size gradients
- a few structurally meaningful properties
- properties that each target at least one real partial or wrong solution family

Avoid:

- properties that merely restate a small-size regime
- properties that do not change the intended solution space in an algorithmically meaningful way
- too many weak properties when two or three stronger ones are enough

### What Counts As A Valid Special Property

Good public properties are mathematically exact and algorithmically meaningful, for example:

- the tree is a path
- the tree is a star
- the graph is bipartite
- the sequence is nondecreasing
- the sequence is a permutation
- all values belong to $\{0, 1\}$
- there are no modifications
- intervals are pairwise disjoint

A property is worth exposing only if it genuinely helps distinguish solution families.

### Public Constraints Versus Hidden Generator Logic

Keep this split strict:

- Public statement:
  - test-point table
  - global guarantees
  - precise property definitions
- Internal data plan:
  - exact generator recipes
  - anti-hack cases
  - seed schedule
  - which wrong solution each public row must collectively kill
  - why multiple files inside the same row are all reinforcing that same universal regime

Do not hide a materially different constraint regime behind the same public row.

## Samples And Distributed Files

For samples, attached sample files, and interactive / communication statements, read `references/samples-and-interaction.md`.

## Practical Defaults For This Skill

When unsure:

- default to a static task
- default to a public test-point table
- default to one dominant hard limit and a few meaningful special properties
- default to a statement that can be fully understood without any narrative
- default to at least $20$ test points
