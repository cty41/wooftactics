# 东晋北伐

> 状态：活跃。史料、设计、人物、待定分四层存放。写作前先读本文件。

## 三分钟上手（写章节前按顺序读）

1. [`open-questions.md`](open-questions.md) —— 先看还没定什么，避免把待定当定案引用。
2. [`design/story-route.md`](design/story-route.md) —— 已定结构：六格梯子、三个镜像、转换链、结局三形状、**已否决清单**。
3. [`sources/README.md`](sources/README.md) —— 按年份定位可用原文与对应设计决定。
4. 动笔前：[`sources/citation-rules-and-pitfalls.md`](sources/citation-rules-and-pitfalls.md)（引语标注纪律 + wikisource 页名坑）。

## 层地图

| 层 | 位置 | 放什么 | 什么时候读 |
| --- | --- | --- | --- |
| 史料 | `sources/` | 已核原文、史实骨架、防误引、查不到 | 写场面、核对年份与引语 |
| 设计 | `design/` | 已定创作决定与设计规则 | 定结构、切章节、决定可玩形态 |
| 人物 | `characters/` | 真实人物条；部分家族设定已迁到 `../private/`（未纳入版本库） | 写人物、查某人说过什么 |
| 待定 | `open-questions.md` | 全部待定 / TODO + 已知空白指针 | 每次会话开头 |
| 归档 | `archive/` | 归档快照已迁到 `../private/`（未纳入版本库） | 只用于核对，不编辑 |

> **本地内容区**：`../private/` 存放未纳入版本库的文档，整个目录被 git 排除（规则在 `.git/info/exclude`，纯本地）。
> 换机器不会跟着 clone 过来，需从 vault 回填；同步用 `story-private-sync` 技能。详见 [`../README.md`](../README.md) 的「本地内容区」。

## 标注约定（重组不得破坏）

- **已核原文**：直接引语逐句标书名卷次。《晋书》与《资治通鉴》措辞不同**不可混用**；仅见一书者注明「仅见 X」；两书异文并列写出。
- **推演**：创作判断，不是史实，引用时必须带标。
- **查不到**就写「查不到」，并把指针登记到 `open-questions.md`；不得用推测填补。
- 史料链接搬迁时**保持原样**。wikisource 页名坑见 `sources/citation-rules-and-pitfalls.md` 末尾。

## 权威顺序

1. `sources/` 的史料 > `design/` 的设计（冲突时史料优先）。
2. `design/` 内部以 `story-route.md` 的「已定案」与「已否决」为准。
3. `open-questions.md` 中的条目**一律不得当作定案引用**。
4. `archive/` 是历史快照，与上述冲突时不作为依据。

## 真实人物的出场规则（硬规则）

真实人物可以出场、可以与主角有交集、可以被记住，但**不得改变其任何已载的决定与结局**。
详见 `design/player-choice-rules.md`。
