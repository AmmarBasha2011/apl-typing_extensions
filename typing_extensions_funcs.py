"""مولّد تلقائياً — مكتبة typing_extensions لـ APL.

مكتبة typing_extensions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية typing_extensions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TYPING_EXTENSIONS_FUNCS = {
    "تيبينج_يكستينسيونس_بارام_سبيك": "typing_extensions.ParamSpec",
    "تيبينج_يكستينسيونس_بروتوكول": "typing_extensions.Protocol",
    "تيبينج_يكستينسيونس_بوفير": "typing_extensions.Buffer",
    "تيبينج_يكستينسيونس_جلب_انوتاتيونس": "typing_extensions.get_annotations",
    "تيبينج_يكستينسيونس_جلب_بروتوكول_ميمبيرس": "typing_extensions.get_protocol_members",
    "تيبينج_يكستينسيونس_جلب_نوع_هينتس": "typing_extensions.get_type_hints",
    "تيبينج_يكستينسيونس_جلب_وريجينال_باسيس": "typing_extensions.get_original_bases",
    "تيبينج_يكستينسيونس_داتاكلاس_ترانسفورم": "typing_extensions.dataclass_transform",
    "تيبينج_يكستينسيونس_دوك": "typing_extensions.Doc",
    "تيبينج_يكستينسيونس_ديبريكاتيد": "typing_extensions.deprecated",
    "تيبينج_يكستينسيونس_ديسجوينت_أساس": "typing_extensions.disjoint_base",
    "تيبينج_يكستينسيونس_رونتيم_تشيكابل": "typing_extensions.runtime_checkable",
    "تيبينج_يكستينسيونس_ريدير": "typing_extensions.Reader",
    "تيبينج_يكستينسيونس_ريدير_اقرأ": "typing_extensions.Reader.read",
    "تيبينج_يكستينسيونس_سوبورتس_ابس": "typing_extensions.SupportsAbs",
    "تيبينج_يكستينسيونس_سوبورتس_بايتات": "typing_extensions.SupportsBytes",
    "تيبينج_يكستينسيونس_سوبورتس_راوند": "typing_extensions.SupportsRound",
    "تيبينج_يكستينسيونس_سوبورتس_صحيح": "typing_extensions.SupportsInt",
    "تيبينج_يكستينسيونس_سوبورتس_عشري": "typing_extensions.SupportsFloat",
    "تيبينج_يكستينسيونس_سوبورتس_فهرس": "typing_extensions.SupportsIndex",
    "تيبينج_يكستينسيونس_سوبورتس_كومبليكس": "typing_extensions.SupportsComplex",
    "تيبينج_يكستينسيونس_سينتينيل": "typing_extensions.sentinel",
    "تيبينج_يكستينسيونس_صحيح_فار": "typing_extensions.IntVar",
    "تيبينج_يكستينسيونس_فورمات": "typing_extensions.Format",
    "تيبينج_يكستينسيونس_ناميد_صف": "typing_extensions.NamedTuple",
    "تيبينج_يكستينسيونس_نوع_الياس_نوع": "typing_extensions.TypeAliasType",
    "تيبينج_يكستينسيونس_نوع_ريبر": "typing_extensions.type_repr",
    "تيبينج_يكستينسيونس_نوع_فار": "typing_extensions.TypeVar",
    "تيبينج_يكستينسيونس_نوع_فار_صف": "typing_extensions.TypeVarTuple",
    "تيبينج_يكستينسيونس_هل_بروتوكول": "typing_extensions.is_protocol",
    "تيبينج_يكستينسيونس_هل_تيبيديكت": "typing_extensions.is_typeddict",
    "تيبينج_يكستينسيونس_وريتير": "typing_extensions.Writer",
    "تيبينج_يكستينسيونس_وريتير_اكتب": "typing_extensions.Writer.write",
    "تيبينج_يكستينسيونس_وفيريد": "typing_extensions.override",
    "تيبينج_يكستينسيونس_يفالوات_فوروارد_ريف": "typing_extensions.evaluate_forward_ref",
}

TYPING_EXTENSIONS_CONSTS = {
    "تيبينج_يكستينسيونس_PEP_560": "typing_extensions.PEP_560",
    "تيبينج_يكستينسيونس_TYPE_تشيكينج": "typing_extensions.TYPE_CHECKING",
    "تيبينج_يكستينسيونس_فورمات_VALUE": "typing_extensions.Format.VALUE",
    "تيبينج_يكستينسيونس_فورمات_VALUE_WITH_FAKE_جلوبالس": "typing_extensions.Format.VALUE_WITH_FAKE_GLOBALS",
    "تيبينج_يكستينسيونس_فورمات_فورواردريف": "typing_extensions.Format.FORWARDREF",
    "تيبينج_يكستينسيونس_فورمات_نص": "typing_extensions.Format.STRING",
}

IMPORT_MODULES = ['typing_extensions']
IMPORT_CHECK = r"(?<![\w.])(?:typing_extensions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TYPING_EXTENSIONS_HELP = [
    "# typing_extensions - مكتبة typing_extensions للغة APL",
]

_TYPING_EXTENSIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _typing_extensions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TYPING_EXTENSIONS_CONSTS:
        return TYPING_EXTENSIONS_CONSTS[word]
    if word in TYPING_EXTENSIONS_FUNCS:
        return TYPING_EXTENSIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TYPING_EXTENSIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TYPING_EXTENSIONS_TOKEN.sub(_typing_extensions_replace, text)
