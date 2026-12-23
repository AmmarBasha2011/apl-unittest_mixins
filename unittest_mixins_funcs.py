"""مولّد تلقائياً — مكتبة unittest_mixins لـ APL.

مكتبة unittest_mixins للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية unittest_mixins، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNITTEST_MIXINS_FUNCS = {
    "مكتبة_ميكسينس_تشانج_دير": "unittest_mixins.mixins.change_dir",
    "مكتبة_ميكسينس_تيمب_دير_ميكسين": "unittest_mixins.mixins.TempDirMixin",
    "مكتبة_ميكسينس_تيمب_دير_ميكسين_تشدير": "unittest_mixins.mixins.TempDirMixin.chdir",
    "مكتبة_ميكسينس_تيمب_دير_ميكسين_سكيب_تيست": "unittest_mixins.mixins.TempDirMixin.skipTest",
    "مكتبة_ميكسينس_تيمب_دير_ميكسين_ضبط_وب": "unittest_mixins.mixins.TempDirMixin.setUp",
    "مكتبة_ميكسينس_تيمب_دير_ميكسين_ماك_ملف": "unittest_mixins.mixins.TempDirMixin.make_file",
    "مكتبة_ميكسينس_ديليد_اسيرتيون_ميكسين": "unittest_mixins.mixins.DelayedAssertionMixin",
    "مكتبة_ميكسينس_ديليد_اسيرتيون_ميكسين_ديليد_اسيرتيونس": "unittest_mixins.mixins.DelayedAssertionMixin.delayed_assertions",
    "مكتبة_ميكسينس_سافيد_سيس_مسار": "unittest_mixins.mixins.saved_sys_path",
    "مكتبة_ميكسينس_ستد_تدفق_كابتورينج_ميكسين": "unittest_mixins.mixins.StdStreamCapturingMixin",
    "مكتبة_ميكسينس_ستد_تدفق_كابتورينج_ميكسين_ستداوت": "unittest_mixins.mixins.StdStreamCapturingMixin.stdout",
    "مكتبة_ميكسينس_ستد_تدفق_كابتورينج_ميكسين_ستدير": "unittest_mixins.mixins.StdStreamCapturingMixin.stderr",
    "مكتبة_ميكسينس_ستد_تدفق_كابتورينج_ميكسين_ضبط_وب": "unittest_mixins.mixins.StdStreamCapturingMixin.setUp",
    "مكتبة_ميكسينس_سيتوب_ويث_كونتيكست_ماناجير": "unittest_mixins.mixins.setup_with_context_manager",
    "مكتبة_ميكسينس_سيس_مسار_اوار_ميكسين": "unittest_mixins.mixins.SysPathAwareMixin",
    "مكتبة_ميكسينس_سيس_مسار_اوار_ميكسين_ضبط_وب": "unittest_mixins.mixins.SysPathAwareMixin.setUp",
    "مكتبة_ميكسينس_ماك_ملف": "unittest_mixins.mixins.make_file",
    "مكتبة_ميكسينس_مودول_اوار_ميكسين": "unittest_mixins.mixins.ModuleAwareMixin",
    "مكتبة_ميكسينس_مودول_اوار_ميكسين_ضبط_وب": "unittest_mixins.mixins.ModuleAwareMixin.setUp",
    "مكتبة_ميكسينس_مودول_اوار_ميكسين_كلينوب_مودوليس": "unittest_mixins.mixins.ModuleAwareMixin.cleanup_modules",
    "مكتبة_ميكسينس_مودول_كلينير": "unittest_mixins.mixins.ModuleCleaner",
    "مكتبة_ميكسينس_مودول_كلينير_كلينوب_مودوليس": "unittest_mixins.mixins.ModuleCleaner.cleanup_modules",
    "مكتبة_ميكسينس_ينفيرونمينت_اوار_ميكسين": "unittest_mixins.mixins.EnvironmentAwareMixin",
    "مكتبة_ميكسينس_ينفيرونمينت_اوار_ميكسين_ديل_ينفيرون": "unittest_mixins.mixins.EnvironmentAwareMixin.del_environ",
    "مكتبة_ميكسينس_ينفيرونمينت_اوار_ميكسين_ضبط_وب": "unittest_mixins.mixins.EnvironmentAwareMixin.setUp",
    "مكتبة_ميكسينس_ينفيرونمينت_اوار_ميكسين_ضبط_ينفيرون": "unittest_mixins.mixins.EnvironmentAwareMixin.set_environ",
}

UNITTEST_MIXINS_CONSTS = {
}

IMPORT_MODULES = ['unittest_mixins', 'unittest_mixins.mixins']
IMPORT_CHECK = r"(?<![\w.])(?:unittest_mixins)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNITTEST_MIXINS_HELP = [
    "# unittest_mixins - مكتبة unittest_mixins للغة APL",
]

_UNITTEST_MIXINS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unittest_mixins_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNITTEST_MIXINS_CONSTS:
        return UNITTEST_MIXINS_CONSTS[word]
    if word in UNITTEST_MIXINS_FUNCS:
        return UNITTEST_MIXINS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNITTEST_MIXINS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNITTEST_MIXINS_TOKEN.sub(_unittest_mixins_replace, text)
