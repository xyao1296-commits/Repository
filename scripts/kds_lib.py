# -*- coding: utf-8 -*-
"""知识蒸馏系统机械层共享库：卡片发现与 frontmatter 解析。"""
import pathlib
import re
import yaml

BASE = pathlib.Path(__file__).resolve().parent.parent
UNITS = BASE / "04-knowledge" / "units"
STRUCTURE = BASE / "04-knowledge" / "structure"

VALID_TYPES = ["person", "institution", "place", "work", "publication", "term", "procedure", "event"]
TYPE_DIRS = {
    "person": "persons", "institution": "institutions", "place": "places",
    "work": "works", "publication": "publications", "term": "terms",
    "procedure": "procedures", "event": "events",
}
REQUIRED_FIELDS = ["title", "name_en", "type", "sources", "created", "updated",
                   "confidence", "consensus", "source_count", "last_verified", "review_due", "version"]
VALID_EVIDENCE = ["unverified", "source_backed", "partially_verified", "externally_verified", "model_supported"]
VALID_CONSENSUS = ["confirmed", "disputed", "tentative"]
VALID_CONFIDENCE = ["low", "medium", "high"]

# topic_memberships[].role 白名单：只回答「这个 KU 在 topic 里扮演什么角色」，
# 取值按知识元类型收敛，避免同一个意思写出 representative_work / key_work / 代表作品 三套写法。
VALID_MEMBER_ROLES = [
    "key_person",            # 人物
    "representative_work",   # 器物 / 作品
    "term_anchor",           # 概念 / 术语
    "procedure",             # 工艺 / 工序
    "geographical_context",  # 地点（作为背景而非主角）
    "source_publication",    # 文献
    "key_institution",       # 机构（第 7 章首个真实机构卡：贝宁工匠行会）
    "key_event",             # 事件（第 8 章首个真实事件卡：1798 法国工业博览会）
]


def parse_frontmatter(path):
    """解析卡片 frontmatter；失败返回 None。"""
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.DOTALL)
    if not m:
        return None
    try:
        data = yaml.safe_load(m.group(1))
    except yaml.YAMLError:
        return None
    return data if isinstance(data, dict) else None


def find_cards():
    """返回所有知识元卡片路径（排除 _template.md）。"""
    cards = []
    for d in TYPE_DIRS.values():
        for p in sorted((UNITS / d).glob("*.md")):
            if p.name == "_template.md":
                continue
            cards.append(p)
    return cards


def is_draft(fm):
    return "model_draft" in (fm.get("tags") or [])


def rel(path):
    return str(path.relative_to(BASE)).replace("\\", "/")


SUB_TYPES_FILE = BASE / "sub-types.yaml"
_sub_types_cache = {}


def load_sub_types():
    """读 sub-types.yaml；返回 {type: {"allowed": [...], "observing": [...]}}。

    文件缺失时返回空字典——调用方须把"没有枚举表"当作错误，不能当成"全部合法"。
    """
    if _sub_types_cache:
        return _sub_types_cache
    if not SUB_TYPES_FILE.exists():
        return {}
    data = yaml.safe_load(SUB_TYPES_FILE.read_text(encoding="utf-8")) or {}
    for t, spec in (data.get("types") or {}).items():
        _sub_types_cache[t] = {
            "allowed": list(spec.get("allowed") or []),
            "observing": list(spec.get("observing") or []),
        }
    return _sub_types_cache


def sub_type_error(fm):
    """校验卡片的 sub_type 是否在该 type 的枚举内；合法返回 None，否则返回错误串。

    三类错误分开报，因为修法不同：类型本身不认（改 type）、枚举表里没这个类型
    （补 sub-types.yaml）、子类型不在该类型下（改 sub_type 或新增枚举值）。
    """
    t = fm.get("type")
    st = fm.get("sub_type")
    registry = load_sub_types()
    if not registry:
        return "sub-types.yaml 缺失或为空，无法校验 sub_type（不得当作通过）"
    if t not in VALID_TYPES:
        return "type=%r 不在合法类型表内" % (t,)
    if t not in registry:
        return "type=%r 在 sub-types.yaml 里没有枚举段" % (t,)
    if not st:
        return "缺 sub_type（type=%s 的合法值：%s）" % (t, "/".join(registry[t]["allowed"]))
    if st not in registry[t]["allowed"]:
        return "sub_type=%r 不在 %s 的枚举内（合法值：%s）" % (
            st, t, "/".join(registry[t]["allowed"]))
    return None

