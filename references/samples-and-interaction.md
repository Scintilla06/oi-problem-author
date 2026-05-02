# Samples, Attached Files, And Interactive Statement Reference

This reference focuses on finals-style sample sections, distributed files, and interactive / communication statement writing.

## Checked Finals References

Recent finals mirrors re-checked for this reference:

- `P11362 [NOIP2024] 编辑字符串`: <https://www.luogu.com.cn/problem/P11362>
- `P11364 [NOIP2024] 树上查询`: <https://www.luogu.com.cn/problem/P11364>
- `P13271 [NOI2025] 机器人`: <https://www.luogu.com.cn/problem/P13271>
- `P10786 [NOI2024] 百万富翁`: <https://www.luogu.com.cn/problem/P10786>

## Finals-Style Samples

Recent finals commonly use one small inline sample, then attach more public sample files.

Observed patterns:

- `P11362` attaches `assign/assign2.in` and `assign/assign2.ans`, then explains that each file contains 10 internal datasets matching test points `1..10` or `11..20`.
- `P11364` attaches several sample files and explicitly states which scale or special property each attached sample satisfies.
- `P13271` attaches several larger samples, each matching a specific test-point range.

The distributed sample files in official packages usually follow one task-specific prefix such as `assign1.in`, `query2.in`, or `robot3.ans`. Even when sample 1 is printed inline in the statement, the contestant package still keeps a corresponding distributed sample file.

When generating a statement:

- always keep one small inline sample that can be explained by hand
- also mirror that same sample as a distributed file under `down/`
- attach more public sample files under `down/` and say exactly what each attached sample demonstrates
- by generic default, use at least three public sample groups in total for static / construction / SPJ tasks, namely one inline sample plus at least two attached sample groups under `down/`; if local `statement_style.sample_policy` overrides this, follow the local config
- if the task is denser, multi-test, or not well represented by one tiny example, prefer at least four public sample groups in total
- for multi-test input, an attached sample may deliberately bundle many internal cases; if so, state clearly how those internal cases correspond to public test points
- attached samples are public-facing examples, not disguised hidden tests
- choose one description style for all attached sample groups in a single task and keep it consistent
- if an attached sample claims `满足测试点 ... 的限制`, that sample must genuinely come from that public regime rather than being a tiny toy instance with the same format
- do not add a `下发文件说明` section if `down/` contains only public sample files
- add `下发文件说明` only when `down/` also contains other public files such as `checker.cpp`, `grader.cpp`, headers, templates, or similar helper files
- if `下发文件说明` is present, use it only for those non-sample helper files
- do not restate `down/query1.in`, `down/query2.ans`, or other sample-file roles in `下发文件说明`
- when helper files need local usage guidance, prefer a compile or run command format such as `g++ grader.cpp player.cpp -O2 -std=c++17 -o a`
- do not describe a shipped executable file as the intended interface

## Attached Sample File Naming

Prefer official-looking names tied to the task directory, for example:

- `down/query1.in`
- `down/query1.ans`
- `down/query2.in`
- `down/query2.ans`
- `down/query3.in`
- `down/query3.ans`

Within one task, use the same prefix for every public sample group and number them consecutively from `1`.

## Good Wording For Attached Samples

Prefer wording such as:

- `样例 2 见选手目录下的 down/query2.in 与 down/query2.ans。该样例满足测试点 1 \sim 10 的限制。`
- `样例 3 见选手目录下的 down/query3.in 与 down/query3.ans。该样例满足测试点 11 \sim 20 的限制。`

Avoid vague wording such as `见附件` or `这是一个更大的样例`.

Also avoid this failure mode:

- the wording says a sample satisfies a large test-point range
- but the actual attached file is much smaller or weaker than that public regime

For this skill, the default safe rule is:

- if the statement uses `该样例满足测试点 a \sim b 的限制`, generate the attached sample with the same generator family and the same public regime `[a,b]`
- use fresh seeds or parameters for the public sample; do not copy an official hidden file under `data/`
- if the statement says the sample bundles many internal cases for that range, build it only from the same generator family and the same public regime
- record the generator path, regime, and sample-specific parameters in `reports/sample-audit.md`

Do not describe a small demonstration-only sample as if it represented a much larger public row.

If you choose another consistent scheme, use it for every attached sample in that task. Do not mix point-range wording, direct bound wording, and bundled multi-test wording in the same statement unless the official source itself truly mixes them. The default should be to pick one scheme and keep it throughout.

## When To Generate Attached Samples

Generate attached public sample files whenever at least one of these holds:

- the input format is long enough that one inline sample is not representative
- the task is multi-test and you want to show a bundled public sample
- a public special property is important enough to deserve its own example
- the intended scale is much larger than the inline sample
- the task is interactive / communication and contestants benefit from seeing the provided helper files in action

For this skill, treat the first item as the default rather than an exception. If the task is static and nontrivial, assume attached public sample files are expected.

## Sample Strength Audit

Prepare an internal report `reports/sample-audit.md`.

For each distributed sample stem such as `query2`, record at least:

- `对应题面样例：样例 2`
- `题面声称：...`
- `来源类型：generated-same-regime | bundled-generated-same-regime | inline-demonstration`
- `来源生成器：...`
- `来源范围：...`
- `生成参数：...`
- `同官方数据重复：否`
- `强度结论：通过`
- `弱样例风险：无`
- `强度说明：...`

Rules:

- `generated-same-regime` means the sample is produced by the same generator family and the same public regime as the intended hidden data, but with fresh parameters or seeds
- `bundled-generated-same-regime` means the sample is a public bundle assembled only from that same generator family and that same claimed regime
- `inline-demonstration` means the sample is mainly for hand explanation and does not claim a large public regime
- if the statement claims a specific public test-point range, do not use a weaker ad-hoc sample source
- do not let a distributed sample under `down/` be byte-identical to an official hidden file under `data/`
- the `强度说明` should explain why the sample is representative instead of merely being syntactically legal

## Interactive And Communication Statement Shape

Use recent Chinese OI finals-style interactive and communication statements as the public style anchor unless local configuration names a different anchor.

Interactive or communication statements in finals usually make these items explicit:

1. the contestant does not implement `main`
2. the contestant must implement one or more specified functions
3. the helper API signatures are written exactly
4. every legality condition on API calls is written exactly
5. the provided `grader.cpp`, headers, templates, and compile command are listed
6. the statement says the sample grader is only a reference implementation and the final grader may differ
7. if adaptivity is possible, the statement says so explicitly
8. the statement explains the local testing protocol only as a local aid, not as the real judging protocol
9. the `下发文件说明` section lists the delivered files and what contestants may or may not modify

## Interactive Writing Rules For This Skill

When generating an interactive / communication statement:

- write a dedicated `交互说明` or `下发文件说明` section
- give the exact function signatures
- state whether calls are batched or one-by-one
- state every bound on call count, query count, returned object size, and legality requirements
- state whether the grader may be adaptive
- state that contestant code must not access hidden grader state or use extra streams
- provide a local compile command when helper files are shipped
- place contestant-visible helper files such as `grader.cpp`, headers, templates, and public checker stubs under `down/`
- explain the local `grader.cpp` input/output protocol only as a local testing aid

## Security And Anti-Overfitting

Finals-style interactive statements usually warn contestants not to depend on the reference grader implementation.

Imitate that rule:

- state that the final grader may differ from the provided reference grader
- if relevant, state that the final grader may be adaptive
- ensure shipped helper files do not expose hidden answers or internal state
- ensure the local protocol cannot be abused through extra file access or side channels
