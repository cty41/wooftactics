---
name: story-private-sync
description: "Use when the user wants to sync, back up, restore, or check the private story documents under .agents/docs/story/private/ — copies them between the repo working tree and the private vault without touching git."
---

# Story Private Sync

`.agents/docs/story/private/` 存放**未纳入版本库**的剧情文档。整个目录被 `.git/info/exclude` 排除，
**不进版本库、不 push**。真身存在私有 vault，本目录只是本地副本。

换机器 clone 下来**不会**有这些文件，必须从 vault 回填。

## Quick Reference

| 需要 | 命令 |
|---|---|
| 看两边是否一致 | `py .agents/skills/story-private-sync/scripts/sync.py status` |
| 备份到 vault | `py .agents/skills/story-private-sync/scripts/sync.py push` |
| 从 vault 回填 | `py .agents/skills/story-private-sync/scripts/sync.py pull` |

必须在仓库根目录运行。脚本只做文件拷贝，**不碰 git、不提交、不 push**。

## vault 路径

按顺序取第一个可用的：

1. 环境变量 `TACTICS_PRIVATE_VAULT`
2. `~/Documents/records/tactics-story-private`

## 行为

- 用 sha256 比对，只拷贝真正变了的文件。
- **保留相对路径**：vault 里的目录结构与 `private/` 完全一致，所以 pull 回去时知道放哪。
- `status` 只读，不写任何文件。
- `push` / `pull` 遇到目标更新但源未变时跳过；两边都变则报 `CONFLICT`，不覆盖，需要人决定。

## 不要做

- 不要把这些文件 `git add -f` 进版本库。
- 不要把 vault 路径写进任何被提交的文件（本 skill 只用环境变量和默认路径）。
- 不要在 vault 开着云同步（OneDrive / iCloud / Obsidian Sync）时放进去。

## 相关

- 目录说明见 `.agents/docs/story/README.md` 的「私人内容区」。
