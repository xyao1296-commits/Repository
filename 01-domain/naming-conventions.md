# Naming Conventions v1.0 — 设计史

> 目录、文件、Skill 与脚本命名规范。通用规则沿用系统总纲；本文件只给设计史语境的命名示例与消歧规则。

## 一、目录命名

```
数字前缀 + 英文主名（kebab-case）

根级:
  01-domain/        # 领域配置
  02-sources/       # 原始来源（第三步设计史章节放这里）
  03-processing/    # 处理中间层
  04-knowledge/     # 知识库（units/ + structure/ + quality/）
  05-outputs/       # 输出产物
  06-runtime/       # 系统运行
```

**禁止**：中文规则文件名、空格、`phase`/`final`/`temp`/`old`/`new` 命名、阶段名与功能名混用。

## 二、文件命名（kebab-case，只允许 a-z、0-9、连字符 -）

```text
# person：英文姓名转写（小写、短横线）
william-morris.md、walter-gropius.md

# work：作品英文名 + 年份后缀（YYYY 或 YYYY-YYYY）
wassily-chair-1925.md、barcelona-chair-1929.md

# publication：书名/文章名（无冗余后缀，目录已表明类型）
pioneers-of-modern-design.md

# term：概念/术语名（noun）
functionalism.md、international-style.md

# procedure：操作方法名（优先 gerund 动作形式）
bentwood-forming.md、tubular-steel-bending.md

# event：事件描述名（含日期的前置）
great-exhibition-1851.md

# institution / place：英文名（不加 -institution/-place 后缀）
bauhaus.md、deutscher-werkbund.md、weimar.md
```

> 上例中的名称仅说明命名格式，不是已建档的知识元。

## 三、命名禁忌（沿用通用）

1. 禁止 doc-id 前缀（❌ `2019-xxx-william-morris.md` ✅ `william-morris.md`）
2. 禁止在文件名中显式加 type 标签（❌ `morris-person.md`）
3. 禁止中文拼音（❌ `weilian-molisi.md`）
4. 禁止空格、特殊字符
5. 禁止 type 值用复数（❌ `type: works` ✅ `type: work`）

## 四、同名消歧规则（设计史示例）

| 组合 | 规则 | 示例 |
|------|------|------|
| term + procedure 同名 | term 用 noun，procedure 用 gerund/动作 | `bentwood.md`(term/材料概念) + `bentwood-forming.md`(procedure) |
| work + term 同名 | work 带年份，term 用类别名 | `barcelona-chair-1929.md`(work) + `chair.md`(term) |
| institution + place 同名 | institution 用组织名，place 用全地名消歧 | `bauhaus.md`(institution) vs `bauhaus-dessau-building.md`(place) |
| 同一 type 内同名 | 必须为不同实体，用品牌/年代消歧 | `chair-no-14-1859.md` vs 其他同名椅 |

## 五、年份后缀规则（works/events）

```text
精确年份：-1925
年代范围：-1849-1854
世纪描述（无具体年份的抽象作品/运动期）：19th-century-xxx.md（序数词非数字）
```

## 六、迁移规则（沿用通用）

1. 先生成 `path-reference-map.md`
2. 逐目录移动，不一次全部迁移
3. 全局 grep + replace 路径引用
4. 引用量最大的 `04-knowledge/` 放最后
5. 每步单独提交
