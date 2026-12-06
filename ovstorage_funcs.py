"""مولّد تلقائياً — مكتبة ovstorage لـ APL.

مكتبة ovstorage للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ovstorage، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OVSTORAGE_FUNCS = {
    "وفستوراج_اسينك_بودي_ينبوت": "ovstorage.AsyncBodyInput",
    "وفستوراج_اسينك_بودي_ينبوت_اكلوس": "ovstorage.AsyncBodyInput.aclose",
    "وفستوراج_الريدي_يكسيستس_خطأ": "ovstorage.AlreadyExistsError",
    "وفستوراج_الياس_سلسلة_تو_لونج_خطأ": "ovstorage.AliasChainTooLongError",
    "وفستوراج_اوث_ريكويريد_خطأ": "ovstorage.AuthRequiredError",
    "وفستوراج_اوث_كانسيليد_خطأ": "ovstorage.AuthCancelledError",
    "وفستوراج_اوث_منتهي_خطأ": "ovstorage.AuthExpiredError",
    "وفستوراج_اوثوريزاتيون_ليس_منتهي_خطأ": "ovstorage.AuthorizationLeaseExpiredError",
    "وفستوراج_بارتيال_كومبليتيون_خطأ": "ovstorage.PartialCompletionError",
    "وفستوراج_بروكير_ريكويريد_خطأ": "ovstorage.BrokerRequiredError",
    "وفستوراج_بروكير_ونافيلابل_خطأ": "ovstorage.BrokerUnavailableError",
    "وفستوراج_بريكونديتيون_بوكيت_خطأ": "ovstorage.PreconditionBucketError",
    "وفستوراج_بريكونديتيون_فيليد_خطأ": "ovstorage.PreconditionFailedError",
    "وفستوراج_بلوجين_ريجيكتيد_خطأ": "ovstorage.PluginRejectedError",
    "وفستوراج_بوليسي_يبوتش_ستال_خطأ": "ovstorage.PolicyEpochStaleError",
    "وفستوراج_بوندليد_بلوجينس_دير": "ovstorage.bundled_plugins_dir",
    "وفستوراج_بيرميسيون_بوكيت_خطأ": "ovstorage.PermissionBucketError",
    "وفستوراج_بيرميسيون_دينيد_خطأ": "ovstorage.PermissionDeniedError",
    "وفستوراج_ترانسينت_بوكيت_خطأ": "ovstorage.TransientBucketError",
    "وفستوراج_ترانسينت_خطأ": "ovstorage.TransientError",
    "وفستوراج_حالة_روت_ونافيلابل_خطأ": "ovstorage.StateRootUnavailableError",
    "وفستوراج_خطأ": "ovstorage.Error",
    "وفستوراج_ديريكتوري_نوت_يمبتي_خطأ": "ovstorage.DirectoryNotEmptyError",
    "وفستوراج_ذاكرة_مؤقتة_قفل_كونتينتيون_خطأ": "ovstorage.CacheLockContentionError",
    "وفستوراج_ذاكرة_مؤقتة_كوروبت_خطأ": "ovstorage.CacheCorruptError",
    "وفستوراج_راوت_كونفليكت_خطأ": "ovstorage.RouteConflictError",
    "وفستوراج_ريديريكت_منتهي_خطأ": "ovstorage.RedirectExpiredError",
    "وفستوراج_ريساورك_يكسهاوستيد_بوكيت_خطأ": "ovstorage.ResourceExhaustedBucketError",
    "وفستوراج_ريساورك_يكسهاوستيد_خطأ": "ovstorage.ResourceExhaustedError",
    "وفستوراج_ستاجينج_منتهي_خطأ": "ovstorage.StagingExpiredError",
    "وفستوراج_كانسيليد_بوكيت_خطأ": "ovstorage.CancelledBucketError",
    "وفستوراج_كانسيليد_خطأ": "ovstorage.CancelledError",
    "وفستوراج_كريدينتيال_منتهي_خطأ": "ovstorage.CredentialExpiredError",
    "وفستوراج_كريدينتيال_ونافيلابل_خطأ": "ovstorage.CredentialUnavailableError",
    "وفستوراج_كوميت_امبيجواوس_خطأ": "ovstorage.CommitAmbiguousError",
    "وفستوراج_كونتينت_تشيكسوم_ميسماتش_خطأ": "ovstorage.ContentChecksumMismatchError",
    "وفستوراج_كونتينت_ميسماتش_خطأ": "ovstorage.ContentMismatchError",
    "وفستوراج_كونفليكت_خطأ": "ovstorage.ConflictError",
    "وفستوراج_لوكيد_خطأ": "ovstorage.LockedError",
    "وفستوراج_موعد_نهائي_يكسيديد_خطأ": "ovstorage.DeadlineExceededError",
    "وفستوراج_نو_راوت_خطأ": "ovstorage.NoRouteError",
    "وفستوراج_نوت_فاوند_بوكيت_خطأ": "ovstorage.NotFoundBucketError",
    "وفستوراج_نوت_فاوند_خطأ": "ovstorage.NotFoundError",
    "وفستوراج_نوت_كونفيجوريد_خطأ": "ovstorage.NotConfiguredError",
    "وفستوراج_نيتورك_فيليسيستيم_ريفوسيد_خطأ": "ovstorage.NetworkFilesystemRefusedError",
    "وفستوراج_وبجيكت_موديفيد_خطأ": "ovstorage.ObjectModifiedError",
    "وفستوراج_وفستوراج_ينيت_اوث_سوبسترات": "ovstorage.ovstorage.init_auth_substrate",
    "وفستوراج_ونسوبورتيد_بوكيت_خطأ": "ovstorage.UnsupportedBucketError",
    "وفستوراج_ونسوبورتيد_خطأ": "ovstorage.UnsupportedError",
    "وفستوراج_ونيد_لوب": "ovstorage.OwnedLoop",
    "وفستوراج_ونيد_لوب_أغلق": "ovstorage.OwnedLoop.close",
    "وفستوراج_ينتيجريتي_فيلور_خطأ": "ovstorage.IntegrityFailureError",
    "وفستوراج_ينتيرنال_بوكيت_خطأ": "ovstorage.InternalBucketError",
    "وفستوراج_ينتيرنال_خطأ": "ovstorage.InternalError",
    "وفستوراج_ينفاليد_ارجومينت_خطأ": "ovstorage.InvalidArgumentError",
    "وفستوراج_ينفاليد_بوكيت_خطأ": "ovstorage.InvalidBucketError",
    "وفستوراج_ينكومباتيبل_نوع_خطأ": "ovstorage.IncompatibleTypeError",
}

OVSTORAGE_CONSTS = {
    "وفستوراج_EXT_AUTH_كريدينتيال": "ovstorage.EXT_AUTH_CREDENTIAL",
    "وفستوراج_EXT_برينسيبال_ID": "ovstorage.EXT_PRINCIPAL_ID",
    "وفستوراج_EXT_برينسيبال_ديسبلي_NAME": "ovstorage.EXT_PRINCIPAL_DISPLAY_NAME",
    "وفستوراج_انونيماوس_برينسيبال_ID": "ovstorage.ANONYMOUS_PRINCIPAL_ID",
    "وفستوراج_وفستوراج_EXT_AUTH_كريدينتيال": "ovstorage.ovstorage.EXT_AUTH_CREDENTIAL",
    "وفستوراج_وفستوراج_EXT_برينسيبال_ID": "ovstorage.ovstorage.EXT_PRINCIPAL_ID",
    "وفستوراج_وفستوراج_EXT_برينسيبال_ديسبلي_NAME": "ovstorage.ovstorage.EXT_PRINCIPAL_DISPLAY_NAME",
    "وفستوراج_وفستوراج_انونيماوس_برينسيبال_ID": "ovstorage.ovstorage.ANONYMOUS_PRINCIPAL_ID",
}

IMPORT_MODULES = ['ovstorage', 'ovstorage.ovstorage']
IMPORT_CHECK = r"(?<![\w.])(?:ovstorage)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OVSTORAGE_HELP = [
    "# ovstorage - مكتبة ovstorage للغة APL",
]

_OVSTORAGE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ovstorage_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OVSTORAGE_CONSTS:
        return OVSTORAGE_CONSTS[word]
    if word in OVSTORAGE_FUNCS:
        return OVSTORAGE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OVSTORAGE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OVSTORAGE_TOKEN.sub(_ovstorage_replace, text)
