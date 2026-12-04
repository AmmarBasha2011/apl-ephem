"""مولّد تلقائياً — مكتبة ephem لـ APL.

مكتبة ephem للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ephem، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

EPHEM_FUNCS = {
    "يفيم_أبداً_وب_خطأ": "ephem.NeverUpError",
    "يفيم_إلى_تيميزون": "ephem.to_timezone",
    "يفيم_اريل": "ephem.Ariel",
    "يفيم_التالي_آخر_كوارتير_مون": "ephem.next_last_quarter_moon",
    "يفيم_التالي_أول_كوارتير_مون": "ephem.next_first_quarter_moon",
    "يفيم_التالي_اوتومنال_يكوينوكس": "ephem.next_autumnal_equinox",
    "يفيم_التالي_جديد_مون": "ephem.next_new_moon",
    "يفيم_التالي_سولستيك": "ephem.next_solstice",
    "يفيم_التالي_سومير_سولستيك": "ephem.next_summer_solstice",
    "يفيم_التالي_فول_مون": "ephem.next_full_moon",
    "يفيم_التالي_فيرنال_يكوينوكس": "ephem.next_vernal_equinox",
    "يفيم_التالي_وينتير_سولستيك": "ephem.next_winter_solstice",
    "يفيم_التالي_يكوينوكس": "ephem.next_equinox",
    "يفيم_انجل": "ephem.Angle",
    "يفيم_بارابوليك_بودي": "ephem.ParabolicBody",
    "يفيم_بريفياوس_آخر_كوارتير_مون": "ephem.previous_last_quarter_moon",
    "يفيم_بريفياوس_أول_كوارتير_مون": "ephem.previous_first_quarter_moon",
    "يفيم_بريفياوس_اوتومنال_يكوينوكس": "ephem.previous_autumnal_equinox",
    "يفيم_بريفياوس_جديد_مون": "ephem.previous_new_moon",
    "يفيم_بريفياوس_سولستيك": "ephem.previous_solstice",
    "يفيم_بريفياوس_سومير_سولستيك": "ephem.previous_summer_solstice",
    "يفيم_بريفياوس_فول_مون": "ephem.previous_full_moon",
    "يفيم_بريفياوس_فيرنال_يكوينوكس": "ephem.previous_vernal_equinox",
    "يفيم_بريفياوس_وينتير_سولستيك": "ephem.previous_winter_solstice",
    "يفيم_بريفياوس_يكوينوكس": "ephem.previous_equinox",
    "يفيم_بلانيت": "ephem.Planet",
    "يفيم_بلانيت_مون": "ephem.PlanetMoon",
    "يفيم_بلانيت_مون_انسخ": "ephem.PlanetMoon.copy",
    "يفيم_بلانيت_مون_بارالاكتيك_انجل": "ephem.PlanetMoon.parallactic_angle",
    "يفيم_بلانيت_مون_كومبوت": "ephem.PlanetMoon.compute",
    "يفيم_بلانيت_مون_وريتيدب": "ephem.PlanetMoon.writedb",
    "يفيم_بلوتو": "ephem.Pluto",
    "يفيم_بودي": "ephem.Body",
    "يفيم_بودي_انسخ": "ephem.Body.copy",
    "يفيم_بودي_بارالاكتيك_انجل": "ephem.Body.parallactic_angle",
    "يفيم_بودي_كومبوت": "ephem.Body.compute",
    "يفيم_بودي_وريتيدب": "ephem.Body.writedb",
    "يفيم_تاريخ": "ephem.Date",
    "يفيم_تاريخ_تاريخ_ووقت": "ephem.Date.datetime",
    "يفيم_تاريخ_تريبل": "ephem.Date.triple",
    "يفيم_تاريخ_صف": "ephem.Date.tuple",
    "يفيم_تيتان": "ephem.Titan",
    "يفيم_تيتانيا": "ephem.Titania",
    "يفيم_تيثيس": "ephem.Tethys",
    "يفيم_ثابت_بودي": "ephem.FixedBody",
    "يفيم_جالاكتيك": "ephem.Galactic",
    "يفيم_جالاكتيك_إلى_راديك": "ephem.Galactic.to_radec",
    "يفيم_جالاكتيك_فروم_راديك": "ephem.Galactic.from_radec",
    "يفيم_جانيميد": "ephem.Ganymede",
    "يفيم_جوبيتير": "ephem.Jupiter",
    "يفيم_دائماً_وب_خطأ": "ephem.AlwaysUpError",
    "يفيم_ديموس": "ephem.Deimos",
    "يفيم_ديون": "ephem.Dione",
    "يفيم_رهي": "ephem.Rhea",
    "يفيم_ساتورن": "ephem.Saturn",
    "يفيم_ستار": "ephem.star",
    "يفيم_ستارس_ستار": "ephem.stars.star",
    "يفيم_سون": "ephem.Sun",
    "يفيم_سيتي": "ephem.city",
    "يفيم_سيتيس_سيتي": "ephem.cities.city",
    "يفيم_سيتيس_لوكوب": "ephem.cities.lookup",
    "يفيم_سيتيس_لوكوب_ويث_جيوناميس": "ephem.cities.lookup_with_geonames",
    "يفيم_سيركومبولار_خطأ": "ephem.CircumpolarError",
    "يفيم_فوبوس": "ephem.Phobos",
    "يفيم_فينوس": "ephem.Venus",
    "يفيم_كاليستو": "ephem.Callisto",
    "يفيم_كوردينات": "ephem.Coordinate",
    "يفيم_لوكالتيم": "ephem.localtime",
    "يفيم_لون_لات_كوردينات": "ephem.LonLatCoordinate",
    "يفيم_لون_لات_كوردينات_جلب": "ephem.LonLatCoordinate.get",
    "يفيم_لون_لات_كوردينات_ضبط": "ephem.LonLatCoordinate.set",
    "يفيم_مارس": "ephem.Mars",
    "يفيم_مون": "ephem.Moon",
    "يفيم_ميراندا": "ephem.Miranda",
    "يفيم_ميركوري": "ephem.Mercury",
    "يفيم_ميماس": "ephem.Mimas",
    "يفيم_نيبتون": "ephem.Neptune",
    "يفيم_نيوتون": "ephem.newton",
    "يفيم_هوليدي": "ephem.holiday",
    "يفيم_هيبيربوليك_بودي": "ephem.HyperbolicBody",
    "يفيم_هيبيريون": "ephem.Hyperion",
    "يفيم_وبسيرفير": "ephem.Observer",
    "يفيم_وبسيرفير_التالي_انتيترانسيت": "ephem.Observer.next_antitransit",
    "يفيم_وبسيرفير_التالي_باس": "ephem.Observer.next_pass",
    "يفيم_وبسيرفير_التالي_ترانسيت": "ephem.Observer.next_transit",
    "يفيم_وبسيرفير_التالي_ريسينج": "ephem.Observer.next_rising",
    "يفيم_وبسيرفير_التالي_سيتينج": "ephem.Observer.next_setting",
    "يفيم_وبسيرفير_انسخ": "ephem.Observer.copy",
    "يفيم_وبسيرفير_بريفياوس_انتيترانسيت": "ephem.Observer.previous_antitransit",
    "يفيم_وبسيرفير_بريفياوس_ترانسيت": "ephem.Observer.previous_transit",
    "يفيم_وبسيرفير_بريفياوس_ريسينج": "ephem.Observer.previous_rising",
    "يفيم_وبسيرفير_بريفياوس_سيتينج": "ephem.Observer.previous_setting",
    "يفيم_وبسيرفير_ديسالو_سيركومبولار": "ephem.Observer.disallow_circumpolar",
    "يفيم_وبسيرفير_كومبوت_بريسور": "ephem.Observer.compute_pressure",
    "يفيم_وبيرون": "ephem.Oberon",
    "يفيم_ورانوس": "ephem.Uranus",
    "يفيم_ومبريل": "ephem.Umbriel",
    "يفيم_يابيتوس": "ephem.Iapetus",
    "يفيم_يرث_ساتيليت": "ephem.EarthSatellite",
    "يفيم_يكليبتيك": "ephem.Ecliptic",
    "يفيم_يكليبتيك_إلى_راديك": "ephem.Ecliptic.to_radec",
    "يفيم_يكليبتيك_فروم_راديك": "ephem.Ecliptic.from_radec",
    "يفيم_يكواتوريال": "ephem.Equatorial",
    "يفيم_يكواتوريال_إلى_راديك": "ephem.Equatorial.to_radec",
    "يفيم_يكواتوريال_جلب": "ephem.Equatorial.get",
    "يفيم_يكواتوريال_ضبط": "ephem.Equatorial.set",
    "يفيم_يكواتوريال_فروم_راديك": "ephem.Equatorial.from_radec",
    "يفيم_يليبتيكال_بودي": "ephem.EllipticalBody",
    "يفيم_ينسيلادوس": "ephem.Enceladus",
    "يفيم_يو": "ephem.Io",
    "يفيم_يوروبا": "ephem.Europa",
}

EPHEM_CONSTS = {
    "يفيم_B1900": "ephem.B1900",
    "يفيم_B1950": "ephem.B1950",
    "يفيم_J2000": "ephem.J2000",
}

IMPORT_MODULES = ['ephem', 'ephem.cities', 'ephem.stars']
IMPORT_CHECK = r"(?<![\w.])(?:ephem)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

EPHEM_HELP = [
    "# ephem - مكتبة ephem للغة APL",
]

_EPHEM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ephem_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in EPHEM_CONSTS:
        return EPHEM_CONSTS[word]
    if word in EPHEM_FUNCS:
        return EPHEM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def EPHEM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _EPHEM_TOKEN.sub(_ephem_replace, text)
