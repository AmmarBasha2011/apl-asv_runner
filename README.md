# مكتبة asv_runner للغة APL

مكتبة asv_runner للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `asv_runner`.

## التثبيت

```
عمار مكتبة تحميل asv_runner
```

أو من داخل مشروعك:

```apl
استورد asv_runner
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `asv_runner`، فلازم تكون متسطبة:

```
pip install asv_runner
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 61، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسف_رونير_إحصاءات_بينوم_بمف` | `asv_runner.statistics.binom_pmf` | دالة |
| `اسف_رونير_إحصاءات_جلب_ير` | `asv_runner.statistics.get_err` | دالة |
| `اسف_رونير_إحصاءات_كوانتيل` | `asv_runner.statistics.quantile` | دالة |
| `اسف_رونير_إحصاءات_كوانتيل_سي` | `asv_runner.statistics.quantile_ci` | دالة |
| `اسف_رونير_إحصاءات_كومبوت_إحصاءات` | `asv_runner.statistics.compute_stats` | دالة |
| `اسف_رونير_إحصاءات_لابلاك_بوستيريور` | `asv_runner.statistics.LaplacePosterior` | دالة |
| `اسف_رونير_إحصاءات_لابلاك_بوستيريور_بدف` | `asv_runner.statistics.LaplacePosterior.pdf` | دالة |
| `اسف_رونير_إحصاءات_لابلاك_بوستيريور_بف` | `asv_runner.statistics.LaplacePosterior.ppf` | دالة |
| `اسف_رونير_إحصاءات_لابلاك_بوستيريور_كدف` | `asv_runner.statistics.LaplacePosterior.cdf` | دالة |
| `اسف_رونير_إحصاءات_لابلاك_بوستيريور_لوجبدف` | `asv_runner.statistics.LaplacePosterior.logpdf` | دالة |
| `اسف_رونير_بينتشماركس_بيكميم_بيك_ميم_بينتشمارك` | `asv_runner.benchmarks.peakmem.PeakMemBenchmark` | دالة |
| `اسف_رونير_بينتشماركس_بيكميم_بيك_ميم_بينتشمارك_شغّل` | `asv_runner.benchmarks.peakmem.PeakMemBenchmark.run` | دالة |
| `اسف_رونير_بينتشماركس_تراك_تراك_بينتشمارك` | `asv_runner.benchmarks.track.TrackBenchmark` | دالة |
| `اسف_رونير_بينتشماركس_تراك_تراك_بينتشمارك_شغّل` | `asv_runner.benchmarks.track.TrackBenchmark.run` | دالة |
| `اسف_رونير_بينتشماركس_تيميراو_تيميراو_بينتشمارك` | `asv_runner.benchmarks.timeraw.TimerawBenchmark` | دالة |
| `اسف_رونير_بينتشماركس_تيميراو_تيميراو_بينتشمارك_دو_بروفيل` | `asv_runner.benchmarks.timeraw.TimerawBenchmark.do_profile` | دالة |
| `اسف_رونير_بينتشماركس_مارك_باراميتيريز` | `asv_runner.benchmarks.mark.parameterize` | دالة |
| `اسف_رونير_بينتشماركس_مارك_باراميتيريز_فونك_ويث` | `asv_runner.benchmarks.mark.parameterize_func_with` | دالة |
| `اسف_رونير_بينتشماركس_مارك_باراميتيريز_كلاس_ويث` | `asv_runner.benchmarks.mark.parameterize_class_with` | دالة |
| `اسف_رونير_بينتشماركس_مارك_بينتشمارك` | `asv_runner.benchmarks.mark.benchmark` | دالة |
| `اسف_رونير_بينتشماركس_مارك_سكيب_بارامس_يف` | `asv_runner.benchmarks.mark.skip_params_if` | دالة |
| `اسف_رونير_بينتشماركس_مارك_سكيب_بينتشمارك` | `asv_runner.benchmarks.mark.skip_benchmark` | دالة |
| `اسف_رونير_بينتشماركس_مارك_سكيب_بينتشمارك_يف` | `asv_runner.benchmarks.mark.skip_benchmark_if` | دالة |
| `اسف_رونير_بينتشماركس_مارك_سكيب_فور_بارامس` | `asv_runner.benchmarks.mark.skip_for_params` | دالة |
| `اسف_رونير_بينتشماركس_مارك_سكيب_نوت_يمبليمينتيد` | `asv_runner.benchmarks.mark.SkipNotImplemented` | دالة |
| `اسف_رونير_بينتشماركس_مارك_مهلة_عند` | `asv_runner.benchmarks.mark.timeout_at` | دالة |
| `اسف_رونير_بينتشماركس_مارك_مهلة_فونك_عند` | `asv_runner.benchmarks.mark.timeout_func_at` | دالة |
| `اسف_رونير_بينتشماركس_مارك_مهلة_كلاس_عند` | `asv_runner.benchmarks.mark.timeout_class_at` | دالة |
| `اسف_رونير_بينتشماركس_ميم_ميم_بينتشمارك` | `asv_runner.benchmarks.mem.MemBenchmark` | دالة |
| `اسف_رونير_بينتشماركس_ميم_ميم_بينتشمارك_شغّل` | `asv_runner.benchmarks.mem.MemBenchmark.run` | دالة |
| `اسف_رونير_بينتشماركس_وقت_وقت_بينتشمارك` | `asv_runner.benchmarks.time.TimeBenchmark` | دالة |
| `اسف_رونير_بينتشماركس_وقت_وقت_بينتشمارك_بينتشمارك_تيمينج` | `asv_runner.benchmarks.time.TimeBenchmark.benchmark_timing` | دالة |
| `اسف_رونير_بينتشماركس_وقت_وقت_بينتشمارك_دو_سيتوب` | `asv_runner.benchmarks.time.TimeBenchmark.do_setup` | دالة |
| `اسف_رونير_بينتشماركس_وقت_وقت_بينتشمارك_شغّل` | `asv_runner.benchmarks.time.TimeBenchmark.run` | دالة |
| `اسف_رونير_ديسكوفيري_جلب_بينتشمارك_فروم_اسم` | `asv_runner.discovery.get_benchmark_from_name` | دالة |
| `اسف_رونير_ديسكوفيري_ديسك_بينتشماركس` | `asv_runner.discovery.disc_benchmarks` | دالة |
| `اسف_رونير_ديسكوفيري_ديسك_مودوليس` | `asv_runner.discovery.disc_modules` | دالة |
| `اسف_رونير_ديسكوفيري_قائمة_بينتشماركس` | `asv_runner.discovery.list_benchmarks` | دالة |
| `اسف_رونير_سيرفير_ريكفال` | `asv_runner.server.recvall` | دالة |
| `اسف_رونير_كونسول_ترونكات_يسار` | `asv_runner.console.truncate_left` | دالة |
| `اسف_رونير_كونسول_جلب_انسوير_افتراضي` | `asv_runner.console.get_answer_default` | دالة |
| `اسف_رونير_كونسول_سجل` | `asv_runner.console.Log` | دالة |
| `اسف_رونير_كونسول_سجل_أضف` | `asv_runner.console.Log.add` | دالة |
| `اسف_رونير_كونسول_سجل_أضف_باديد` | `asv_runner.console.Log.add_padded` | دالة |
| `اسف_رونير_كونسول_سجل_خطأ` | `asv_runner.console.Log.error` | دالة |
| `اسف_رونير_كونسول_سجل_دوت` | `asv_runner.console.Log.dot` | دالة |
| `اسف_رونير_كونسول_سجل_ديبوج` | `asv_runner.console.Log.debug` | دالة |
| `اسف_رونير_كونسول_سجل_ستيب` | `asv_runner.console.Log.step` | دالة |
| `اسف_رونير_كونسول_سجل_ضبط_ليفيل` | `asv_runner.console.Log.set_level` | دالة |
| `اسف_رونير_كونسول_سجل_ضبط_نيتيمس` | `asv_runner.console.Log.set_nitems` | دالة |
| `اسف_رونير_كونسول_سجل_فلوش` | `asv_runner.console.Log.flush` | دالة |
| `اسف_رونير_كونسول_سجل_معلومات` | `asv_runner.console.Log.info` | دالة |
| `اسف_رونير_كونسول_سجل_هل_ديبوج_ينابليد` | `asv_runner.console.Log.is_debug_enabled` | دالة |
| `اسف_رونير_كونسول_سجل_وارنينج` | `asv_runner.console.Log.warning` | دالة |
| `اسف_رونير_كونسول_سجل_ينابل` | `asv_runner.console.Log.enable` | دالة |
| `اسف_رونير_كونسول_سجل_يندينت` | `asv_runner.console.Log.indent` | دالة |
| `اسف_رونير_كونسول_كولور_برينت` | `asv_runner.console.color_print` | دالة |
| `اسف_رونير_كونسول_يساتي` | `asv_runner.console.isatty` | دالة |
| `اسف_رونير_وتيل_سيلديف` | `asv_runner.util.ceildiv` | دالة |
| `اسف_رونير_وتيل_هومان_عشري` | `asv_runner.util.human_float` | دالة |
| `اسف_رونير_وتيل_هومان_وقت` | `asv_runner.util.human_time` | دالة |
| `اسف_رونير_كونسول_WIN` | `asv_runner.console.WIN` | ثابت |
