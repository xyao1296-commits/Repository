# 分类账（Candidate Ledger）

阅读提炼时逐对象记录 admit / pending / reject。按章节分文件。

## 已建分类账

| 章节 | 文件 | admit | pending |
|---|---|---|---|
| 第 1 章 史前时代 | `ch01-prehistoric.md` | 15 张卡 | 见文件 |
| 第 2 章 早期文明 | `ch02-early-civilizations.md` | 25 张卡 | 见文件 |
| 第 3 章 古典时期和早期拜占庭 | `ch03-classical-byzantine.md` | 31 张卡（27 准入 + 4 端点） | 10 项 |
| 第 4 章 中世纪欧洲和伊斯兰世界 | `ch04-medieval-islamic.md` | 30 张卡 | 6 项 |
| 第 5 章 亚洲、非洲和美洲 | `ch05-asia-africa-americas.md` | 33 张卡 | 10 项 |

## 记录格式

```markdown
| 对象 | 行号/定位 | 消歧 | 角色 | 类型/子类 | 准入结论 | 理由 | 后续 |
|---|---|---|---|---|---|---|---|
| <名称> | <来源定位> | new/same/merge/undecided | subject/actor/context/... | <type>/<sub_type> | admit/pending/reject | <理由> | <建卡/待决/记mention> |
```

## 准入四问（建卡前必过，见 prompts.md 提示词 2）

1. 断言问：来源是否作出超出「名字」的陈述？
2. 端点问：是否是某条正式关系不可替代的端点？
3. 区分问：与既有知识元是否可明确区分？
4. 角色问：角色是否可建卡？（mention_only / subject_matter / apparatus 一律 reject）

> 出现频率高、是名人、以后可能用到——都不是断言。
