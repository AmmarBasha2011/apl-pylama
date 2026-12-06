"""مولّد تلقائياً — مكتبة pylama لـ APL.

مكتبة pylama للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pylama، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYLAMA_FUNCS = {
    "بيلاما_إعداد_بارس_خيارات": "pylama.config.parse_options",
    "بيلاما_إعداد_بارس_لينتيرس": "pylama.config.parse_linters",
    "بيلاما_إعداد_بروسيس_قيمة": "pylama.config.process_value",
    "بيلاما_إعداد_بريبار_سورتير": "pylama.config.prepare_sorter",
    "بيلاما_إعداد_تومل_ناميسباك": "pylama.config_toml.Namespace",
    "بيلاما_إعداد_تومل_ناميسباك_بارس": "pylama.config_toml.Namespace.parse",
    "بيلاما_إعداد_جلب_إعداد": "pylama.config.get_config",
    "بيلاما_إعداد_جلب_إعداد_تومل": "pylama.config.get_config_toml",
    "بيلاما_إعداد_جلب_إعداد_يني": "pylama.config.get_config_ini",
    "بيلاما_إعداد_جلب_افتراضي_إعداد_ملف": "pylama.config.get_default_config_file",
    "بيلاما_إعداد_سيتوب_بارسير": "pylama.config.setup_parser",
    "بيلاما_إعداد_سيتوب_لوجير": "pylama.config.setup_logger",
    "بيلاما_إعداد_فيكس_باثنام_سيب": "pylama.config.fix_pathname_sep",
    "بيلاما_إعداد_قسّم_كسب_نص": "pylama.config.split_csp_str",
    "بيلاما_بيتيست_بيتيست_ادوبتيون": "pylama.pytest.pytest_addoption",
    "بيلاما_بيتيست_بيتيست_حمّل_ينيتيال_كونفتيستس": "pylama.pytest.pytest_load_initial_conftests",
    "بيلاما_بيتيست_بيتيست_سيسيونستارت": "pylama.pytest.pytest_sessionstart",
    "بيلاما_بيتيست_بيتيست_سيسيونفينيش": "pylama.pytest.pytest_sessionfinish",
    "بيلاما_بيتيست_بيتيست_كوليكت_ملف": "pylama.pytest.pytest_collect_file",
    "بيلاما_بيتيست_بيلاما_خطأ": "pylama.pytest.PylamaError",
    "بيلاما_بيتيست_بيلاما_عنصر": "pylama.pytest.PylamaItem",
    "بيلاما_بيتيست_بيلاما_عنصر_رونتيست": "pylama.pytest.PylamaItem.runtest",
    "بيلاما_بيتيست_بيلاما_عنصر_ريبر_فيلور": "pylama.pytest.PylamaItem.repr_failure",
    "بيلاما_بيتيست_بيلاما_عنصر_سيتوب": "pylama.pytest.PylamaItem.setup",
    "بيلاما_بيتيست_بيلاما_ملف": "pylama.pytest.PylamaFile",
    "بيلاما_بيتيست_بيلاما_ملف_كوليكت": "pylama.pytest.PylamaFile.collect",
    "بيلاما_بيتيست_تشيك_ملف": "pylama.pytest.check_file",
    "بيلاما_تشيك_اسينك_تشيك_اسينك": "pylama.check_async.check_async",
    "بيلاما_تشيك_اسينك_وركير": "pylama.check_async.worker",
    "بيلاما_كور_شغّل": "pylama.core.run",
    "بيلاما_كونتيكست_شغّل_كونتيكست": "pylama.context.RunContext",
    "بيلاما_كونتيكست_شغّل_كونتيكست_بوش": "pylama.context.RunContext.push",
    "بيلاما_كونتيكست_شغّل_كونتيكست_جلب_بارامس": "pylama.context.RunContext.get_params",
    "بيلاما_كونتيكست_شغّل_كونتيكست_جلب_صفّي": "pylama.context.RunContext.get_filter",
    "بيلاما_كونتيكست_شغّل_كونتيكست_حدّث_بارامس": "pylama.context.RunContext.update_params",
    "بيلاما_ليبس_ينيراما_INI_سكانير": "pylama.libs.inirama.INIScanner",
    "بيلاما_ليبس_ينيراما_INI_سكانير_بر_سكان": "pylama.libs.inirama.INIScanner.pre_scan",
    "بيلاما_ليبس_ينيراما_سكانير": "pylama.libs.inirama.Scanner",
    "بيلاما_ليبس_ينيراما_سكانير_بر_سكان": "pylama.libs.inirama.Scanner.pre_scan",
    "بيلاما_ليبس_ينيراما_سكانير_ريسيت": "pylama.libs.inirama.Scanner.reset",
    "بيلاما_ليبس_ينيراما_سكانير_سكان": "pylama.libs.inirama.Scanner.scan",
    "بيلاما_ليبس_ينيراما_سيكتيون": "pylama.libs.inirama.Section",
    "بيلاما_ليبس_ينيراما_ناميسباك": "pylama.libs.inirama.Namespace",
    "بيلاما_ليبس_ينيراما_ناميسباك_اقرأ": "pylama.libs.inirama.Namespace.read",
    "بيلاما_ليبس_ينيراما_ناميسباك_اكتب": "pylama.libs.inirama.Namespace.write",
    "بيلاما_ليبس_ينيراما_ناميسباك_بارس": "pylama.libs.inirama.Namespace.parse",
    "بيلاما_ليبس_ينيراما_ينتيربولاتيون_سيكتيون": "pylama.libs.inirama.InterpolationSection",
    "بيلاما_ليبس_ينيراما_ينتيربولاتيون_سيكتيون_جلب": "pylama.libs.inirama.InterpolationSection.get",
    "بيلاما_ليبس_ينيراما_ينتيربولاتيون_سيكتيون_عناصر": "pylama.libs.inirama.InterpolationSection.items",
    "بيلاما_ليبس_ينيراما_ينتيربولاتيون_سيكتيون_يتيريتيمس": "pylama.libs.inirama.InterpolationSection.iteritems",
    "بيلاما_ليبس_ينيراما_ينتيربولاتيون_ناميسباك": "pylama.libs.inirama.InterpolationNamespace",
    "بيلاما_لينت_بيلاما_بيدوكستيل_لينتير": "pylama.lint.pylama_pydocstyle.Linter",
    "بيلاما_لينت_بيلاما_بيدوكستيل_لينتير_أضف_ارجس": "pylama.lint.pylama_pydocstyle.Linter.add_args",
    "بيلاما_لينت_بيلاما_بيدوكستيل_لينتير_شغّل_تشيك": "pylama.lint.pylama_pydocstyle.Linter.run_check",
    "بيلاما_لينت_بيلاما_بيفلاكيس_لينتير": "pylama.lint.pylama_pyflakes.Linter",
    "بيلاما_لينت_بيلاما_بيفلاكيس_لينتير_شغّل_تشيك": "pylama.lint.pylama_pyflakes.Linter.run_check",
    "بيلاما_لينت_بيلاما_بيكوديستيل_لينتير": "pylama.lint.pylama_pycodestyle.Linter",
    "بيلاما_لينت_بيلاما_بيكوديستيل_لينتير_شغّل_تشيك": "pylama.lint.pylama_pycodestyle.Linter.run_check",
    "بيلاما_لينت_بيلاما_مكاب_لينتير": "pylama.lint.pylama_mccabe.Linter",
    "بيلاما_لينت_بيلاما_مكاب_لينتير_أضف_ارجس": "pylama.lint.pylama_mccabe.Linter.add_args",
    "بيلاما_لينت_بيلاما_مكاب_لينتير_شغّل_تشيك": "pylama.lint.pylama_mccabe.Linter.run_check",
    "بيلاما_لينت_بيلاما_ميبي_لينتير": "pylama.lint.pylama_mypy.Linter",
    "بيلاما_لينت_بيلاما_ميبي_لينتير_شغّل_تشيك": "pylama.lint.pylama_mypy.Linter.run_check",
    "بيلاما_لينت_لينتير": "pylama.lint.Linter",
    "بيلاما_لينت_لينتير_V_2": "pylama.lint.LinterV2",
    "بيلاما_لينت_لينتير_V_2_شغّل_تشيك": "pylama.lint.LinterV2.run_check",
    "بيلاما_لينت_لينتير_أضف_ارجس": "pylama.lint.Linter.add_args",
    "بيلاما_لينت_لينتير_شغّل": "pylama.lint.Linter.run",
    "بيلاما_لينت_لينتير_ميتا": "pylama.lint.LinterMeta",
    "بيلاما_مين_تشيك_باثس": "pylama.main.check_paths",
    "بيلاما_مين_تشيك_مسار": "pylama.main.check_path",
    "بيلاما_مين_ديسبلي_يرورس": "pylama.main.display_errors",
    "بيلاما_مين_شيل": "pylama.main.shell",
    "بيلاما_هوك_جيت_هوك": "pylama.hook.git_hook",
    "بيلاما_هوك_شغّل": "pylama.hook.run",
    "بيلاما_هوك_هج_هوك": "pylama.hook.hg_hook",
    "بيلاما_هوك_ينستال_جيت": "pylama.hook.install_git",
    "بيلاما_هوك_ينستال_هج": "pylama.hook.install_hg",
    "بيلاما_هوك_ينستال_هوك": "pylama.hook.install_hook",
    "بيلاما_وتيلس_اقرأ": "pylama.utils.read",
    "بيلاما_وتيلس_اقرأ_ستدين": "pylama.utils.read_stdin",
    "بيلاما_وتيلس_جلب_أسطر": "pylama.utils.get_lines",
    "بيلاما_يرورس_احذف_دوبليكاتيس": "pylama.errors.remove_duplicates",
    "بيلاما_يرورس_افتراضي_سورتير": "pylama.errors.default_sorter",
    "بيلاما_يرورس_خطأ": "pylama.errors.Error",
    "بيلاما_يرورس_خطأ_إلى_قاموس": "pylama.errors.Error.to_dict",
    "بيلاما_يرورس_خطأ_فورمات": "pylama.errors.Error.format",
}

PYLAMA_CONSTS = {
    "بيلاما_إعداد_افتراضي_سيكتيون": "pylama.config.DEFAULT_SECTION",
    "بيلاما_بيتيست_افتراضي_فورمات": "pylama.pytest.DEFAULT_FORMAT",
    "بيلاما_بيتيست_هيستكي": "pylama.pytest.HISTKEY",
    "بيلاما_تشيك_اسينك_CPU_COUNT": "pylama.check_async.CPU_COUNT",
    "بيلاما_لينت_TYPE_تشيكينج": "pylama.lint.TYPE_CHECKING",
    "بيلاما_مين_افتراضي_فورمات": "pylama.main.DEFAULT_FORMAT",
    "بيلاما_هوك_PIPE": "pylama.hook.PIPE",
}

IMPORT_MODULES = ['pylama', 'pylama.check_async', 'pylama.config', 'pylama.config_toml', 'pylama.context', 'pylama.core', 'pylama.errors', 'pylama.hook', 'pylama.libs.inirama', 'pylama.lint', 'pylama.lint.pylama_mccabe', 'pylama.lint.pylama_mypy', 'pylama.lint.pylama_pycodestyle', 'pylama.lint.pylama_pydocstyle', 'pylama.lint.pylama_pyflakes', 'pylama.main', 'pylama.pytest', 'pylama.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pylama)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYLAMA_HELP = [
    "# pylama - مكتبة pylama للغة APL",
]

_PYLAMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pylama_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYLAMA_CONSTS:
        return PYLAMA_CONSTS[word]
    if word in PYLAMA_FUNCS:
        return PYLAMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYLAMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYLAMA_TOKEN.sub(_pylama_replace, text)
