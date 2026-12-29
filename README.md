Last updated: 2026-12-04

# مكتبة ephem للغة APL

مكتبة ephem للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ephem`.

## التثبيت

```
عمار مكتبة تحميل ephem
```

أو من داخل مشروعك:

```apl
استورد ephem
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ephem`، فلازم تكون متسطبة:

```
pip install ephem
```

## الكلمات اللي بتضيفها

**114 عنصراً عربياً** (الدوال: 111، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يفيم_أبداً_وب_خطأ` | `ephem.NeverUpError` | دالة |
| `يفيم_إلى_تيميزون` | `ephem.to_timezone` | دالة |
| `يفيم_اريل` | `ephem.Ariel` | دالة |
| `يفيم_التالي_آخر_كوارتير_مون` | `ephem.next_last_quarter_moon` | دالة |
| `يفيم_التالي_أول_كوارتير_مون` | `ephem.next_first_quarter_moon` | دالة |
| `يفيم_التالي_اوتومنال_يكوينوكس` | `ephem.next_autumnal_equinox` | دالة |
| `يفيم_التالي_جديد_مون` | `ephem.next_new_moon` | دالة |
| `يفيم_التالي_سولستيك` | `ephem.next_solstice` | دالة |
| `يفيم_التالي_سومير_سولستيك` | `ephem.next_summer_solstice` | دالة |
| `يفيم_التالي_فول_مون` | `ephem.next_full_moon` | دالة |
| `يفيم_التالي_فيرنال_يكوينوكس` | `ephem.next_vernal_equinox` | دالة |
| `يفيم_التالي_وينتير_سولستيك` | `ephem.next_winter_solstice` | دالة |
| `يفيم_التالي_يكوينوكس` | `ephem.next_equinox` | دالة |
| `يفيم_انجل` | `ephem.Angle` | دالة |
| `يفيم_بارابوليك_بودي` | `ephem.ParabolicBody` | دالة |
| `يفيم_بريفياوس_آخر_كوارتير_مون` | `ephem.previous_last_quarter_moon` | دالة |
| `يفيم_بريفياوس_أول_كوارتير_مون` | `ephem.previous_first_quarter_moon` | دالة |
| `يفيم_بريفياوس_اوتومنال_يكوينوكس` | `ephem.previous_autumnal_equinox` | دالة |
| `يفيم_بريفياوس_جديد_مون` | `ephem.previous_new_moon` | دالة |
| `يفيم_بريفياوس_سولستيك` | `ephem.previous_solstice` | دالة |
| `يفيم_بريفياوس_سومير_سولستيك` | `ephem.previous_summer_solstice` | دالة |
| `يفيم_بريفياوس_فول_مون` | `ephem.previous_full_moon` | دالة |
| `يفيم_بريفياوس_فيرنال_يكوينوكس` | `ephem.previous_vernal_equinox` | دالة |
| `يفيم_بريفياوس_وينتير_سولستيك` | `ephem.previous_winter_solstice` | دالة |
| `يفيم_بريفياوس_يكوينوكس` | `ephem.previous_equinox` | دالة |
| `يفيم_بلانيت` | `ephem.Planet` | دالة |
| `يفيم_بلانيت_مون` | `ephem.PlanetMoon` | دالة |
| `يفيم_بلانيت_مون_انسخ` | `ephem.PlanetMoon.copy` | دالة |
| `يفيم_بلانيت_مون_بارالاكتيك_انجل` | `ephem.PlanetMoon.parallactic_angle` | دالة |
| `يفيم_بلانيت_مون_كومبوت` | `ephem.PlanetMoon.compute` | دالة |
| `يفيم_بلانيت_مون_وريتيدب` | `ephem.PlanetMoon.writedb` | دالة |
| `يفيم_بلوتو` | `ephem.Pluto` | دالة |
| `يفيم_بودي` | `ephem.Body` | دالة |
| `يفيم_بودي_انسخ` | `ephem.Body.copy` | دالة |
| `يفيم_بودي_بارالاكتيك_انجل` | `ephem.Body.parallactic_angle` | دالة |
| `يفيم_بودي_كومبوت` | `ephem.Body.compute` | دالة |
| `يفيم_بودي_وريتيدب` | `ephem.Body.writedb` | دالة |
| `يفيم_تاريخ` | `ephem.Date` | دالة |
| `يفيم_تاريخ_تاريخ_ووقت` | `ephem.Date.datetime` | دالة |
| `يفيم_تاريخ_تريبل` | `ephem.Date.triple` | دالة |
| `يفيم_تاريخ_صف` | `ephem.Date.tuple` | دالة |
| `يفيم_تيتان` | `ephem.Titan` | دالة |
| `يفيم_تيتانيا` | `ephem.Titania` | دالة |
| `يفيم_تيثيس` | `ephem.Tethys` | دالة |
| `يفيم_ثابت_بودي` | `ephem.FixedBody` | دالة |
| `يفيم_جالاكتيك` | `ephem.Galactic` | دالة |
| `يفيم_جالاكتيك_إلى_راديك` | `ephem.Galactic.to_radec` | دالة |
| `يفيم_جالاكتيك_فروم_راديك` | `ephem.Galactic.from_radec` | دالة |
| `يفيم_جانيميد` | `ephem.Ganymede` | دالة |
| `يفيم_جوبيتير` | `ephem.Jupiter` | دالة |
| `يفيم_دائماً_وب_خطأ` | `ephem.AlwaysUpError` | دالة |
| `يفيم_ديموس` | `ephem.Deimos` | دالة |
| `يفيم_ديون` | `ephem.Dione` | دالة |
| `يفيم_رهي` | `ephem.Rhea` | دالة |
| `يفيم_ساتورن` | `ephem.Saturn` | دالة |
| `يفيم_ستار` | `ephem.star` | دالة |
| `يفيم_ستارس_ستار` | `ephem.stars.star` | دالة |
| `يفيم_سون` | `ephem.Sun` | دالة |
| `يفيم_سيتي` | `ephem.city` | دالة |
| `يفيم_سيتيس_سيتي` | `ephem.cities.city` | دالة |
| `يفيم_سيتيس_لوكوب` | `ephem.cities.lookup` | دالة |
| `يفيم_سيتيس_لوكوب_ويث_جيوناميس` | `ephem.cities.lookup_with_geonames` | دالة |
| `يفيم_سيركومبولار_خطأ` | `ephem.CircumpolarError` | دالة |
| `يفيم_فوبوس` | `ephem.Phobos` | دالة |
| `يفيم_فينوس` | `ephem.Venus` | دالة |
| `يفيم_كاليستو` | `ephem.Callisto` | دالة |
| `يفيم_كوردينات` | `ephem.Coordinate` | دالة |
| `يفيم_لوكالتيم` | `ephem.localtime` | دالة |
| `يفيم_لون_لات_كوردينات` | `ephem.LonLatCoordinate` | دالة |
| `يفيم_لون_لات_كوردينات_جلب` | `ephem.LonLatCoordinate.get` | دالة |
| `يفيم_لون_لات_كوردينات_ضبط` | `ephem.LonLatCoordinate.set` | دالة |
| `يفيم_مارس` | `ephem.Mars` | دالة |
| `يفيم_مون` | `ephem.Moon` | دالة |
| `يفيم_ميراندا` | `ephem.Miranda` | دالة |
| `يفيم_ميركوري` | `ephem.Mercury` | دالة |
| `يفيم_ميماس` | `ephem.Mimas` | دالة |
| `يفيم_نيبتون` | `ephem.Neptune` | دالة |
| `يفيم_نيوتون` | `ephem.newton` | دالة |
| `يفيم_هوليدي` | `ephem.holiday` | دالة |
| `يفيم_هيبيربوليك_بودي` | `ephem.HyperbolicBody` | دالة |
| `يفيم_هيبيريون` | `ephem.Hyperion` | دالة |
| `يفيم_وبسيرفير` | `ephem.Observer` | دالة |
| `يفيم_وبسيرفير_التالي_انتيترانسيت` | `ephem.Observer.next_antitransit` | دالة |
| `يفيم_وبسيرفير_التالي_باس` | `ephem.Observer.next_pass` | دالة |
| `يفيم_وبسيرفير_التالي_ترانسيت` | `ephem.Observer.next_transit` | دالة |
| `يفيم_وبسيرفير_التالي_ريسينج` | `ephem.Observer.next_rising` | دالة |
| `يفيم_وبسيرفير_التالي_سيتينج` | `ephem.Observer.next_setting` | دالة |
| `يفيم_وبسيرفير_انسخ` | `ephem.Observer.copy` | دالة |
| `يفيم_وبسيرفير_بريفياوس_انتيترانسيت` | `ephem.Observer.previous_antitransit` | دالة |
| `يفيم_وبسيرفير_بريفياوس_ترانسيت` | `ephem.Observer.previous_transit` | دالة |
| `يفيم_وبسيرفير_بريفياوس_ريسينج` | `ephem.Observer.previous_rising` | دالة |
| `يفيم_وبسيرفير_بريفياوس_سيتينج` | `ephem.Observer.previous_setting` | دالة |
| `يفيم_وبسيرفير_ديسالو_سيركومبولار` | `ephem.Observer.disallow_circumpolar` | دالة |
| `يفيم_وبسيرفير_كومبوت_بريسور` | `ephem.Observer.compute_pressure` | دالة |
| `يفيم_وبيرون` | `ephem.Oberon` | دالة |
| `يفيم_ورانوس` | `ephem.Uranus` | دالة |
| `يفيم_ومبريل` | `ephem.Umbriel` | دالة |
| `يفيم_يابيتوس` | `ephem.Iapetus` | دالة |
| `يفيم_يرث_ساتيليت` | `ephem.EarthSatellite` | دالة |
| `يفيم_يكليبتيك` | `ephem.Ecliptic` | دالة |
| `يفيم_يكليبتيك_إلى_راديك` | `ephem.Ecliptic.to_radec` | دالة |
| `يفيم_يكليبتيك_فروم_راديك` | `ephem.Ecliptic.from_radec` | دالة |
| `يفيم_يكواتوريال` | `ephem.Equatorial` | دالة |
| `يفيم_يكواتوريال_إلى_راديك` | `ephem.Equatorial.to_radec` | دالة |
| `يفيم_يكواتوريال_جلب` | `ephem.Equatorial.get` | دالة |
| `يفيم_يكواتوريال_ضبط` | `ephem.Equatorial.set` | دالة |
| `يفيم_يكواتوريال_فروم_راديك` | `ephem.Equatorial.from_radec` | دالة |
| `يفيم_يليبتيكال_بودي` | `ephem.EllipticalBody` | دالة |
| `يفيم_ينسيلادوس` | `ephem.Enceladus` | دالة |
| `يفيم_يو` | `ephem.Io` | دالة |
| `يفيم_يوروبا` | `ephem.Europa` | دالة |
| `يفيم_B1900` | `ephem.B1900` | ثابت |
| `يفيم_B1950` | `ephem.B1950` | ثابت |
| `يفيم_J2000` | `ephem.J2000` | ثابت |
