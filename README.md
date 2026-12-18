# 喻嘉言 · 三书思维技能

> ⚠️ **本仓库仅供中医文献与学术方法研究，不构成任何诊疗建议，不提供处方与剂量。**
> 有病请就医。仓库内一切"治法"均为**历史文本的整理与还原**，不是可执行的医疗方案。

[![Version](https://img.shields.io/badge/版本-V0.4.1-blue)](CHANGELOG.md)
[![Verify](https://github.com/idavailable/yujiayan/actions/workflows/verify.yml/badge.svg)](https://github.com/idavailable/yujiayan/actions/workflows/verify.yml)
[![Corpus](https://img.shields.io/badge/语料-三书%2031.8万字-orange)]()
[![Coverage](https://img.shields.io/badge/15维度-14%2F15-green)]()
[![License](https://img.shields.io/badge/代码-MIT-lightgrey)](LICENSE)

> 把清初医家**喻嘉言（喻昌）**的《寓意草》《医门法律》《尚论篇》，蒸馏成可被 AI 调用的人物技能。
> 他一个人干了三件事：**解经**（重编 397 法）、**临证**（先议病后用药）、**立规**（法 + 律）。

---

## 语料来源与权利声明

本仓库的**方法论、脚本、索引、分析文本**为原创整理，以 MIT 发布（见 `LICENSE`）。
**语料部分（`modules/`）不适用 MIT**，其权利状态如下：

| 语料 | 底本 | 来源 |
|---|---|---|
| 《寓意草》 | 通行本 | cmedalib（古代中国医学图书馆）`oldTCMBooksA/274.htm` |
| 《医门法律》 | 通行本 | cmedalib `oldTCMBooksA/206.htm` |
| 《尚论篇》 | 通行本 | cmedalib `oldTCMBooks/997.htm` |
| 宋本《伤寒论》 | 赵开美本系统 | cmedalib `oldTCMBooks/972.htm` |

- 四部书本身均为**公版古籍**（作者逝世逾三百年），原文无著作权。
- 但上述站点首页标注「以下图书只作自学研究」，其**电子文本的整理成果**可能另主张权利。本仓库保存这些文本的目的是**文本校勘与引文校验**（`scripts/check_quotes.py` 需原文作基准），属研究性使用。
- **如权利人提出异议，将立即移除 `modules/` 下对应文件**，仓库仍可通过自带脚本从上述站点重新获取。
- 若你不希望转载全文，只删 `modules/01`–`04-*.md`、保留索引与 `references/` 即可——方法论与 64 案引文不依赖全文存活，但 `check_quotes.py` 会失效。

**引用格式建议**：注明"据 cmedalib 电子本，参校通行本"，并回纸本核。本仓库已实测该电子本存在系统性讹字（「烦躁」多作「烦燥」×21），详见 `references/42-songben-collation.md`。

---

## 这是什么

一个**人物型 skill**：让 AI 以喻嘉言的思路与口吻回答中医问题——先按议病式把病情钉死，再用反证法判断可治不可治，最后才谈药；谈理论则走大气论、秋燥论；谈条文则按他的重编体例。

**三书分工（不可互代）**：

| 书 | 管什么 | 体量 |
|---|---|:--:|
| **寓意草** | 临证：议病式十八问、60 案、辟惊风、五可治 | 5.9 万字 |
| **医门法律** | 规范：大气论、秋燥论、四诊法则、113 处「律」 | 17.9 万字 |
| **尚论篇** | 解经：鼎足大纲三法、重编 397 法、宋本编次批评 | 8.0 万字 |

## 它能做什么

| 能做 | 例子 |
|---|---|
| 还原辨证路径 | 「脉已无根为什么就判死？」「鼻如烟煤一定是肺绝吗？」 |
| 讲他的理论 | 「胸中大气和宗气是一回事吗？」「秋燥为什么不是秋湿？」 |
| 解伤寒条文 | 「这条属风伤卫还是寒伤营？」（按他的三篇体例，不按宋本） |
| 呈现学术立场 | 「他为什么把惊风说成凿空妄谭？」「为什么骂王叔和？」 |
| 文言笔法演绎 | 立论→反证→断言收束 |
| 守边界 | 问针灸取穴 → 直接说三书无系统论述 |

## 它不做什么

- ❌ **不开方、不给剂量**（除三书明载者，且会标注"原书记录，非用药建议"）
- ❌ 不用现代医学术语解释他的理路
- ❌ 不拿宋本条文号套他的书（这是最容易出错的地方）
- ❌ 不替代执业医师

## 四条必须知道的诚实标注

1. **「三纲」二字他一次没用过**——原话是「鼎足大纲三法」。"三纲鼎立"是后人概括语。
2. **大气 ≠ 宗气 ≠ 膻中气**——他专文辨析三者不同，混同即失真。
3. **引他的条文不能标宋本编号**——他重编了篇次，详见 `references/40-songben-crosswalk.md`。
4. **「急流挽舟」与「逆流挽舟」都是他的**——分属两书：《寓意草》作「急流挽舟」，《医门法律·痢疾论》作「逆流挽舟」（并作「逆挽」）。引哪句须按书标。

## 目录

```
yujiayan/
├── SKILL.md                     # 主文件（回答流程 + 文言速查卡 + 四条诚实标注 + 关键词索引 26 条）
├── CHANGELOG.md                 # 版本记录（含实证数据与诚实缺口）
├── modules/
│   ├── 00-index.md              # 三书总导航（跨书主题地图）
│   ├── 00-index-yuyicao.md      # 寓意草 63 篇（0 失配）
│   ├── 00-index-yimenfalu.md    # 医门法律 24 卷门 + 32 篇
│   ├── 00-index-shanglun.md     # 尚论篇 4 卷 + 13 篇
│   ├── 01-yuyicao.md            # 767 行
│   ├── 02-yimen-falu.md         # 3,800+ 行
│   ├── 03-shanglun-pian.md      # 1,000+ 行
│   └── 04-shanghan-songben.md   # 宋本《伤寒论》3.3 万字（校勘基准）
├── cases/                       # 64 案，覆盖《寓意草》全 63 篇（四段链）
│   ├── 00-index.md              # 病证/治法/预后/启发式 四向检索
│   ├── 01-06-*.md               # 伤寒/危证/脾胃/血证/小儿/杂证（初编 23 案）
│   ├── 07-shanghan-2.md         # 伤寒外感续（11）
│   ├── 08-women.md              # 妇人（7）
│   ├── 09-neizhang.md           # 内伤杂证 胀痞痰喘痿膈疝漏足患（18）
│   └── 10-yilun.md              # 医论·调摄·批判（5）
├── references/                  # 15 份维度分析
│   ├── 01-core-philosophy.md    # 四层六定理（含大气/燥气）
│   ├── 02-decision-heuristics.md# 44 条启发式（每条带案源）
│   ├── 03-expression-dna.md     # 文言语体 + 比喻库 28 条 + 负面清单
│   ├── 04-antipatterns-boundaries.md  # 11 反模式 + 律条体系 + 边界 6 层
│   ├── 05-biography-legacy.md   # 生平（一手/二手分级）
│   ├── 06-tensions.md           # 5 组张力
│   ├── 07-intellectual-lineage.md
│   ├── 08-faq.md                # 11 问
│   ├── 09-clinical-safety.md
│   ├── 11-diet-wellness.md      # 痰证忌粥、损谷则愈
│   ├── 12-dosage-framework.md   # 三体系剂量
│   ├── 24-formula-pattern-system.md  # 三纲三方 + 清燥救肺汤
│   ├── 40-songben-crosswalk.md  # 宋本↔喻氏重编本（S8 高危）：结构对照+10 处锚点
│   ├── 41-shanglun-structure.md # 五步条辨法
│   └── 42-songben-collation.md  # 351 条逐条校勘（逐字同 175／异文 140／未见 36）
└── scripts/                     # 10 个校验工具（全部可独立运行，任意目录可跑）
    ├── verify.py                # 一键全量自检（9 项汇总，CI 入口）
    ├── health_check.py          # 仓库自检 8 项（版本/死链/孤儿/重复/编码/行号/关键词行数/医案计数）
    ├── check_quotes.py          # 引文核验：376 条，查改字·改标点·臆补缺字
    ├── check_speaker.py         # 说话人归属审计：414 条，查把评语/病家语当传主语
    ├── audit_truncation.py      # 压缩失真审计：482 条，摊开每条引文丢掉的前后文
    ├── crosswalk_songben.py     # 尚论篇引文 ↔ 宋本逐条校勘（351 条）
    ├── validate_keyword_refs.py # 关键词索引有效性（26 条）
    ├── validate_index.py        # 索引行号与原文逐行一致性
    ├── extract_titles.py        # 标题提取（通用工具）
    └── gen_index.py             # 索引生成（通用工具）
```

## 引号约定（重要）

| 引号 | 含义 | 可否当原文用 |
|---|---|:--:|
| `「…」` | **原文引用**，可被 `check_quotes.py` 验证 | ✅ |
| `"…"` | 术语 / 标签 / 话术示范 / 后人概括语 | ❌ |
| 标〔拟作示范〕 | 我为演示语气而拟的句子 | ❌ |

`「」` 是唯一承诺"字字有出处"的标记。见到 `"…"` 就说明那不是他的原话。

## 安装

```bash
# 方式一：git clone（推荐，便于 git pull 升级）
git clone https://github.com/idavailable/yujiayan.git ~/.workbuddy/skills/yujiayan

# 方式二：已有本地目录，直接拷
cp -r yujiayan-skill ~/.workbuddy/skills/yujiayan
```

装完重启会话，问「喻嘉言怎么看燥证」即触发。

**装完先自检**（应全绿）：

```bash
cd ~/.workbuddy/skills/yujiayan
python3 scripts/verify.py             # 一键全量：9/9 通过
python3 scripts/health_check.py       # 8/8
python3 scripts/check_quotes.py       # 不符 0
```

## 用法（提问示例）

**触发**：「喻嘉言的思路看这个案」「寓意草里怎么说」「大气论是什么」「秋燥为什么不是秋湿」「他为什么不认惊风」

## 校验

**一键全量**（推荐；GitHub Actions 每次 push/PR 自动跑同一入口）：

```bash
python3 scripts/verify.py                                     # 9/9 通过
```

**分项**：

```bash
python3 scripts/health_check.py                               # 8/8
python3 scripts/check_quotes.py                               # 376 条引文，不符 0
python3 scripts/check_speaker.py                              # 414 条，评语误引 0
python3 scripts/audit_truncation.py                           # 482 条，出核对表
python3 scripts/audit_truncation.py --hot --md 核对表.md       # 只看丢了否定/条件词的
python3 scripts/crosswalk_songben.py                          # 351 条已判
python3 scripts/validate_keyword_refs.py --skill SKILL.md     # 26 条 0 失效
python3 scripts/validate_index.py --index modules/00-index-yuyicao.md  --src modules/01-yuyicao.md
python3 scripts/validate_index.py --index modules/00-index-yimenfalu.md --src modules/02-yimen-falu.md
python3 scripts/validate_index.py --index modules/00-index-shanglun.md  --src modules/03-shanglun-pian.md
```

> 所有脚本都按「仓库根目录」解析默认路径，可在任意目录下直接运行。

## 覆盖率自评：14/15

| 维度 | 状态 |
|---|---|
| 1 心智模型 / 2 决策 / 3 表达 / 4 反模式 / 5 边界 / 6 剂量 / 7 饮食 / 8 条辨 / 9 生平 / 10 方证 / 11 张力 / 12 谱系 / 13 FAQ / 14 安全 | ✅ |
| 15 功法 | — 不适用（非道医） |

## 实证数据（可复核）

- 太阳上篇实测 **53 条纹 / 53 处［原文］**，与他自记「法五十三条」吻合
- 太阳中篇 **58 / 58**，与「法五十八条」吻合
- 全书 398 处条纹标记、354 处［原文］，与号称"397 法"差 43 条 → **不要拿 397 当校验基准**

## 免责

仅供**学术研究与角色演绎**，不构成医疗建议。所有剂量为 17 世纪记录，未经现代临床验证；附子干姜各五钱（≈18.7g）远超现代药典上限，**严禁照搬试药**。

语料来源：古代中国医学图书馆（cmedalib）简体电子本三册。电子本存在讹字与丢字，已修 2 处结构相关讹字，其余保留原样并在 `references/04` 标注。
