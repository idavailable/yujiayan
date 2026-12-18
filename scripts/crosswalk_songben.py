#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""《尚论篇》引文 ↔ 宋本《伤寒论》逐条校勘

为什么做这个
------------
references/40 长期卡在"锚点级"：知道两套编次篇次不同，不知道**他引的条文与宋本是否逐字相同**。
有了宋本原文（modules/04），此问题可实测。宋本原书无条号（398 条是后人编次），
硬套编号只会制造伪精确，故本脚本**按文本比对，不按编号**，用「篇名 + 条文首句」定位。

四级判定（关键：把"异体字"与"真异文"分开）
--------------------------------------------
  [同] 去标点＋归一异体字后，完全包含于宋本            -> 逐字相同
  [字] 定位成功，差异全部落在异体字表内                -> 仅字形不同（鞕/硬、讝/谵、欬/咳…）
  [异] 定位成功，但存在异体字表以外的差异              -> 真异文／讹字，须逐条看
  [无] 定位失败                                       -> 非《伤寒论》文（喻氏自撰论说或他书）

用法
----
    python3 crosswalk_songben.py                 # 汇总 + 异文清单
    python3 crosswalk_songben.py --md 报告.md     # 出完整校勘表
    python3 crosswalk_songben.py --show 异         # 只看真异文
"""
import argparse
import collections
import difflib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

PUNCT = re.compile(r"[。，；：！？、\s…．·“”‘’（）()《》〈〉「」\[\]【】]")
VERSE = re.compile(r"（[一二三四五六七八九十百零〇\d]{1,4}）(.{4,}?)［原文］", re.S)

# 异体字／古字归一表（据本项目实测高频差异建立，仅用于"定位"与"分档"，不改动原文）
VARS = {
    "硬": "鞕", "谵": "讝", "咳": "欬", "谷": "榖", "蛔": "蚘",
    "踡": "蜷", "术": "朮", "涩": "濇", "丸": "圆", "藏": "脏",
    "症": "证", "暖": "煖",
}
FOLD = {ord(k): v for k, v in VARS.items()}


def norm(s: str) -> str:
    """去标点，供报告差异用"""
    return PUNCT.sub("", s)


def fold(s: str) -> str:
    """去标点 + 归一异体字，供定位与判"同"用"""
    return norm(s).translate(FOLD)


def load_songben(path: str):
    with open(path, encoding="utf-8") as f:
        raw = f.read()
    secs, pos = {}, 0
    for line in raw.split("\n"):
        m = re.match(r"^## (.+)$", line)
        if m:
            secs[m.group(1).strip()] = pos
        pos += len(line) + 1
    return norm(raw), fold(raw), secs


def sec_of(secs: dict, offset: int) -> str:
    best, bestp = "?", -1
    for name, p in secs.items():
        if p <= offset and p > bestp:
            best, bestp = name, p
    return best


def extract_yu(path: str):
    with open(path, encoding="utf-8") as f:
        raw = f.read()
    out = []
    for blk in re.split(r"(?m)^### ", raw)[1:]:
        title = blk.split("\n", 1)[0].strip()
        for m in VERSE.finditer(blk):
            body = re.sub(r"\s+", "", m.group(1))
            out.append((title, m.group(0)[1:m.group(0).index("）")], body))
    return out


def locate(n_fold: str, sf: str):
    """多锚点定位，返回 (起点, 覆盖率)。覆盖率 = 喻条被匹配上的字数 / 喻条总字数。

    用覆盖率而非 ratio：宋本把方药组成、条序号、校注都并进同一行，
    窗口里必然有大量"多出来的字"，ratio 会被稀释，覆盖率不会。
    """
    best, bestc = None, 0.0
    for st in (0, len(n_fold) // 4, len(n_fold) // 2, len(n_fold) * 3 // 4):
        a = n_fold[st:st + 5]
        if len(a) < 4:
            continue
        for m in list(re.finditer(re.escape(a), sf))[:12]:
            c = max(0, m.start() - st)
            win = sf[c:c + len(n_fold) + 400]
            matched = sum(b.size for b in
                          difflib.SequenceMatcher(None, n_fold, win, autojunk=False).get_matching_blocks())
            cov = matched / len(n_fold)
            if cov > bestc:
                best, bestc = c, cov
    return best, bestc


def main() -> int:
    ap = argparse.ArgumentParser(description="尚论篇引文 ↔ 宋本逐条校勘")
    ap.add_argument("--songben", default="modules/04-shanghan-songben.md")
    ap.add_argument("--yu", default="modules/03-shanglun-pian.md")
    ap.add_argument("--md", help="输出完整校勘表")
    ap.add_argument("--show", choices=["同", "字", "异", "无"], help="只列某一档")
    args = ap.parse_args()

    if not os.path.exists(args.songben):
        print("缺少宋本语料，先跑 .build/build_songben.py", file=sys.stderr)
        return 2
    snorm, sf, secs = load_songben(args.songben)
    items = extract_yu(args.yu)
    print(f"宋本 {len(snorm)} 字（去标点）／喻氏标注［原文］{len(items)} 条\n")

    rows, stat = [], collections.Counter()
    varpair = collections.Counter()
    for title, no, body in items:
        nf, nb = fold(body), norm(body)
        if len(nf) < 6:
            continue
        kind, off, note = None, -1, ""
        pos = sf.find(nf)
        if pos >= 0:
            kind, off = "同", pos
        else:
            cand, r = locate(nf, sf)
            if cand is not None and r >= 0.60:
                off = cand
                win_f = sf[off:off + len(nf) + 400]
                win_n = snorm[off:off + len(nb) + 400]
                sm = difflib.SequenceMatcher(None, nf, win_f, autojunk=False)
                matched = sum(b.size for b in sm.get_matching_blocks())
                miss = len(nf) - matched
                # 只取「喻条里没被匹配上的部分」——宋本多出来的方药/校注不影响判定
                gaps, allvar = [], True
                for tag, i1, i2, j1, j2 in sm.get_opcodes():
                    if tag == "equal" or i1 >= len(nb):
                        continue
                    pa = nb[i1:i2]
                    pb = win_n[j1:j2]
                    if not pa:
                        continue                      # 纯插入（宋本多出），忽略
                    if len(pa) == 1 and len(pb) == 1:
                        varpair[(pa, pb)] += 1
                        if VARS.get(pb) != pa and VARS.get(pa) != pb:
                            allvar = False
                    else:
                        allvar = False
                    if len(gaps) < 3:
                        gaps.append(f"喻『{pa or '（缺）'}』/ 宋『{pb or '（缺）'}』")
                if miss == 0:
                    kind = "同"
                elif miss <= max(2, int(len(nf) * 0.04)):
                    kind = "字" if allvar else "异"
                    note = "；".join(gaps)
                else:
                    kind = "无"
                    note = f"仅匹配 {len(nf) - miss}/{len(nf)} 字"
            else:
                kind = "无"
        stat[kind] += 1
        rows.append(dict(title=title, no=no, body=body, kind=kind, off=off,
                         sec=sec_of(secs, off) if off >= 0 else "—", note=note))

    total = sum(stat.values())
    print(f"[同] 逐字相同 {stat['同']}   [字] 仅异体字 {stat['字']}   "
          f"[异] 真异文 {stat['异']}   [无] 宋本未见 {stat['无']}   合计 {total}")
    if total:
        print(f"    逐字相同 {stat['同'] / total * 100:.1f}%｜含异体字归一后相同 "
              f"{(stat['同'] + stat['字']) / total * 100:.1f}%")

    if stat["异"]:
        print(f"\n=== 真异文（{stat['异']} 条，前 14）===")
        for r in [x for x in rows if x["kind"] == "异"][:14]:
            print(f"\n《{r['title'][:14]}》第 {r['no']} 条 ⇒ 宋本·{r['sec'][:16]}")
            print(f"  喻：{r['body'][:56]}")
            print(f"  差：{r['note'][:120]}")

    if varpair:
        print("\n=== 异体字差异排行（喻→宋）===")
        print("  " + "  ".join(f"{a}→{b}×{c}" for (a, b), c in varpair.most_common(10)))

    if args.md:
        show = [r for r in rows if not args.show or r["kind"] == args.show]
        with open(args.md, "w", encoding="utf-8") as f:
            f.write("# 《尚论篇》引文 ↔ 宋本《伤寒论》逐条校勘\n\n")
            f.write(f"宋本语料：`modules/04-shanghan-songben.md`（{len(snorm)} 字，去标点计）。\n\n")
            f.write(f"喻氏标注 `［原文］` 者 {total} 条：**逐字相同 {stat['同']}**、"
                    f"仅异体字差异 {stat['字']}、真异文 {stat['异']}、宋本未见 {stat['无']}。\n\n")
            f.write("> 判定：去标点＋归一异体字后全文包含 → [同]；定位成功且差异全在异体字表内 → [字]；"
                    "其余可定位者为 [异]；不可定位为 [无]。\n")
            f.write("> **不标宋本条号**：宋本原书无条号，通行 398 条为后人编次；本表以「篇名 + 条文首句」定位。\n\n")
            f.write("| 篇（喻氏） | 条 | 判 | 宋本篇 | 差异（喻/宋） |\n|---|:--:|:--:|---|---|\n")
            for r in show:
                note = (r["note"] or "—").replace("|", "／")[:130]
                f.write(f"| {r['title'][:20]} | {r['no']} | {r['kind']} | {r['sec'][:18]} | {note} |\n")
        print(f"\n校勘表已写 {args.md}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
