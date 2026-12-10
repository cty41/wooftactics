# Tactics Knowledge Update Log

## 2026-12-10
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:9d40d30c3f9aaf8b958af9b9a54061f228d039fc8c7751d6232fddb92c2e2321`。
* **Update**: 剧情文档从 `.agents/docs/` 平铺区独立到 `.agents/docs/story/`：945 行单文件世界圣经按「史料 / 设计 / 人物 / 待定」拆成 16 个可一次读完的小文件（最大 7.8k 字符），「东晋北伐」与「兄弟远行」两个故事分家，交接文档原样归档。拆分逐字搬运，未改动任何史料正文；`brainstorm.md` 未触碰。
* **Update**: 结局三个形状降级为讨论稿。形状甲与乙都假设「主角作为洛阳的汉人小吏」随苻晖七万入长安，而 2026-12-08 已定案 365 之后主角是游击队，中间缺一个「放下刀」的时点（未定）。
* **Update**: 4 份未纳入版本库的剧情文档迁到 `.agents/docs/story/private/`，整个目录由 `.git/info/exclude` 排除，不进版本库；真身在作者的私有 vault，新增 `story-private-sync` 技能做双向同步。

## 2026-12-07
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:6685c2881c18001859e752360be06d738201e0f4f5c0b83f8262073be8c9a325`。
* **Sync**: `okf-maintenance` 已同步到来源指纹 `sha256:2a8edfe36f5592b1cc042d15a58cecaeb066fa17cf63a91c713259d4e602e6a4`。
* **Sync**: `godot-agent-workflow` 已同步到来源指纹 `sha256:6ab25ab922e4230047bc6747c5e626246781ffeabc74ed6a3f6049ad9bcc6dd0`。

## 2026-11-19
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:a90ec2da530825a46a3de9143158f3b0ce2c9fab98af4a59161ad58bbfdc2f97`。
* **Sync**: `okf-maintenance` 已同步到来源指纹 `sha256:9526a8dfcbdd26d40523638083e6fa3df3517678b61feda1b0f5a0a43e6fa456`。
* **Sync**: `godot-agent-workflow` 已同步到来源指纹 `sha256:9f47aa598dd68bbb472be63b57d56f8c833085ce2bfe314ea74ccc868c86c531`。
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:3e7b1581cbe401b31909b60ea76581efbbcbdea70a6d477eecdf49b17e4bb3a1`。
* **Update**: 已交付的 Agent 工作流规格从根目录 `docs/compose/spec/` 挪到 `.agents/compose/spec/`。该目录不是玩法设计，交付后保留，不纳入 OKF 监控。

## 2026-11-18
* **Update**: `roguelike-run` 的冻结规则改指同页 2026-11-09 探索说明，不再指向不存在的探索移动合同。

## 2026-11-16
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:9cd7e40ffa9b56e63d11326fc438c3d8ac8202850215d8038ba7dbd28252221d`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:ffa549e1abd2d5d24936039b38d9a05049254a185f268f6587388a73fb4454fe`。
* **Sync**: `gameplay-test-framework` 已同步到来源指纹 `sha256:25ffc7a5396671c500f4adaf507d86886bf473e78b99bd98d56473f9ea2c8712`。
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:efad656ae258b0f21dca3840bd64f3ba1710204d59d957f749e719fcdbc2321f`。
* **Update**: 节点完成自己回答欠不欠升级。战斗和会开战的事件欠一次标准升级，首领、休息、商店、检定和默认宝箱不欠；宝箱可以单独打开这同一种升级。
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:83d1cc2e8613196417793a72faf2b0f0cac36059dbbd18596ee243f4ecffb414`。
* **Update**: 人工验收收成打一局法师、死灵、亚马逊；旧切片暂缓；已通过结论挪到 `manual-acceptance-history.md`。

## 2026-11-15
* **Sync**: `godot-agent-workflow` 已同步到来源指纹 `sha256:1b46d68b3de3f6a6b769ff3337541ca821b2de247ada335fcd37d9e59b4f16ec`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:c46dfa60a02de3d794fb03feeb72b4e6cc3795af506f5bd381fa1e6f74fed5f9`。
* **Sync**: `okf-maintenance` 已同步到来源指纹 `sha256:fe5006286a1fb58f1fd6a0402b26e52e9ea5dc409a4ac01c683b84760159b172`。

## 2026-11-13
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:60f149f3d0cb09366816122047c8f6fae6a882f9f89d993e26957b730fb74ae6`。
* **Update**: 人工验收账本改为中文，待验收只保留观感、手感、难度和编辑器操作；`project-documentation` 记下这条边界。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:3a7731642665d0e26be86c5eb73476ecae3ebfae1b8fdc11f620c8a974ca1291`。
* **Sync**: `okf-maintenance` 已同步到来源指纹 `sha256:db241d4f96685136a364f4aac5e5d665764515ae6658473958208f7f23c62d96`。
* **Sync**: `godot-agent-workflow` 已同步到来源指纹 `sha256:111d608e0fa72891b1ad60ee8b1429bee631da49e96e24b3d09e1fc15131dc48`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:3e548122f1d775fe8a5e872aad79c4321c45bc2a391df081f4ffedc83e96c61d`。

## 2026-11-11
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:360c2b66c45786e4e62bd887afd39f06e6a4c40229616bf5dc932bee1344a581`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:3f610d7c0c16541c3f0dd13ff5bf36f17c53e462e00d4f9ed81577f9cd2d6aa8`。
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:0d8458d28aa9d2ce0579a30fa5b88b0234830a12075d7854155cd8807d09b67b`。
* **Sync**: `pure-run-artwork` 已同步到来源指纹 `sha256:b5e4f895e847a084fc9558f6e5b7eb1a9bc56f45f475a48264c65bfd380b7b9a`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:c358a7a8d7dc711a8c1499b27a23cb3b696cd767509559583b974589fc2da14b`。
* **Sync**: `gameplay-test-framework` 已同步到来源指纹 `sha256:d882f70d1184515a1c9e67dc399a61a1a64c4d1d62c8772b848f78ec82278f2f`。
* **Sync**: `battle-system` 已同步到来源指纹 `sha256:95671c96f8d72227d7e43b4e8896ec324f8ef4416c060ce27500ec86c68f8d68`。
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:becc8697cfbfc89bfd527b78c6eead03e50572b29ff982ec4d04afcb870ee8c4`。
* **Sync**: `godot-agent-workflow` 已同步到来源指纹 `sha256:c16caffa872e7bb818ed60bd60474e05ac1f9a7520eb92c349257925108da61f`。

## 2026-11-10
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:6ca76c281ba3aba8fb7612f013337ea6b5bce505e4f364081c02ef66a7e9f1cd`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:71e24ca0db86983a922044324dc1b4cefec5f07db28d5fc681e3cbc0be73de7e`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:78297cd588b02da48f1eeb4513cb4f5739d59557e22a7d9c91ea165947408824`。
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:0e88ebae31beafa3519b88a9e2c0ad3b75048d63e103accb98a15976274ee4b9`。
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:53fc69b50c2739bcd1183465414349073b851cf99592eda0482cf8224224f196`。
* **Sync**: `okf-maintenance` 已同步到来源指纹 `sha256:6cbc205727fc2c77cfb3d890742c5768fce0d860e6042b6f4b599a666018d52e`。
* **Sync**: `godot-agent-workflow` 已同步到来源指纹 `sha256:083909e73201bad4b44e63790d499412265b8b57850f8baf73b48ec1f11d5eec`。

## 2026-11-09
* **Sync**: `pure-run-artwork` 已同步到来源指纹 `sha256:6f813b431397a307bfd35dde65796670a084d6635740d23b123f3fb10866c69e`。
* **Sync**: `battle-system` 已同步到来源指纹 `sha256:2cd176e0e3af46b11ee0eeaa72208d50e8530297b0097cb1bb3675da968271b4`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:26e4046471809c59d28319ebcb2d28283539574cb94b6e33c929126b899a47d8`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:985ed6199ae05dc6733b2c8bdaef8d65dec7d1a1ba3c4cccbfd2a844b299263e`。
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:d32aa2e37bf42af4007ff8ac5ccf9ab17fabadc31756bdc493fbdeb3df483a20`。

## 2026-11-06
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:85763cde68f3a42f39fc289012810682b87ec66bdb6d2ec24fa768f7325347e1`。
* **Sync**: `pure-run-artwork` 已同步到来源指纹 `sha256:17740309b8adbe3564fc2e85163b6c6630d291d3eec98f420e0efc78f6f2cba9`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:37eb60c10b667700d355de1f07f79100e6c6660a6d7acb1b9c88473402c89ddd`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:85f8da74341854dba67f8f6632b003316458374264e6358fba85bccbdfc14f20`。
* **Sync**: `battle-system` 已同步到来源指纹 `sha256:25cf1211f79811944678786366b6f6183723fb9fd783fff83066d5d0e2ea89c2`。

## 2026-11-05
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:a8cdaddf9eb29806834eace8beaef026f3e54cb7fd35533701d17cedbfd81b84`。
* **Sync**: `pure-run-artwork` 已同步到来源指纹 `sha256:e32e5271c2b33dd1fadd6a2534dfdfac1b57f4a1f10922b698459e860e5584b3`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:dc95d5f7d9efff9b1dc80da1649c42b5dbd12ddade40c0969c758a694f6bf5a0`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:79f28b134861efd84b6347d28f1d986c46524ce74a4012cdbac99f6993d3f8f6`。
* **Sync**: `battle-system` 已同步到来源指纹 `sha256:72dae0a9bceedfb65e5cbd93ea7f2c22b7724df26a195e2d05550ebf8ca20908`。
* **Sync**: `godot-agent-workflow` 已同步到来源指纹 `sha256:584179b37d4d680bca8e86addbaa1373c34a57aff1da1a7a3bb7cbdfd329755a`。

## 2026-10-30
* **Sync**: `pure-run-artwork` 已同步到来源指纹 `sha256:ff4c374a7151cb4e067bf70ccfc7d31c896013e7896b96df1802eafc38ffa898`。
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:d011bd32edb922163ab7818e7fab7f6115f3ffe81b6ba652dbbbfd95846e7102`。
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:60ccb2fc3d922a7efc809340f9914b6eac5d3df5294f2d91717a964cfdd5373a`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:172e8c4d43213701c9243a2b719f49c90d5b00f56b69df7e4a22291477443466`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:72c1c47c3eb098931e6e78a610a04f6f17acef1297c90ff4578a7f421e968b7b`。
* **Sync**: `battle-system` 已同步到来源指纹 `sha256:7b471c97dc582bb88864fdb4711f7f7c79898eeeb1c7c187dd3c3dbfeefaa6d3`。
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:97585efb5506f23376c6797fe7dc2c404146822d3c6425563adaa343c51afdb4`。
* **Sync**: `gameplay-test-framework` 已同步到来源指纹 `sha256:4210f39c239c71a9bd5167e33cbeeb3ebe9f0e9689e2eb271e2de2ac93c62b3b`。

## 2026-10-29
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:750ee952e11366b76962fe6af75df22758b6daf676587181942630b6432e73d1`。
* **Sync**: `pure-run-artwork` 已同步到来源指纹 `sha256:b68ac9db0a3266db692294d1cb6d2f9a21fcc8fe1b6f33b7f7cd8b0b91846251`。

## 2026-10-28
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:ddb4aa11e6487c780afdf6e50ac9407c5744ab0d4a430e04f25c28dcbca24f22`。
* **Sync**: `gameplay-test-framework` 已同步到来源指纹 `sha256:1d967f2271eee9dea46a94a6b3bbbebcacd47a2edcbfc24fb3ae24beaf5740d3`。
* **Sync**: `battle-system` 已同步到来源指纹 `sha256:dbdcb3d3c8bffea9ad186974b8fe7bf3104ffdc1a7bc539600018b047ec18522`。
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:1e9a8a5b107be9d8fd4c8846bc279cf4d1efc2ebe7217316e445d3fa02cad488`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:af3347165e2dee3848c443d42b95686997f0792e1e2a43d5a137fafc974efa89`。
* **Sync**: `pure-run-artwork` 已同步到来源指纹 `sha256:9ddae4b59b972577d18733577003a326dca242a18b5dd9b283908329b6c9bb1b`。

## 2026-10-27
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:f7fe18e3154733d11127366070867d40e1050d600d42208b1afe8e8c82628df7`。
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:a119321fd4416318bec0b64dd1595242ae451e203ed1bd497cfcb5696950c27f`。
* **Sync**: `godot-agent-workflow` 已同步到来源指纹 `sha256:5564e73c853485947f733344d63d1fc3e492ed5c78e0d1a7b1ed9687d307054f`。

## 2026-10-26
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:ed2320d758b8dc60e8e485b499212cfd4de2b8f67a2f78ae0da49925e01981eb`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:05c1fcec90954fd6a5bc32165ecf7d18a3dd44573a9ed27e75e150c78e73551b`。
* **Sync**: `godot-agent-workflow` 已同步到来源指纹 `sha256:e34a5fee4a025376213eade042c191d9d1dc87e4c15babf2c03c14b20386f40c`。
* **Sync**: `okf-maintenance` 已同步到来源指纹 `sha256:878fed9f1c5c4bd6edfe4dbd9ca575d6c78327c90377b34a6cf5068ac09efac5`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:9cfcafe01c578089d5a18053b40368a81763113106f4d426441596ae6f0fea9f`。
* **Update**: 默认开发改为当前 workspace checkout，不另开 worktree；新增 	actics-git-workspace skill，always-on 规则只留指针。

## 单 Act 节点宿主改造首切片

* **Update**: 明确全Act常驻/同宿主为批准目标而非现状；补纯Core节点映射、前进型DAG安全校验；Setup最终选择一次CAS保存首战checkpoint；FullRunTransition保存失败不发遭遇请求。旧InitialExploration/StartNewRun、全Act运行时和V12仍待迁移，人工验收未晋升。

## 2026-10-22
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:d683fa906f9b88264d5913b2267b912ed36b5a9b8e882e7019c86e03be84cfa7`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:5dddd6c5d69e51c8399fc7e89a3f916d0709503be026c9c4745a2b03646d6207`。
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:d2557e410860f5f4d93ce23bdaedcd2cdc40d346d4f37677f159bd228d7307be`。
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:e84efc7d3a1aab9a0748ab7d3177615888e9ec6b60ed57ffec5372ec54ad07b9`。

## 2026-10-21
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:d6549c230f47d14f8e8971fdfaef1e3185e4f1ea2eec138f8db2242ff517bee1`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:14edf231a4b59d9cd87ad242d61d47747499f66edff95b5964ef40973e88837a`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:451ffbee4812174be28bb2e42455aa33033596fa71df8680c4282c1a69c34f05`。
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:0fb38e6dd86c9f42fd624436d7319d1541ab95fee73a7c0e664f71377ca61036`。

## 2026-09-24
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:9a316a85594028519ed6a1839fa336e275b5993b06b81a03c834aaafe7d1a147`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:33e5b38d16e64f816aa3d2c01ff06ad0f2ce37b682929034db02e05316001307`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:452285493661a300b9292d92222e312ddda899f4716095b7112ce1e06ac0e3b6`。
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:6d8a1534eabc76fe8fda2f16093f66a1716fa3b604a9e33e2bd3ffb5dbd0c961`。
* **Sync**: `battle-system` 已同步到来源指纹 `sha256:2e080f30a60e64778860d4f979b1466f1294edc36b4c2684112571f0994a14fb`。

## 2026-09-23
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:54959954cdb7766ab3f0ebc3b7d0c617c90444d5842072c60ba0bd1f95969757`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:2033c5452d1206f1aeceda7c003ab8ad216c55061beb746b87d6f297bce621d4`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:467037c0288d5da5f7bb00376171d143c9b54236b25dd62b5c11b2f6750e92fa`。
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:a7679221b769ed867019ae744f29e92c5d00f0cf327190365e1c6972b0ae0ae5`。
* **Sync**: `battle-system` 已同步到来源指纹 `sha256:93cd81f361805512c5906ea27196212b7f01c820d21d021e10076cbc7b9df1ed`。

## 2026-09-22
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:974162370afce085aabefc66e87e76447f0dbd4452669fc92376205b6a11a502`。
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:06f3370caf1610d254ac0742605b377cea24e40d0439f4d15c57601cb15c1fc1`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:b706e3ad109d8cf5726e3f49a0df99589683a57254966cfed08ee27a65525648`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:44a29e259ba26373b94eac0475a277655b5b63e5c3562bd6fcc8fcab33fa303a`。
* **Sync**: `godot-agent-workflow` 已同步到来源指纹 `sha256:b8d265fa087b6f4ff8edfbfb508c903f61bba0e93edc1635678442be4ecc21ab`。
* **Sync**: `battle-system` 已同步到来源指纹 `sha256:09c5aed099e7b8c77ab99808e4afeb8420ae0202b463bbc071a9af2f01a1eb44`。

## 2026-09-21
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:8781d239edc506ae75b2e02ff4a257d969d0b4d261c9ff25aff61f4a1b66617f`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:b5c3ecb5aa32d8eb2edff506d4d78e17eeffdb471ce6ecaaceca6b6f5737bddc`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:b8f2ac2e93d4cdd9ee3d4f841a9703a88ad4acde042a100c31e7fefdcf3b2087`。
* **Sync**: `roguelike-run` 已同步到来源指纹 `sha256:ec378fdba989acd77c9c42d13b873f443ca84ca13ef83f4d837685d6f8c305cc`。
* **Sync**: `okf-maintenance` 已同步到来源指纹 `sha256:cb345f5d516be73265b15b4f1e3505ef7713397cb3a9d3c82b71cd348b45f696`。
* **Sync**: `godot-agent-workflow` 已同步到来源指纹 `sha256:1f65c870913676f763601ce5a72fed9f824615df7ccde0ff8b159ac0f69bda73`。
* **Sync**: `gameplay-test-framework` 已同步到来源指纹 `sha256:9a0d4e4943fbcb07a5ef83075469800e9a61801ad5789dc9319b6df1f9e012d7`。
* **Sync**: `battle-system` 已同步到来源指纹 `sha256:b12c5d6b3de42a8245ca4f7d66503367419e5d1bf117bf9d1943710122fc14b0`。

## 2026-09-19
* **Sync**: `pure-run-artwork` 已同步到来源指纹 `sha256:6afbf2959a75e8c84661df9c594c27b67f9b9105b4d1414e40dbb4ba7c14a9ca`。
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:0afec2261b24bc7cb5242e63b2b59207cb13eb2df6923a1800663a7a3cc8ff4c`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:4a3e56e3bcbfeec2191778ce7e6076e456bc386eb099ea0a02e35b31a0ae8c19`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:d425cb8a99f150e8e1e2559f0955731ee5c887954f73a752e8e056bef71cb570`。
* **Sync**: `godot-agent-workflow` 已同步到来源指纹 `sha256:148bdb1c1e9ef9f3361f9fb5884cce4896cff81933f18e8d02e7fbe7a3973de9`。

## 2026-09-18
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:21c98c31fa0a2983eca85ca0b10a1c5de10c29857443011fceabd25bca1ac3ba`。
* **Sync**: `pure-run-artwork` 已同步到来源指纹 `sha256:468c73c09f64930ad7d7506c9c69d96771102e68aaec0bebc7cc7a07e90faa26`。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:8bd77ca1ddc8b9fdba42dbaf3ede9bd4ea88906651f78522afe325caeded5e00`。
* **Sync**: `godot-migration` 已同步到来源指纹 `sha256:3057361c637345be64d0669dc87a1e211eff5dc4bd8c4edd23d754cb3796e6d5`。
## 2026-09-17
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:eaeea37fce4b70429612b2957ee304b52d47594aa28f1fe39345d5aa85e4593a`。
* **Update**: 用户明确选择将 PR #4 的 Start Camp、Esc Run 生命周期、诗人运行时与动态先攻四项人工门禁记为 deferred（不是 passed），不运行高耗时 GitHub CI，并立即以 merge commit 合入。
* **Sync**: `project-architecture` 已同步到来源指纹 `sha256:068bccc6c1e4e4a98f059c2c106e6837c91673b01319107fb2aacf4eb5755c83`。
* **Sync**: `okf-maintenance` 已同步到来源指纹 `sha256:6fe1ef2aac5e0f0dac5479e110f0a562dd23c81d115b17adb637f54a2e5fdaa8`。
* **Sync**: `godot-agent-workflow` 已同步到来源指纹 `sha256:d803273a4fcef4df0c2d3f13258dae6388dc17d967d451176e5e44a0c79e0eb9`。

## 2026-09-16
* **Update**: 验证流程改为成本递增的本地优先策略：最小相关测试、相关本地门禁、产品代码收口时至多一次统一 verifier；未经用户明确要求或已批准计划授权，不主动触发/重跑 GitHub Actions、远程 RC/导出或制品构建，纯文档与人工账本只运行轻量门禁。
* **Sync**: `project-documentation` 已同步到来源指纹 `sha256:a9d0e14ee12574b9992fed437b5d0989b3b278ce3c4a72d05ce645af963df2ec`。
* **Update**: PR #4 合入最新 main 后，人工账本保留诗人和动态先攻为 pending，并把 Start Camp 与 Esc Run 生命周期回归加入本轮验收顺序；旧 Home/Main Menu 合同已由 `CONTINUE`、`OPTIONS`、`ABANDON RUN`、`SAVE AND QUIT` 取代，自动门禁不代替人工 verdict。

## 归档

更早记录按月归档：`log-archive-2026-09.md`、`log-archive-2026-08.md`、`log-archive-2026-07.md`。
