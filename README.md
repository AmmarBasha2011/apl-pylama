Last updated: 2026-12-06

# مكتبة pylama للغة APL

مكتبة pylama للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pylama`.

## التثبيت

```
عمار مكتبة تحميل pylama
```

أو من داخل مشروعك:

```apl
استورد pylama
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pylama`، فلازم تكون متسطبة:

```
pip install pylama
```

## الكلمات اللي بتضيفها

**94 عنصراً عربياً** (الدوال: 87، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيلاما_إعداد_بارس_خيارات` | `pylama.config.parse_options` | دالة |
| `بيلاما_إعداد_بارس_لينتيرس` | `pylama.config.parse_linters` | دالة |
| `بيلاما_إعداد_بروسيس_قيمة` | `pylama.config.process_value` | دالة |
| `بيلاما_إعداد_بريبار_سورتير` | `pylama.config.prepare_sorter` | دالة |
| `بيلاما_إعداد_تومل_ناميسباك` | `pylama.config_toml.Namespace` | دالة |
| `بيلاما_إعداد_تومل_ناميسباك_بارس` | `pylama.config_toml.Namespace.parse` | دالة |
| `بيلاما_إعداد_جلب_إعداد` | `pylama.config.get_config` | دالة |
| `بيلاما_إعداد_جلب_إعداد_تومل` | `pylama.config.get_config_toml` | دالة |
| `بيلاما_إعداد_جلب_إعداد_يني` | `pylama.config.get_config_ini` | دالة |
| `بيلاما_إعداد_جلب_افتراضي_إعداد_ملف` | `pylama.config.get_default_config_file` | دالة |
| `بيلاما_إعداد_سيتوب_بارسير` | `pylama.config.setup_parser` | دالة |
| `بيلاما_إعداد_سيتوب_لوجير` | `pylama.config.setup_logger` | دالة |
| `بيلاما_إعداد_فيكس_باثنام_سيب` | `pylama.config.fix_pathname_sep` | دالة |
| `بيلاما_إعداد_قسّم_كسب_نص` | `pylama.config.split_csp_str` | دالة |
| `بيلاما_بيتيست_بيتيست_ادوبتيون` | `pylama.pytest.pytest_addoption` | دالة |
| `بيلاما_بيتيست_بيتيست_حمّل_ينيتيال_كونفتيستس` | `pylama.pytest.pytest_load_initial_conftests` | دالة |
| `بيلاما_بيتيست_بيتيست_سيسيونستارت` | `pylama.pytest.pytest_sessionstart` | دالة |
| `بيلاما_بيتيست_بيتيست_سيسيونفينيش` | `pylama.pytest.pytest_sessionfinish` | دالة |
| `بيلاما_بيتيست_بيتيست_كوليكت_ملف` | `pylama.pytest.pytest_collect_file` | دالة |
| `بيلاما_بيتيست_بيلاما_خطأ` | `pylama.pytest.PylamaError` | دالة |
| `بيلاما_بيتيست_بيلاما_عنصر` | `pylama.pytest.PylamaItem` | دالة |
| `بيلاما_بيتيست_بيلاما_عنصر_رونتيست` | `pylama.pytest.PylamaItem.runtest` | دالة |
| `بيلاما_بيتيست_بيلاما_عنصر_ريبر_فيلور` | `pylama.pytest.PylamaItem.repr_failure` | دالة |
| `بيلاما_بيتيست_بيلاما_عنصر_سيتوب` | `pylama.pytest.PylamaItem.setup` | دالة |
| `بيلاما_بيتيست_بيلاما_ملف` | `pylama.pytest.PylamaFile` | دالة |
| `بيلاما_بيتيست_بيلاما_ملف_كوليكت` | `pylama.pytest.PylamaFile.collect` | دالة |
| `بيلاما_بيتيست_تشيك_ملف` | `pylama.pytest.check_file` | دالة |
| `بيلاما_تشيك_اسينك_تشيك_اسينك` | `pylama.check_async.check_async` | دالة |
| `بيلاما_تشيك_اسينك_وركير` | `pylama.check_async.worker` | دالة |
| `بيلاما_كور_شغّل` | `pylama.core.run` | دالة |
| `بيلاما_كونتيكست_شغّل_كونتيكست` | `pylama.context.RunContext` | دالة |
| `بيلاما_كونتيكست_شغّل_كونتيكست_بوش` | `pylama.context.RunContext.push` | دالة |
| `بيلاما_كونتيكست_شغّل_كونتيكست_جلب_بارامس` | `pylama.context.RunContext.get_params` | دالة |
| `بيلاما_كونتيكست_شغّل_كونتيكست_جلب_صفّي` | `pylama.context.RunContext.get_filter` | دالة |
| `بيلاما_كونتيكست_شغّل_كونتيكست_حدّث_بارامس` | `pylama.context.RunContext.update_params` | دالة |
| `بيلاما_ليبس_ينيراما_INI_سكانير` | `pylama.libs.inirama.INIScanner` | دالة |
| `بيلاما_ليبس_ينيراما_INI_سكانير_بر_سكان` | `pylama.libs.inirama.INIScanner.pre_scan` | دالة |
| `بيلاما_ليبس_ينيراما_سكانير` | `pylama.libs.inirama.Scanner` | دالة |
| `بيلاما_ليبس_ينيراما_سكانير_بر_سكان` | `pylama.libs.inirama.Scanner.pre_scan` | دالة |
| `بيلاما_ليبس_ينيراما_سكانير_ريسيت` | `pylama.libs.inirama.Scanner.reset` | دالة |
| `بيلاما_ليبس_ينيراما_سكانير_سكان` | `pylama.libs.inirama.Scanner.scan` | دالة |
| `بيلاما_ليبس_ينيراما_سيكتيون` | `pylama.libs.inirama.Section` | دالة |
| `بيلاما_ليبس_ينيراما_ناميسباك` | `pylama.libs.inirama.Namespace` | دالة |
| `بيلاما_ليبس_ينيراما_ناميسباك_اقرأ` | `pylama.libs.inirama.Namespace.read` | دالة |
| `بيلاما_ليبس_ينيراما_ناميسباك_اكتب` | `pylama.libs.inirama.Namespace.write` | دالة |
| `بيلاما_ليبس_ينيراما_ناميسباك_بارس` | `pylama.libs.inirama.Namespace.parse` | دالة |
| `بيلاما_ليبس_ينيراما_ينتيربولاتيون_سيكتيون` | `pylama.libs.inirama.InterpolationSection` | دالة |
| `بيلاما_ليبس_ينيراما_ينتيربولاتيون_سيكتيون_جلب` | `pylama.libs.inirama.InterpolationSection.get` | دالة |
| `بيلاما_ليبس_ينيراما_ينتيربولاتيون_سيكتيون_عناصر` | `pylama.libs.inirama.InterpolationSection.items` | دالة |
| `بيلاما_ليبس_ينيراما_ينتيربولاتيون_سيكتيون_يتيريتيمس` | `pylama.libs.inirama.InterpolationSection.iteritems` | دالة |
| `بيلاما_ليبس_ينيراما_ينتيربولاتيون_ناميسباك` | `pylama.libs.inirama.InterpolationNamespace` | دالة |
| `بيلاما_لينت_بيلاما_بيدوكستيل_لينتير` | `pylama.lint.pylama_pydocstyle.Linter` | دالة |
| `بيلاما_لينت_بيلاما_بيدوكستيل_لينتير_أضف_ارجس` | `pylama.lint.pylama_pydocstyle.Linter.add_args` | دالة |
| `بيلاما_لينت_بيلاما_بيدوكستيل_لينتير_شغّل_تشيك` | `pylama.lint.pylama_pydocstyle.Linter.run_check` | دالة |
| `بيلاما_لينت_بيلاما_بيفلاكيس_لينتير` | `pylama.lint.pylama_pyflakes.Linter` | دالة |
| `بيلاما_لينت_بيلاما_بيفلاكيس_لينتير_شغّل_تشيك` | `pylama.lint.pylama_pyflakes.Linter.run_check` | دالة |
| `بيلاما_لينت_بيلاما_بيكوديستيل_لينتير` | `pylama.lint.pylama_pycodestyle.Linter` | دالة |
| `بيلاما_لينت_بيلاما_بيكوديستيل_لينتير_شغّل_تشيك` | `pylama.lint.pylama_pycodestyle.Linter.run_check` | دالة |
| `بيلاما_لينت_بيلاما_مكاب_لينتير` | `pylama.lint.pylama_mccabe.Linter` | دالة |
| `بيلاما_لينت_بيلاما_مكاب_لينتير_أضف_ارجس` | `pylama.lint.pylama_mccabe.Linter.add_args` | دالة |
| `بيلاما_لينت_بيلاما_مكاب_لينتير_شغّل_تشيك` | `pylama.lint.pylama_mccabe.Linter.run_check` | دالة |
| `بيلاما_لينت_بيلاما_ميبي_لينتير` | `pylama.lint.pylama_mypy.Linter` | دالة |
| `بيلاما_لينت_بيلاما_ميبي_لينتير_شغّل_تشيك` | `pylama.lint.pylama_mypy.Linter.run_check` | دالة |
| `بيلاما_لينت_لينتير` | `pylama.lint.Linter` | دالة |
| `بيلاما_لينت_لينتير_V_2` | `pylama.lint.LinterV2` | دالة |
| `بيلاما_لينت_لينتير_V_2_شغّل_تشيك` | `pylama.lint.LinterV2.run_check` | دالة |
| `بيلاما_لينت_لينتير_أضف_ارجس` | `pylama.lint.Linter.add_args` | دالة |
| `بيلاما_لينت_لينتير_شغّل` | `pylama.lint.Linter.run` | دالة |
| `بيلاما_لينت_لينتير_ميتا` | `pylama.lint.LinterMeta` | دالة |
| `بيلاما_مين_تشيك_باثس` | `pylama.main.check_paths` | دالة |
| `بيلاما_مين_تشيك_مسار` | `pylama.main.check_path` | دالة |
| `بيلاما_مين_ديسبلي_يرورس` | `pylama.main.display_errors` | دالة |
| `بيلاما_مين_شيل` | `pylama.main.shell` | دالة |
| `بيلاما_هوك_جيت_هوك` | `pylama.hook.git_hook` | دالة |
| `بيلاما_هوك_شغّل` | `pylama.hook.run` | دالة |
| `بيلاما_هوك_هج_هوك` | `pylama.hook.hg_hook` | دالة |
| `بيلاما_هوك_ينستال_جيت` | `pylama.hook.install_git` | دالة |
| `بيلاما_هوك_ينستال_هج` | `pylama.hook.install_hg` | دالة |
| `بيلاما_هوك_ينستال_هوك` | `pylama.hook.install_hook` | دالة |
| `بيلاما_وتيلس_اقرأ` | `pylama.utils.read` | دالة |
| `بيلاما_وتيلس_اقرأ_ستدين` | `pylama.utils.read_stdin` | دالة |
| `بيلاما_وتيلس_جلب_أسطر` | `pylama.utils.get_lines` | دالة |
| `بيلاما_يرورس_احذف_دوبليكاتيس` | `pylama.errors.remove_duplicates` | دالة |
| `بيلاما_يرورس_افتراضي_سورتير` | `pylama.errors.default_sorter` | دالة |
| `بيلاما_يرورس_خطأ` | `pylama.errors.Error` | دالة |
| `بيلاما_يرورس_خطأ_إلى_قاموس` | `pylama.errors.Error.to_dict` | دالة |
| `بيلاما_يرورس_خطأ_فورمات` | `pylama.errors.Error.format` | دالة |
| `بيلاما_إعداد_افتراضي_سيكتيون` | `pylama.config.DEFAULT_SECTION` | ثابت |
| `بيلاما_بيتيست_افتراضي_فورمات` | `pylama.pytest.DEFAULT_FORMAT` | ثابت |
| `بيلاما_بيتيست_هيستكي` | `pylama.pytest.HISTKEY` | ثابت |
| `بيلاما_تشيك_اسينك_CPU_COUNT` | `pylama.check_async.CPU_COUNT` | ثابت |
| `بيلاما_لينت_TYPE_تشيكينج` | `pylama.lint.TYPE_CHECKING` | ثابت |
| `بيلاما_مين_افتراضي_فورمات` | `pylama.main.DEFAULT_FORMAT` | ثابت |
| `بيلاما_هوك_PIPE` | `pylama.hook.PIPE` | ثابت |
