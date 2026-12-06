"""مولّد تلقائياً — مكتبة habanero لـ APL.

مكتبة habanero للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية habanero، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HABANERO_FUNCS = {
    "هابانيرو_رتّب_فاليدات_رتّب": "habanero.sort.validate_sort",
    "هابانيرو_ريسبونس_وركس": "habanero.response.Works",
    "هابانيرو_ريسبونس_وركس_إجمالي_ريسولتس": "habanero.response.Works.total_results",
    "هابانيرو_ريسبونس_وركس_ستاتوس": "habanero.response.Works.status",
    "هابانيرو_ريسبونس_وركس_عناصر": "habanero.response.Works.items",
    "هابانيرو_ريسبونس_وركس_عناصر_بير_باج": "habanero.response.Works.items_per_page",
    "هابانيرو_ريسبونس_وركس_كويري": "habanero.response.Works.query",
    "هابانيرو_ريسبونس_وركس_لينكس": "habanero.response.Works.links",
    "هابانيرو_ريسبونس_وركس_ميساج": "habanero.response.Works.message",
    "هابانيرو_ريسبونس_وركس_ميساج_فيرسيون": "habanero.response.Works.message_version",
    "هابانيرو_ريسبونس_وركس_ميساج_نوع": "habanero.response.Works.message_type",
    "هابانيرو_ريكويست_ريكويست": "habanero.request.request",
    "هابانيرو_ريكويست_كلاس_ريكويست": "habanero.request_class.Request",
    "هابانيرو_ريكويست_كلاس_ريكويست_دو_ريكويست": "habanero.request_class.Request.do_request",
    "هابانيرو_سيليكت_فاليدات_سيليكت": "habanero.select.validate_select",
    "هابانيرو_فاسيتس_فاليدات_فاسيتس": "habanero.facets.validate_facets",
    "هابانيرو_فيلتيرهاندلير_رينام_مفاتيح": "habanero.filterhandler.rename_keys",
    "هابانيرو_فيلتيرهاندلير_سويتش": "habanero.filterhandler.switch",
    "هابانيرو_فيلتيرهاندلير_سويتش_فيلتيرس": "habanero.filterhandler.switch_filters",
    "هابانيرو_فيلتيرهاندلير_صفّي_هاندلير": "habanero.filterhandler.filter_handler",
    "هابانيرو_فيلد_كويريس_فاليدات_فيلد_كويريس": "habanero.field_queries.validate_field_queries",
    "هابانيرو_كاونتس_كاونتس_سيتاتيون_عدد": "habanero.counts.counts.citation_count",
    "هابانيرو_كروسريف_كروسريف_كروسريف": "habanero.crossref.crossref.Crossref",
    "هابانيرو_كروسريف_كروسريف_كروسريف_أنواع": "habanero.crossref.crossref.Crossref.types",
    "هابانيرو_كروسريف_كروسريف_كروسريف_بريفيكسيس": "habanero.crossref.crossref.Crossref.prefixes",
    "هابانيرو_كروسريف_كروسريف_كروسريف_جاورنالس": "habanero.crossref.crossref.Crossref.journals",
    "هابانيرو_كروسريف_كروسريف_كروسريف_ريجيستراتيون_اجينسي": "habanero.crossref.crossref.Crossref.registration_agency",
    "هابانيرو_كروسريف_كروسريف_كروسريف_صفّي_ديتيلس": "habanero.crossref.crossref.Crossref.filter_details",
    "هابانيرو_كروسريف_كروسريف_كروسريف_صفّي_ناميس": "habanero.crossref.crossref.Crossref.filter_names",
    "هابانيرو_كروسريف_كروسريف_كروسريف_عشوائي_دويس": "habanero.crossref.crossref.Crossref.random_dois",
    "هابانيرو_كروسريف_كروسريف_كروسريف_فونديرس": "habanero.crossref.crossref.Crossref.funders",
    "هابانيرو_كروسريف_كروسريف_كروسريف_ليسينسيس": "habanero.crossref.crossref.Crossref.licenses",
    "هابانيرو_كروسريف_كروسريف_كروسريف_ميمبيرس": "habanero.crossref.crossref.Crossref.members",
    "هابانيرو_كروسريف_كروسريف_كروسريف_وركس": "habanero.crossref.crossref.Crossref.works",
    "هابانيرو_كروسريف_وركسكونتينير_وركس_كونتينير": "habanero.crossref.workscontainer.WorksContainer",
    "هابانيرو_كروسريف_وركسكونتينير_وركس_كونتينير_وركس_هاندلير": "habanero.crossref.workscontainer.WorksContainer.works_handler",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري": "habanero.crossref.worksquery.WorksQuery",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_أنواع": "habanero.crossref.worksquery.WorksQuery.types",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_بريفيكسيس": "habanero.crossref.worksquery.WorksQuery.prefixes",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_جاورنالس": "habanero.crossref.worksquery.WorksQuery.journals",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_حد": "habanero.crossref.worksquery.WorksQuery.limit",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_رتّب": "habanero.crossref.worksquery.WorksQuery.sort",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_سيليكت": "habanero.crossref.worksquery.WorksQuery.select",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_صفّي": "habanero.crossref.worksquery.WorksQuery.filter",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_عدد": "habanero.crossref.worksquery.WorksQuery.count",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_فاسيت": "habanero.crossref.worksquery.WorksQuery.facet",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_فونديرس": "habanero.crossref.worksquery.WorksQuery.funders",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_كورسور": "habanero.crossref.worksquery.WorksQuery.cursor",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_كويري": "habanero.crossref.worksquery.WorksQuery.query",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_ميمبيرس": "habanero.crossref.worksquery.WorksQuery.members",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_وردير": "habanero.crossref.worksquery.WorksQuery.order",
    "هابانيرو_كروسريف_وركسكويري_وركس_كويري_يكسيكوت": "habanero.crossref.worksquery.WorksQuery.execute",
    "هابانيرو_كن_ستيليس_كسل_ستيليس": "habanero.cn.styles.csl_styles",
    "هابانيرو_كن_كن_كونتينت_نيجوتياتيون": "habanero.cn.cn.content_negotiation",
    "هابانيرو_كنريكويست_CN_ريكويست": "habanero.cnrequest.CNRequest",
    "هابانيرو_كنريكويست_فيكس_بيبتيكس": "habanero.cnrequest.fix_bibtex",
    "هابانيرو_كنريكويست_ماك_ريكويست": "habanero.cnrequest.make_request",
    "هابانيرو_نوركس_نو_وركس": "habanero.noworks.NoWorks",
    "هابانيرو_نوركس_نو_وركس_ستاتوس": "habanero.noworks.NoWorks.status",
    "هابانيرو_نوركس_نو_وركس_ميساج": "habanero.noworks.NoWorks.message",
    "هابانيرو_نوركس_نو_وركس_ميساج_فيرسيون": "habanero.noworks.NoWorks.message_version",
    "هابانيرو_نوركس_نو_وركس_ميساج_نوع": "habanero.noworks.NoWorks.message_type",
    "هابانيرو_هابانيرو_وتيلس_بارس_جسون_ير": "habanero.habanero_utils.parse_json_err",
    "هابانيرو_هابانيرو_وتيلس_تشيك_جسون": "habanero.habanero_utils.check_json",
    "هابانيرو_هابانيرو_وتيلس_تشيك_كوارجس": "habanero.habanero_utils.check_kwargs",
    "هابانيرو_هابانيرو_وتيلس_رينام_كويري_فيلتيرس": "habanero.habanero_utils.rename_query_filters",
    "هابانيرو_هابانيرو_وتيلس_سوب_نص": "habanero.habanero_utils.sub_str",
    "هابانيرو_هابانيرو_وتيلس_سويتش_كلاسيس": "habanero.habanero_utils.switch_classes",
    "هابانيرو_هابانيرو_وتيلس_صفّي_قاموس": "habanero.habanero_utils.filter_dict",
    "هابانيرو_هابانيرو_وتيلس_كونفيرتير": "habanero.habanero_utils.converter",
    "هابانيرو_هابانيرو_وتيلس_ماك_وا": "habanero.habanero_utils.make_ua",
    "هابانيرو_هابانيرو_وتيلس_هل_جسون": "habanero.habanero_utils.is_json",
    "هابانيرو_هابانيرو_وتيلس_يفيلسيستر": "habanero.habanero_utils.ifelsestr",
    "هابانيرو_يكسيبتيونس_خطأ": "habanero.exceptions.Error",
    "هابانيرو_يكسيبتيونس_ريكويست_خطأ": "habanero.exceptions.RequestError",
}

HABANERO_CONSTS = {
    "هابانيرو_كن_كن_CN_BASE_URL": "habanero.cn.cn.CN_BASE_URL",
    "هابانيرو_كن_كونستانتس_CN_BASE_URL": "habanero.cn.constants.CN_BASE_URL",
}

IMPORT_MODULES = ['habanero', 'habanero.cn.cn', 'habanero.cn.constants', 'habanero.cn.styles', 'habanero.cnrequest', 'habanero.counts.counts', 'habanero.crossref.crossref', 'habanero.crossref.workscontainer', 'habanero.crossref.worksquery', 'habanero.exceptions', 'habanero.facets', 'habanero.field_queries', 'habanero.filterhandler', 'habanero.habanero_utils', 'habanero.noworks', 'habanero.request', 'habanero.request_class', 'habanero.response', 'habanero.select', 'habanero.sort']
IMPORT_CHECK = r"(?<![\w.])(?:habanero)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HABANERO_HELP = [
    "# habanero - مكتبة habanero للغة APL",
]

_HABANERO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _habanero_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HABANERO_CONSTS:
        return HABANERO_CONSTS[word]
    if word in HABANERO_FUNCS:
        return HABANERO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HABANERO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HABANERO_TOKEN.sub(_habanero_replace, text)
