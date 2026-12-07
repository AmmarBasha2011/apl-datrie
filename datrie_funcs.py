"""مولّد تلقائياً — مكتبة datrie لـ APL.

مكتبة datrie للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datrie، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATRIE_FUNCS = {
    "داتري_أساس_تري": "datrie.BaseTrie",
    "داتري_أساس_تري_اسحب": "datrie.BaseTrie.pop",
    "داتري_أساس_تري_اقرأ": "datrie.BaseTrie.read",
    "داتري_أساس_تري_اكتب": "datrie.BaseTrie.write",
    "داتري_أساس_تري_الأطول_بريفيكس": "datrie.BaseTrie.longest_prefix",
    "داتري_أساس_تري_الأطول_بريفيكس_عنصر": "datrie.BaseTrie.longest_prefix_item",
    "داتري_أساس_تري_الأطول_بريفيكس_قيمة": "datrie.BaseTrie.longest_prefix_value",
    "داتري_أساس_تري_امسح": "datrie.BaseTrie.clear",
    "داتري_أساس_تري_بريفيكس_عناصر": "datrie.BaseTrie.prefix_items",
    "داتري_أساس_تري_بريفيكس_قيم": "datrie.BaseTrie.prefix_values",
    "داتري_أساس_تري_بريفيكسيس": "datrie.BaseTrie.prefixes",
    "داتري_أساس_تري_تكرار_بريفيكس_عناصر": "datrie.BaseTrie.iter_prefix_items",
    "داتري_أساس_تري_تكرار_بريفيكس_قيم": "datrie.BaseTrie.iter_prefix_values",
    "داتري_أساس_تري_تكرار_بريفيكسيس": "datrie.BaseTrie.iter_prefixes",
    "داتري_أساس_تري_جلب": "datrie.BaseTrie.get",
    "داتري_أساس_تري_حدّث": "datrie.BaseTrie.update",
    "داتري_أساس_تري_حمّل": "datrie.BaseTrie.load",
    "داتري_أساس_تري_ساف": "datrie.BaseTrie.save",
    "داتري_أساس_تري_سوفيكسيس": "datrie.BaseTrie.suffixes",
    "داتري_أساس_تري_ضبط_افتراضي": "datrie.BaseTrie.setdefault",
    "داتري_أساس_تري_عناصر": "datrie.BaseTrie.items",
    "داتري_أساس_تري_قيم": "datrie.BaseTrie.values",
    "داتري_أساس_تري_مفاتيح": "datrie.BaseTrie.keys",
    "داتري_أساس_تري_هل_ديرتي": "datrie.BaseTrie.is_dirty",
    "داتري_أساس_تري_يملك_مفاتيح_ويث_بريفيكس": "datrie.BaseTrie.has_keys_with_prefix",
    "داتري_أساس_حالة": "datrie.BaseState",
    "داتري_أساس_حالة_بيانات": "datrie.BaseState.data",
    "داتري_أساس_مكرر": "datrie.BaseIterator",
    "داتري_أساس_مكرر_بيانات": "datrie.BaseIterator.data",
    "داتري_الفا_طبّق": "datrie.AlphaMap",
    "داتري_الفا_طبّق_أضف_الفابيت": "datrie.AlphaMap.add_alphabet",
    "داتري_الفا_طبّق_أضف_مدى": "datrie.AlphaMap.add_range",
    "داتري_تري": "datrie.Trie",
    "داتري_تري_اقرأ": "datrie.Trie.read",
    "داتري_تري_اكتب": "datrie.Trie.write",
    "داتري_تري_الأطول_بريفيكس_عنصر": "datrie.Trie.longest_prefix_item",
    "داتري_تري_الأطول_بريفيكس_قيمة": "datrie.Trie.longest_prefix_value",
    "داتري_تري_بريفيكس_عناصر": "datrie.Trie.prefix_items",
    "داتري_تري_بريفيكس_قيم": "datrie.Trie.prefix_values",
    "داتري_تري_تكرار_بريفيكس_عناصر": "datrie.Trie.iter_prefix_items",
    "داتري_تري_تكرار_بريفيكس_قيم": "datrie.Trie.iter_prefix_values",
    "داتري_تري_جلب": "datrie.Trie.get",
    "داتري_تري_ضبط_افتراضي": "datrie.Trie.setdefault",
    "داتري_تري_عناصر": "datrie.Trie.items",
    "داتري_تري_قيم": "datrie.Trie.values",
    "داتري_حالة": "datrie.State",
    "داتري_حالة_بيانات": "datrie.State.data",
    "داتري_داتري_خطأ": "datrie.DatrieError",
    "داتري_مكرر": "datrie.Iterator",
    "داتري_مكرر_بيانات": "datrie.Iterator.data",
}

DATRIE_CONSTS = {
}

IMPORT_MODULES = ['datrie']
IMPORT_CHECK = r"(?<![\w.])(?:datrie)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATRIE_HELP = [
    "# datrie - مكتبة datrie للغة APL",
]

_DATRIE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datrie_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATRIE_CONSTS:
        return DATRIE_CONSTS[word]
    if word in DATRIE_FUNCS:
        return DATRIE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATRIE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATRIE_TOKEN.sub(_datrie_replace, text)
