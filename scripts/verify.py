#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""一键全量自检：把 9 个校验脚本串成一张表，任一阻断项失败即退出码 1

用法：
    python3 scripts/verify.py            # 汇总表
    python3 scripts/verify.py --verbose  # 失败项打印完整输出
    python3 scripts/verify.py --quick    # 跳过耗时的校勘/压缩审计

退出码：0 = 全部通过；1 = 有失败项
"""
import argparse
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

# (名称, 参数列表, 是否阻断)
CHECKS = [
    ("仓库自检 health_check", ["scripts/health_check.py"], True),
    ("引文核验 check_quotes", ["scripts/check_quotes.py", "--quiet"], True),
    ("说话人归属 check_speaker", ["scripts/check_speaker.py"], True),
    ("关键词索引 validate_keyword_refs", ["scripts/validate_keyword_refs.py", "--skill", "SKILL.md", "--quiet"], True),
    ("寓意草索引 validate_index", ["scripts/validate_index.py",
                                "--index", "modules/00-index-yuyicao.md", "--src", "modules/01-yuyicao.md"], True),
    ("医门法律索引 validate_index", ["scripts/validate_index.py",
                                 "--index", "modules/00-index-yimenfalu.md", "--src", "modules/02-yimen-falu.md"], True),
    ("尚论篇索引 validate_index", ["scripts/validate_index.py",
                                "--index", "modules/00-index-shanglun.md", "--src", "modules/03-shanglun-pian.md"], True),
    ("宋本对勘 crosswalk_songben", ["scripts/crosswalk_songben.py"], True),
    ("压缩审计 audit_truncation", ["scripts/audit_truncation.py"], False),
]


def run(args):
    try:
        p = subprocess.run([sys.executable] + args, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=180)
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except Exception as e:  # noqa: BLE001
        return 2, f"执行失败: {e}"


def brief(out: str) -> str:
    lines = [l.strip() for l in out.splitlines() if l.strip()]
    if lines and lines[0].startswith("引文总数"):
        return lines[0][:120]
    for l in reversed(lines):
        if any(k in l for k in ("汇总", "PASS", "通过", "合计", "引文核验", "不匹配", "说话人归属")):
            return l[:120]
    return lines[-1][:120] if lines else ""


def main() -> int:
    ap = argparse.ArgumentParser(description="一键全量自检")
    ap.add_argument("--verbose", action="store_true", help="失败项打印完整输出")
    ap.add_argument("--quick", action="store_true", help="跳过 crosswalk 与 audit_truncation")
    args = ap.parse_args()

    results = []
    for name, cmd, blocking in CHECKS:
        if args.quick and not blocking:
            continue
        if args.quick and "crosswalk" in name:
            continue
        code, out = run(cmd)
        ok = (code == 0) or (not blocking)
        results.append((name, ok, blocking, code, out))

    width = max(len(r[0]) for r in results)
    print(f"{'状态':<6}{'检查项':<{width + 2}}结果")
    print("-" * (width + 30))
    for name, ok, blocking, code, out in results:
        tag = "✅" if ok else "❌"
        if not blocking:
            tag = "ℹ️ "
        print(f"{tag:<6}{name:<{width + 2}}{brief(out)}")

    failed = [r for r in results if not r[1]]
    print(f"\n汇总: {len(results) - len(failed)}/{len(results)} 通过")
    if failed:
        for name, _, _, _, out in failed:
            print(f"\n=== 失败: {name} ===")
            print(out if args.verbose else out[-1200:])
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
