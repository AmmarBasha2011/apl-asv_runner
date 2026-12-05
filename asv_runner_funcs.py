"""مولّد تلقائياً — مكتبة asv_runner لـ APL.

مكتبة asv_runner للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asv_runner، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ASV_RUNNER_FUNCS = {
    "اسف_رونير_إحصاءات_بينوم_بمف": "asv_runner.statistics.binom_pmf",
    "اسف_رونير_إحصاءات_جلب_ير": "asv_runner.statistics.get_err",
    "اسف_رونير_إحصاءات_كوانتيل": "asv_runner.statistics.quantile",
    "اسف_رونير_إحصاءات_كوانتيل_سي": "asv_runner.statistics.quantile_ci",
    "اسف_رونير_إحصاءات_كومبوت_إحصاءات": "asv_runner.statistics.compute_stats",
    "اسف_رونير_إحصاءات_لابلاك_بوستيريور": "asv_runner.statistics.LaplacePosterior",
    "اسف_رونير_إحصاءات_لابلاك_بوستيريور_بدف": "asv_runner.statistics.LaplacePosterior.pdf",
    "اسف_رونير_إحصاءات_لابلاك_بوستيريور_بف": "asv_runner.statistics.LaplacePosterior.ppf",
    "اسف_رونير_إحصاءات_لابلاك_بوستيريور_كدف": "asv_runner.statistics.LaplacePosterior.cdf",
    "اسف_رونير_إحصاءات_لابلاك_بوستيريور_لوجبدف": "asv_runner.statistics.LaplacePosterior.logpdf",
    "اسف_رونير_بينتشماركس_بيكميم_بيك_ميم_بينتشمارك": "asv_runner.benchmarks.peakmem.PeakMemBenchmark",
    "اسف_رونير_بينتشماركس_بيكميم_بيك_ميم_بينتشمارك_شغّل": "asv_runner.benchmarks.peakmem.PeakMemBenchmark.run",
    "اسف_رونير_بينتشماركس_تراك_تراك_بينتشمارك": "asv_runner.benchmarks.track.TrackBenchmark",
    "اسف_رونير_بينتشماركس_تراك_تراك_بينتشمارك_شغّل": "asv_runner.benchmarks.track.TrackBenchmark.run",
    "اسف_رونير_بينتشماركس_تيميراو_تيميراو_بينتشمارك": "asv_runner.benchmarks.timeraw.TimerawBenchmark",
    "اسف_رونير_بينتشماركس_تيميراو_تيميراو_بينتشمارك_دو_بروفيل": "asv_runner.benchmarks.timeraw.TimerawBenchmark.do_profile",
    "اسف_رونير_بينتشماركس_مارك_باراميتيريز": "asv_runner.benchmarks.mark.parameterize",
    "اسف_رونير_بينتشماركس_مارك_باراميتيريز_فونك_ويث": "asv_runner.benchmarks.mark.parameterize_func_with",
    "اسف_رونير_بينتشماركس_مارك_باراميتيريز_كلاس_ويث": "asv_runner.benchmarks.mark.parameterize_class_with",
    "اسف_رونير_بينتشماركس_مارك_بينتشمارك": "asv_runner.benchmarks.mark.benchmark",
    "اسف_رونير_بينتشماركس_مارك_سكيب_بارامس_يف": "asv_runner.benchmarks.mark.skip_params_if",
    "اسف_رونير_بينتشماركس_مارك_سكيب_بينتشمارك": "asv_runner.benchmarks.mark.skip_benchmark",
    "اسف_رونير_بينتشماركس_مارك_سكيب_بينتشمارك_يف": "asv_runner.benchmarks.mark.skip_benchmark_if",
    "اسف_رونير_بينتشماركس_مارك_سكيب_فور_بارامس": "asv_runner.benchmarks.mark.skip_for_params",
    "اسف_رونير_بينتشماركس_مارك_سكيب_نوت_يمبليمينتيد": "asv_runner.benchmarks.mark.SkipNotImplemented",
    "اسف_رونير_بينتشماركس_مارك_مهلة_عند": "asv_runner.benchmarks.mark.timeout_at",
    "اسف_رونير_بينتشماركس_مارك_مهلة_فونك_عند": "asv_runner.benchmarks.mark.timeout_func_at",
    "اسف_رونير_بينتشماركس_مارك_مهلة_كلاس_عند": "asv_runner.benchmarks.mark.timeout_class_at",
    "اسف_رونير_بينتشماركس_ميم_ميم_بينتشمارك": "asv_runner.benchmarks.mem.MemBenchmark",
    "اسف_رونير_بينتشماركس_ميم_ميم_بينتشمارك_شغّل": "asv_runner.benchmarks.mem.MemBenchmark.run",
    "اسف_رونير_بينتشماركس_وقت_وقت_بينتشمارك": "asv_runner.benchmarks.time.TimeBenchmark",
    "اسف_رونير_بينتشماركس_وقت_وقت_بينتشمارك_بينتشمارك_تيمينج": "asv_runner.benchmarks.time.TimeBenchmark.benchmark_timing",
    "اسف_رونير_بينتشماركس_وقت_وقت_بينتشمارك_دو_سيتوب": "asv_runner.benchmarks.time.TimeBenchmark.do_setup",
    "اسف_رونير_بينتشماركس_وقت_وقت_بينتشمارك_شغّل": "asv_runner.benchmarks.time.TimeBenchmark.run",
    "اسف_رونير_ديسكوفيري_جلب_بينتشمارك_فروم_اسم": "asv_runner.discovery.get_benchmark_from_name",
    "اسف_رونير_ديسكوفيري_ديسك_بينتشماركس": "asv_runner.discovery.disc_benchmarks",
    "اسف_رونير_ديسكوفيري_ديسك_مودوليس": "asv_runner.discovery.disc_modules",
    "اسف_رونير_ديسكوفيري_قائمة_بينتشماركس": "asv_runner.discovery.list_benchmarks",
    "اسف_رونير_سيرفير_ريكفال": "asv_runner.server.recvall",
    "اسف_رونير_كونسول_ترونكات_يسار": "asv_runner.console.truncate_left",
    "اسف_رونير_كونسول_جلب_انسوير_افتراضي": "asv_runner.console.get_answer_default",
    "اسف_رونير_كونسول_سجل": "asv_runner.console.Log",
    "اسف_رونير_كونسول_سجل_أضف": "asv_runner.console.Log.add",
    "اسف_رونير_كونسول_سجل_أضف_باديد": "asv_runner.console.Log.add_padded",
    "اسف_رونير_كونسول_سجل_خطأ": "asv_runner.console.Log.error",
    "اسف_رونير_كونسول_سجل_دوت": "asv_runner.console.Log.dot",
    "اسف_رونير_كونسول_سجل_ديبوج": "asv_runner.console.Log.debug",
    "اسف_رونير_كونسول_سجل_ستيب": "asv_runner.console.Log.step",
    "اسف_رونير_كونسول_سجل_ضبط_ليفيل": "asv_runner.console.Log.set_level",
    "اسف_رونير_كونسول_سجل_ضبط_نيتيمس": "asv_runner.console.Log.set_nitems",
    "اسف_رونير_كونسول_سجل_فلوش": "asv_runner.console.Log.flush",
    "اسف_رونير_كونسول_سجل_معلومات": "asv_runner.console.Log.info",
    "اسف_رونير_كونسول_سجل_هل_ديبوج_ينابليد": "asv_runner.console.Log.is_debug_enabled",
    "اسف_رونير_كونسول_سجل_وارنينج": "asv_runner.console.Log.warning",
    "اسف_رونير_كونسول_سجل_ينابل": "asv_runner.console.Log.enable",
    "اسف_رونير_كونسول_سجل_يندينت": "asv_runner.console.Log.indent",
    "اسف_رونير_كونسول_كولور_برينت": "asv_runner.console.color_print",
    "اسف_رونير_كونسول_يساتي": "asv_runner.console.isatty",
    "اسف_رونير_وتيل_سيلديف": "asv_runner.util.ceildiv",
    "اسف_رونير_وتيل_هومان_عشري": "asv_runner.util.human_float",
    "اسف_رونير_وتيل_هومان_وقت": "asv_runner.util.human_time",
}

ASV_RUNNER_CONSTS = {
    "اسف_رونير_كونسول_WIN": "asv_runner.console.WIN",
}

IMPORT_MODULES = ['asv_runner', 'asv_runner.benchmarks.mark', 'asv_runner.benchmarks.mem', 'asv_runner.benchmarks.peakmem', 'asv_runner.benchmarks.time', 'asv_runner.benchmarks.timeraw', 'asv_runner.benchmarks.track', 'asv_runner.console', 'asv_runner.discovery', 'asv_runner.server', 'asv_runner.statistics', 'asv_runner.util']
IMPORT_CHECK = r"(?<![\w.])(?:asv_runner)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ASV_RUNNER_HELP = [
    "# asv_runner - مكتبة asv_runner للغة APL",
]

_ASV_RUNNER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _asv_runner_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ASV_RUNNER_CONSTS:
        return ASV_RUNNER_CONSTS[word]
    if word in ASV_RUNNER_FUNCS:
        return ASV_RUNNER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ASV_RUNNER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ASV_RUNNER_TOKEN.sub(_asv_runner_replace, text)
