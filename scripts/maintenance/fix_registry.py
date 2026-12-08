# -*- coding: utf-8 -*-
"""修订 dimension-registry：Theme 层已建，规则须与实况对齐（不是让实况迁就旧规则）。"""
import pathlib

p = pathlib.Path("E:/知识库/my-agent/01-domain/dimension-registry.md")
s = p.read_text(encoding="utf-8")

# 1) §1.3 组织能力：区分 proposed 与 core
old = ("3. **维度必须有组织能力**：一个 Level 2 维度至少能稳定组织 2 个 Level 3 Theme，"
       "每个 Theme 继续组织可操作 Topic。")
new = ("3. **维度必须有组织能力**：一个 Level 2 维度必须能组织出 Theme——`proposed` 阶段允许先有 1 个"
       "（语料不足时强行拆分会把一个问题群切成两半），晋升 `core` 前须稳定组织 **≥2** 个 Level 3 Theme；"
       "每个 Theme 须组织 ≥2 个 Topic。")
assert old in s
s = s.replace(old, new, 1)

# 2) §2 标题与说明：纳入第 3 章
s = s.replace("## 二、当前维度（proposed，第 1、2 章涌现）",
              "## 二、当前维度（proposed，第 1–3 章涌现）", 1)
s = s.replace("> 以下 4 个维度由 30 张真实卡（第 1、2 章）语义涌现",
              "> 以下 4 个维度由 71 张真实卡（第 1–3 章）语义涌现", 1)

# 3) §2 表加 Theme 列
old_tbl = ("| 代码 | 中文 | 英文 | 核心问题 | 状态 |\n"
           "|---|---|---|---|---|\n"
           "| D1 | 视觉信息与符号系统 | Visual Information & Symbolic Systems | 如何用视觉符号承载意义与价值？ | proposed |\n"
           "| D2 | 材料、工艺与制造技术 | Materials, Craft & Manufacturing | 如何把原材料（石/黏土/金属）加工成器物？ | proposed |\n"
           "| D3 | 器物、功能与复杂系统 | Objects, Function & Complex Systems | 设计物与船只、城市等复杂系统的形式功能如何组织？ | proposed |\n"
           "| D4 | 设计概念与知识制度 | Design Concepts & Knowledge Institutions | 如何界定「设计」，并分类、记录、传承设计知识？ | proposed |")
new_tbl = ("| 代码 | 中文 | 英文 | 核心问题 | 状态 | Theme | Topic |\n"
           "|---|---|---|---|---|---|---|\n"
           "| D1 | 视觉信息与符号系统 | Visual Information & Symbolic Systems | 如何用视觉符号承载意义与价值？ | proposed | 2（T1、T2） | 3 |\n"
           "| D2 | 材料、工艺与制造技术 | Materials, Craft & Manufacturing | 如何把原材料（石/黏土/金属）加工成器物？ | proposed | 2（T3、T4） | 4 |\n"
           "| D3 | 器物、功能与复杂系统 | Objects, Function & Complex Systems | 设计物与船只、城市等复杂系统的形式功能如何组织？ | proposed | 2（T5、T6） | 4 |\n"
           "| D4 | 设计概念与知识制度 | Design Concepts & Knowledge Institutions | 如何界定「设计」，并分类、记录、传承设计知识？ | proposed | 1（T7） | 2 |")
assert old_tbl in s
s = s.replace(old_tbl, new_tbl, 1)

# 4) §2 结尾说明
old_note = "> 完整涌现依据见 `03-processing/reports/discovery-ch01-02.md`。4 个维度均为候选，待后续章节（工业革命、现代设计等）验证拆分/合并/新增。"
new_note = ("> 完整涌现依据见 `03-processing/reports/discovery-ch01-02.md`、`discovery-ch03.md`。"
            "4 个维度均为候选，待后续章节（工业革命、现代设计等）验证拆分/合并/新增。\n>\n"
            "> Theme 层（Level 3）建于 2026-12-03，7 个 Theme 覆盖 13 个 Topic，见 `04-knowledge/structure/themes/`。"
            "**D4 只有 1 个 Theme（T7）**：该维度目前只有 2 个 Topic，正好构成一个问题群；"
            "要凑第 2 个只能把这两个 Topic 再拆一遍，属人为切分，故不做。"
            "待出现设计教育、设计批评、专利与标准等材料、可支撑独立问题群时再分第 2 个 Theme，"
            "条件满足后 D4 才具备晋升 `core` 的资格。")
assert old_note in s
s = s.replace(old_note, new_note, 1)

# 5) §3 proposed 行：与已建候选结构不矛盾
old_row = "| `proposed` | 候选维度 | 记录观察，不修改正式 hierarchy |"
new_row = ("| `proposed` | 候选维度 | 可建候选 Theme/Topic 并在文件内标 `status: proposed`；"
           "不写入对外正式 hierarchy，不据此宣称结构已定型 |")
assert old_row in s
s = s.replace(old_row, new_row, 1)

# 6) 变更记录
s = s.rstrip() + ("\n- 2026-12-03：第 3 章摄入后建 Theme 层（7 个），修订 §1.3——维度组织能力按状态分级："
                  "`proposed` 允许 1 个 Theme，`core` 要求 ≥2；同步修订 §3 `proposed` 的允许操作，"
                  "原文「不修改正式 hierarchy」与已建 7 个候选 Theme 的事实冲突，改为「可建候选结构、"
                  "不据此宣称定型」。D4 只有 1 个 Theme 的理由与补建条件记于 §2。\n")
p.write_text(s, encoding="utf-8")
print("registry 已修订")
