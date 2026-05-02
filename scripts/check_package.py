#!/usr/bin/env python3
"""Check whether an oi-problem-author package follows the expected layout and style."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


COMMON_REQUIRED = [
    "problem.md",
    "solution.md",
    "solutions/std.cpp",
    "reports/input-lock.md",
    "reports/design-brief.md",
    "reports/sample-audit.md",
    "reports/nonstd-solutions.md",
    "reports/score-matrix.md",
    "reports/validation-summary.md",
    "reports/std-audit.md",
]

TASK_REQUIRED = {
    "static": [],
    "construction": ["down/checker.cpp"],
    "spj": ["down/checker.cpp"],
    "interactive": ["down/grader.cpp"],
    "communication": ["down/grader.cpp"],
}


def has_nonempty_file(path: Path) -> bool:
    return path.is_file() and path.read_text(encoding="utf-8").strip() != ""


def count_list_lines(text: str) -> int:
    total = 0
    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("- ") or stripped.startswith("* ") or re.match(r"\d+\.\s", stripped):
            total += 1
    return total


def count_problem_list_lines(text: str) -> int:
    total = 0
    current_section = ""
    recent_context: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        heading = re.fullmatch(r"#+\s*(.+?)\s*", stripped)
        if heading:
            current_section = heading.group(1)
            recent_context = []
            continue
        is_list = bool(re.match(r"\s*(?:[-*]|\d+\.)\s", line))
        if is_list:
            allowed = current_section in {"输入格式", "输出格式", "交互说明"}
            if not allowed:
                context = " ".join(recent_context[-2:])
                if any(keyword in context for keyword in ["操作", "询问", "命令", "调用", "接口", "类型如下", "以下几种"]):
                    allowed = True
            if not allowed:
                total += 1
        if stripped and not is_list:
            recent_context.append(stripped)
            recent_context = recent_context[-3:]
    return total


def backtick_math_hits(text: str) -> list[str]:
    hits = []
    for match in re.finditer(r"`([^`\n]+)`", text):
        token = match.group(1)
        if "." in token or "/" in token:
            continue
        if any(ch in token for ch in "_^=<>(),"):
            hits.append(token)
            continue
        if " " not in token and re.fullmatch(r"[A-Za-z0-9+\-*]+", token):
            hits.append(token)
    return hits


def math_with_cjk_hits(text: str) -> list[str]:
    hits: list[str] = []
    patterns = [
        r"\$\$(.*?)\$\$",
        r"(?<!\$)\$(?!\$)([^$\n]+?)\$(?!\$)",
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, text, re.S):
            segment = match.group(1)
            if re.search(r"[\u3400-\u4dbf\u4e00-\u9fff]", segment):
                snippet = re.sub(r"\s+", " ", segment).strip()
                hits.append(snippet[:80])
    return hits


def quoted_literal_hits(text: str) -> list[str]:
    hits: list[str] = []
    patterns = [
        r'"([A-Za-z0-9_+\-!?]{1,32})"',
        r"'([A-Za-z0-9_+\-!?])'",
    ]
    for pattern in patterns:
        for match in re.finditer(pattern, text):
            token = match.group(1)
            if token.endswith(("cpp", "h", "in", "ans", "out")):
                continue
            hits.append(match.group(0))
    return hits


def extract_big_oh(text: str) -> str | None:
    patterns = [
        r"\\mathcal\s*O\s*\(",
        r"(?<![A-Za-z])O\s*\(",
    ]
    matches: list[re.Match[str]] = []
    for pattern in patterns:
        matches.extend(re.finditer(pattern, text))
    for match in sorted(matches, key=lambda item: item.start()):
        open_pos = match.end() - 1
        depth = 0
        for idx in range(open_pos, len(text)):
            ch = text[idx]
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    body = re.sub(r"\s+", "", text[open_pos + 1 : idx])
                    return f"O({body})"
    return None


def extract_labeled_value(text: str, label: str) -> str | None:
    pattern = re.compile(rf"^\s*(?:[-*]\s*)?{re.escape(label)}\s*[:：]\s*(.+?)\s*$", re.M)
    match = pattern.search(text)
    if not match:
        return None
    value = match.group(1).strip()
    return value or None


def cross_problem_hits(text: str) -> list[str]:
    patterns = [
        r"(?:IOI|NOI|NOIP|APIO|BOI|CEOI|JOI|USACO|Codeforces|CF|AtCoder|Luogu|洛谷)\s*\d{2,4}",
        r"这与[^。\n]{0,80}(?:相同|类似|一致)",
        r"与[^。\n]{0,80}(?:某题|某个题目|某道题|题目)[^。\n]{0,40}(?:相同|类似|一致)",
    ]
    hits: list[str] = []
    for pattern in patterns:
        for match in re.finditer(pattern, text):
            hits.append(match.group(0))
    return hits


def normalize_complexity(text: str) -> str:
    body = extract_big_oh(text)
    if body is None:
        body = text
    body = body.strip()
    if body.startswith("O(") and body.endswith(")"):
        body = body[2:-1]
    return canonicalize_complexity_body(body)


def split_top_level(expr: str, sep: str = "+") -> list[str]:
    parts: list[str] = []
    depth = 0
    last = 0
    for idx, ch in enumerate(expr):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == sep and depth == 0:
            parts.append(expr[last:idx])
            last = idx + 1
    parts.append(expr[last:])
    return [part for part in parts if part]


def strip_outer_parens(expr: str) -> str:
    while expr.startswith("(") and expr.endswith(")"):
        depth = 0
        ok = True
        for idx, ch in enumerate(expr):
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0 and idx != len(expr) - 1:
                    ok = False
                    break
        if not ok:
            break
        expr = expr[1:-1]
    return expr


def expand_additive_products(expr: str) -> list[str]:
    expr = strip_outer_parens(expr)
    parts = split_top_level(expr, "+")
    if len(parts) > 1:
        terms: list[str] = []
        for part in parts:
            terms.extend(expand_additive_products(part))
        return terms
    if expr.startswith("("):
        depth = 0
        closing = -1
        for idx, ch in enumerate(expr):
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    closing = idx
                    break
        if closing != -1:
            inner = expr[1:closing]
            suffix = expr[closing + 1 :]
            inner_parts = split_top_level(inner, "+")
            if suffix and len(inner_parts) > 1:
                terms: list[str] = []
                for part in inner_parts:
                    terms.extend(expand_additive_products(part + suffix))
                return terms
    if expr.endswith(")"):
        depth = 0
        opening = -1
        for idx in range(len(expr) - 1, -1, -1):
            ch = expr[idx]
            if ch == ")":
                depth += 1
            elif ch == "(":
                depth -= 1
                if depth == 0:
                    opening = idx
                    break
        if opening != -1:
            prefix = expr[:opening]
            inner = expr[opening + 1 : -1]
            inner_parts = split_top_level(inner, "+")
            if prefix and len(inner_parts) > 1:
                terms: list[str] = []
                for part in inner_parts:
                    terms.extend(expand_additive_products(prefix + part))
                return terms
    return [expr]


def canonicalize_complexity_body(body: str) -> str:
    expr = body
    for token in ["\\mathcal", "\\left", "\\right", "\\cdot", "{", "}", " ", "\t", "\n"]:
        expr = expr.replace(token, "")
    expr = strip_outer_parens(expr)
    terms = expand_additive_products(expr)
    grouped: dict[str, list[str]] = {}
    singletons: list[str] = []
    atom_pattern = re.compile(r"^([A-Za-z](?:_[A-Za-z0-9]+)?(?:\^\d+)?)(.+)$")
    for term in terms:
        term = strip_outer_parens(term)
        match = atom_pattern.match(term)
        if match:
            head = match.group(1)
            tail = match.group(2)
            grouped.setdefault(tail, []).append(head)
        else:
            singletons.append(term)
    canonical_terms: list[str] = []
    for tail, heads in grouped.items():
        uniq = sorted(set(heads))
        if len(uniq) == 1:
            canonical_terms.append(f"{uniq[0]}{tail}")
        else:
            canonical_terms.append(f"({'+'.join(uniq)}){tail}")
    canonical_terms.extend(sorted(singletons))
    return "+".join(sorted(canonical_terms))


def extract_property_letters(text: str) -> list[str]:
    letters: set[str] = set()
    for match in re.finditer(r"性质\s*\$([A-Z]+)\$", text):
        letters.update(match.group(1))
    return sorted(letters)


def parse_sample_stem(stem: str) -> tuple[str, int] | None:
    match = re.search(r"(\d+)$", stem)
    if not match:
        return None
    digits = match.group(1)
    prefix = stem[: -len(digits)]
    if not prefix:
        return None
    if len(digits) > 1 and digits.startswith("0"):
        return None
    return prefix, int(digits)


def detect_sample_styles(text: str) -> set[str]:
    styles: set[str] = set()
    for line in text.splitlines():
        if "down/" not in line or ".in" not in line:
            continue
        if "满足测试点" in line:
            styles.add("testpoint")
        elif "组测试数据" in line:
            styles.add("bundled")
        elif "满足" in line:
            styles.add("bound")
    return styles


def suspicious_assumption_hits(text: str) -> list[str]:
    patterns = [
        r"默认",
        r"额外假设",
        r"附加假设",
        r"为方便起见",
        r"可以认为输入",
        r"这里进一步假设",
    ]
    hits: list[str] = []
    for pattern in patterns:
        for match in re.finditer(pattern, text):
            hits.append(match.group(0))
    return hits


def parse_score_entries(text: str) -> dict[str, dict[str, object]]:
    entries: dict[str, dict[str, object]] = {}
    summary_pattern = re.compile(
        r"^\s*[-*]\s*([A-Za-z0-9_.-]+)\s*:\s*预期得分\s*=\s*(\d+)\s+实际得分\s*=\s*(\d+)\s+越界得分\s*=\s*(是|否)\s*$",
    )
    status_pattern = re.compile(r"^(?:[-*]\s*)?测试点状态\s*[:：]\s*(.+?)\s*$")
    current: str | None = None
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        match = summary_pattern.match(line)
        if match:
            name = match.group(1)
            entries[name] = {
                "expected": int(match.group(2)),
                "actual": int(match.group(3)),
                "overscore": match.group(4),
                "point_status": None,
            }
            current = name
            continue
        if current is None:
            continue
        status_match = status_pattern.match(line)
        if status_match:
            entries[current]["point_status"] = parse_point_status_map(status_match.group(1))
    return entries


def parse_point_status_map(text: str) -> dict[str, str] | None:
    entries: dict[str, str] = {}
    for part in text.split(","):
        item = part.strip()
        if not item:
            continue
        if "=" not in item:
            return None
        stem, status = item.split("=", 1)
        stem = stem.strip()
        status = status.strip()
        if not stem or not status:
            return None
        entries[stem] = status
    return entries


def split_level2_sections(text: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    matches = list(re.finditer(r"^##\s+([A-Za-z0-9_.-]+)\s*$", text, re.M))
    for idx, match in enumerate(matches):
        start = match.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        sections[match.group(1)] = text[start:end].strip()
    return sections


def normalize_report_stem(token: str) -> str | None:
    value = token.strip()
    if not value:
        return None
    value = re.sub(r"^data/", "", value)
    value = re.sub(r"\.(?:in|out|ans)$", "", value)
    return value or None


def parse_csv_items(text: str) -> list[str]:
    items: list[str] = []
    for part in re.split(r"[,，]", text):
        item = part.strip()
        if item:
            items.append(item)
    return items


def parse_stem_list(text: str) -> list[str]:
    stems: list[str] = []
    for part in parse_csv_items(text):
        stem = normalize_report_stem(part)
        if stem:
            stems.append(stem)
    return stems


def find_sample_claim_line(text: str, stem: str) -> str | None:
    needle = f"down/{stem}.in"
    for line in text.splitlines():
        if needle in line:
            return line.strip()
    return None


def extract_testpoint_range(text: str) -> tuple[int, int] | None:
    range_match = re.search(r"测试点\s*\$?\s*(\d+)\s*(?:\\sim|~|-)\s*(\d+)\s*\$?", text)
    if range_match:
        return int(range_match.group(1)), int(range_match.group(2))
    single_match = re.search(r"测试点\s*\$?\s*(\d+)\s*\$?", text)
    if single_match:
        point = int(single_match.group(1))
        return point, point
    return None


def classify_sample_claim(line: str | None) -> str:
    if line is None:
        return "none"
    if "组测试数据" in line:
        return "bundled"
    if "满足测试点" in line:
        return "testpoint"
    if "满足" in line:
        return "bound"
    return "none"


def extract_markdown_section(text: str, title: str) -> str | None:
    lines = text.splitlines()
    start = None
    for idx, line in enumerate(lines):
        if re.fullmatch(rf"#+\s*{re.escape(title)}\s*", line.strip()):
            start = idx + 1
            break
    if start is None:
        return None
    end = len(lines)
    for idx in range(start, len(lines)):
        if re.match(r"^#+\s+", lines[idx].strip()):
            end = idx
            break
    return "\n".join(lines[start:end]).strip()


def has_command_format(text: str) -> bool:
    tokens = ["g++", "clang++", "python3", "python", "javac", "java", "rustc"]
    return any(token in text for token in tokens)


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint an oi-problem-author package.")
    parser.add_argument("root", help="Package root directory to inspect")
    parser.add_argument(
        "--task-type",
        choices=["static", "construction", "spj", "interactive", "communication"],
        default="static",
        help="Task type that determines which judge helpers are required",
    )
    args = parser.parse_args()

    root = Path(args.root).resolve()
    missing: list[str] = []
    failures: list[str] = []
    warnings: list[str] = []

    for rel in COMMON_REQUIRED + TASK_REQUIRED[args.task_type]:
        if not has_nonempty_file(root / rel):
            missing.append(rel)

    if not (root / "down").exists():
        missing.append("down/")
    if (root / "data" / "input").exists():
        failures.append("do not use data/input/; place all .in files directly under data/")
    if (root / "data" / "output").exists():
        failures.append("do not use data/output/; place all .out files directly under data/")
    if (root / "reports" / "editorial.md").exists():
        failures.append("do not use reports/editorial.md; write the official editorial to solution.md")
    if (root / "files").exists():
        failures.append("do not use files/; place all contestant-visible distributed files under down/")

    alt_solutions = sorted((root / "solutions" / "alt").glob("*.cpp"))
    if not alt_solutions:
        missing.append("solutions/alt/*.cpp")

    generators = [path for path in (root / "data" / "gen").glob("*") if path.is_file()]
    if not generators:
        missing.append("data/gen/*")

    inputs = sorted((root / "data").glob("*.in"))
    outputs = sorted((root / "data").glob("*.out"))
    input_stems = sorted(path.stem for path in inputs)
    output_stems = sorted(path.stem for path in outputs)
    data_prefix = None
    if len(inputs) < 20:
        failures.append(f"need at least 20 official .in files under data/; found {len(inputs)}")
    if len(outputs) < 20:
        failures.append(f"need at least 20 official .out files under data/; found {len(outputs)}")
    if inputs and outputs and len(inputs) != len(outputs):
        failures.append(f"official data file counts do not match under data/: {len(inputs)} .in files vs {len(outputs)} .out files")
    if inputs and outputs and input_stems != output_stems:
        failures.append("official .in and .out files under data/ must share the same stems")
    if inputs:
        if 100 % len(inputs) != 0:
            failures.append(f"the total number of official data files must divide 100; found {len(inputs)}")
        parsed = [parse_sample_stem(stem) for stem in input_stems]
        if any(item is None for item in parsed):
            failures.append("official data file stems under data/ must use one common English-name prefix plus a positive integer suffix")
        else:
            pairs = [item for item in parsed if item is not None]
            prefixes = {prefix for prefix, _ in pairs}
            numbers = sorted(number for _, number in pairs)
            if len(prefixes) != 1:
                failures.append(f"official data files under data/ must share one common prefix; found {sorted(prefixes)}")
            else:
                data_prefix = pairs[0][0]
            if numbers[0] != 1 or numbers != list(range(1, len(numbers) + 1)):
                failures.append(f"official data files under data/ must be numbered consecutively from 1; found {numbers}")

    for rel in ["problem.md", "solution.md"]:
        path = root / rel
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        hits = backtick_math_hits(text)
        if hits:
            failures.append(f"{rel} contains backticked math-like text: {hits[:8]}")
        cjk_math_hits = math_with_cjk_hits(text)
        if cjk_math_hits:
            failures.append(f"{rel} contains Chinese text inside math formulas: {cjk_math_hits[:8]}")
        literal_hits = quoted_literal_hits(text)
        if literal_hits:
            failures.append(f"{rel} contains quoted ASCII string/char literals; use \\texttt typography instead: {literal_hits[:8]}")
        list_lines = count_problem_list_lines(text) if rel == "problem.md" else count_list_lines(text)
        if rel == "problem.md" and list_lines > 8:
            failures.append(f"problem.md uses too many markdown list lines outside allowed contexts ({list_lines})")
        if rel == "solution.md" and list_lines > 6:
            failures.append(f"solution.md uses too many markdown list lines ({list_lines})")
        if rel == "solution.md":
            refs = cross_problem_hits(text)
            if refs:
                failures.append(f"solution.md contains cross-problem references: {refs[:8]}")
        if rel == "problem.md" and ("见附件" in text or "见附加文件" in text):
            failures.append("problem.md uses vague attached-sample wording such as 见附件; mention concrete down/ file names instead")

    problem_text = (root / "problem.md").read_text(encoding="utf-8") if (root / "problem.md").exists() else ""
    sample_stems: list[str] = []
    down_dir = root / "down"
    if down_dir.exists():
        attached = [path.name for path in down_dir.iterdir() if path.is_file()]
        sample_stems = sorted(
            stem
            for stem in {path.stem for path in down_dir.glob("*.in")}
            if (down_dir / f"{stem}.ans").exists() or (down_dir / f"{stem}.out").exists()
        )
        if attached:
            for name in attached:
                if name not in problem_text:
                    warnings.append(f"problem.md does not mention attached file {name}")
        if args.task_type in {"static", "construction", "spj"} and len(sample_stems) < 3:
            failures.append(
                f"need at least 3 public sample groups under down/ for {args.task_type} tasks; found {len(sample_stems)}"
            )
        if sample_stems:
            parsed = [parse_sample_stem(stem) for stem in sample_stems]
            if any(item is None for item in parsed):
                failures.append("public sample file stems under down/ must use one common prefix plus a positive integer suffix")
            else:
                pairs = [item for item in parsed if item is not None]
                prefixes = {prefix for prefix, _ in pairs}
                numbers = sorted(number for _, number in pairs)
                if len(prefixes) != 1:
                    failures.append(f"public sample files under down/ must share one common prefix; found {sorted(prefixes)}")
                if numbers[0] != 1 or numbers != list(range(1, len(numbers) + 1)):
                    failures.append(f"public sample files under down/ must be numbered consecutively from 1; found {numbers}")
                sample1_name = f"{pairs[0][0]}1.in"
                if sample1_name not in problem_text:
                    failures.append(f"problem.md does not explicitly mention the sample 1 distributed file {sample1_name}")
            for stem in sample_stems:
                if not (down_dir / f"{stem}.ans").exists():
                    failures.append(f"public sample group {stem} has no .ans file under down/")
                for suffix in [".in", ".ans"]:
                    path = down_dir / f"{stem}{suffix}"
                    if path.exists() and path.read_text(encoding="utf-8").strip() == "":
                        failures.append(f"distributed sample file {path.name} is empty")
            styles = detect_sample_styles(problem_text)
            if len(styles) > 1:
                failures.append(f"problem.md mixes several attached-sample description styles: {sorted(styles)}")
        if "特殊性质" in problem_text and not extract_property_letters(problem_text):
            failures.append("problem.md has a `特殊性质` column or mention but no mathematical property definitions were found")
        sample_files = {
            f"{stem}.in"
            for stem in sample_stems
        } | {
            f"{stem}.ans"
            for stem in sample_stems
            if (down_dir / f"{stem}.ans").exists()
        }
        extra_public_files = sorted(name for name in attached if name not in sample_files)
        has_distribution_section = "下发文件说明" in problem_text
        if extra_public_files and not has_distribution_section:
            failures.append("problem.md is missing `下发文件说明` for non-sample public files under down/")
        if not extra_public_files and has_distribution_section:
            failures.append("problem.md should not contain `下发文件说明` when down/ contains only public sample files")
        distribution_section = extract_markdown_section(problem_text, "下发文件说明")
        if extra_public_files:
            if distribution_section is None:
                failures.append("problem.md has no readable `下发文件说明` section body")
            else:
                if "样例" in distribution_section:
                    failures.append("`下发文件说明` should not mention sample files or sample roles")
                for name in sample_files:
                    if name in distribution_section:
                        failures.append(f"`下发文件说明` should not mention sample file {name}")
                for name in extra_public_files:
                    if name not in distribution_section:
                        failures.append(f"problem.md does not explain public helper file {name} in `下发文件说明`")
                if any(name.endswith((".cpp", ".py", ".java", ".rs")) for name in extra_public_files):
                    if not has_command_format(distribution_section):
                        failures.append("`下发文件说明` should provide a concrete local command format for helper files")
                if re.search(r"\.exe\b|可执行文件", distribution_section):
                    failures.append("`下发文件说明` should describe command formats rather than shipped executable files")
        for idx in range(2, len(sample_stems) + 1):
            if f"样例 {idx}" not in problem_text:
                warnings.append(f"problem.md does not explicitly label 样例 {idx}")

    sample_audit_report = root / "reports" / "sample-audit.md"
    if sample_audit_report.is_file():
        audit_text = sample_audit_report.read_text(encoding="utf-8")
        audit_sections = split_level2_sections(audit_text)
        shallow_values = {"[TODO]", "TODO", "同上", "略"}
        for stem in sample_stems:
            section = audit_sections.get(stem)
            if section is None:
                failures.append(f"sample-audit.md is missing the section `## {stem}`")
                continue
            labels = {
                "对应题面样例": extract_labeled_value(section, "对应题面样例"),
                "题面声称": extract_labeled_value(section, "题面声称"),
                "来源类型": extract_labeled_value(section, "来源类型"),
                "来源生成器": extract_labeled_value(section, "来源生成器"),
                "来源范围": extract_labeled_value(section, "来源范围"),
                "生成参数": extract_labeled_value(section, "生成参数"),
                "同官方数据重复": extract_labeled_value(section, "同官方数据重复"),
                "强度结论": extract_labeled_value(section, "强度结论"),
                "弱样例风险": extract_labeled_value(section, "弱样例风险"),
                "强度说明": extract_labeled_value(section, "强度说明"),
            }
            for label, value in labels.items():
                if value is None:
                    failures.append(f"sample-audit.md is missing `{label}: ...` in section `{stem}`")
            if labels["强度结论"] is not None and "通过" not in labels["强度结论"]:
                failures.append(f"sample-audit.md does not conclude `强度结论：通过` for `{stem}`")
            if labels["弱样例风险"] is not None and labels["弱样例风险"] != "无":
                failures.append(f"sample-audit.md does not conclude `弱样例风险：无` for `{stem}`")
            if labels["同官方数据重复"] is not None and labels["同官方数据重复"] != "否":
                failures.append(f"sample-audit.md does not conclude `同官方数据重复：否` for `{stem}`")
            if labels["强度说明"] in shallow_values:
                failures.append(f"sample-audit.md gives an overly shallow `强度说明` for `{stem}`")
            if labels["生成参数"] in shallow_values:
                failures.append(f"sample-audit.md gives an overly shallow `生成参数` for `{stem}`")

            claim_line = find_sample_claim_line(problem_text, stem)
            claim_style = classify_sample_claim(claim_line)
            claimed_range = extract_testpoint_range(claim_line or "")
            claimed_text = labels["题面声称"] or ""
            audit_claimed_range = extract_testpoint_range(claimed_text)
            source_range_text = labels["来源范围"] or ""
            audit_source_range = extract_testpoint_range(source_range_text)
            if claim_style == "testpoint":
                if claimed_text in {"", "无", "不适用"}:
                    failures.append(f"sample-audit.md must record the claimed public range for `{stem}`")
                if claimed_range is None:
                    failures.append(f"problem.md mentions `满足测试点` for `{stem}` but the range could not be parsed")
                elif audit_claimed_range != claimed_range:
                    failures.append(f"sample-audit.md does not match the claimed test-point range for `{stem}`")
            elif claim_style == "bundled":
                if claimed_text in {"", "无", "不适用"}:
                    failures.append(f"sample-audit.md must record the bundled sample claim for `{stem}`")
            elif claim_style == "none" and claimed_text not in {"", "无", "不适用"}:
                warnings.append(f"sample-audit.md records a public claim for `{stem}` even though no attached-sample claim was detected")

            source_type = labels["来源类型"]
            generators = parse_csv_items(labels["来源生成器"] or "")
            if source_type is not None and source_type not in {
                "generated-same-regime",
                "bundled-generated-same-regime",
                "inline-demonstration",
                "representative-generated",
            }:
                failures.append(f"sample-audit.md uses an unknown `来源类型` for `{stem}`: {source_type}")
            if not generators:
                failures.append(f"sample-audit.md has no readable `来源生成器` for `{stem}`")
                continue
            for generator in generators:
                generator_rel = re.sub(r"^data/gen/", "", generator.strip())
                if not generator_rel:
                    failures.append(f"sample-audit.md has an unreadable generator entry for `{stem}`")
                    continue
                if not (root / "data" / "gen" / generator_rel).is_file():
                    failures.append(f"sample-audit.md references missing generator `{generator}` for `{stem}`")

            if claim_style == "testpoint" and source_type != "generated-same-regime":
                failures.append(f"sample `{stem}` claims a test-point range, so `来源类型` must be `generated-same-regime`")
            if claim_style == "bundled" and source_type != "bundled-generated-same-regime":
                failures.append(f"sample `{stem}` uses bundled wording, so `来源类型` must be `bundled-generated-same-regime`")
            if claim_style in {"testpoint", "bundled"}:
                if source_range_text in {"", "无", "不适用"}:
                    failures.append(f"sample-audit.md must record `来源范围` for `{stem}`")
                elif claimed_range is not None and audit_source_range != claimed_range:
                    failures.append(f"sample-audit.md does not match the claimed source regime for `{stem}`")

            sample_in = down_dir / f"{stem}.in"
            sample_ans = down_dir / f"{stem}.ans"
            if claim_style in {"testpoint", "bundled"} and claimed_range is not None and sample_in.is_file():
                for point_idx in range(claimed_range[0], claimed_range[1] + 1):
                    official_in = root / "data" / f"{data_prefix}{point_idx}.in" if data_prefix is not None else None
                    official_out = root / "data" / f"{data_prefix}{point_idx}.out" if data_prefix is not None else None
                    if official_in is not None and official_in.is_file():
                        if sample_in.read_text(encoding="utf-8").rstrip() == official_in.read_text(encoding="utf-8").rstrip():
                            failures.append(
                                f"sample `{stem}` is identical to official hidden file `{official_in.stem}.in`; regenerate it with fresh parameters"
                            )
                    if sample_ans.is_file() and official_out is not None and official_out.is_file():
                        if sample_ans.read_text(encoding="utf-8").rstrip() == official_out.read_text(encoding="utf-8").rstrip():
                            failures.append(
                                f"sample `{stem}` answer is identical to official hidden file `{official_out.stem}.out`; regenerate it with fresh parameters"
                            )

    input_lock = root / "reports" / "input-lock.md"
    if input_lock.is_file():
        lock_text = input_lock.read_text(encoding="utf-8")
        lock_labels = {
            "输入材料类型": extract_labeled_value(lock_text, "输入材料类型"),
            "题面锁定项": extract_labeled_value(lock_text, "题面锁定项"),
            "题面允许补全项": extract_labeled_value(lock_text, "题面允许补全项"),
            "题面新增假设": extract_labeled_value(lock_text, "题面新增假设"),
            "题面一致性结论": extract_labeled_value(lock_text, "题面一致性结论"),
            "题解锁定项": extract_labeled_value(lock_text, "题解锁定项"),
            "题解允许补全项": extract_labeled_value(lock_text, "题解允许补全项"),
            "题解新增假设": extract_labeled_value(lock_text, "题解新增假设"),
            "题解一致性结论": extract_labeled_value(lock_text, "题解一致性结论"),
            "修改说明": extract_labeled_value(lock_text, "修改说明"),
        }
        for label, value in lock_labels.items():
            if value is None:
                failures.append(f"missing labeled line `{label}: ...` in reports/input-lock.md")
        input_type = (lock_labels["输入材料类型"] or "").strip().lower()
        strict_lock = any(token in input_type for token in ["statement", "editorial", "package"])
        if strict_lock:
            if lock_labels["题面一致性结论"] is not None and "一致" not in lock_labels["题面一致性结论"]:
                failures.append("reports/input-lock.md does not conclude `题面一致性结论：一致`")
            if lock_labels["题解一致性结论"] is not None and "一致" not in lock_labels["题解一致性结论"]:
                failures.append("reports/input-lock.md does not conclude `题解一致性结论：一致`")
            if lock_labels["题面新增假设"] is not None and lock_labels["题面新增假设"] != "无":
                failures.append("reports/input-lock.md records a new statement-side assumption for locked input; rewrite instead of silently changing the task")
            if lock_labels["题解新增假设"] is not None and lock_labels["题解新增假设"] != "无":
                failures.append("reports/input-lock.md records a new editorial-side assumption for locked input; rewrite instead of silently changing the proof")
        problem_text = (root / "problem.md").read_text(encoding="utf-8") if (root / "problem.md").exists() else ""
        solution_text = (root / "solution.md").read_text(encoding="utf-8") if (root / "solution.md").exists() else ""
        if lock_labels["题面新增假设"] == "无":
            hits = suspicious_assumption_hits(problem_text)
            if hits:
                warnings.append(f"problem.md contains assumption-like phrases despite `题面新增假设：无`: {hits[:8]}")
        if lock_labels["题解新增假设"] == "无":
            hits = suspicious_assumption_hits(solution_text)
            if hits:
                warnings.append(f"solution.md contains assumption-like phrases despite `题解新增假设：无`: {hits[:8]}")

    design_brief = root / "reports" / "design-brief.md"
    std_audit = root / "reports" / "std-audit.md"
    solution = root / "solution.md"
    if design_brief.is_file() and std_audit.is_file() and solution.is_file():
        brief_text = design_brief.read_text(encoding="utf-8")
        audit_text = std_audit.read_text(encoding="utf-8")
        solution_text = solution.read_text(encoding="utf-8")

        labels = {
            "英文题名": extract_labeled_value(brief_text, "英文题名"),
            "锁定目标复杂度": extract_labeled_value(brief_text, "锁定目标复杂度"),
            "官方题解复杂度": extract_labeled_value(brief_text, "官方题解复杂度"),
            "同约束行妥协": extract_labeled_value(brief_text, "同约束行妥协"),
            "同约束行覆盖结论": extract_labeled_value(brief_text, "同约束行覆盖结论"),
            "特殊性质设计": extract_labeled_value(brief_text, "特殊性质设计"),
            "无效特殊性质": extract_labeled_value(brief_text, "无效特殊性质"),
            "特殊性质合理性结论": extract_labeled_value(brief_text, "特殊性质合理性结论"),
            "复杂度锁定结论": extract_labeled_value(brief_text, "复杂度锁定结论"),
            "题解承诺复杂度": extract_labeled_value(audit_text, "题解承诺复杂度"),
            "实现实际复杂度": extract_labeled_value(audit_text, "实现实际复杂度"),
            "最重过程": extract_labeled_value(audit_text, "最重过程"),
            "调用次数": extract_labeled_value(audit_text, "调用次数"),
            "一致性结论": extract_labeled_value(audit_text, "一致性结论"),
        }
        for label, value in labels.items():
            if value is None:
                failures.append(f"missing labeled line `{label}: ...` in design/audit reports")

        if labels["复杂度锁定结论"] is not None and "一致" not in labels["复杂度锁定结论"]:
            failures.append("design-brief.md does not conclude `复杂度锁定结论：一致`")
        if labels["同约束行妥协"] is not None and labels["同约束行妥协"] != "无":
            failures.append("design-brief.md does not conclude `同约束行妥协：无`")
        if labels["同约束行覆盖结论"] is not None and "通过" not in labels["同约束行覆盖结论"]:
            failures.append("design-brief.md does not conclude `同约束行覆盖结论：通过`")
        if labels["一致性结论"] is not None and "一致" not in labels["一致性结论"]:
            failures.append("std-audit.md does not conclude `一致性结论：一致`")
        english_title = labels["英文题名"]
        if english_title is not None and not re.fullmatch(r"[A-Za-z0-9_-]+", english_title):
            failures.append("design-brief.md must use an ASCII English short name in `英文题名`")
        if english_title is not None and data_prefix is not None and english_title != data_prefix:
            failures.append(
                f"official data files under data/ must use the English title prefix `{english_title}`; found `{data_prefix}`"
            )

        problem_text = ""
        problem_path = root / "problem.md"
        if problem_path.is_file():
            problem_text = problem_path.read_text(encoding="utf-8")
        property_letters = extract_property_letters(problem_text)
        if property_letters:
            if labels["特殊性质合理性结论"] is not None and "通过" not in labels["特殊性质合理性结论"]:
                failures.append("design-brief.md does not conclude `特殊性质合理性结论：通过`")
            if labels["无效特殊性质"] is not None and labels["无效特殊性质"] != "无":
                failures.append("design-brief.md does not conclude `无效特殊性质：无`")
            design_line = labels["特殊性质设计"] or ""
            if not design_line or design_line == "无":
                failures.append("design-brief.md is missing a concrete `特殊性质设计：...` line for used public properties")
            for letter in property_letters:
                if letter not in design_line:
                    failures.append(f"design-brief.md does not map public property `{letter}` to a concrete separation purpose")
        else:
            if labels["特殊性质设计"] is not None and labels["特殊性质设计"] not in {"无", "不适用"}:
                warnings.append("design-brief.md records public-property design even though problem.md exposes no public property")

        complexity_values = {}
        for label in ["锁定目标复杂度", "官方题解复杂度", "题解承诺复杂度", "实现实际复杂度"]:
            value = labels[label]
            if value is not None:
                complexity_values[label] = normalize_complexity(value)

        solution_complexity = None
        for key in ["总时间复杂度", "时间复杂度"]:
            value = extract_labeled_value(solution_text, key)
            if value is not None:
                solution_complexity = normalize_complexity(value)
                break
        if solution_complexity is None:
            raw = extract_big_oh(solution_text)
            if raw is not None:
                solution_complexity = normalize_complexity(raw)
        if solution_complexity is None:
            failures.append("solution.md does not expose a parseable complexity line")
        else:
            complexity_values["solution.md"] = solution_complexity

        if complexity_values:
            unique_values = {value for value in complexity_values.values()}
            if len(unique_values) > 1:
                pairs = ", ".join(f"{key}={value}" for key, value in complexity_values.items())
                failures.append(f"complexity mismatch across locked target, editorial, and std audit: {pairs}")

    val = root / "reports" / "validation-summary.md"
    if val.is_file():
        text = val.read_text(encoding="utf-8")
        symbol_audit = extract_labeled_value(text, "题面符号审计")
        overscore_audit = extract_labeled_value(text, "非正解越界得分结论")
        full_run_audit = extract_labeled_value(text, "非正解全点评测")
        sample_audit = extract_labeled_value(text, "样例强度审计")
        if symbol_audit is None:
            failures.append("validation-summary.md is missing `题面符号审计：...`")
        elif "通过" not in symbol_audit:
            failures.append("validation-summary.md does not conclude `题面符号审计：通过`")
        if overscore_audit is None:
            failures.append("validation-summary.md is missing `非正解越界得分结论：...`")
        elif overscore_audit != "无":
            failures.append("validation-summary.md does not conclude `非正解越界得分结论：无`")
        if full_run_audit is None:
            failures.append("validation-summary.md is missing `非正解全点评测：...`")
        elif "通过" not in full_run_audit:
            failures.append("validation-summary.md does not conclude `非正解全点评测：通过`")
        if sample_audit is None:
            failures.append("validation-summary.md is missing `样例强度审计：...`")
        elif "通过" not in sample_audit:
            failures.append("validation-summary.md does not conclude `样例强度审计：通过`")
        if "独立" not in text:
            warnings.append("validation-summary.md does not explicitly mention an independent checker")
        if "复杂度" not in text and "audit" not in text.lower():
            warnings.append("validation-summary.md does not explicitly mention a complexity audit")

    score_matrix = root / "reports" / "score-matrix.md"
    if score_matrix.is_file():
        entries = parse_score_entries(score_matrix.read_text(encoding="utf-8"))
        if "std" not in entries:
            failures.append("score-matrix.md is missing the machine-checkable line for std")
        else:
            expected = int(entries["std"]["expected"])
            actual = int(entries["std"]["actual"])
            overscore = str(entries["std"]["overscore"])
            if expected != 100 or actual != 100 or overscore != "否":
                failures.append("the std entry in score-matrix.md must be `预期得分=100 实际得分=100 越界得分=否`")
        per_point_score = 100 // len(inputs) if inputs and 100 % len(inputs) == 0 else None
        disallowed_statuses = {"SKIP", "UNRUN", "UNTESTED", "PENDING", "TODO"}
        for name, entry in entries.items():
            point_status = entry.get("point_status")
            if point_status is None:
                failures.append(f"score-matrix.md is missing `测试点状态：...` for solution `{name}`")
                continue
            if point_status is None or not isinstance(point_status, dict):
                failures.append(f"score-matrix.md has an unreadable `测试点状态` line for solution `{name}`")
                continue
            if set(point_status) != set(input_stems):
                missing_stems = sorted(set(input_stems) - set(point_status))
                extra_stems = sorted(set(point_status) - set(input_stems))
                failures.append(
                    f"score-matrix.md must list every official data stem for solution `{name}`; missing {missing_stems}, extra {extra_stems}"
                )
                continue
            for stem, status in point_status.items():
                if status in disallowed_statuses:
                    failures.append(
                        f"score-matrix.md uses a non-execution placeholder status `{status}` for solution `{name}` on `{stem}`"
                    )
                elif not re.fullmatch(r"[A-Z][A-Z0-9_-]*", status):
                    failures.append(
                        f"score-matrix.md uses an unreadable test status `{status}` for solution `{name}` on `{stem}`"
                    )
            if per_point_score is not None:
                actual_from_points = sum(1 for status in point_status.values() if status == "AC") * per_point_score
                if actual_from_points != int(entry["actual"]):
                    failures.append(
                        f"score-matrix.md has inconsistent actual score for `{name}`: summary {entry['actual']}, statuses imply {actual_from_points}"
                    )
            if name == "std" and any(status != "AC" for status in point_status.values()):
                failures.append("the std entry in score-matrix.md must be AC on every official test file")
        for path in alt_solutions:
            stem = path.stem
            if stem not in entries:
                failures.append(f"score-matrix.md is missing the machine-checkable line for alt solution `{stem}`")
                continue
            expected = int(entries[stem]["expected"])
            actual = int(entries[stem]["actual"])
            overscore = str(entries[stem]["overscore"])
            if actual > expected:
                failures.append(f"alt solution `{stem}` over-scores in score-matrix.md: expected {expected}, actual {actual}")
            if overscore != "否":
                failures.append(f"alt solution `{stem}` has `越界得分=是` in score-matrix.md")

    nonstd_report = root / "reports" / "nonstd-solutions.md"
    if nonstd_report.is_file():
        sections = split_level2_sections(nonstd_report.read_text(encoding="utf-8"))
        required_labels = [
            "类别",
            "相对正解差异",
            "遗漏 / 错误点",
            "复杂度",
            "应通过测试点",
            "应失败测试点",
            "失败原因",
        ]
        shallow_values = {"[TODO]", "TODO", "同上", "略"}
        for path in alt_solutions:
            stem = path.stem
            section = sections.get(stem)
            if section is None:
                failures.append(f"nonstd-solutions.md is missing the section `## {stem}`")
                continue
            for label in required_labels:
                value = extract_labeled_value(section, label)
                if value is None:
                    failures.append(f"nonstd-solutions.md is missing `{label}: ...` in section `{stem}`")
                    continue
                if label in {"相对正解差异", "遗漏 / 错误点", "失败原因"} and value in shallow_values:
                    failures.append(f"nonstd-solutions.md gives an overly shallow `{label}` for `{stem}`")

    print(f"Checking {root}")
    if missing:
        print("Missing required artifacts:")
        for item in missing:
            print(f"- {item}")
    if failures:
        print("Failures:")
        for item in failures:
            print(f"- {item}")
    if warnings:
        print("Warnings:")
        for item in warnings:
            print(f"- {item}")
    if not missing and not failures:
        print("Required artifacts and hard checks passed.")
    return 1 if missing or failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
