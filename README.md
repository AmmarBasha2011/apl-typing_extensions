Last updated: 2026-12-07

# مكتبة typing_extensions للغة APL

مكتبة typing_extensions للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `typing_extensions`.

## التثبيت

```
عمار مكتبة تحميل typing_extensions
```

أو من داخل مشروعك:

```apl
استورد typing_extensions
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `typing_extensions`، فلازم تكون متسطبة:

```
pip install typing_extensions
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 35، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيبينج_يكستينسيونس_بارام_سبيك` | `typing_extensions.ParamSpec` | دالة |
| `تيبينج_يكستينسيونس_بروتوكول` | `typing_extensions.Protocol` | دالة |
| `تيبينج_يكستينسيونس_بوفير` | `typing_extensions.Buffer` | دالة |
| `تيبينج_يكستينسيونس_جلب_انوتاتيونس` | `typing_extensions.get_annotations` | دالة |
| `تيبينج_يكستينسيونس_جلب_بروتوكول_ميمبيرس` | `typing_extensions.get_protocol_members` | دالة |
| `تيبينج_يكستينسيونس_جلب_نوع_هينتس` | `typing_extensions.get_type_hints` | دالة |
| `تيبينج_يكستينسيونس_جلب_وريجينال_باسيس` | `typing_extensions.get_original_bases` | دالة |
| `تيبينج_يكستينسيونس_داتاكلاس_ترانسفورم` | `typing_extensions.dataclass_transform` | دالة |
| `تيبينج_يكستينسيونس_دوك` | `typing_extensions.Doc` | دالة |
| `تيبينج_يكستينسيونس_ديبريكاتيد` | `typing_extensions.deprecated` | دالة |
| `تيبينج_يكستينسيونس_ديسجوينت_أساس` | `typing_extensions.disjoint_base` | دالة |
| `تيبينج_يكستينسيونس_رونتيم_تشيكابل` | `typing_extensions.runtime_checkable` | دالة |
| `تيبينج_يكستينسيونس_ريدير` | `typing_extensions.Reader` | دالة |
| `تيبينج_يكستينسيونس_ريدير_اقرأ` | `typing_extensions.Reader.read` | دالة |
| `تيبينج_يكستينسيونس_سوبورتس_ابس` | `typing_extensions.SupportsAbs` | دالة |
| `تيبينج_يكستينسيونس_سوبورتس_بايتات` | `typing_extensions.SupportsBytes` | دالة |
| `تيبينج_يكستينسيونس_سوبورتس_راوند` | `typing_extensions.SupportsRound` | دالة |
| `تيبينج_يكستينسيونس_سوبورتس_صحيح` | `typing_extensions.SupportsInt` | دالة |
| `تيبينج_يكستينسيونس_سوبورتس_عشري` | `typing_extensions.SupportsFloat` | دالة |
| `تيبينج_يكستينسيونس_سوبورتس_فهرس` | `typing_extensions.SupportsIndex` | دالة |
| `تيبينج_يكستينسيونس_سوبورتس_كومبليكس` | `typing_extensions.SupportsComplex` | دالة |
| `تيبينج_يكستينسيونس_سينتينيل` | `typing_extensions.sentinel` | دالة |
| `تيبينج_يكستينسيونس_صحيح_فار` | `typing_extensions.IntVar` | دالة |
| `تيبينج_يكستينسيونس_فورمات` | `typing_extensions.Format` | دالة |
| `تيبينج_يكستينسيونس_ناميد_صف` | `typing_extensions.NamedTuple` | دالة |
| `تيبينج_يكستينسيونس_نوع_الياس_نوع` | `typing_extensions.TypeAliasType` | دالة |
| `تيبينج_يكستينسيونس_نوع_ريبر` | `typing_extensions.type_repr` | دالة |
| `تيبينج_يكستينسيونس_نوع_فار` | `typing_extensions.TypeVar` | دالة |
| `تيبينج_يكستينسيونس_نوع_فار_صف` | `typing_extensions.TypeVarTuple` | دالة |
| `تيبينج_يكستينسيونس_هل_بروتوكول` | `typing_extensions.is_protocol` | دالة |
| `تيبينج_يكستينسيونس_هل_تيبيديكت` | `typing_extensions.is_typeddict` | دالة |
| `تيبينج_يكستينسيونس_وريتير` | `typing_extensions.Writer` | دالة |
| `تيبينج_يكستينسيونس_وريتير_اكتب` | `typing_extensions.Writer.write` | دالة |
| `تيبينج_يكستينسيونس_وفيريد` | `typing_extensions.override` | دالة |
| `تيبينج_يكستينسيونس_يفالوات_فوروارد_ريف` | `typing_extensions.evaluate_forward_ref` | دالة |
| `تيبينج_يكستينسيونس_PEP_560` | `typing_extensions.PEP_560` | ثابت |
| `تيبينج_يكستينسيونس_TYPE_تشيكينج` | `typing_extensions.TYPE_CHECKING` | ثابت |
| `تيبينج_يكستينسيونس_فورمات_VALUE` | `typing_extensions.Format.VALUE` | ثابت |
| `تيبينج_يكستينسيونس_فورمات_VALUE_WITH_FAKE_جلوبالس` | `typing_extensions.Format.VALUE_WITH_FAKE_GLOBALS` | ثابت |
| `تيبينج_يكستينسيونس_فورمات_فورواردريف` | `typing_extensions.Format.FORWARDREF` | ثابت |
| `تيبينج_يكستينسيونس_فورمات_نص` | `typing_extensions.Format.STRING` | ثابت |
