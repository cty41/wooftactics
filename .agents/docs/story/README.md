# 剧情文档区

本目录放剧情（故事）文档，与 `.agents/docs/` 其余玩法 / 美术 / 工具链 / 验收账本文档分开。

| 故事 | 目录 | 状态 | 入口 |
| --- | --- | --- | --- |
| 东晋北伐（主线） | `jin-northern-expedition/` | 活跃 | [jin-northern-expedition/README.md](jin-northern-expedition/README.md) |
| 兄弟远行（架空找药） | `brothers-journey/` | 搁置 | [brothers-journey/README.md](brothers-journey/README.md) |

## 目录约定

- 路径与文件名用英文 kebab-case，正文中文。
- 故事子目录内不使用日期前缀（排序由层目录 + 文件名里的年份承担）；`archive/` 与 `brothers-journey/` 保留原文件名。
- 分层：`sources/`（史料）· `design/`（设计定案）· `characters/`（人物）· `open-questions.md`（待定）· `archive/`（冻结快照）。
- 「待定 / TODO」只登记在对应故事的 `open-questions.md`；其他文件内只留指针，不复制条目。
- 「查不到」是已核查完毕的负面结论，**留在原史料文件**，只在 `open-questions.md` 的「已知空白索引」里登记指针。
- 交接文档一律进 `archive/`，不合并、不改写、不删除。

## 通用写作材料

AI 味毛病清单、四个外部写作技能仓调研、四条**尚未采纳**的通用写作原则，都在
[brothers-journey/2026-11-23-session-handoff.md](brothers-journey/2026-11-23-session-handoff.md)。

## 本地内容区

`private/` 存放**未纳入版本库**的剧情文档，真身在作者的私有 vault，仓库里只保留本地副本，
**整个目录被 git 排除**（规则写在 `.git/info/exclude`，纯本地、不进版本库）。

具体有哪些文件、为什么排除，由作者掌握，不在本仓库记录。

**换机器时这些文件不会跟着 clone 过来**，需要从 vault 回填；同步用 `story-private-sync` 技能。
