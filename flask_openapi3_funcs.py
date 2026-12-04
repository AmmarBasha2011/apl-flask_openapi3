"""مولّد تلقائياً — مكتبة flask_openapi3 لـ APL.

مكتبة flask_openapi3 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_openapi3، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_OPENAPI3_FUNCS = {
    "فلاسك_وبينابي_3_بلوجينس_أساس_بلوجين": "flask_openapi3.plugins.BasePlugin",
    "فلاسك_وبينابي_3_بلوجينس_أساس_بلوجين_ريجيستير": "flask_openapi3.plugins.BasePlugin.register",
    "فلاسك_وبينابي_3_بلويبرينت_API_بلويبرينت": "flask_openapi3.blueprint.APIBlueprint",
    "فلاسك_وبينابي_3_بلويبرينت_API_بلويبرينت_ريجيستير_ابي": "flask_openapi3.blueprint.APIBlueprint.register_api",
    "فلاسك_وبينابي_3_ريكويست_فاليدات_ريكويست": "flask_openapi3.request.validate_request",
    "فلاسك_وبينابي_3_سكافولد_API_سكافولد": "flask_openapi3.scaffold.APIScaffold",
    "فلاسك_وبينابي_3_سكافولد_API_سكافولد_إنشاء_عرض_فونك": "flask_openapi3.scaffold.APIScaffold.create_view_func",
    "فلاسك_وبينابي_3_سكافولد_API_سكافولد_احذف": "flask_openapi3.scaffold.APIScaffold.delete",
    "فلاسك_وبينابي_3_سكافولد_API_سكافولد_باتش": "flask_openapi3.scaffold.APIScaffold.patch",
    "فلاسك_وبينابي_3_سكافولد_API_سكافولد_بوت": "flask_openapi3.scaffold.APIScaffold.put",
    "فلاسك_وبينابي_3_سكافولد_API_سكافولد_بوست": "flask_openapi3.scaffold.APIScaffold.post",
    "فلاسك_وبينابي_3_سكافولد_API_سكافولد_جلب": "flask_openapi3.scaffold.APIScaffold.get",
    "فلاسك_وبينابي_3_سكافولد_API_سكافولد_جلب_فاليدات_ريسبونس": "flask_openapi3.scaffold.APIScaffold.get_validate_response",
    "فلاسك_وبينابي_3_سكافولد_API_سكافولد_ريجيستير_ابي": "flask_openapi3.scaffold.APIScaffold.register_api",
    "فلاسك_وبينابي_3_عرض_API_عرض": "flask_openapi3.view.APIView",
    "فلاسك_وبينابي_3_عرض_API_عرض_دوك": "flask_openapi3.view.APIView.doc",
    "فلاسك_وبينابي_3_عرض_API_عرض_راوت": "flask_openapi3.view.APIView.route",
    "فلاسك_وبينابي_3_عرض_API_عرض_ريجيستير": "flask_openapi3.view.APIView.register",
    "فلاسك_وبينابي_3_موديلس_API_سبيك": "flask_openapi3.models.APISpec",
    "فلاسك_وبينابي_3_موديلس_O_اوث_إعداد": "flask_openapi3.models.OAuthConfig",
    "فلاسك_وبينابي_3_موديلس_باراميتير_باراميتير": "flask_openapi3.models.parameter.Parameter",
    "فلاسك_وبينابي_3_موديلس_باراميتير_ين_نوع_باراميتير_ين_نوع": "flask_openapi3.models.parameter_in_type.ParameterInType",
    "فلاسك_وبينابي_3_موديلس_بيانات_نوع_بيانات_نوع": "flask_openapi3.models.data_type.DataType",
    "فلاسك_وبينابي_3_موديلس_تاج_تاج": "flask_openapi3.models.tag.Tag",
    "فلاسك_وبينابي_3_موديلس_ديسكريميناتور_ديسكريميناتور": "flask_openapi3.models.discriminator.Discriminator",
    "فلاسك_وبينابي_3_موديلس_راو_موديل": "flask_openapi3.models.RawModel",
    "فلاسك_وبينابي_3_موديلس_ريسبونس_ريسبونس": "flask_openapi3.models.response.Response",
    "فلاسك_وبينابي_3_موديلس_ريفيرينك_ريفيرينك": "flask_openapi3.models.reference.Reference",
    "فلاسك_وبينابي_3_موديلس_ريكويست_بودي_ريكويست_بودي": "flask_openapi3.models.request_body.RequestBody",
    "فلاسك_وبينابي_3_موديلس_ستشيما_ستشيما": "flask_openapi3.models.schema.Schema",
    "فلاسك_وبينابي_3_موديلس_ستيل_قيم_ستيل_قيم": "flask_openapi3.models.style_values.StyleValues",
    "فلاسك_وبينابي_3_موديلس_سيرفير_سيرفير": "flask_openapi3.models.server.Server",
    "فلاسك_وبينابي_3_موديلس_سيرفير_فاريابل_سيرفير_فاريابل": "flask_openapi3.models.server_variable.ServerVariable",
    "فلاسك_وبينابي_3_موديلس_سيكوريتي_ستشيم_سيكوريتي_ستشيم": "flask_openapi3.models.security_scheme.SecurityScheme",
    "فلاسك_وبينابي_3_موديلس_سيكوريتي_ستشيم_ين_نوع_سيكوريتي_ستشيم_ين_نوع": "flask_openapi3.models.security_scheme_in_type.SecuritySchemeInType",
    "فلاسك_وبينابي_3_موديلس_فاليداتيون_خطأ_فاليداتيون_خطأ_موديل": "flask_openapi3.models.validation_error.ValidationErrorModel",
    "فلاسك_وبينابي_3_موديلس_كسمل_XML": "flask_openapi3.models.xml.XML",
    "فلاسك_وبينابي_3_موديلس_كومبونينتس_كومبونينتس": "flask_openapi3.models.components.Components",
    "فلاسك_وبينابي_3_موديلس_كونتاكت_كونتاكت": "flask_openapi3.models.contact.Contact",
    "فلاسك_وبينابي_3_موديلس_ليسينس_ليسينس": "flask_openapi3.models.license.License",
    "فلاسك_وبينابي_3_موديلس_لينك_لينك": "flask_openapi3.models.link.Link",
    "فلاسك_وبينابي_3_موديلس_مسار_عنصر_مسار_عنصر": "flask_openapi3.models.path_item.PathItem",
    "فلاسك_وبينابي_3_موديلس_معلومات_معلومات": "flask_openapi3.models.info.Info",
    "فلاسك_وبينابي_3_موديلس_ملف_ملف_ستوراج": "flask_openapi3.models.file.FileStorage",
    "فلاسك_وبينابي_3_موديلس_ملف_ملف_ستوراج_فاليدات": "flask_openapi3.models.file.FileStorage.validate",
    "فلاسك_وبينابي_3_موديلس_ميديا_نوع_ميديا_نوع": "flask_openapi3.models.media_type.MediaType",
    "فلاسك_وبينابي_3_موديلس_هيدير_هيدير": "flask_openapi3.models.header.Header",
    "فلاسك_وبينابي_3_موديلس_وبيراتيون_وبيراتيون": "flask_openapi3.models.operation.Operation",
    "فلاسك_وبينابي_3_موديلس_وث_فلو_O_اوث_فلو": "flask_openapi3.models.oauth_flow.OAuthFlow",
    "فلاسك_وبينابي_3_موديلس_وث_فلوس_O_اوث_فلوس": "flask_openapi3.models.oauth_flows.OAuthFlows",
    "فلاسك_وبينابي_3_موديلس_يكسامبل_يكسامبل": "flask_openapi3.models.example.Example",
    "فلاسك_وبينابي_3_موديلس_يكستيرنال_دوكومينتاتيون_يكستيرنال_دوكومينتاتيون": "flask_openapi3.models.external_documentation.ExternalDocumentation",
    "فلاسك_وبينابي_3_موديلس_ينكودينج_ينكودينج": "flask_openapi3.models.encoding.Encoding",
    "فلاسك_وبينابي_3_وبينابي_افتح_API": "flask_openapi3.openapi.OpenAPI",
    "فلاسك_وبينابي_3_وبينابي_افتح_API_جينيرات_سبيك_جسون": "flask_openapi3.openapi.OpenAPI.generate_spec_json",
    "فلاسك_وبينابي_3_وبينابي_افتح_API_ريجيستير_ابي": "flask_openapi3.openapi.OpenAPI.register_api",
    "فلاسك_وبينابي_3_وبينابي_افتح_API_ريجيستير_ابي_عرض": "flask_openapi3.openapi.OpenAPI.register_api_view",
    "فلاسك_وبينابي_3_وتيلس_بارس_اند_ستور_تاجس": "flask_openapi3.utils.parse_and_store_tags",
    "فلاسك_وبينابي_3_وتيلس_بارس_باراميتيرس": "flask_openapi3.utils.parse_parameters",
    "فلاسك_وبينابي_3_وتيلس_بارس_بودي": "flask_openapi3.utils.parse_body",
    "فلاسك_وبينابي_3_وتيلس_بارس_رول": "flask_openapi3.utils.parse_rule",
    "فلاسك_وبينابي_3_وتيلس_بارس_فورم": "flask_openapi3.utils.parse_form",
    "فلاسك_وبينابي_3_وتيلس_بارس_كوكي": "flask_openapi3.utils.parse_cookie",
    "فلاسك_وبينابي_3_وتيلس_بارس_كويري": "flask_openapi3.utils.parse_query",
    "فلاسك_وبينابي_3_وتيلس_بارس_مسار": "flask_openapi3.utils.parse_path",
    "فلاسك_وبينابي_3_وتيلس_بارس_ميثود": "flask_openapi3.utils.parse_method",
    "فلاسك_وبينابي_3_وتيلس_بارس_هيدير": "flask_openapi3.utils.parse_header",
    "فلاسك_وبينابي_3_وتيلس_جلب_ريسبونسيس": "flask_openapi3.utils.get_responses",
    "فلاسك_وبينابي_3_وتيلس_جلب_موديل_ستشيما": "flask_openapi3.utils.get_model_schema",
    "فلاسك_وبينابي_3_وتيلس_جلب_وبيراتيون": "flask_openapi3.utils.get_operation",
    "فلاسك_وبينابي_3_وتيلس_جلب_وبيراتيون_يد_فور_مسار": "flask_openapi3.utils.get_operation_id_for_path",
    "فلاسك_وبينابي_3_وتيلس_شغّل_فاليدات_ريسبونس": "flask_openapi3.utils.run_validate_response",
    "فلاسك_وبينابي_3_وتيلس_كونفيرت_ريسبونسيس_مفتاح_إلى_نص": "flask_openapi3.utils.convert_responses_key_to_string",
    "فلاسك_وبينابي_3_وتيلس_ماك_فاليداتيون_خطأ_ريسبونس": "flask_openapi3.utils.make_validation_error_response",
    "فلاسك_وبينابي_3_وتيلس_نورماليز_اسم": "flask_openapi3.utils.normalize_name",
}

FLASK_OPENAPI3_CONSTS = {
    "فلاسك_وبينابي_3_موديلس_باراميتير_ين_نوع_باراميتير_ين_نوع_PATH": "flask_openapi3.models.parameter_in_type.ParameterInType.PATH",
    "فلاسك_وبينابي_3_موديلس_باراميتير_ين_نوع_باراميتير_ين_نوع_QUERY": "flask_openapi3.models.parameter_in_type.ParameterInType.QUERY",
    "فلاسك_وبينابي_3_موديلس_باراميتير_ين_نوع_باراميتير_ين_نوع_كوكي": "flask_openapi3.models.parameter_in_type.ParameterInType.COOKIE",
    "فلاسك_وبينابي_3_موديلس_باراميتير_ين_نوع_باراميتير_ين_نوع_هيدير": "flask_openapi3.models.parameter_in_type.ParameterInType.HEADER",
    "فلاسك_وبينابي_3_موديلس_بيانات_نوع_بيانات_نوع_ARRAY": "flask_openapi3.models.data_type.DataType.ARRAY",
    "فلاسك_وبينابي_3_موديلس_بيانات_نوع_بيانات_نوع_بولين": "flask_openapi3.models.data_type.DataType.BOOLEAN",
    "فلاسك_وبينابي_3_موديلس_بيانات_نوع_بيانات_نوع_رقم": "flask_openapi3.models.data_type.DataType.NUMBER",
    "فلاسك_وبينابي_3_موديلس_بيانات_نوع_بيانات_نوع_نص": "flask_openapi3.models.data_type.DataType.STRING",
    "فلاسك_وبينابي_3_موديلس_بيانات_نوع_بيانات_نوع_وبجيكت": "flask_openapi3.models.data_type.DataType.OBJECT",
    "فلاسك_وبينابي_3_موديلس_بيانات_نوع_بيانات_نوع_ينتيجير": "flask_openapi3.models.data_type.DataType.INTEGER",
    "فلاسك_وبينابي_3_موديلس_رد_نداء_TYPE_تشيكينج": "flask_openapi3.models.callback.TYPE_CHECKING",
    "فلاسك_وبينابي_3_موديلس_سيكوريتي_ستشيم_ين_نوع_سيكوريتي_ستشيم_ين_نوع_QUERY": "flask_openapi3.models.security_scheme_in_type.SecuritySchemeInType.QUERY",
    "فلاسك_وبينابي_3_موديلس_سيكوريتي_ستشيم_ين_نوع_سيكوريتي_ستشيم_ين_نوع_كوكي": "flask_openapi3.models.security_scheme_in_type.SecuritySchemeInType.COOKIE",
    "فلاسك_وبينابي_3_موديلس_سيكوريتي_ستشيم_ين_نوع_سيكوريتي_ستشيم_ين_نوع_هيدير": "flask_openapi3.models.security_scheme_in_type.SecuritySchemeInType.HEADER",
    "فلاسك_وبينابي_3_موديلس_وبينابي3_REF_بريفيكس": "flask_openapi3.models.OPENAPI3_REF_PREFIX",
    "فلاسك_وبينابي_3_موديلس_وبينابي3_REF_تيمبلات": "flask_openapi3.models.OPENAPI3_REF_TEMPLATE",
    "فلاسك_وبينابي_3_موديلس_ينكودينج_TYPE_تشيكينج": "flask_openapi3.models.encoding.TYPE_CHECKING",
    "فلاسك_وبينابي_3_وبينابي_وبينابي3_REF_بريفيكس": "flask_openapi3.openapi.OPENAPI3_REF_PREFIX",
    "فلاسك_وبينابي_3_وتيلس_وبينابي3_REF_بريفيكس": "flask_openapi3.utils.OPENAPI3_REF_PREFIX",
    "فلاسك_وبينابي_3_وتيلس_وبينابي3_REF_تيمبلات": "flask_openapi3.utils.OPENAPI3_REF_TEMPLATE",
}

IMPORT_MODULES = ['flask_openapi3', 'flask_openapi3.blueprint', 'flask_openapi3.models', 'flask_openapi3.models.callback', 'flask_openapi3.models.components', 'flask_openapi3.models.contact', 'flask_openapi3.models.data_type', 'flask_openapi3.models.discriminator', 'flask_openapi3.models.encoding', 'flask_openapi3.models.example', 'flask_openapi3.models.external_documentation', 'flask_openapi3.models.file', 'flask_openapi3.models.header', 'flask_openapi3.models.info', 'flask_openapi3.models.license', 'flask_openapi3.models.link', 'flask_openapi3.models.media_type', 'flask_openapi3.models.oauth_flow', 'flask_openapi3.models.oauth_flows', 'flask_openapi3.models.operation', 'flask_openapi3.models.parameter', 'flask_openapi3.models.parameter_in_type', 'flask_openapi3.models.path_item', 'flask_openapi3.models.reference', 'flask_openapi3.models.request_body', 'flask_openapi3.models.response', 'flask_openapi3.models.schema', 'flask_openapi3.models.security_scheme', 'flask_openapi3.models.security_scheme_in_type', 'flask_openapi3.models.server', 'flask_openapi3.models.server_variable', 'flask_openapi3.models.style_values', 'flask_openapi3.models.tag', 'flask_openapi3.models.validation_error', 'flask_openapi3.models.xml', 'flask_openapi3.openapi', 'flask_openapi3.plugins', 'flask_openapi3.request', 'flask_openapi3.scaffold', 'flask_openapi3.utils', 'flask_openapi3.view']
IMPORT_CHECK = r"(?<![\w.])(?:flask_openapi3)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_OPENAPI3_HELP = [
    "# flask_openapi3 - مكتبة flask_openapi3 للغة APL",
]

_FLASK_OPENAPI3_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_openapi3_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_OPENAPI3_CONSTS:
        return FLASK_OPENAPI3_CONSTS[word]
    if word in FLASK_OPENAPI3_FUNCS:
        return FLASK_OPENAPI3_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_OPENAPI3_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_OPENAPI3_TOKEN.sub(_flask_openapi3_replace, text)
