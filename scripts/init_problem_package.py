#!/usr/bin/env python3
"""Create an OI package with the oi-problem-author default layout."""

from __future__ import annotations

import argparse
import os
from pathlib import Path


def default_base() -> Path:
    """Return the configured package root without reading private repository files."""
    env_root = os.environ.get("OPA_OUTPUT_ROOT")
    if env_root:
        return Path(env_root).expanduser()
    return Path.home() / "oi-problem-packages"


COMMON_DIRS = [
    "solutions/alt",
    "data/gen",
    "down",
    "reports",
]

COMMON_FILES = {
    "problem.md": (
        "# 题目描述\n\n[TODO]\n\n"
        "# 输入格式\n\n[TODO]\n\n"
        "# 输出格式\n\n[TODO]\n\n"
        "# 样例 1\n\n[TODO]\n\n"
        "# 样例解释 1\n\n该样例对应选手目录下的 down/{task}1.in 与 down/{task}1.ans。[TODO]\n\n"
        "# 样例 2\n\n"
        "见选手目录下的 down/{task}2.in 与 down/{task}2.ans。[TODO]\n\n"
        "# 样例 3\n\n"
        "见选手目录下的 down/{task}3.in 与 down/{task}3.ans。[TODO]\n\n"
        "# 数据范围\n\n[TODO]\n"
    ),
    "solution.md": "# 题解\n\n[TODO]\n\n时间复杂度 [TODO]。\n",
    "solutions/std.cpp": "#include <bits/stdc++.h>\n\nusing namespace std;\n\nint main() {\n  return 0;\n}\n",
    "solutions/alt/bruteforce.cpp": "#include <bits/stdc++.h>\n\nusing namespace std;\n\nint main() {\n  return 0;\n}\n",
    "reports/input-lock.md": (
        "# Input Lock\n\n"
        "输入材料类型：idea\n\n"
        "题面锁定项：[TODO]\n\n"
        "题面允许补全项：[TODO]\n\n"
        "题面新增假设：无\n\n"
        "题面一致性结论：不适用\n\n"
        "题解锁定项：[TODO]\n\n"
        "题解允许补全项：[TODO]\n\n"
        "题解新增假设：无\n\n"
        "题解一致性结论：不适用\n\n"
        "修改说明：无\n"
    ),
    "reports/design-brief.md": (
        "# Design Brief\n\n"
        "英文题名：{task}\n\n"
        "锁定目标算法：[TODO]\n\n"
        "锁定目标复杂度：[TODO]\n\n"
        "官方题解算法：[TODO]\n\n"
        "官方题解复杂度：[TODO]\n\n"
        "同约束行妥协：无\n\n"
        "同约束行覆盖结论：通过\n\n"
        "特殊性质设计：无\n\n"
        "无效特殊性质：无\n\n"
        "特殊性质合理性结论：不适用\n\n"
        "复杂度锁定结论：一致\n"
    ),
    "reports/sample-audit.md": (
        "# Sample Audit\n\n"
        "## {task}1\n\n"
        "对应题面样例：样例 1\n\n"
        "题面声称：无\n\n"
        "来源类型：inline-demonstration\n\n"
        "来源生成器：[TODO]\n\n"
        "来源范围：无\n\n"
        "生成参数：[TODO]\n\n"
        "同官方数据重复：否\n\n"
        "强度结论：通过\n\n"
        "弱样例风险：无\n\n"
        "强度说明：[TODO]\n\n"
        "## {task}2\n\n"
        "对应题面样例：样例 2\n\n"
        "题面声称：[TODO]\n\n"
        "来源类型：generated-same-regime\n\n"
        "来源生成器：[TODO]\n\n"
        "来源范围：[TODO]\n\n"
        "生成参数：[TODO]\n\n"
        "同官方数据重复：否\n\n"
        "强度结论：通过\n\n"
        "弱样例风险：无\n\n"
        "强度说明：[TODO]\n\n"
        "## {task}3\n\n"
        "对应题面样例：样例 3\n\n"
        "题面声称：[TODO]\n\n"
        "来源类型：generated-same-regime\n\n"
        "来源生成器：[TODO]\n\n"
        "来源范围：[TODO]\n\n"
        "生成参数：[TODO]\n\n"
        "同官方数据重复：否\n\n"
        "强度结论：通过\n\n"
        "弱样例风险：无\n\n"
        "强度说明：[TODO]\n"
    ),
    "reports/nonstd-solutions.md": (
        "# Non-Standard Solutions\n\n"
        "## bruteforce\n\n"
        "类别：[TODO]\n\n"
        "相对正解差异：[TODO]\n\n"
        "遗漏 / 错误点：[TODO]\n\n"
        "复杂度：[TODO]\n\n"
        "应通过测试点：[TODO]\n\n"
        "应失败测试点：[TODO]\n\n"
        "失败原因：[TODO]\n\n"
        "备注：即使理论上已超出能力范围，也需要实际跑完全部测试点以验证数据是否足够强。\n"
    ),
    "reports/score-matrix.md": (
        "# Score Matrix\n\n"
        "- std: 预期得分=100 实际得分=100 越界得分=否\n"
        "  测试点状态：[TODO]\n"
        "- bruteforce: 预期得分=0 实际得分=0 越界得分=否\n"
        "  测试点状态：[TODO]\n"
    ),
    "reports/validation-summary.md": (
        "# Validation Summary\n\n"
        "独立校验器：[TODO]\n\n"
        "复杂度审计：[TODO]\n\n"
        "题面符号审计：通过\n\n"
        "非正解越界得分结论：无\n\n"
        "非正解全点评测：通过\n\n"
        "样例强度审计：通过\n\n"
        "[TODO]\n"
    ),
    "reports/std-audit.md": (
        "# Standard Solution Audit\n\n"
        "题解承诺复杂度：[TODO]\n\n"
        "实现实际复杂度：[TODO]\n\n"
        "最重过程：[TODO]\n\n"
        "调用次数：[TODO]\n\n"
        "一致性结论：一致\n"
    ),
}

TASK_FILES = {
    "construction": {
        "down/checker.cpp": "#include <bits/stdc++.h>\n\nusing namespace std;\n\nint main(int argc, char *argv[]) {\n  return 0;\n}\n",
    },
    "spj": {
        "down/checker.cpp": "#include <bits/stdc++.h>\n\nusing namespace std;\n\nint main(int argc, char *argv[]) {\n  return 0;\n}\n",
    },
    "interactive": {
        "down/grader.cpp": "#include <bits/stdc++.h>\n\nusing namespace std;\n\nint main() {\n  return 0;\n}\n",
    },
    "communication": {
        "down/grader.cpp": "#include <bits/stdc++.h>\n\nusing namespace std;\n\nint main() {\n  return 0;\n}\n",
    },
}

TASK_DISTRIBUTION_SECTIONS = {
    "construction": (
        "# 下发文件说明\n\n"
        "选手目录下下发了 `down/checker.cpp`，该文件仅用于本地校验输出格式与合法性。"
        "可使用命令 `g++ checker.cpp -O2 -std=c++17 -o checker` 编译。\n"
    ),
    "spj": (
        "# 下发文件说明\n\n"
        "选手目录下下发了 `down/checker.cpp`，该文件仅用于本地校验输出格式与合法性。"
        "可使用命令 `g++ checker.cpp -O2 -std=c++17 -o checker` 编译。\n"
    ),
    "interactive": (
        "# 下发文件说明\n\n"
        "选手目录下下发了 `down/grader.cpp`。提交时你只需提交选手程序；本地调试时可使用命令 "
        "`g++ grader.cpp player.cpp -O2 -std=c++17 -o a` 编译。\n"
    ),
    "communication": (
        "# 下发文件说明\n\n"
        "选手目录下下发了 `down/grader.cpp`。提交时你只需提交选手程序；本地调试时可使用命令 "
        "`g++ grader.cpp player.cpp -O2 -std=c++17 -o a` 编译。\n"
    ),
}

GENERATOR_TEMPLATE = """#!/usr/bin/env python3
from random import randint, seed


def main() -> None:
    seed(1)
    print(1)
    print(5)
    print(*[randint(1, 10) for _ in range(5)])


if __name__ == "__main__":
    main()
"""


def write_if_missing(path: Path, content: str) -> bool:
    if path.exists():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Create an OI problem package skeleton.")
    parser.add_argument("name", help="Package directory name")
    parser.add_argument(
        "--path",
        default=None,
        help="Base directory that will contain the package. Defaults to OPA_OUTPUT_ROOT or ~/oi-problem-packages.",
    )
    parser.add_argument(
        "--task-type",
        choices=["static", "construction", "spj", "interactive", "communication"],
        default="static",
        help="Task type that determines which judging helpers are scaffolded",
    )
    args = parser.parse_args()

    base = Path(args.path).expanduser() if args.path else default_base()
    root = (base.resolve() / args.name).resolve()
    root.mkdir(parents=True, exist_ok=True)

    created: list[str] = []
    for rel in COMMON_DIRS:
        path = root / rel
        path.mkdir(parents=True, exist_ok=True)
        created.append(f"dir  {path.relative_to(root)}")

    files = dict(COMMON_FILES)
    files["data/gen/gen_sample.py"] = GENERATOR_TEMPLATE
    files.update(TASK_FILES.get(args.task_type, {}))
    if args.task_type in TASK_DISTRIBUTION_SECTIONS:
        files["problem.md"] = files["problem.md"] + "\n" + TASK_DISTRIBUTION_SECTIONS[args.task_type]

    for rel, content in files.items():
        rendered = content.replace("{task}", args.name)
        if write_if_missing(root / rel, rendered):
            created.append(f"file {rel}")

    print(f"Initialized {root}")
    for item in created:
        print(item)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
