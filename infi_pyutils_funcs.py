"""مولّد تلقائياً — مكتبة infi_pyutils لـ APL.

مكتبة infi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية infi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INFI_PYUTILS_FUNCS = {
    "ينفي_بيوتيلس_إعادة_محاولة_أبداً_إعادة_محاولة_ستراتيجي": "infi.pyutils.retry.NeverRetryStrategy",
    "ينفي_بيوتيلس_إعادة_محاولة_أبداً_إعادة_محاولة_ستراتيجي_عند_خطأ": "infi.pyutils.retry.NeverRetryStrategy.on_error",
    "ينفي_بيوتيلس_إعادة_محاولة_أي_إعادة_محاولة_ستراتيجي": "infi.pyutils.retry.AnyRetryStrategy",
    "ينفي_بيوتيلس_إعادة_محاولة_أي_إعادة_محاولة_ستراتيجي_عند_خطأ": "infi.pyutils.retry.AnyRetryStrategy.on_error",
    "ينفي_بيوتيلس_إعادة_محاولة_أي_إعادة_محاولة_ستراتيجي_عند_سوكسيس": "infi.pyutils.retry.AnyRetryStrategy.on_success",
    "ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ديليجات_إلى_سيلف": "infi.pyutils.retry.RetryDelegateToSelf",
    "ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ديليجات_إلى_سيلف_عند_خطأ": "infi.pyutils.retry.RetryDelegateToSelf.on_error",
    "ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ديليجات_إلى_سيلف_عند_سوكسيس": "infi.pyutils.retry.RetryDelegateToSelf.on_success",
    "ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ستراتيجي": "infi.pyutils.retry.RetryStrategy",
    "ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ستراتيجي_عند_خطأ": "infi.pyutils.retry.RetryStrategy.on_error",
    "ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ستراتيجي_عند_سوكسيس": "infi.pyutils.retry.RetryStrategy.on_success",
    "ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_فونك": "infi.pyutils.retry.retry_func",
    "ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_فونك_عند": "infi.pyutils.retry.retry_func_on",
    "ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_فونك_يكسيبت_فور": "infi.pyutils.retry.retry_func_except_for",
    "ينفي_بيوتيلس_إعادة_محاولة_إعادة_محاولة_ميثود": "infi.pyutils.retry.retry_method",
    "ينفي_بيوتيلس_إعادة_محاولة_انتظار_اند_إعادة_محاولة_ستراتيجي": "infi.pyutils.retry.WaitAndRetryStrategy",
    "ينفي_بيوتيلس_إعادة_محاولة_انتظار_اند_إعادة_محاولة_ستراتيجي_عند_خطأ": "infi.pyutils.retry.WaitAndRetryStrategy.on_error",
    "ينفي_بيوتيلس_إعادة_محاولة_انتظار_اند_إعادة_محاولة_ستراتيجي_عند_سوكسيس": "infi.pyutils.retry.WaitAndRetryStrategy.on_success",
    "ينفي_بيوتيلس_إعادة_محاولة_بيناري_أسّي_تأخير_إعادة_محاولة_ستراتيجي": "infi.pyutils.retry.BinaryExponentialDelayRetryStrategy",
    "ينفي_بيوتيلس_إعادة_محاولة_بيناري_أسّي_تأخير_إعادة_محاولة_ستراتيجي_عند_خطأ": "infi.pyutils.retry.BinaryExponentialDelayRetryStrategy.on_error",
    "ينفي_بيوتيلس_إعادة_محاولة_بيناري_أسّي_تأخير_إعادة_محاولة_ستراتيجي_عند_سوكسيس": "infi.pyutils.retry.BinaryExponentialDelayRetryStrategy.on_success",
    "ينفي_بيوتيلس_إعادة_محاولة_دائماً_إعادة_محاولة_ستراتيجي": "infi.pyutils.retry.AlwaysRetryStrategy",
    "ينفي_بيوتيلس_إعادة_محاولة_دائماً_إعادة_محاولة_ستراتيجي_عند_خطأ": "infi.pyutils.retry.AlwaysRetryStrategy.on_error",
    "ينفي_بيوتيلس_إعادة_محاولة_ريتريابل": "infi.pyutils.retry.Retryable",
    "ينفي_بيوتيلس_إعادة_محاولة_ريتريابل_عند_خطأ": "infi.pyutils.retry.Retryable.on_error",
    "ينفي_بيوتيلس_إعادة_محاولة_ريتريابل_عند_سوكسيس": "infi.pyutils.retry.Retryable.on_success",
    "ينفي_بيوتيلس_إعادة_محاولة_ين_ضبط_إعادة_محاولة_ستراتيجي": "infi.pyutils.retry.InSetRetryStrategy",
    "ينفي_بيوتيلس_إعادة_محاولة_ين_ضبط_إعادة_محاولة_ستراتيجي_عند_خطأ": "infi.pyutils.retry.InSetRetryStrategy.on_error",
    "ينفي_بيوتيلس_إعادة_محاولة_ين_ضبط_إعادة_محاولة_ستراتيجي_عند_سوكسيس": "infi.pyutils.retry.InSetRetryStrategy.on_success",
    "ينفي_بيوتيلس_باتش_باتش": "infi.pyutils.patch.patch",
    "ينفي_بيوتيلس_باتش_مونكي_باتش": "infi.pyutils.patch.monkey_patch",
    "ينفي_بيوتيلس_باتش_ونمونكي_باتش": "infi.pyutils.patch.unmonkey_patch",
    "ينفي_بيوتيلس_بريديكاتيس_اجريجات": "infi.pyutils.predicates.Aggregate",
    "ينفي_بيوتيلس_بريديكاتيس_اند": "infi.pyutils.predicates.And",
    "ينفي_بيوتيلس_بريديكاتيس_ديكتيوناري_عناصر": "infi.pyutils.predicates.DictionaryItems",
    "ينفي_بيوتيلس_بريديكاتيس_محمول": "infi.pyutils.predicates.Predicate",
    "ينفي_بيوتيلس_بريديكاتيس_نوت": "infi.pyutils.predicates.Not",
    "ينفي_بيوتيلس_بريديكاتيس_وبجيكت_اتريبوتيس": "infi.pyutils.predicates.ObjectAttributes",
    "ينفي_بيوتيلس_بريديكاتيس_ور": "infi.pyutils.predicates.Or",
    "ينفي_بيوتيلس_بريديكاتيس_يدينتيتي": "infi.pyutils.predicates.Identity",
    "ينفي_بيوتيلس_بريديكاتيس_يكواليتي": "infi.pyutils.predicates.Equality",
    "ينفي_بيوتيلس_بيثون_كومبات_جلب_ونديرلينج_فونكتيون": "infi.pyutils.python_compat.get_underlying_function",
    "ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير": "infi.pyutils.reference_counter.ReferenceCounter",
    "ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير_أضف_ريفيرينك": "infi.pyutils.reference_counter.ReferenceCounter.add_reference",
    "ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير_أضف_زيرو_ريفكاونت_رد_نداء": "infi.pyutils.reference_counter.ReferenceCounter.add_zero_refcount_callback",
    "ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير_احذف_ريفيرينك": "infi.pyutils.reference_counter.ReferenceCounter.remove_reference",
    "ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير_جلب_ريفيرينك_عدد": "infi.pyutils.reference_counter.ReferenceCounter.get_reference_count",
    "ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير_جلب_ريفيرينك_كونتيكست": "infi.pyutils.reference_counter.ReferenceCounter.get_reference_context",
    "ينفي_بيوتيلس_ريفيرينك_كاونتير_ريفيرينك_كاونتير_ديبيند_عند_كاونتير": "infi.pyutils.reference_counter.ReferenceCounter.depend_on_counter",
    "ينفي_بيوتيلس_ريفيرينك_كاونتير_ينفاليد_ريفيرينك_عدد": "infi.pyutils.reference_counter.InvalidReferenceCount",
    "ينفي_بيوتيلس_فونكتورس_دائماً_دائماً": "infi.pyutils.functors.always.Always",
    "ينفي_بيوتيلس_فونكتورس_فونكتور_فونكتور": "infi.pyutils.functors.functor.Functor",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_ارجومينت": "infi.pyutils.function_signature.Argument",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_ارجومينت_يملك_افتراضي": "infi.pyutils.function_signature.Argument.has_default",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور": "infi.pyutils.function_signature.FunctionSignature",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_جلب_ارج_ناميس": "infi.pyutils.function_signature.FunctionSignature.get_arg_names",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_جلب_ارجس": "infi.pyutils.function_signature.FunctionSignature.get_args",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_جلب_ريكويريد_ارج_ناميس": "infi.pyutils.function_signature.FunctionSignature.get_required_arg_names",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_جلب_سيلف_ارج_اسم": "infi.pyutils.function_signature.FunctionSignature.get_self_arg_name",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_جلب_نورماليزيد_ارجس": "infi.pyutils.function_signature.FunctionSignature.get_normalized_args",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_جلب_نوم_ارجس": "infi.pyutils.function_signature.FunctionSignature.get_num_args",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_هل_باوند_ميثود": "infi.pyutils.function_signature.FunctionSignature.is_bound_method",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_هل_كلاس_ميثود": "infi.pyutils.function_signature.FunctionSignature.is_class_method",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_يملك_فاريابل_ارجس": "infi.pyutils.function_signature.FunctionSignature.has_variable_args",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_فونكتيون_سيجناتور_يملك_فاريابل_كوارجس": "infi.pyutils.function_signature.FunctionSignature.has_variable_kwargs",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_هل_باوند_ميثود": "infi.pyutils.function_signature.is_bound_method",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_هل_فونكتيون": "infi.pyutils.function_signature.is_function",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_هل_كلاس": "infi.pyutils.function_signature.is_class",
    "ينفي_بيوتيلس_فونكتيون_سيجناتور_هل_كلاس_ميثود": "infi.pyutils.function_signature.is_class_method",
    "ينفي_بيوتيلس_كيد_وبجيكت_كومبارابل_حسب_مفتاح": "infi.pyutils.keyed_object.ComparableByKey",
    "ينفي_بيوتيلس_كيد_وبجيكت_هاشابل_حسب_مفتاح": "infi.pyutils.keyed_object.HashableByKey",
    "ينفي_بيوتيلس_كيد_وبجيكت_يكوال_حسب_مفتاح": "infi.pyutils.keyed_object.EqualByKey",
    "ينفي_بيوتيلس_ميثود_طبّق_بيندير": "infi.pyutils.method_map.Binder",
    "ينفي_بيوتيلس_ميثود_طبّق_بيندير_جلب": "infi.pyutils.method_map.Binder.get",
    "ينفي_بيوتيلس_ميثود_طبّق_ميثود_طبّق": "infi.pyutils.method_map.MethodMap",
    "ينفي_بيوتيلس_ميثود_طبّق_ميثود_طبّق_ريجيستير": "infi.pyutils.method_map.MethodMap.register",
    "ينفي_بيوتيلس_ميثود_طبّق_ميثود_طبّق_ريجيستيرينج": "infi.pyutils.method_map.MethodMap.registering",
    "ينفي_بيوتيلس_ميسك_ريبريفي": "infi.pyutils.misc.Reprify",
    "ينفي_بيوتيلس_ميسك_ريكورسيف_جيتاتر": "infi.pyutils.misc.recursive_getattr",
    "ينفي_بيوتيلس_يتيراتيون_رينوميرات": "infi.pyutils.iteration.renumerate",
    "ينفي_بيوتيلس_يتيراتيون_كرر": "infi.pyutils.iteration.iterate",
    "ينفي_بيوتيلس_يتيراتيون_يتيراتيون": "infi.pyutils.iteration.Iteration",
    "ينفي_بيوتيلس_يكسيبتيونس_ريفليكتيون_استثناء": "infi.pyutils.exceptions.ReflectionException",
    "ينفي_بيوتيلس_يكسيبتيونس_سيجناتور_استثناء": "infi.pyutils.exceptions.SignatureException",
    "ينفي_بيوتيلس_يكسيبتيونس_ميسينج_ارجومينتس": "infi.pyutils.exceptions.MissingArguments",
    "ينفي_بيوتيلس_يكسيبتيونس_ونكنون_ارجومينتس": "infi.pyutils.exceptions.UnknownArguments",
    "ينفي_بيوتيلس_يكسيبتيونس_ينفاليد_كيورد_ارجومينت": "infi.pyutils.exceptions.InvalidKeywordArgument",
    "ينفي_بيوتيلس_ينومس_فيرسيونيد_أساس": "infi.pyutils.enums.VersionedBase",
    "ينفي_بيوتيلس_ينومس_فيرسيونيد_أساس_اس_فيرسيون": "infi.pyutils.enums.VersionedBase.as_version",
    "ينفي_بيوتيلس_ينومس_فيرسيونيد_أساس_بيند_إلى_فيرسيون": "infi.pyutils.enums.VersionedBase.bind_to_version",
    "ينفي_بيوتيلس_ينومس_فيرسيونيد_أساس_جلب_باوند_فيرسيون": "infi.pyutils.enums.VersionedBase.get_bound_version",
    "ينفي_بيوتيلس_ينومس_فيرسيونيد_أساس_هل_باوند": "infi.pyutils.enums.VersionedBase.is_bound",
    "ينفي_بيوتيلس_ينومس_قيمة": "infi.pyutils.enums.Value",
    "ينفي_بيوتيلس_ينومس_قيمة_جلب_اسم": "infi.pyutils.enums.Value.get_name",
    "ينفي_بيوتيلس_ينومس_قيمة_جلب_قيم": "infi.pyutils.enums.Value.get_values",
    "ينفي_بيوتيلس_ينومس_قيمة_جلب_قيمة": "infi.pyutils.enums.Value.get_value",
    "ينفي_بيوتيلس_ينومس_ونباوند_استثناء": "infi.pyutils.enums.UnboundException",
    "ينفي_بيوتيلس_ينومس_ينوم": "infi.pyutils.enums.Enum",
    "ينفي_بيوتيلس_ينومس_ينوم_بيند_إلى_فيرسيون": "infi.pyutils.enums.Enum.bind_to_version",
    "ينفي_بيوتيلس_ينومس_ينوم_جلب": "infi.pyutils.enums.Enum.get",
}

INFI_PYUTILS_CONSTS = {
    "ينفي_بيوتيلس_ينومس_ALL": "infi.pyutils.enums.ALL",
}

IMPORT_MODULES = ['infi', 'infi.pyutils.enums', 'infi.pyutils.exceptions', 'infi.pyutils.function_signature', 'infi.pyutils.functors.always', 'infi.pyutils.functors.functor', 'infi.pyutils.iteration', 'infi.pyutils.keyed_object', 'infi.pyutils.method_map', 'infi.pyutils.misc', 'infi.pyutils.patch', 'infi.pyutils.predicates', 'infi.pyutils.python_compat', 'infi.pyutils.reference_counter', 'infi.pyutils.retry']
IMPORT_CHECK = r"(?<![\w.])(?:infi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INFI_PYUTILS_HELP = [
    "# infi_pyutils - مكتبة infi للغة APL",
]

_INFI_PYUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _infi_pyutils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INFI_PYUTILS_CONSTS:
        return INFI_PYUTILS_CONSTS[word]
    if word in INFI_PYUTILS_FUNCS:
        return INFI_PYUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INFI_PYUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INFI_PYUTILS_TOKEN.sub(_infi_pyutils_replace, text)
