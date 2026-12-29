Last updated: 2026-12-07

# مكتبة datrie للغة APL

مكتبة datrie للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `datrie`.

## التثبيت

```
عمار مكتبة تحميل datrie
```

أو من داخل مشروعك:

```apl
استورد datrie
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `datrie`، فلازم تكون متسطبة:

```
pip install datrie
```

## الكلمات اللي بتضيفها

**50 عنصراً عربياً** (الدوال: 50، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `داتري_أساس_تري` | `datrie.BaseTrie` | دالة |
| `داتري_أساس_تري_اسحب` | `datrie.BaseTrie.pop` | دالة |
| `داتري_أساس_تري_اقرأ` | `datrie.BaseTrie.read` | دالة |
| `داتري_أساس_تري_اكتب` | `datrie.BaseTrie.write` | دالة |
| `داتري_أساس_تري_الأطول_بريفيكس` | `datrie.BaseTrie.longest_prefix` | دالة |
| `داتري_أساس_تري_الأطول_بريفيكس_عنصر` | `datrie.BaseTrie.longest_prefix_item` | دالة |
| `داتري_أساس_تري_الأطول_بريفيكس_قيمة` | `datrie.BaseTrie.longest_prefix_value` | دالة |
| `داتري_أساس_تري_امسح` | `datrie.BaseTrie.clear` | دالة |
| `داتري_أساس_تري_بريفيكس_عناصر` | `datrie.BaseTrie.prefix_items` | دالة |
| `داتري_أساس_تري_بريفيكس_قيم` | `datrie.BaseTrie.prefix_values` | دالة |
| `داتري_أساس_تري_بريفيكسيس` | `datrie.BaseTrie.prefixes` | دالة |
| `داتري_أساس_تري_تكرار_بريفيكس_عناصر` | `datrie.BaseTrie.iter_prefix_items` | دالة |
| `داتري_أساس_تري_تكرار_بريفيكس_قيم` | `datrie.BaseTrie.iter_prefix_values` | دالة |
| `داتري_أساس_تري_تكرار_بريفيكسيس` | `datrie.BaseTrie.iter_prefixes` | دالة |
| `داتري_أساس_تري_جلب` | `datrie.BaseTrie.get` | دالة |
| `داتري_أساس_تري_حدّث` | `datrie.BaseTrie.update` | دالة |
| `داتري_أساس_تري_حمّل` | `datrie.BaseTrie.load` | دالة |
| `داتري_أساس_تري_ساف` | `datrie.BaseTrie.save` | دالة |
| `داتري_أساس_تري_سوفيكسيس` | `datrie.BaseTrie.suffixes` | دالة |
| `داتري_أساس_تري_ضبط_افتراضي` | `datrie.BaseTrie.setdefault` | دالة |
| `داتري_أساس_تري_عناصر` | `datrie.BaseTrie.items` | دالة |
| `داتري_أساس_تري_قيم` | `datrie.BaseTrie.values` | دالة |
| `داتري_أساس_تري_مفاتيح` | `datrie.BaseTrie.keys` | دالة |
| `داتري_أساس_تري_هل_ديرتي` | `datrie.BaseTrie.is_dirty` | دالة |
| `داتري_أساس_تري_يملك_مفاتيح_ويث_بريفيكس` | `datrie.BaseTrie.has_keys_with_prefix` | دالة |
| `داتري_أساس_حالة` | `datrie.BaseState` | دالة |
| `داتري_أساس_حالة_بيانات` | `datrie.BaseState.data` | دالة |
| `داتري_أساس_مكرر` | `datrie.BaseIterator` | دالة |
| `داتري_أساس_مكرر_بيانات` | `datrie.BaseIterator.data` | دالة |
| `داتري_الفا_طبّق` | `datrie.AlphaMap` | دالة |
| `داتري_الفا_طبّق_أضف_الفابيت` | `datrie.AlphaMap.add_alphabet` | دالة |
| `داتري_الفا_طبّق_أضف_مدى` | `datrie.AlphaMap.add_range` | دالة |
| `داتري_تري` | `datrie.Trie` | دالة |
| `داتري_تري_اقرأ` | `datrie.Trie.read` | دالة |
| `داتري_تري_اكتب` | `datrie.Trie.write` | دالة |
| `داتري_تري_الأطول_بريفيكس_عنصر` | `datrie.Trie.longest_prefix_item` | دالة |
| `داتري_تري_الأطول_بريفيكس_قيمة` | `datrie.Trie.longest_prefix_value` | دالة |
| `داتري_تري_بريفيكس_عناصر` | `datrie.Trie.prefix_items` | دالة |
| `داتري_تري_بريفيكس_قيم` | `datrie.Trie.prefix_values` | دالة |
| `داتري_تري_تكرار_بريفيكس_عناصر` | `datrie.Trie.iter_prefix_items` | دالة |
| `داتري_تري_تكرار_بريفيكس_قيم` | `datrie.Trie.iter_prefix_values` | دالة |
| `داتري_تري_جلب` | `datrie.Trie.get` | دالة |
| `داتري_تري_ضبط_افتراضي` | `datrie.Trie.setdefault` | دالة |
| `داتري_تري_عناصر` | `datrie.Trie.items` | دالة |
| `داتري_تري_قيم` | `datrie.Trie.values` | دالة |
| `داتري_حالة` | `datrie.State` | دالة |
| `داتري_حالة_بيانات` | `datrie.State.data` | دالة |
| `داتري_داتري_خطأ` | `datrie.DatrieError` | دالة |
| `داتري_مكرر` | `datrie.Iterator` | دالة |
| `داتري_مكرر_بيانات` | `datrie.Iterator.data` | دالة |
