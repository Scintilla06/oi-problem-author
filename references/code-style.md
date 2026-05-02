# Configurable Code Style Reference

This public reference defines how to use code style settings without embedding any one person's private files or habits. The generated C++ should follow the active user's local configuration first, then these generic defaults.

## Source Of Truth

Before writing `solutions/std.cpp` or auxiliary solutions, look for the local style config described in `references/user-configuration.md`.

Use this priority order:

1. explicit instructions in the current conversation
2. `code_style` in the local config file
3. style already present in the target package or repository
4. the generic fallback defaults in this file

Do not infer or mention private archive paths unless the user supplied them in the current private session or local config.

## Generic Fallback Defaults

These defaults are intentionally neutral and portable.

### Language

Use C++17 unless the task environment or local config requires another standard.

### File Header

A safe fallback header is:

```cpp
#include <bits/stdc++.h>

using namespace std;
```

Add macros, aliases, pragmas, custom fast I/O, or namespace wrappers only when they are present in the user's configured style or clearly beneficial for the task.

### Input And Output

Prefer the simplest correct I/O method. For ordinary static tasks, `cin` with `ios::sync_with_stdio(false); cin.tie(nullptr);` is acceptable. For heavy input, use a handwritten or buffered reader only if the configured style requests it or the constraints justify it. For interactive tasks, do not use buffered input/output patterns that can break flushing.

### Naming

Contest-style short names are acceptable for standard solutions, especially for common objects such as `n`, `m`, `q`, `ans`, `a`, `f`, `g`, `dfs`, and `solve`. If the local config specifies more descriptive names or a specific macro vocabulary, follow that instead.

### Layout

Generic fallback formatting:

- brace on the same line
- consistent indentation, defaulting to 2 spaces
- blank lines between major logical blocks
- low comment density in submitted solutions
- helper functions near the related algorithmic section

### Data Placement

For contest solutions, global arrays and standalone helper functions are acceptable. Use structs or classes only when they make the implementation clearer. Do not introduce a large reusable template library unless the local config explicitly asks for it.

### STL Usage

Use standard containers directly. If the configured style prefers spaced template syntax such as `vector <int>` or compact syntax such as `vector<int>`, follow that preference consistently.

## Optional Traits

The following are style knobs, not mandatory defaults:

- loop macros such as `rep` / `per`
- `#define int long long`
- `using i64 = long long;`
- custom fast input namespace
- GCC optimization pragmas
- debug helper macros kept in submitted files
- personal template snippets

Use an optional trait only when it is configured, already present in the package, or clearly justified.

## Things Not To Imitate By Default

Avoid these unless the active user explicitly configured them:

- old or third-party template macros with unclear ownership
- verbose debug output or local file redirection in final submissions
- excessive comments explaining obvious code
- heavy abstraction layers in short contest solutions
- implementation style copied from unrelated official solutions or other contestants

## Code Generation Guidance

When generating the standard solution or auxiliary solutions:

- state which style source was used in `reports/design-brief.md` or `reports/std-audit.md` if style matters
- follow local config over this fallback document
- keep the code clean enough to compile as a contest submission
- do not leak local paths, usernames, private sample file names, or credentials in comments or macros
- if no local style config exists, use the generic fallback and mention that the output is not personalized
