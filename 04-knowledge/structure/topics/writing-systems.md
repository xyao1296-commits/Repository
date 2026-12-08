---
title: 文字系统的设计
name_en: Design of Writing Systems
node_type: topic
dimension: visual-information-symbols
status: proposed
---

# 文字系统的设计

**研究问题**：早期文明如何把口语/意义转化为视觉符号系统，并选择合适的书写材料？

**成员 KU**：
- [楔形文字](../../units/terms/cuneiform.md)（苏美尔，最早有记载文字）
- [埃及象形文字](../../units/terms/hieroglyphs.md)（埃及，未走音标路线）
- [腓尼基字母](../../units/terms/phoenician-alphabet.md)（首个字母系统）
- [甲骨文](../../units/terms/oracle-bone-script.md)（中国首个文字）
- [汉字](../../units/terms/chinese-script.md)（语标系统）
- [纸莎草纸](../../units/terms/papyrus.md)（书写材料，书的起源）
- [希腊字母](../../units/terms/greek-alphabet.md)（腓尼基字母直接促进形成）
- [罗马字母](../../units/terms/roman-alphabet.md)（同句并列；原文用「罗马字母」，不用「拉丁字母」）
- [金文](../../units/terms/bronze-inscriptions.md)（青铜器上的文字，与甲骨文以载体区分）
- [大篆](../../units/terms/large-seal-script.md)（周代主要书写文字，篆文）
- [小篆](../../units/terms/small-seal-script.md)（秦统一文字后的阶段）
- [楷书](../../units/terms/regular-script.md)（末段，又称真书）

**成员角色**：楔形文字/象形文字/腓尼基字母/甲骨文/汉字为各「独立发明或奠基的文字系统」；希腊字母与罗马字母为「腓尼基字母的下游」（两条边同源并列，非链式）；纸莎草纸为「书写材料/载体」；金文—大篆—小篆—楷书为「汉字书体的序列成员」，`part_of` 指向汉字。

**边界**：本章覆盖三类内容——文字系统的发明（苏美尔、埃及、中国）、字母系统的分化（腓尼基 → 希腊/罗马/阿拉伯/希伯来，全在 L0067 一句内）、书体序列的演变（甲骨文 → 金文 → 大篆 → 小篆 → 楷书）。书体序列的 `part_of` 依据是「中国汉字」一节的结构，原句未用「属于」，均为 `inferred`。印章/货币的符号系统不在此 Topic，见「所有权与价值的视觉符号」。
