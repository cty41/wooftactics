# 会话交接：故事骨架与通用写作技能

日期：2026-11-23。给另一个 agent。本文是这次谈话的上下文，不另立设定。故事事实以 [2026-11-20-brothers-journey-outline.md](../private/brothers-journey/2026-11-20-brothers-journey-outline.md) 为准。

## 现在不要做

- 不要替作者写出门场面。好友自己跟上的正文由作者写。
- 不要把故事收成名叫「兄弟远行」的项目技能。作者要的是通用技能，而且这一步选择先不定。
- 不要安装 `fiction-studio`、`novel-architect` 或下面克隆来的仓库。它们只供阅读。
- 不要改游戏代码、Resource、测试。
- 不要发明人名、物种、国家、药的真假、叔叔下落、到达时的代价。
- 不要把真实年月、病情、城市和意外写进场面。两段现实经历收在同一位虚构的爷爷身上。
- 不要把两兄弟设定写回来。

## 故事现在是什么样

主角只有一人，作者以自己为原型。原先的哥哥改为从小一起的好友，位置接近《指环王》里弗罗多的山姆。叔叔是小时候崇拜的冒险家，出发对白不提他，也不和找药并列。

一句话：架空的鱼米之乡里，大多数人安逸度日。这一家却一再出门。大德鲁伊爷爷昏迷之后，相信传说的主角要自己去找能治百病的药草。不信药的好友听见他要一个人走，就自己跟上。

世界只有这几句，还不是世界圣经：架空，时代手感参照南北朝后期的多国征伐，不照搬史实，不使用北周、杨坚、成汉、玛雅、苏州、成都作为世界里的地名。故乡远离主战场，属于哪个政权未定。居民以动物按人的方式生活为主，物种未定。药草主要是这一家的故事，外面少部分人只当传说。出发时事情还挽回得了。这是一条更好的时间线：现实里有些假如做不到，故事里他们还能去改变。

作者觉得模型写的场面 AI 味重。已指出的毛病是对称短句、功能动作（把包带拉紧），以及把骨架里的判断句搬进正文。口吻禁则在 [2026-11-23-brothers-journey-voice.md](2026-11-23-brothers-journey-voice.md)。那一页只是这场故事的材料，不是通用技能。

## 写作技能读完了什么

本机原来没有写小说的技能。作者要求先克隆再读，不急着做。仓库在 `d:\codes\`，没有执行 `npx skills add`。

- `d:\codes\agent`：`alt-code-ai/agent`，技能 `skills/fiction-writing-prose/SKILL.md`。原则是只写经历、不解释。整篇常驻，并鼓励堆细节和给对话配动作。
- `d:\codes\creative-writing-skills`：入口是 `skills/creative-writing-craft/SKILL.md`，文风在 `resources/prose-writing.md`。它点名了 AI 的中间距离和句式重复，并且写明用到哪份参考才读哪份。
- `d:\codes\novel-writer-skills`：整库。对话技巧在 `templates/skills/writing-techniques/dialogue-techniques/SKILL.md`。能分开两人腔调，也会推动发明口头禅。
- `d:\codes\tronghieu-agent-skills`：因 `d:\codes\agent-skills` 已存在而改名。读 `skills/fiction-studio/SKILL.md`。
- `d:\codes\fengjiehzi-skills`：因 `d:\codes\skills` 已存在而改名。读 `novel-architect/SKILL.md`。

「逼着发明」的意思：技能要求场面必须有具体细节，作者还没给时，模型自己补上。这和要不要做世界圣经不是同一件事。

`fiction-studio` 和 `novel-architect` 的流程是先做设定总表，再写大纲和正文，并由模型起草。不建议直接启用，因为它们会填空着的格子，也会把正文写掉。作者认为世界圣经有必要，但还没定由谁写、空着的格子补不补。

曾建议只吸取这四条，做成通用技能，作者选择先不定，所以下面四条尚未采纳：

- 一次只做一件事。做世界时不改句子，写句子时不补设定。
- 世界圣经只整理已经定下的内容。空着的格子保持空白，除非作者点名要补。
- 正文默认作者写。模型只在作者交来句子，或明确要求续写时才动笔。
- 入口短。文风和世界分开放，用到才读。结构参照 `creative-writing-craft`。

## 相关文件

- 权威骨架：[2026-11-20-brothers-journey-outline.md](../private/brothers-journey/2026-11-20-brothers-journey-outline.md)
- 口吻材料：[2026-11-23-brothers-journey-voice.md](2026-11-23-brothers-journey-voice.md)
- 较早的交接，人物关系以骨架的 2026-11-23 修订为准：[2026-11-20-brothers-journey-handoff.md](2026-11-20-brothers-journey-handoff.md)
- 曾准备给 SillyTavern 的提示，当前不用它写正文：[2026-11-20-brothers-journey-st.md](2026-11-20-brothers-journey-st.md)、[2026-11-20-brothers-departure-listen.md](2026-11-20-brothers-departure-listen.md)
- 计划记录：`C:\Users\15507\.cursor\plans\故事口吻_6f3dc867.plan.md`
