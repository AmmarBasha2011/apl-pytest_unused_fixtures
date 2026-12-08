"""مولّد تلقائياً — مكتبة pytest_unused_fixtures لـ APL.

مكتبة pytest_unused_fixtures للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_unused_fixtures، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_UNUSED_FIXTURES_FUNCS = {
    "بيتيست_ونوسيد_فيكستوريس_بلوجين_بيتيست_ونوسيد_فيكستوريس_بلوجين": "pytest_unused_fixtures.plugin.PytestUnusedFixturesPlugin",
    "بيتيست_ونوسيد_فيكستوريس_بلوجين_بيتيست_ونوسيد_فيكستوريس_بلوجين_بيتيست_تيرمينال_سوماري": "pytest_unused_fixtures.plugin.PytestUnusedFixturesPlugin.pytest_terminal_summary",
    "بيتيست_ونوسيد_فيكستوريس_بلوجين_بيتيست_ونوسيد_فيكستوريس_بلوجين_بيتيست_رونتيستلوب": "pytest_unused_fixtures.plugin.PytestUnusedFixturesPlugin.pytest_runtestloop",
    "بيتيست_ونوسيد_فيكستوريس_بلوجين_بيتيست_ونوسيد_فيكستوريس_بلوجين_بيتيست_سيسيونفينيش": "pytest_unused_fixtures.plugin.PytestUnusedFixturesPlugin.pytest_sessionfinish",
    "بيتيست_ونوسيد_فيكستوريس_بلوجين_بيتيست_ونوسيد_فيكستوريس_بلوجين_بيتيست_فيكستور_سيتوب": "pytest_unused_fixtures.plugin.PytestUnusedFixturesPlugin.pytest_fixture_setup",
    "بيتيست_ونوسيد_فيكستوريس_بلوجين_بيتيست_ونوسيد_فيكستوريس_بلوجين_بيتيست_كوليكتيون_فينيش": "pytest_unused_fixtures.plugin.PytestUnusedFixturesPlugin.pytest_collection_finish",
    "بيتيست_ونوسيد_فيكستوريس_بلوجين_بيتيست_ونوسيد_فيكستوريس_بلوجين_جلب_فيكستور_معلومات": "pytest_unused_fixtures.plugin.PytestUnusedFixturesPlugin.get_fixture_info",
    "بيتيست_ونوسيد_فيكستوريس_بلوجين_فيكستور_معلومات": "pytest_unused_fixtures.plugin.FixtureInfo",
    "بيتيست_ونوسيد_فيكستوريس_خيارات_بيتيست_ادوبتيون": "pytest_unused_fixtures.options.pytest_addoption",
    "بيتيست_ونوسيد_فيكستوريس_خيارات_بيتيست_كونفيجور": "pytest_unused_fixtures.options.pytest_configure",
    "بيتيست_ونوسيد_فيكستوريس_ديكوراتورس_يجنور_ونوسيد_فيكستور": "pytest_unused_fixtures.decorators.ignore_unused_fixture",
    "بيتيست_ونوسيد_فيكستوريس_كسديست_بيتيست_ونوسيد_فيكستوريس_بلوجين_كسديست": "pytest_unused_fixtures.xdist.PytestUnusedFixturesPluginXdist",
    "بيتيست_ونوسيد_فيكستوريس_كسديست_بيتيست_ونوسيد_فيكستوريس_بلوجين_كسديست_بيتيست_تيستنوديدون": "pytest_unused_fixtures.xdist.PytestUnusedFixturesPluginXdist.pytest_testnodedown",
    "بيتيست_ونوسيد_فيكستوريس_كسديست_بيتيست_ونوسيد_فيكستوريس_بلوجين_كسديست_بيتيست_سيسيونفينيش": "pytest_unused_fixtures.xdist.PytestUnusedFixturesPluginXdist.pytest_sessionfinish",
}

PYTEST_UNUSED_FIXTURES_CONSTS = {
    "بيتيست_ونوسيد_فيكستوريس_بلوجين_TYPE_تشيكينج": "pytest_unused_fixtures.plugin.TYPE_CHECKING",
    "بيتيست_ونوسيد_فيكستوريس_بلوجين_يجنور_ATTR_NAME": "pytest_unused_fixtures.plugin.IGNORE_ATTR_NAME",
    "بيتيست_ونوسيد_فيكستوريس_خيارات_TYPE_تشيكينج": "pytest_unused_fixtures.options.TYPE_CHECKING",
    "بيتيست_ونوسيد_فيكستوريس_ديكوراتورس_TYPE_تشيكينج": "pytest_unused_fixtures.decorators.TYPE_CHECKING",
    "بيتيست_ونوسيد_فيكستوريس_ديكوراتورس_يجنور_ATTR_NAME": "pytest_unused_fixtures.decorators.IGNORE_ATTR_NAME",
    "بيتيست_ونوسيد_فيكستوريس_كسديست_TYPE_تشيكينج": "pytest_unused_fixtures.xdist.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_unused_fixtures', 'pytest_unused_fixtures.decorators', 'pytest_unused_fixtures.options', 'pytest_unused_fixtures.plugin', 'pytest_unused_fixtures.xdist']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_unused_fixtures)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_UNUSED_FIXTURES_HELP = [
    "# pytest_unused_fixtures - مكتبة pytest_unused_fixtures للغة APL",
]

_PYTEST_UNUSED_FIXTURES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_unused_fixtures_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_UNUSED_FIXTURES_CONSTS:
        return PYTEST_UNUSED_FIXTURES_CONSTS[word]
    if word in PYTEST_UNUSED_FIXTURES_FUNCS:
        return PYTEST_UNUSED_FIXTURES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_UNUSED_FIXTURES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_UNUSED_FIXTURES_TOKEN.sub(_pytest_unused_fixtures_replace, text)
