Last updated: 2026-12-06

# مكتبة infi_pyutils للغة APL

مكتبة infi للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `infi`.

## التثبيت

```
عمار مكتبة تحميل infi_pyutils
```

أو من داخل مشروعك:

```apl
استورد infi
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `infi`، فلازم تكون متسطبة:

```
pip install infi.pyutils
```

## الكلمات اللي بتضيفها

**101 عنصراً عربياً** (الدوال: 100، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينفي_بيوتيلس_إعادة_محاولة_أبداً_إعادة_محاولة_ستراتيجي` | `infi.pyutils.retry.NeverRetryStrategy` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_أبداً_إعادة_محاولة_ستراتيجي_عند_خطأ` | `infi.pyutils.retry.NeverRetryStrategy.on_error` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_أي_إعادة_محاولة_ستراتيجي` | `infi.pyutils.retry.AnyRetryStrategy` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_أي_إعادة_محاولة_ستراتيجي_عند_خطأ` | `infi.pyutils.retry.AnyRetryStrategy.on_error` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_أي_إعادة_محاولة_ستراتيجي_عند_سوكسيس` | `infi.pyutils.retry.AnyRetryStrategy.on_success` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ديليجات_إلى_سيلف` | `infi.pyutils.retry.RetryDelegateToSelf` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ديليجات_إلى_سيلف_عند_خطأ` | `infi.pyutils.retry.RetryDelegateToSelf.on_error` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ديليجات_إلى_سيلف_عند_سوكسيس` | `infi.pyutils.retry.RetryDelegateToSelf.on_success` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ستراتيجي` | `infi.pyutils.retry.RetryStrategy` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ستراتيجي_عند_خطأ` | `infi.pyutils.retry.RetryStrategy.on_error` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ستراتيجي_عند_سوكسيس` | `infi.pyutils.retry.RetryStrategy.on_success` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_فونك` | `infi.pyutils.retry.retry_func` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_فونك_عند` | `infi.pyutils.retry.retry_func_on` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_فونك_يكسيبت_فور` | `infi.pyutils.retry.retry_func_except_for` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ميثود` | `infi.pyutils.retry.retry_method` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_انتظار_اند_إعادة_محاولة_ستراتيجي` | `infi.pyutils.retry.WaitAndRetryStrategy` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_انتظار_اند_إعادة_محاولة_ستراتيجي_عند_خطأ` | `infi.pyutils.retry.WaitAndRetryStrategy.on_error` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_انتظار_اند_إعادة_محاولة_ستراتيجي_عند_سوكسيس` | `infi.pyutils.retry.WaitAndRetryStrategy.on_success` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_بيناري_أسّي_تأخير_إعادة_محاولة_ستراتيجي` | `infi.pyutils.retry.BinaryExponentialDelayRetryStrategy` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_بيناري_أسّي_تأخير_إعادة_محاولة_ستراتيجي_عند_خطأ` | `infi.pyutils.retry.BinaryExponentialDelayRetryStrategy.on_error` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_بيناري_أسّي_تأخير_إعادة_محاولة_ستراتيجي_عند_سوكسيس` | `infi.pyutils.retry.BinaryExponentialDelayRetryStrategy.on_success` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_دائماً_إعادة_محاولة_ستراتيجي` | `infi.pyutils.retry.AlwaysRetryStrategy` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_دائماً_إعادة_محاولة_ستراتيجي_عند_خطأ` | `infi.pyutils.retry.AlwaysRetryStrategy.on_error` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_ريتريابل` | `infi.pyutils.retry.Retryable` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_ريتريابل_عند_خطأ` | `infi.pyutils.retry.Retryable.on_error` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_ريتريابل_عند_سوكسيس` | `infi.pyutils.retry.Retryable.on_success` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_ين_ضبط_إعادة_محاولة_ستراتيجي` | `infi.pyutils.retry.InSetRetryStrategy` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_ين_ضبط_إعادة_محاولة_ستراتيجي_عند_خطأ` | `infi.pyutils.retry.InSetRetryStrategy.on_error` | دالة |
| `ينفي_بيوتيلس_إعادة_محاولة_ين_ضبط_إعادة_محاولة_ستراتيجي_عند_سوكسيس` | `infi.pyutils.retry.InSetRetryStrategy.on_success` | دالة |
| `ينفي_بيوتيلس_باتش_باتش` | `infi.pyutils.patch.patch` | دالة |
| `ينفي_بيوتيلس_باتش_مونكي_باتش` | `infi.pyutils.patch.monkey_patch` | دالة |
| `ينفي_بيوتيلس_باتش_ونمونكي_باتش` | `infi.pyutils.patch.unmonkey_patch` | دالة |
| `ينفي_بيوتيلس_بريديكاتيس_اجريجات` | `infi.pyutils.predicates.Aggregate` | دالة |
| `ينفي_بيوتيلس_بريديكاتيس_اند` | `infi.pyutils.predicates.And` | دالة |
| `ينفي_بيوتيلس_بريديكاتيس_ديكتيوناري_عناصر` | `infi.pyutils.predicates.DictionaryItems` | دالة |
| `ينفي_بيوتيلس_بريديكاتيس_محمول` | `infi.pyutils.predicates.Predicate` | دالة |
| `ينفي_بيوتيلس_بريديكاتيس_نوت` | `infi.pyutils.predicates.Not` | دالة |
| `ينفي_بيوتيلس_بريديكاتيس_وبجيكت_اتريبوتيس` | `infi.pyutils.predicates.ObjectAttributes` | دالة |
| `ينفي_بيوتيلس_بريديكاتيس_ور` | `infi.pyutils.predicates.Or` | دالة |
| `ينفي_بيوتيلس_بريديكاتيس_يدينتيتي` | `infi.pyutils.predicates.Identity` | دالة |
| `ينفي_بيوتيلس_بريديكاتيس_يكواليتي` | `infi.pyutils.predicates.Equality` | دالة |
| `ينفي_بيوتيلس_بيثون_كومبات_جلب_ونديرلينج_فونكتيون` | `infi.pyutils.python_compat.get_underlying_function` | دالة |
| `ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير` | `infi.pyutils.reference_counter.ReferenceCounter` | دالة |
| `ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير_أضف_ريفيرينك` | `infi.pyutils.reference_counter.ReferenceCounter.add_reference` | دالة |
| `ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير_أضف_زيرو_ريفكاونت_رد_نداء` | `infi.pyutils.reference_counter.ReferenceCounter.add_zero_refcount_callback` | دالة |
| `ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير_احذف_ريفيرينك` | `infi.pyutils.reference_counter.ReferenceCounter.remove_reference` | دالة |
| `ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير_جلب_ريفيرينك_عدد` | `infi.pyutils.reference_counter.ReferenceCounter.get_reference_count` | دالة |
| `ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير_جلب_ريفيرينك_كونتيكست` | `infi.pyutils.reference_counter.ReferenceCounter.get_reference_context` | دالة |
| `ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير_ديبيند_عند_كاونتير` | `infi.pyutils.reference_counter.ReferenceCounter.depend_on_counter` | دالة |
| `ينفي_بيوتيلس_ريفيرينك_كاونتير_ينفاليد_ريفيرينك_عدد` | `infi.pyutils.reference_counter.InvalidReferenceCount` | دالة |
| `ينفي_بيوتيلس_فونكتورس_دائماً_دائماً` | `infi.pyutils.functors.always.Always` | دالة |
| `ينفي_بيوتيلس_فونكتورس_فونكتور_فونكتور` | `infi.pyutils.functors.functor.Functor` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_ارجومينت` | `infi.pyutils.function_signature.Argument` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_ارجومينت_يملك_افتراضي` | `infi.pyutils.function_signature.Argument.has_default` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور` | `infi.pyutils.function_signature.FunctionSignature` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_جلب_ارج_ناميس` | `infi.pyutils.function_signature.FunctionSignature.get_arg_names` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_جلب_ارجس` | `infi.pyutils.function_signature.FunctionSignature.get_args` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_جلب_ريكويريد_ارج_ناميس` | `infi.pyutils.function_signature.FunctionSignature.get_required_arg_names` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_جلب_سيلف_ارج_اسم` | `infi.pyutils.function_signature.FunctionSignature.get_self_arg_name` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_جلب_نورماليزيد_ارجس` | `infi.pyutils.function_signature.FunctionSignature.get_normalized_args` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_جلب_نوم_ارجس` | `infi.pyutils.function_signature.FunctionSignature.get_num_args` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_هل_باوند_ميثود` | `infi.pyutils.function_signature.FunctionSignature.is_bound_method` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_هل_كلاس_ميثود` | `infi.pyutils.function_signature.FunctionSignature.is_class_method` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_يملك_فاريابل_ارجس` | `infi.pyutils.function_signature.FunctionSignature.has_variable_args` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_يملك_فاريابل_كوارجس` | `infi.pyutils.function_signature.FunctionSignature.has_variable_kwargs` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_هل_باوند_ميثود` | `infi.pyutils.function_signature.is_bound_method` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_هل_فونكتيون` | `infi.pyutils.function_signature.is_function` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_هل_كلاس` | `infi.pyutils.function_signature.is_class` | دالة |
| `ينفي_بيوتيلس_فونكتيون_سيجناتور_هل_كلاس_ميثود` | `infi.pyutils.function_signature.is_class_method` | دالة |
| `ينفي_بيوتيلس_كيد_وبجيكت_كومبارابل_حسب_مفتاح` | `infi.pyutils.keyed_object.ComparableByKey` | دالة |
| `ينفي_بيوتيلس_كيد_وبجيكت_هاشابل_حسب_مفتاح` | `infi.pyutils.keyed_object.HashableByKey` | دالة |
| `ينفي_بيوتيلس_كيد_وبجيكت_يكوال_حسب_مفتاح` | `infi.pyutils.keyed_object.EqualByKey` | دالة |
| `ينفي_بيوتيلس_ميثود_طبّق_بيندير` | `infi.pyutils.method_map.Binder` | دالة |
| `ينفي_بيوتيلس_ميثود_طبّق_بيندير_جلب` | `infi.pyutils.method_map.Binder.get` | دالة |
| `ينفي_بيوتيلس_ميثود_طبّق_ميثود_طبّق` | `infi.pyutils.method_map.MethodMap` | دالة |
| `ينفي_بيوتيلس_ميثود_طبّق_ميثود_طبّق_ريجيستير` | `infi.pyutils.method_map.MethodMap.register` | دالة |
| `ينفي_بيوتيلس_ميثود_طبّق_ميثود_طبّق_ريجيستيرينج` | `infi.pyutils.method_map.MethodMap.registering` | دالة |
| `ينفي_بيوتيلس_ميسك_ريبريفي` | `infi.pyutils.misc.Reprify` | دالة |
| `ينفي_بيوتيلس_ميسك_ريكورسيف_جيتاتر` | `infi.pyutils.misc.recursive_getattr` | دالة |
| `ينفي_بيوتيلس_يتيراتيون_رينوميرات` | `infi.pyutils.iteration.renumerate` | دالة |
| `ينفي_بيوتيلس_يتيراتيون_كرر` | `infi.pyutils.iteration.iterate` | دالة |
| `ينفي_بيوتيلس_يتيراتيون_يتيراتيون` | `infi.pyutils.iteration.Iteration` | دالة |
| `ينفي_بيوتيلس_يكسيبتيونس_ريفليكتيون_استثناء` | `infi.pyutils.exceptions.ReflectionException` | دالة |
| `ينفي_بيوتيلس_يكسيبتيونس_سيجناتور_استثناء` | `infi.pyutils.exceptions.SignatureException` | دالة |
| `ينفي_بيوتيلس_يكسيبتيونس_ميسينج_ارجومينتس` | `infi.pyutils.exceptions.MissingArguments` | دالة |
| `ينفي_بيوتيلس_يكسيبتيونس_ونكنون_ارجومينتس` | `infi.pyutils.exceptions.UnknownArguments` | دالة |
| `ينفي_بيوتيلس_يكسيبتيونس_ينفاليد_كيورد_ارجومينت` | `infi.pyutils.exceptions.InvalidKeywordArgument` | دالة |
| `ينفي_بيوتيلس_ينومس_فيرسيونيد_أساس` | `infi.pyutils.enums.VersionedBase` | دالة |
| `ينفي_بيوتيلس_ينومس_فيرسيونيد_أساس_اس_فيرسيون` | `infi.pyutils.enums.VersionedBase.as_version` | دالة |
| `ينفي_بيوتيلس_ينومس_فيرسيونيد_أساس_بيند_إلى_فيرسيون` | `infi.pyutils.enums.VersionedBase.bind_to_version` | دالة |
| `ينفي_بيوتيلس_ينومس_فيرسيونيد_أساس_جلب_باوند_فيرسيون` | `infi.pyutils.enums.VersionedBase.get_bound_version` | دالة |
| `ينفي_بيوتيلس_ينومس_فيرسيونيد_أساس_هل_باوند` | `infi.pyutils.enums.VersionedBase.is_bound` | دالة |
| `ينفي_بيوتيلس_ينومس_قيمة` | `infi.pyutils.enums.Value` | دالة |
| `ينفي_بيوتيلس_ينومس_قيمة_جلب_اسم` | `infi.pyutils.enums.Value.get_name` | دالة |
| `ينفي_بيوتيلس_ينومس_قيمة_جلب_قيم` | `infi.pyutils.enums.Value.get_values` | دالة |
| `ينفي_بيوتيلس_ينومس_قيمة_جلب_قيمة` | `infi.pyutils.enums.Value.get_value` | دالة |
| `ينفي_بيوتيلس_ينومس_ونباوند_استثناء` | `infi.pyutils.enums.UnboundException` | دالة |
| `ينفي_بيوتيلس_ينومس_ينوم` | `infi.pyutils.enums.Enum` | دالة |
| `ينفي_بيوتيلس_ينومس_ينوم_بيند_إلى_فيرسيون` | `infi.pyutils.enums.Enum.bind_to_version` | دالة |
| `ينفي_بيوتيلس_ينومس_ينوم_جلب` | `infi.pyutils.enums.Enum.get` | دالة |
| `ينفي_بيوتيلس_ينومس_ALL` | `infi.pyutils.enums.ALL` | ثابت |
