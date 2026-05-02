# Output Layout Reference

Use this reference when creating a fresh package.

## Default Output Root

If the user does not specify another path, create packages under:

`~/oi-problem-packages/`

Create one subdirectory per task.

## Required Layout

The default package tree is:

```text
<task>/
├── problem.md
├── solution.md
├── solutions/
│   ├── std.cpp
│   └── alt/
├── data/
│   ├── <english-name>1.in
│   ├── <english-name>1.out
│   └── gen/
├── down/
├── reports/
│   ├── input-lock.md
│   ├── design-brief.md
│   ├── sample-audit.md
│   ├── nonstd-solutions.md
│   ├── score-matrix.md
│   ├── validation-summary.md
│   └── std-audit.md
└── judgers/            (optional, for judge-only non-public files)
```

Rules:

- put all official `.in` and `.out` files directly under `data/`
- use one common English task-name prefix under `data/`, such as `query1.in`, `query1.out`, `query2.in`, `query2.out`
- keep generators under `data/gen/`
- put all contestant-visible distributed files under `down/`
- use one common task-specific sample-file prefix under `down/`, such as `down/query1.in`, `down/query1.ans`, `down/query2.in`, `down/query2.ans`
- write the official editorial to `solution.md` in the package root
- do not create `data/input/`
- do not create `data/output/`
- do not write the official editorial to `reports/editorial.md`
- do not use `files/`

## Helper Files

Use `down/` for:

- attached public sample files
- public grader headers
- public templates
- public checker / grader source files when they are shipped to contestants
- other public helper files shipped to contestants

Explain every file in `problem.md`.

Use `judgers/` only for private judge-side files that are not part of the contestant-visible package.
