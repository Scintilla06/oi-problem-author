# User Code Style Reference

This reference summarizes the user's C++ contest style from repeated high-confidence samples under the `OI` directory, with emphasis on 2023 material.

## Sample Selection

High-confidence sample pool:

- representative accepted solutions from the user's private archive
- representative classroom or training solutions supplied by the user
- recent C++17 solutions that consistently show the same contest-coding style

These files repeat the same macro vocabulary, I/O style, naming habits, and overall structure. That recurrence is strong evidence that the style is genuinely the user's.

## Noise To Exclude

Do not infer the user's style from these sources:

- `grader.cpp`, `sample.cpp`, `template.cpp`, `fastio.cpp`
- `gen.cpp`, `pai.cpp`, `brute.cpp`, `spj.cpp`, `checker.cpp`
- directories named `source/<name>` containing many contestants' files
- directories clearly labeled as official solutions,题解,标程,题库, libraries, or imported repos
- old or third-party template collections

In particular, some archived training directories contain clear noise sources such as:

- `source/...`
- `题解_数据_标程/...`

Use them only for package conventions, not for personal code style.

## Stable Style Traits

These are the safest defaults when generating code in the user's voice.

### File Header

Common header:

```cpp
#include <bits/stdc++.h>

using namespace std;

#define rep(i, s, e) for (int i = s; i <= e; ++i)
#define drep(i, s, e) for (int i = s; i >= e; --i)
#define file(a) freopen(#a".in", "r", stdin), freopen(#a".out", "w", stdout)
#define pv(a) cout << #a << " = " << a << endl
#define pa(a, l, r) cout << #a " : "; rep(_, l, r) cout << a[_] << ' '; cout << endl
```

Notes:

- `rep` and `drep` are the dominant loop macros.
- `file(a)` appears often in local task files, but should only be used when file I/O is actually intended.
- `pv` and `pa` are debug helpers; they often remain defined even when unused.

### Input

Most representative default:

```cpp
int read() {
  int x = 0, f = 1; char c = getchar();
  for (; c < '0' || c > '9'; c = getchar()) if (c == '-') f = -1;
  for (; c >= '0' && c <= '9'; c = getchar()) x = x * 10 + c - 48;
  return x * f;
}
```

This is more characteristic than `cin` and should be the default unless interaction forbids it.

### Naming

The naming style is terse and contest-oriented:

- globals like `n`, `m`, `q`, `ans`, `tot`, `lst`
- arrays like `a`, `b`, `f`, `g`, `pre`, `nxt`, `to`, `fail`
- helper functions like `get`, `merge`, `solve`, `dfs`, `calc`, `ask`

Prefer short names over descriptive enterprise-style names.

### Layout

Stable formatting traits:

- brace on the same line
- 2-space indentation is common
- blank lines between major logical blocks
- low comment density
- short helper functions placed near the first use domain

### Data Placement

The user strongly prefers:

- global arrays with `const int N = ...`
- standalone helper functions
- minimal class machinery
- struct only when grouping a few related fields is clearly useful

### STL Usage

Common forms:

- `vector <int> e[N];`
- `vector <node> qry[N];`
- `pair <int, int>` and similar old-school spaced template style

This is not mandatory on every line, but it is more in-character than very modern compact STL formatting.

## Common Helper Patterns

These helpers appear often enough to be considered stylistically natural:

- `cmax`, `cmin`
- `inc`, `dec`, `mul`, `qpow`
- DSU helpers `get`, `merge`
- segment-tree aliases like `ls`, `rs`, `mid`

If the task needs modular arithmetic or a classical data structure, these helpers fit well.

## Optional But Real Variants

These occur repeatedly, but not often enough to be mandatory defaults.

### `#define int long long`

Used in several files, but clearly not universal.

Rule:

- use it only when the whole solution is arithmetic-heavy and benefits from the shorthand
- otherwise prefer plain `int` with explicit `long long` or `i64` where needed

### `signed main()`

Appears sometimes, especially together with `#define int long long`.

Rule:

- acceptable, but not required

### `namespace io`

Appears in a few performance-critical files.

Rule:

- use only when plain `read()` is insufficient and the task genuinely needs faster buffered I/O

### Optimization Pragmas

Examples like:

```cpp
#pragma GCC optimize("Ofast")
#pragma GCC optimize("unroll-loops")
```

Rule:

- optional
- use only on very heavy solutions, not by default

### `using i64 = long long;`

Appears occasionally.

Rule:

- fine when the file does not use `#define int long long`

## Things Not To Imitate

Avoid these unless the current target file already uses them:

- old `register`, `re`, `il` style macros from older or imported files
- overly generic template libraries
- verbose comments explaining obvious code
- heavy abstraction layers
- STL-centric "clean architecture" style

The user's characteristic style is compact, direct, and tuned for contest speed.

## Code Generation Guidance

When this skill writes the standard solution or auxiliary solutions:

- start from the stable macro block unless the repo or task already enforces a different style
- prefer the handwritten `read()`
- keep the code terse and mostly comment-free
- use globals and flat helper functions
- keep naming short
- do not force every optional quirk into every file

A good generated solution should feel like the user's 2023 contest code, not like a generic modern C++ library.
