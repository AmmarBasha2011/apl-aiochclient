"""مولّد تلقائياً — مكتبة aiochclient لـ APL.

مكتبة aiochclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiochclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOCHCLIENT_FUNCS = {
    "يوتشكلينت_أنواع_I_بف_4_نوع": "aiochclient.types.IPv4Type",
    "يوتشكلينت_أنواع_I_بف_4_نوع_ب_نوع": "aiochclient.types.IPv4Type.p_type",
    "يوتشكلينت_أنواع_I_بف_4_نوع_كونفيرت": "aiochclient.types.IPv4Type.convert",
    "يوتشكلينت_أنواع_I_بف_4_نوع_ونكونفيرت": "aiochclient.types.IPv4Type.unconvert",
    "يوتشكلينت_أنواع_I_بف_6_نوع": "aiochclient.types.IPv6Type",
    "يوتشكلينت_أنواع_I_بف_6_نوع_ب_نوع": "aiochclient.types.IPv6Type.p_type",
    "يوتشكلينت_أنواع_I_بف_6_نوع_كونفيرت": "aiochclient.types.IPv6Type.convert",
    "يوتشكلينت_أنواع_I_بف_6_نوع_ونكونفيرت": "aiochclient.types.IPv6Type.unconvert",
    "يوتشكلينت_أنواع_UUID_نوع": "aiochclient.types.UUIDType",
    "يوتشكلينت_أنواع_UUID_نوع_ب_نوع": "aiochclient.types.UUIDType.p_type",
    "يوتشكلينت_أنواع_UUID_نوع_كونفيرت": "aiochclient.types.UUIDType.convert",
    "يوتشكلينت_أنواع_UUID_نوع_ونكونفيرت": "aiochclient.types.UUIDType.unconvert",
    "يوتشكلينت_أنواع_أساس_نوع": "aiochclient.types.BaseType",
    "يوتشكلينت_أنواع_أساس_نوع_ب_نوع": "aiochclient.types.BaseType.p_type",
    "يوتشكلينت_أنواع_أساس_نوع_تسلسل_بارسير": "aiochclient.types.BaseType.seq_parser",
    "يوتشكلينت_أنواع_أساس_نوع_ديكود": "aiochclient.types.BaseType.decode",
    "يوتشكلينت_أنواع_أساس_نوع_كونفيرت": "aiochclient.types.BaseType.convert",
    "يوتشكلينت_أنواع_أساس_نوع_ونكونفيرت": "aiochclient.types.BaseType.unconvert",
    "يوتشكلينت_أنواع_احذف_سينجل_كوتيس": "aiochclient.types.remove_single_quotes",
    "يوتشكلينت_أنواع_اري_نوع": "aiochclient.types.ArrayType",
    "يوتشكلينت_أنواع_اري_نوع_ب_نوع": "aiochclient.types.ArrayType.p_type",
    "يوتشكلينت_أنواع_اري_نوع_كونفيرت": "aiochclient.types.ArrayType.convert",
    "يوتشكلينت_أنواع_اري_نوع_ونكونفيرت": "aiochclient.types.ArrayType.unconvert",
    "يوتشكلينت_أنواع_بي_2_تش": "aiochclient.types.py2ch",
    "يوتشكلينت_أنواع_تاريخ_بارس": "aiochclient.types.date_parse",
    "يوتشكلينت_أنواع_تاريخ_نوع": "aiochclient.types.DateType",
    "يوتشكلينت_أنواع_تاريخ_نوع_ب_نوع": "aiochclient.types.DateType.p_type",
    "يوتشكلينت_أنواع_تاريخ_نوع_كونفيرت": "aiochclient.types.DateType.convert",
    "يوتشكلينت_أنواع_تاريخ_نوع_ونكونفيرت": "aiochclient.types.DateType.unconvert",
    "يوتشكلينت_أنواع_تاريخ_وقت_64_نوع": "aiochclient.types.DateTime64Type",
    "يوتشكلينت_أنواع_تاريخ_وقت_64_نوع_ب_نوع": "aiochclient.types.DateTime64Type.p_type",
    "يوتشكلينت_أنواع_تاريخ_وقت_64_نوع_كونفيرت": "aiochclient.types.DateTime64Type.convert",
    "يوتشكلينت_أنواع_تاريخ_وقت_نوع": "aiochclient.types.DateTimeType",
    "يوتشكلينت_أنواع_تاريخ_وقت_نوع_ب_نوع": "aiochclient.types.DateTimeType.p_type",
    "يوتشكلينت_أنواع_تاريخ_وقت_نوع_كونفيرت": "aiochclient.types.DateTimeType.convert",
    "يوتشكلينت_أنواع_تاريخ_وقت_نوع_ونكونفيرت": "aiochclient.types.DateTimeType.unconvert",
    "يوتشكلينت_أنواع_تاريخ_ووقت_بارس": "aiochclient.types.datetime_parse",
    "يوتشكلينت_أنواع_تاريخ_ووقت_بارس_ف": "aiochclient.types.datetime_parse_f",
    "يوتشكلينت_أنواع_جسون_2_تش": "aiochclient.types.json2ch",
    "يوتشكلينت_أنواع_ديسيمال_نوع": "aiochclient.types.DecimalType",
    "يوتشكلينت_أنواع_ديسيمال_نوع_كونفيرت": "aiochclient.types.DecimalType.convert",
    "يوتشكلينت_أنواع_ديسيمال_نوع_ونكونفيرت": "aiochclient.types.DecimalType.unconvert",
    "يوتشكلينت_أنواع_روس_2_تش": "aiochclient.types.rows2ch",
    "يوتشكلينت_أنواع_صحيح_نوع": "aiochclient.types.IntType",
    "يوتشكلينت_أنواع_صحيح_نوع_كونفيرت": "aiochclient.types.IntType.convert",
    "يوتشكلينت_أنواع_صحيح_نوع_ونكونفيرت": "aiochclient.types.IntType.unconvert",
    "يوتشكلينت_أنواع_صف_نوع": "aiochclient.types.TupleType",
    "يوتشكلينت_أنواع_صف_نوع_ب_نوع": "aiochclient.types.TupleType.p_type",
    "يوتشكلينت_أنواع_صف_نوع_كونفيرت": "aiochclient.types.TupleType.convert",
    "يوتشكلينت_أنواع_صف_نوع_ونكونفيرت": "aiochclient.types.TupleType.unconvert",
    "يوتشكلينت_أنواع_طبّق_نوع": "aiochclient.types.MapType",
    "يوتشكلينت_أنواع_طبّق_نوع_ب_نوع": "aiochclient.types.MapType.p_type",
    "يوتشكلينت_أنواع_طبّق_نوع_كونفيرت": "aiochclient.types.MapType.convert",
    "يوتشكلينت_أنواع_طبّق_نوع_ونكونفيرت": "aiochclient.types.MapType.unconvert",
    "يوتشكلينت_أنواع_عشري_نوع": "aiochclient.types.FloatType",
    "يوتشكلينت_أنواع_عشري_نوع_ونكونفيرت": "aiochclient.types.FloatType.unconvert",
    "يوتشكلينت_أنواع_لو_كارديناليتي_نوع": "aiochclient.types.LowCardinalityType",
    "يوتشكلينت_أنواع_لو_كارديناليتي_نوع_ب_نوع": "aiochclient.types.LowCardinalityType.p_type",
    "يوتشكلينت_أنواع_منطقي_نوع": "aiochclient.types.BoolType",
    "يوتشكلينت_أنواع_منطقي_نوع_ب_نوع": "aiochclient.types.BoolType.p_type",
    "يوتشكلينت_أنواع_منطقي_نوع_كونفيرت": "aiochclient.types.BoolType.convert",
    "يوتشكلينت_أنواع_منطقي_نوع_ونكونفيرت": "aiochclient.types.BoolType.unconvert",
    "يوتشكلينت_أنواع_نص_نوع": "aiochclient.types.StrType",
    "يوتشكلينت_أنواع_نص_نوع_ب_نوع": "aiochclient.types.StrType.p_type",
    "يوتشكلينت_أنواع_نص_نوع_كونفيرت": "aiochclient.types.StrType.convert",
    "يوتشكلينت_أنواع_نص_نوع_ونكونفيرت": "aiochclient.types.StrType.unconvert",
    "يوتشكلينت_أنواع_نوثينج_نوع": "aiochclient.types.NothingType",
    "يوتشكلينت_أنواع_نوثينج_نوع_ب_نوع": "aiochclient.types.NothingType.p_type",
    "يوتشكلينت_أنواع_نوثينج_نوع_كونفيرت": "aiochclient.types.NothingType.convert",
    "يوتشكلينت_أنواع_نولابل_نوع": "aiochclient.types.NullableType",
    "يوتشكلينت_أنواع_نولابل_نوع_ب_نوع": "aiochclient.types.NullableType.p_type",
    "يوتشكلينت_أنواع_نولابل_نوع_ونكونفيرت": "aiochclient.types.NullableType.unconvert",
    "يوتشكلينت_أنواع_نيستيد_نوع": "aiochclient.types.NestedType",
    "يوتشكلينت_أنواع_نيستيد_نوع_ب_نوع": "aiochclient.types.NestedType.p_type",
    "يوتشكلينت_أنواع_نيستيد_نوع_كونفيرت": "aiochclient.types.NestedType.convert",
    "يوتشكلينت_أنواع_نيستيد_نوع_ونكونفيرت": "aiochclient.types.NestedType.unconvert",
    "يوتشكلينت_أنواع_وهات_بي_كونفيرتير": "aiochclient.types.what_py_converter",
    "يوتشكلينت_أنواع_وهات_بي_نوع": "aiochclient.types.what_py_type",
    "يوتشكلينت_أنواع_يمبتي_كونفيرتور": "aiochclient.types.empty_convertor",
    "يوتشكلينت_ريكوردس_ريكورد": "aiochclient.records.Record",
    "يوتشكلينت_ريكوردس_ريكوردس_فابريك": "aiochclient.records.RecordsFabric",
    "يوتشكلينت_ريكوردس_ريكوردس_فابريك_جديد": "aiochclient.records.RecordsFabric.new",
    "يوتشكلينت_ريكوردس_فروم_جسون_فابريك": "aiochclient.records.FromJsonFabric",
    "يوتشكلينت_ريكوردس_فروم_جسون_فابريك_جديد": "aiochclient.records.FromJsonFabric.new",
    "يوتشكلينت_سقل_وهير": "aiochclient.sql.Where",
    "يوتشكلينت_كلينت_تش_كلينت": "aiochclient.client.ChClient",
    "يوتشكلينت_كلينت_تش_كلينت_أدرج_ملف": "aiochclient.client.ChClient.insert_file",
    "يوتشكلينت_كلينت_تش_كلينت_أغلق": "aiochclient.client.ChClient.close",
    "يوتشكلينت_كلينت_تش_كلينت_فيتش": "aiochclient.client.ChClient.fetch",
    "يوتشكلينت_كلينت_تش_كلينت_فيتشرو": "aiochclient.client.ChClient.fetchrow",
    "يوتشكلينت_كلينت_تش_كلينت_فيتشفال": "aiochclient.client.ChClient.fetchval",
    "يوتشكلينت_كلينت_تش_كلينت_فيتشون": "aiochclient.client.ChClient.fetchone",
    "يوتشكلينت_كلينت_تش_كلينت_كرر": "aiochclient.client.ChClient.iterate",
    "يوتشكلينت_كلينت_تش_كلينت_كورسور": "aiochclient.client.ChClient.cursor",
    "يوتشكلينت_كلينت_تش_كلينت_هل_اليف": "aiochclient.client.ChClient.is_alive",
    "يوتشكلينت_كلينت_تش_كلينت_يكسيكوت": "aiochclient.client.ChClient.execute",
    "يوتشكلينت_كلينت_كويري_أنواع": "aiochclient.client.QueryTypes",
    "يوتشكلينت_هتب_كلينتس_ابك_هتب_كلينت_ABC": "aiochclient.http_clients.abc.HttpClientABC",
    "يوتشكلينت_هتب_كلينتس_ابك_هتب_كلينت_ABC_أغلق": "aiochclient.http_clients.abc.HttpClientABC.close",
    "يوتشكلينت_هتب_كلينتس_ابك_هتب_كلينت_ABC_بوست_ريتورن_أسطر": "aiochclient.http_clients.abc.HttpClientABC.post_return_lines",
    "يوتشكلينت_هتب_كلينتس_ابك_هتب_كلينت_ABC_بوست_نو_ريتورن": "aiochclient.http_clients.abc.HttpClientABC.post_no_return",
    "يوتشكلينت_هتب_كلينتس_ابك_هتب_كلينت_ABC_تشوس_هتب_كلينت": "aiochclient.http_clients.abc.HttpClientABC.choose_http_client",
    "يوتشكلينت_هتب_كلينتس_ابك_هتب_كلينت_ABC_جلب": "aiochclient.http_clients.abc.HttpClientABC.get",
    "يوتشكلينت_هتب_كلينتس_هتبكس_هتبكس_هتب_كلينت": "aiochclient.http_clients.httpx.HttpxHttpClient",
    "يوتشكلينت_هتب_كلينتس_هتبكس_هتبكس_هتب_كلينت_أغلق": "aiochclient.http_clients.httpx.HttpxHttpClient.close",
    "يوتشكلينت_هتب_كلينتس_هتبكس_هتبكس_هتب_كلينت_بوست_ريتورن_أسطر": "aiochclient.http_clients.httpx.HttpxHttpClient.post_return_lines",
    "يوتشكلينت_هتب_كلينتس_هتبكس_هتبكس_هتب_كلينت_بوست_نو_ريتورن": "aiochclient.http_clients.httpx.HttpxHttpClient.post_no_return",
    "يوتشكلينت_هتب_كلينتس_هتبكس_هتبكس_هتب_كلينت_جلب": "aiochclient.http_clients.httpx.HttpxHttpClient.get",
    "يوتشكلينت_هتب_كلينتس_يوهتب_يوهتب_هتب_كلينت": "aiochclient.http_clients.aiohttp.AiohttpHttpClient",
    "يوتشكلينت_هتب_كلينتس_يوهتب_يوهتب_هتب_كلينت_أغلق": "aiochclient.http_clients.aiohttp.AiohttpHttpClient.close",
    "يوتشكلينت_هتب_كلينتس_يوهتب_يوهتب_هتب_كلينت_بوست_ريتورن_أسطر": "aiochclient.http_clients.aiohttp.AiohttpHttpClient.post_return_lines",
    "يوتشكلينت_هتب_كلينتس_يوهتب_يوهتب_هتب_كلينت_بوست_نو_ريتورن": "aiochclient.http_clients.aiohttp.AiohttpHttpClient.post_no_return",
    "يوتشكلينت_هتب_كلينتس_يوهتب_يوهتب_هتب_كلينت_جلب": "aiochclient.http_clients.aiohttp.AiohttpHttpClient.get",
    "يوتشكلينت_يكسيبتيونس_تش_كلينت_خطأ": "aiochclient.exceptions.ChClientError",
}

AIOCHCLIENT_CONSTS = {
    "يوتشكلينت_أنواع_أساس_نوع_ARR_CLS": "aiochclient.types.BaseType.ARR_CLS",
    "يوتشكلينت_أنواع_أساس_نوع_ARR_OP": "aiochclient.types.BaseType.ARR_OP",
    "يوتشكلينت_أنواع_أساس_نوع_CM": "aiochclient.types.BaseType.CM",
    "يوتشكلينت_أنواع_أساس_نوع_DQ": "aiochclient.types.BaseType.DQ",
    "يوتشكلينت_أنواع_أساس_نوع_TUP_CLS": "aiochclient.types.BaseType.TUP_CLS",
    "يوتشكلينت_أنواع_أساس_نوع_TUP_OP": "aiochclient.types.BaseType.TUP_OP",
    "يوتشكلينت_أنواع_أساس_نوع_يسكاب_OP": "aiochclient.types.BaseType.ESCAPE_OP",
}

IMPORT_MODULES = ['aiochclient', 'aiochclient.client', 'aiochclient.exceptions', 'aiochclient.http_clients.abc', 'aiochclient.http_clients.aiohttp', 'aiochclient.http_clients.httpx', 'aiochclient.records', 'aiochclient.sql', 'aiochclient.types']
IMPORT_CHECK = r"(?<![\w.])(?:aiochclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOCHCLIENT_HELP = [
    "# aiochclient - مكتبة aiochclient للغة APL",
]

_AIOCHCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiochclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOCHCLIENT_CONSTS:
        return AIOCHCLIENT_CONSTS[word]
    if word in AIOCHCLIENT_FUNCS:
        return AIOCHCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOCHCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOCHCLIENT_TOKEN.sub(_aiochclient_replace, text)
