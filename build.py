#!/usr/bin/env python3
"""Gynecolopedia · generador estático (misma base que Microbiolopedia, Cardiolopedia, Neurolopedia, Hormonapedia y Oncolopedia).

Uso: python3 build.py  ->  escribe la web en dist/
Contenido en src/es/<sección>/NN-slug.md (cabecera --- clave: valor ---).
Imágenes: assets/img/<clave>.jpg con sus créditos en src/imagenes.json.
"""
import sys, html, json, os, re, runpy, shutil
import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
OUT = os.path.join(ROOT, "dist")
SITE = "https://gynecolopedia.com/"
TODAY = "2026-12-05"
MAIL = "partenopides@gmail.com"
V = "4"
NAME = "Gynecolopedia"

# ----- secciones: (slug, menú, título, descripción, imagen de la tarjeta) -----
SECTIONS = {
    "es": [
        ("ginecologia", "Ginecología", "Ginecología", "Salud ginecológica a lo largo de la vida: menstruación y endocrinología, útero, ovarios y dolor pélvico, infecciones, vulva y vagina, oncología y prevención, suelo pélvico, menopausia, mama y salud sexual.", "g"),
        ("obstetricia", "Obstetricia", "Obstetricia", "Desde la preconcepción hasta el posparto: embarazo normal, medicina fetal y diagnóstico prenatal, complicaciones maternas y de la placenta, trabajo de parto y nacimiento, puerperio, lactancia y urgencias.", "o"),
        ("salud-reproductiva", "Fertilidad", "Fertilidad y salud reproductiva", "Anticoncepción y decisiones reproductivas, estudio de la fertilidad, reproducción asistida, genética reproductiva, preservación de la fertilidad y situaciones complejas.", "f"),
        ("atencion-integral", "Atención integral", "Prevención, cirugía y atención integral", "Lo que conecta ginecología, obstetricia y reproducción: prevención, atención respetuosa e informada por el trauma, cirugía y recuperación, y aprendizaje y práctica profesional.", "a"),
        ("pruebas", "Pruebas", "Pruebas y diagnóstico", "Exploración, ecografía, citología y prueba del VPH, colposcopia, histeroscopia, estudios hormonales y de fertilidad, cribado y diagnóstico prenatal y monitorización fetal: para qué sirve cada prueba y qué limitaciones tiene.", "p"),
        ("tratamientos", "Tratamientos", "Tratamientos y rehabilitación", "Fármacos, dispositivos, cirugía y rehabilitación: sangrado uterino, endometriosis, menopausia, suelo pélvico, cáncer ginecológico, reproducción asistida, complicaciones del embarazo, parto y posparto.", "t"),
        ("farmacos", "Fármacos", "Fármacos en ginecología y obstetricia", "Anticonceptivos hormonales, terapia hormonal de la menopausia, fezolinetant, análogos de la GnRH, ácido tranexámico, inductores de la ovulación, oxitocina, misoprostol, sulfato de magnesio, aspirina, progesterona e inhibidores de PARP.", "d"),
        ("guias", "Guías", "Guías y sociedades científicas", "SEGO, ACOG, RCOG, FIGO, NICE, OMS, ESHRE y ESGO: qué publica cada una, cómo leer sus recomendaciones y los programas de cribado en España.", "l"),
        ("novedades", "Novedades", "Novedades y avances", "Vacuna del VPH en dosis única, autotoma para el cribado, fármacos no hormonales para los sofocos, nuevos tratamientos orales para miomas y endometriosis, cribado de preeclampsia, trasplante de útero e inteligencia artificial.", "n"),
        ("historia", "Historia", "Historia de la ginecología y la obstetricia", "De las parteras de la Antigüedad a la fecundación in vitro: la cesárea, el fórceps, la fiebre puerperal, la anestesia en el parto, la citología, la ecografía, la píldora, la talidomida, la vacuna del VPH y la caída de la mortalidad materna.", "y"),
        ("personajes", "Personajes", "Las personas detrás de la ginecología y la obstetricia", "De Soranos de Éfeso y Trota de Salerno a Semmelweis, Papanicolaou, Virginia Apgar, Ian Donald, Steptoe y Edwards, zur Hausen y Catherine Hamlin.", "h"),
        ("preguntas-frecuentes", "Preguntas", "Preguntas frecuentes", "Respuestas cortas y claras: revisiones ginecológicas, reglas dolorosas, la píldora, la edad para tener hijos, ejercicio en el embarazo, terapia hormonal, VPH positivo, urgencias en el embarazo y más.", "q"),
    ],
    "en": [
        ("gynaecology", "Gynaecology", "Gynaecology", "Gynaecological health across the lifespan: menstruation and endocrinology, uterus, ovaries and pelvic pain, infections, vulva and vagina, oncology and prevention, pelvic floor, menopause, breast and sexual health.", "g"),
        ("obstetrics", "Obstetrics", "Obstetrics", "From preconception to the postnatal period: routine pregnancy, fetal medicine and prenatal diagnosis, maternal and placental complications, labour and birth, postpartum care, breastfeeding and emergencies.", "o"),
        ("reproductive-health", "Fertility", "Fertility and reproductive health", "Contraception and reproductive decisions, fertility investigations, assisted reproduction, reproductive genetics, fertility preservation and complex situations.", "f"),
        ("comprehensive-care", "Comprehensive care", "Prevention, surgery and comprehensive care", "What links gynaecology, obstetrics and reproduction: prevention, respectful and trauma-informed care, surgery and recovery, and learning and professional practice.", "a"),
        ("tests", "Tests", "Tests and diagnosis", "Examination, ultrasound, cervical screening and HPV testing, colposcopy, hysteroscopy, hormone and fertility tests, prenatal screening and diagnosis and fetal monitoring: what each test is for and its limits.", "p"),
        ("treatments", "Treatments", "Treatment and rehabilitation", "Medicines, devices, surgery and rehabilitation: uterine bleeding, endometriosis, menopause, pelvic floor, gynaecological cancer, assisted reproduction, pregnancy complications, labour and the postnatal period.", "t"),
        ("drugs", "Drugs", "Drugs in obstetrics and gynaecology", "Hormonal contraceptives, menopausal hormone therapy, fezolinetant, GnRH analogues, tranexamic acid, ovulation induction, oxytocin, misoprostol, magnesium sulfate, aspirin, progesterone and PARP inhibitors.", "d"),
        ("guidelines", "Guidelines", "Guidelines and scientific societies", "SEGO, ACOG, RCOG, FIGO, NICE, WHO, ESHRE and ESGO: what each publishes, how to read their recommendations and Spain's screening programmes.", "l"),
        ("advances", "Advances", "News and advances", "Single-dose HPV vaccination, HPV self-sampling, non-hormonal drugs for hot flushes, new oral treatments for fibroids and endometriosis, pre-eclampsia screening, uterus transplantation and artificial intelligence.", "n"),
        ("history", "History", "History of obstetrics and gynaecology", "From the midwives of antiquity to IVF: caesarean section, the forceps, puerperal fever, anaesthesia in childbirth, the smear test, ultrasound, the pill, thalidomide, the HPV vaccine and the fall in maternal mortality.", "y"),
        ("people", "People", "The people behind obstetrics and gynaecology", "From Soranus of Ephesus and Trota of Salerno to Semmelweis, Papanicolaou, Virginia Apgar, Ian Donald, Steptoe and Edwards, zur Hausen and Catherine Hamlin.", "h"),
        ("faq", "FAQ", "Frequently asked questions", "Short, clear answers: gynaecology check-ups, painful periods, the pill, age and fertility, exercise in pregnancy, hormone therapy, a positive HPV test, emergencies in pregnancy and more.", "q"),
    ],
}
EXTRA = {"es": [("blog", "Blog"), ("examenes", "Exámenes"), ("congresos", "Congresos")], "en": [("blog", "Blog"), ("exams", "Exams"), ("congresses", "Congresses")]}
PROJECT = {
    "es": [("quien-esta-detras", "Quién está detrás"), ("enfoque-editorial", "Enfoque editorial"), ("fuentes", "Fuentes"), ("aviso-legal", "Aviso legal"), ("privacidad", "Privacidad"), ("cookies", "Cookies")],
    "en": [("about", "About"), ("editorial-approach", "Editorial approach"), ("sources", "Sources"), ("legal-notice", "Legal notice"), ("privacy", "Privacy"), ("cookies", "Cookies")],
}
MEGA = {
    "es": [("Las tres áreas", ["ginecologia", "obstetricia", "salud-reproductiva", "atencion-integral"]),
           ("Diagnóstico y tratamiento", ["pruebas", "tratamientos", "farmacos", "guias", "novedades"]),
           ("Aprender", ["historia", "personajes", "preguntas-frecuentes", "blog", "examenes", "congresos"])],
    "en": [("The three areas", ["gynaecology", "obstetrics", "reproductive-health", "comprehensive-care"]),
           ("Diagnosis and treatment", ["tests", "treatments", "drugs", "guidelines", "advances"]),
           ("Learn", ["history", "people", "faq", "blog", "exams", "congresses"])],
}
TOPNAV = {"es": ["ginecologia", "obstetricia", "salud-reproductiva", "pruebas", "tratamientos", "guias"],
          "en": ["gynaecology", "obstetrics", "reproductive-health", "tests", "treatments", "guidelines"]}
PAIR = {"": "", "quien-esta-detras/": "about/", "enfoque-editorial/": "editorial-approach/", "aviso-legal/": "legal-notice/",
        "privacidad/": "privacy/", "cookies/": "cookies/", "fuentes/": "sources/", "examenes/": "exams/", "congresos/": "congresses/", "temas/": "topics/", "buscar/": "search/"}
for (a, *_), (b, *_) in zip(SECTIONS["es"], SECTIONS["en"]):
    PAIR[a + "/"] = b + "/"

T = {
    "es": dict(skip="Saltar al contenido", menu="Menú", other="EN", other_full="English", otherlang="en", tagline="Conocimiento para cada etapa de la vida.",
               desc="Enciclopedia de ginecología y obstetricia en castellano: salud ginecológica, embarazo, parto y puerperio, fertilidad y anticoncepción, menopausia, pruebas, tratamientos y guías. Con fuentes científicas actuales.",
               foot="Ginecología, obstetricia y salud reproductiva. Información educativa que acompaña; no realiza diagnósticos ni interpreta síntomas, pruebas o ecografías. Las decisiones requieren valoración clínica y contexto individual.",
               help="¿Sangrado abundante en el embarazo, dolor abdominal intenso, fiebre después del parto, dolor de cabeza fuerte con visión borrosa o el bebé se mueve mucho menos? Acude a urgencias o llama al <b>112</b>. Para el resto de dudas, habla con tu <b>matrona</b>, tu <b>médico de familia</b> o tu <b>ginecólogo</b>.",
               sec="Secciones", proj="Proyecto", net="Red de webs", read="Leer →", upd="Actualizado", refs="Fuentes",
               err="¿Has visto un error? Escríbenos a", by="Texto: Alejandro Rosàs, médico de familia",
               author="Creada por Alejandro Rosàs, médico de familia con más de 38 años de experiencia en atención primaria (col. 28574, Barcelona).",
               lic='© 2026 Alejandro Rosàs · Contenido bajo licencia <a href="https://creativecommons.org/licenses/by-nc/4.0/deed.es" rel="license noopener" style="display:inline">CC BY-NC 4.0</a>, salvo las imágenes, que conservan la licencia indicada en cada una',
               more="En esta sección", home="Inicio", explore="Explorar", alltopics="Todos los temas →", toc="En este artículo",
               disclaimer="Información educativa con fuentes. No sustituye la valoración de tu matrona, tu médico o tu ginecólogo. Ante sangrado abundante, dolor intenso, fiebre alta tras el parto o disminución de los movimientos del bebé, acude a urgencias o llama al 112.",
               posts="Entradas recientes", allposts="Todas las entradas", locale="es_ES"),
    "en": dict(skip="Skip to content", menu="Menu", other="ES", other_full="Español", otherlang="es", tagline="Knowledge for every stage of life.",
               desc="An encyclopedia of obstetrics and gynaecology: gynaecological health, pregnancy, birth and the postnatal period, fertility and contraception, menopause, tests, treatments and guidelines. With up-to-date scientific sources.",
               foot="Gynaecology, obstetrics and reproductive health. Educational information; it does not diagnose or interpret symptoms, tests or scans. Decisions need clinical assessment and individual context.",
               help="Heavy bleeding in pregnancy, severe abdominal pain, fever after giving birth, a bad headache with blurred vision or your baby moving much less? Go to A&amp;E or call <b>112 in Europe, or your local emergency number</b>. For anything else, talk to your <b>midwife</b>, <b>GP</b> or <b>gynaecologist</b>.",
               sec="Sections", proj="Project", net="Sister sites", read="Read →", upd="Updated", refs="Sources",
               err="Spotted a mistake? Write to", by="Text: Alejandro Rosàs, family physician",
               author="Created by Alejandro Rosàs, a family physician with over 38 years in primary care (licence 28574, Barcelona).",
               lic='© 2026 Alejandro Rosàs · Content licensed under <a href="https://creativecommons.org/licenses/by-nc/4.0/" rel="license noopener" style="display:inline">CC BY-NC 4.0</a>, except images, which keep the licence shown on each',
               more="In this section", home="Home", explore="Explore", alltopics="All topics →", toc="In this article",
               disclaimer="Educational information with sources. It does not replace advice from your midwife, doctor or gynaecologist. For heavy bleeding, severe pain, high fever after birth or reduced baby movements, go to A&E or call emergency services.",
               posts="Latest posts", allposts="All posts", locale="en_GB"),
}
NET_CERCA = ("Medpedia", "Farmacos.ai", "Oncolopedia", "Hormonapedia", "Geneticapedia", "Enfermeria.si")
NETWORK = [("Medpedia", "https://medpedia.net"), ("Medicapedia", "https://medicapedia.org"), ("Farmacos.ai", "https://farmacos.ai"), ("Oncolopedia", "https://oncolopedia.com"), ("Hormonapedia", "https://hormonapedia.com"), ("Geneticapedia", "https://geneticapedia.com"), ("Uronephropedia", "https://uronephropedia.com"), ("Epidemiopedia", "https://epidemiopedia.com"), ("Microbiolopedia", "https://microbiolopedia.com"), ("Rheumatopedia", "https://rheumatopedia.com"), ("Gastroenteropedia", "https://gastroenteropedia.com"), ("Pulmonopedia", "https://pulmonopedia.com"), ("Cardiolopedia", "https://cardiolopedia.com"), ("Neurolopedia", "https://neurolopedia.com"),
           ("Psycholopedia", "https://psycholopedia.com"), ("Enfermeria.si", "https://enfermeria.si"), ("Enciclopedias.si", "https://enciclopedias.si")]
MONTHS = ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre']
MONTHS_EN = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']


def fdate(d, lang):
    y, m, dd = d[:4], int(d[5:7]), int(d[8:10])
    return f"{dd} de {MONTHS[m-1]} de {y}" if lang == "es" else f"{dd} {MONTHS_EN[m-1]} {y}"


esc = html.escape


def prefix(path):
    d = path.count("/")
    return "./" if d == 0 else "../" * d


AVAIL = {"es": None, "en": None}


def avail(lang):
    if AVAIL[lang] is None:
        a = set()
        for s in SECTIONS[lang]:
            d = os.path.join(SRC, lang, s[0])
            if os.path.isdir(d) and any(f.endswith(".md") for f in os.listdir(d)):
                a.add(s[0])
        if os.path.exists(os.path.join(SRC, lang, "datos.py")):
            a.update(u for u, _ in EXTRA[lang] if u != "blog")
        bd = os.path.join(SRC, lang, "blog")
        if os.path.isdir(bd) and any(f.endswith(".md") for f in os.listdir(bd)):
            a.add("blog")
        if os.path.exists(os.path.join(SRC, "eventos.json")):
            a.add("congresos" if lang == "es" else "congresses")
        if os.path.exists(os.path.join(SRC, "examenes.ok")):
            a.add("examenes" if lang == "es" else "exams")
        AVAIL[lang] = a
    return AVAIL[lang]


def label(lang, slug):
    for s in SECTIONS[lang]:
        if s[0] == slug:
            return s[1]
    for u, n in EXTRA[lang]:
        if u == slug:
            return n
    return slug


def nav(lang, r):
    base = r + ("en/" if lang == "en" else "")
    t = T[lang]
    tops = list(TOPNAV[lang])
    if lang == "en" and not any(u in avail("en") for u in tops):
        # La versión inglesa aún no tiene secciones: el menú lleva a las secciones en español
        es_of = {s[0]: e[0] for s, e in zip(SECTIONS["en"], SECTIONS["es"])}
        es_of.update({u: e for (u, _), (e, _) in zip(EXTRA["en"], EXTRA["es"])})
        items = "".join(f'<a class="mtop" href="{r}{es_of[u]}/" hreflang="es" title="In Spanish">{esc(label(lang, u))}</a>' for u in tops)
        cols = "".join(f'<div class="mcol"><p class="mh">{esc(h)}</p><ul>' + "".join(f'<li><a href="{r}{es_of[u]}/" hreflang="es">{esc(label(lang, u))} <small>(ES)</small></a></li>' for u in slugs) + '</ul></div>' for h, slugs in MEGA[lang])
        cols += f'<div class="mcol"><p class="mh">Project</p><ul><li><a href="{base}about/">About</a></li><li><a href="{base}editorial-approach/">Editorial approach</a></li></ul></div>'
        return (items + f'<button class="mbtn" type="button" aria-expanded="false" aria-controls="mega">{t["explore"]}</button>'
                f'<div class="mega" id="mega"><div class="mgrid">{cols}</div><p class="mall">The full encyclopedia is currently in Spanish. <a href="{r}temas/" hreflang="es">All topics (ES)</a></p></div>')
    items = "".join(f'<a class="mtop" href="{base}{u}/">{esc(label(lang, u))}</a>' for u in tops if u in avail(lang))
    cols = ""
    for h, slugs in MEGA[lang]:
        lis = "".join(f'<li><a href="{base}{u}/">{esc(label(lang, u))}</a></li>' for u in slugs if u in avail(lang))
        if lis:
            cols += f'<div class="mcol"><p class="mh">{esc(h)}</p><ul>{lis}</ul></div>'
    if not cols:
        return items
    return (items + f'<button class="mbtn" type="button" aria-expanded="false" aria-controls="mega">{t["explore"]}</button>'
            f'<div class="mega" id="mega"><div class="mgrid">{cols}</div><p class="mall"><a href="{base}{"temas" if lang == "es" else "topics"}/">{t["alltopics"]}</a></p></div>')


def page(lang, path, title, desc, body, *, ldtype="WebPage", extra_ld=None, full_title=False, alt=None, og_type="website", og_img=None):
    t = T[lang]
    r = prefix(path)
    base = r + ("en/" if lang == "en" else "")
    url = SITE + path
    if alt is None:
        rel = path[3:] if lang == "en" else path
        if lang == "es":
            alt = ("en/" + PAIR[rel]) if rel in PAIR else None
            seg = PAIR.get(rel, "").strip("/").split("/")[0]
            proj = [u for u, _ in PROJECT["en"]]
            if alt and seg and seg not in avail("en") and seg not in proj and seg != "topics":
                alt = None
        else:
            inv = {v: k for k, v in PAIR.items()}
            alt = inv.get(rel)
    es_url, en_url = (path, alt) if lang == "es" else (alt, path)
    hreflang = ""
    if es_url is not None and en_url is not None:
        hreflang = (f'<link rel="alternate" hreflang="es" href="{SITE}{es_url}"><link rel="alternate" hreflang="en" href="{SITE}{en_url}">'
                    f'<link rel="alternate" hreflang="x-default" href="{SITE}{es_url}">')
    other_href = r + (en_url if lang == "es" else es_url) if (es_url is not None and en_url is not None) else r + ("en/" if lang == "es" else "")
    has_pair = es_url is not None and en_url is not None
    lang_title = t['other_full'] if has_pair else ("English: esta página solo existe en español; el enlace lleva a la portada en inglés" if lang == "es" else "Español: this page is only in English; the link goes to the Spanish home page")
    ft = title if full_title else f"{title} · {NAME}"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": SITE + "#org", "name": NAME, "url": SITE, "logo": SITE + "assets/favicon.svg"},
        {"@type": "WebSite", "@id": SITE + "#web", "name": NAME, "url": SITE, "inLanguage": ["es", "en"], "publisher": {"@id": SITE + "#org"}},
        dict({"@type": ldtype, "@id": url + "#page", "url": url, "name": title, "description": desc, "inLanguage": lang,
              "isPartOf": {"@id": SITE + "#web"}, "dateModified": TODAY}, **(extra_ld or {}))]}
    sections_links = "".join(f'<a href="{base}{s[0]}/">{esc(s[1])}</a>' for s in SECTIONS[lang] if s[0] in avail(lang)) + "".join(f'<a href="{base}{u}/">{esc(n)}</a>' for u, n in EXTRA[lang] if u in avail(lang))
    if lang == "en" and not sections_links:
        sections_links = "".join(f'<a href="{r}{es[0]}/" hreflang="es">{esc(en[1])} <small>(ES)</small></a>' for es, en in zip(SECTIONS["es"], SECTIONS["en"])) + "".join(f'<a href="{r}{es}/" hreflang="es">{esc(n)} <small>(ES)</small></a>' for (es, _), (_, n) in zip(EXTRA["es"], EXTRA["en"]))
    proj_links = "".join(f'<a href="{base}{u}/">{esc(n)}</a>' for u, n in PROJECT[lang])
    net_links = "".join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in NETWORK if n in NET_CERCA) + ('<a href="https://medpedia.net" rel="noopener">Toda la red →</a>' if lang == "es" else '<a href="https://medpedia.net" rel="noopener">The whole network →</a>')
    rss = f'<link rel="alternate" type="application/rss+xml" title="{NAME}" href="{base}blog/feed.xml">' if "blog" in avail(lang) else ""
    noindex = '<meta name="robots" content="noindex">' if path.endswith("404.html") or path in ("buscar/", "en/search/") else ""
    canon = "" if path.endswith("404.html") else f'<link rel="canonical" href="{url}">'
    ogi = SITE + "assets/img/" + og_img + ".jpg" if og_img else SITE + "assets/og-gynecolopedia.jpg"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(ft)}</title>
<meta name="description" content="{esc(desc)}">{noindex}
{canon}
{hreflang}
<meta property="og:title" content="{esc(ft)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="{og_type}"><meta property="og:site_name" content="{NAME}"><meta property="og:url" content="{url}"><meta property="og:locale" content="{t['locale']}"><meta name="twitter:card" content="summary_large_image"><meta property="og:image" content="{ogi}">
<meta name="theme-color" content="#283e3c">
{rss}
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}assets/fonts.css?v={V}">
<link rel="stylesheet" href="{r}assets/site.css?v={V}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="wrap">
  <a class="brand" href="{base}" aria-label="{NAME}"><span class="sym" aria-hidden="true"><img src="{r}assets/favicon.svg" alt="" width="26" height="26" style="display:block"></span>{NAME}</a>
  <button class="burger" type="button" aria-expanded="false" aria-controls="menu">{t['menu']}</button>
  <nav class="menu" id="menu" aria-label="{t['sec']}">{nav(lang, r)}</nav>
  <a class="lang" href="{other_href}" hreflang="{t['otherlang']}" lang="{t['otherlang']}" aria-label="{lang_title}" title="{lang_title}">{t['other']}</a>
</div></header>

<main id="main">
{body}
</main>
<footer class="foot"><div class="wrap">
  <div class="cols">
    <div><a class="brand" href="{base}"><span class="sym" aria-hidden="true"><img src="{r}assets/favicon.svg" alt="" width="26" height="26" style="display:block"></span>{NAME}</a><p style="margin-top:10px">{t['foot']}</p><div class="help">{t['help'].replace('@@BASE@@', base)}</div></div>
    <div><h2 class="fh">{t['sec']}</h2>{sections_links}</div>
    <div><h2 class="fh">{t['proj']}</h2>{proj_links}</div>
    <div><h2 class="fh">{t['net']}</h2>{net_links}</div>
  </div>
  <p style="margin:22px 0 0">{t['author']} <a style="display:inline" href="{base}{PROJECT[lang][0][0]}/">{PROJECT[lang][0][1]}</a></p><p style="margin:6px 0 0">{t['tagline']}</p><p style="margin:6px 0 0">{t['lic']}</p>
</div></footer>
<script src="{r}assets/app.js?v={V}" defer></script>
<script src="{r}assets/buscar.js?v={V}" defer></script>
</body>
</html>
"""


_ROTOS_F = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tools", "linkcheck", "rotos.json")
ROTOS = set(json.load(open(_ROTOS_F))) if os.path.exists(_ROTOS_F) else set()


def _desenlaza(html):
    """Quita el enlace (deja el texto y la cita) de las URL comprobadas como rotas."""
    if not ROTOS:
        return html
    def f(m):
        return m.group(2) if m.group(1).replace("&amp;", "&") in ROTOS else m.group(0)
    return re.sub(r'<a [^>]*?href="(https?://[^"]+)"[^>]*>(.*?)</a>(?: ↗)?', f, html, flags=re.S)


def write(path, content):
    content = _desenlaza(content)
    fp = os.path.join(OUT, path if path.endswith(".html") or "." in os.path.basename(path) else os.path.join(path, "index.html"))
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    with open(fp, "w", encoding="utf-8") as f:
        f.write(content)


def read_md(fp):
    raw = open(fp, encoding="utf-8").read()
    meta = {}
    if raw.startswith("---"):
        head, raw = raw[3:].split("\n---", 1)
        for line in head.strip().splitlines():
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, raw.strip()


IMG = json.load(open(os.path.join(SRC, "imagenes.json"), encoding="utf-8")) if os.path.exists(os.path.join(SRC, "imagenes.json")) else {}


# Autores limpios para créditos importados de Wikimedia con cadenas técnicas: (autor, obra original de)
ART_FIX = {}
ART_EN = {}


def credit(key, lang="es", plain=False):
    c = IMG.get(key)
    if not c:
        return ""
    art = re.sub(r"\s+", " ", c.get("artist") or "").strip()
    if key in ART_FIX:
        a, orig = ART_FIX[key]
        if lang != "es":
            a, orig = ART_EN.get(a, a), (ART_EN.get(orig, orig) if orig else None)
        art = a + ((", a partir de " if lang == "es" else ", after ") + orig if orig else "")
    if len(art) > 80:
        art = art[:77].rsplit(" ", 1)[0] + "…"
    lic_t = c.get("license") or ""
    if lang == "es":
        art = art.replace("Unknown author", "Autor desconocido").replace("Unknown", "Desconocido")
        lic_t = {"Public domain": "Dominio público", "No restrictions": "Sin restricciones", "Copyrighted free use": "Uso libre con copyright"}.get(lic_t, lic_t)
    src = c.get("source", "Wikimedia Commons")
    if plain:
        return f'{"Imagen" if lang == "es" else "Image"}: {art} · {lic_t} · {src}'
    lic = f'<a href="{esc(c["license_url"])}" rel="license noopener">{esc(lic_t)}</a>' if c.get("license_url") else esc(lic_t)
    return f'<span class="credit">{"Imagen" if lang == "es" else "Image"}: {esc(art)} · {lic} · <a href="{esc(c["page"])}" rel="noopener">{esc(src)}</a></span>'


def has_img(key):
    return bool(key) and (os.path.exists(os.path.join(ROOT, "assets", "img", key + ".jpg")) or (bool(IMG.get(key, {}).get("remoto")) and os.environ.get("GX_REMOTO") == "1"))


def isrc(key, r="@@R@@"):
    return f"{r}assets/img/{key}.jpg"


def figure(key, alt, cap, lang, cls="fig"):
    if not has_img(key):
        return ""
    c = IMG.get(key, {})
    wh = f' width="{c["w"]}" height="{c["h"]}"' if c.get("w") else ""
    return f'<figure class="{cls}"><img src="{isrc(key)}" alt="{esc(alt)}"{wh} loading="lazy" decoding="async"><figcaption>{esc(cap)} {credit(key, lang)}</figcaption></figure>'


def figs(text, lang):
    def rep(m):
        parts = [x.strip() for x in m.group(1).split("|")]
        return "\n" + figure(parts[0], parts[1], parts[2] if len(parts) > 2 else "", lang) + "\n"
    return re.sub(r"^!fig (.+)$", rep, text, flags=re.M)


def _inl(t):
    h = markdown.markdown(t.strip())
    return re.sub(r"^<p>|</p>$", "", h.strip()).replace(" // ", "<br>")


def esquemas(text):
    """Bloques :::esquema (diagrama de flujo) y :::escalones (escalera de tratamiento) dentro de los .md."""
    def flow(m):
        title, body = m.group(2).strip(), m.group(3)
        kind = m.group(1)
        out = []
        if kind == "escalones":
            rows = [l.split("::", 1) for l in body.strip().splitlines() if "::" in l]
            cells = "".join(f'<li style="--i:{i}"><span class="esc-k">{_inl(a)}</span><span class="esc-v">{_inl(b)}</span></li>' for i, (a, b) in enumerate(rows))
            return f'\n<figure class="esq esc"><figcaption class="esq-t">{_inl(title)}</figcaption><ol class="esc-l">{cells}</ol></figure>\n'
        for line in body.strip().splitlines():
            line = line.strip()
            if not line:
                continue
            tag, txt = line[0], line[1:].strip()
            if out:
                out.append('<div class="esq-ar" aria-hidden="true"></div>')
            if tag == "|":
                br = [b.split("::", 1) if "::" in b else ("", b) for b in txt.split("||")]
                cells = "".join(f'<div class="esq-b">' + (f'<span class="esq-l">{_inl(a)}</span>' if a.strip() else "") + f'{_inl(b)}</div>' for a, b in br)
                out.append(f'<div class="esq-br" style="--n:{len(br)}">{cells}</div>')
            else:
                cls = {">": "", "?": " q", "!": " alarm", "=": " ok"}.get(tag, "")
                out.append(f'<div class="esq-n{cls}">{_inl(txt if tag in ">?!=" else line)}</div>')
        return f'\n<figure class="esq"><figcaption class="esq-t">{_inl(title)}</figcaption><div class="esq-flow">{"".join(out)}</div></figure>\n'
    return re.sub(r"^:::(esquema|escalones)[ \t]+(.*?)\n(.*?)^:::[ \t]*$", flow, text, flags=re.M | re.S)


def md(text, lang):
    text = esquemas(figs(text, lang))
    h = markdown.markdown(text, extensions=["tables", "attr_list", "sane_lists", "toc"], extension_configs={"toc": {"slugify": lambda s, sep: __import__("build_extra").slugify(s)}})
    ref = T[lang]["refs"]
    h = re.sub(rf'(<h2[^>]*>{ref}</h2>\s*)<ol>', r'\1<ol class="refs">', h)
    h = re.sub(r"<table>", '<div class="table-scroll"><table>', h).replace("</table>", "</table></div>")
    h = re.sub(r'<a href="(https?://[^"]+)">', r'<a href="\1" rel="noopener">', h)
    # cajas: párrafos que empiezan por «Importante:» o «Acude a urgencias»
    h = re.sub(r'<p><strong>(Señales de alarma|Acude a urgencias|Actúa inmediatamente|Importante|Warning signs|Act immediately|Important)([^<]*)</strong>', r'<p class="disclaim alarm"><strong>\1\2</strong>', h)
    h = re.sub(r'<p><strong>(En resumen|In brief|In short)</strong></p>\s*(<ul>.*?</ul>)', r'<aside class="resumen"><p class="resh">\1</p>\2</aside>', h, count=1, flags=re.S)
    return h


def toc(h, lang):
    hs = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', h)
    if len(hs) < 3:
        return ""
    return f'<nav class="toc" aria-label="{T[lang]["toc"]}"><p class="toch">{T[lang]["toc"]}</p><ol>' + "".join(f'<li><a href="#{i}">{re.sub("<[^>]+>", "", x)}</a></li>' for i, x in hs) + "</ol></nav>"


def strip_tags(h):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h)).strip()


def load_section(lang, slug):
    d = os.path.join(SRC, lang, slug)
    items = []
    if not os.path.isdir(d):
        return items
    def _k(fn):
        m = re.match(r"(\d+)-", fn)
        return (int(m.group(1)) if m else 10**6, fn)
    for fn in sorted(os.listdir(d), key=_k):
        if fn.endswith(".md"):
            meta, body = read_md(os.path.join(d, fn))
            m = re.match(r"(\d+)-(.+)\.md$", fn)
            meta["slug"] = m.group(2) if m else fn[:-3]
            meta["num"] = m.group(1) if m else fn[:-3]
            meta["body"] = body
            meta["sec"] = slug
            items.append(meta)
    return items


_GLOS = {}
_GLOS_SKIP = {"sangre", "blood", "célula", "cell", "digestión", "digestion", "intestino", "gut", "hígado", "liver", "estómago", "stomach"}


def glos_terms(lang):
    if lang not in _GLOS:
        import runpy
        from build_extra import slugify as _sl
        fp = os.path.join(SRC, lang, "datos.py")
        terms = []
        if os.path.exists(fp):
            for term, d in runpy.run_path(fp)["GLOSARIO"]:
                if term.lower() in _GLOS_SKIP or len(term) < 3:
                    continue
                plain = html.unescape(re.sub(r"<[^>]+>", "", d)).strip()
                if len(plain) > 160:
                    plain = plain[:157].rsplit(" ", 1)[0] + "…"
                terms.append((term, _sl(term), plain))
        terms.sort(key=lambda x: -len(x[0]))
        _GLOS[lang] = terms
    return _GLOS[lang]


def glos_link(h, lang, gl_prefix, maxn=12):
    """Enlaza la primera aparición de cada término del glosario en párrafos y listas."""
    gl = gl_prefix + ("glosario/" if lang == "es" else "glossary/")
    terms = glos_terms(lang)
    if not terms:
        return h
    parts = re.split(r"(<[^>]+>)", h)
    block = {"a": 0, "h": 0, "skip": 0}
    inside = 0
    used = set()
    n = 0
    for i, part in enumerate(parts):
        if part.startswith("<"):
            m = re.match(r"</?\s*([a-zA-Z0-9]+)", part)
            tag = m.group(1).lower() if m else ""
            dlt = -1 if part.startswith("</") else 1
            if tag == "a": block["a"] += dlt
            elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"): block["h"] += dlt
            elif tag in ("table", "figcaption", "code", "pre", "aside", "blockquote", "summary", "strong"): block["skip"] += dlt
            elif tag in ("p", "li") and not part.endswith("/>"): inside += dlt
            continue
        if n >= maxn or inside <= 0 or any(v > 0 for v in block.values()) or not part.strip():
            continue
        reps = []
        for term, slug, plain in terms:
            if slug in used or n >= maxn:
                continue
            mm = re.search(r"(?<![\w-])(" + re.escape(term) + r")(?![\w-])", part, re.I)
            if not mm or "\x00" in part[mm.start():mm.end()]:
                continue
            reps.append(f'<a class="gl" href="{gl}#{slug}" title="{esc(plain)}">{mm.group(1)}</a>')
            part = part[:mm.start()] + f"\x00{len(reps)-1}\x00" + part[mm.end():]
            used.add(slug)
            n += 1
        parts[i] = re.sub(r"\x00(\d+)\x00", lambda m2: reps[int(m2.group(1))], part)
    return "".join(parts)


def related(item, allitems, lang, base):
    """Lecturas relacionadas: campo «rel» con rutas sección/slug separadas por comas."""
    out = []
    idx = {f'{i["sec"]}/{i["slug"]}': i for i in allitems}
    for k in [x.strip() for x in item.get("rel", "").split(",") if x.strip()]:
        if k in idx:
            out.append(idx[k])
    if not out:
        return ""
    return (f'<div class="box"><h4>{"Lecturas relacionadas" if lang == "es" else "Related reading"}</h4><ul>'
            + "".join(f'<li><a href="{base}{o["sec"]}/{o["slug"]}/">{esc(o["title"])}</a></li>' for o in out) + "</ul></div>")


ENL = runpy.run_path(os.path.join(SRC, "enlaces.py")) if os.path.exists(os.path.join(SRC, "enlaces.py")) else {}


def red_links(lang, sec, item):
    """Recuadros hacia Medicapedia (historia de la enfermedad) y Farmacos.ai (fichas de fármacos)."""
    if not ENL:
        return "", ""
    en = lang == "en"
    k = f'{sec[0]}/{item["slug"]}'
    if en:
        inv = {v: kk for kk, v in PAIR.items()}
        k = inv.get(k + "/", "").rstrip("/")
    box = callout = ""
    med = ENL["MEDICA"].get(k, [])
    if med:
        if en:
            lis = "".join(f'<li><a href="https://medicapedia.org/en/enf/{m}.html" target="_blank" rel="noopener">{esc(ENL["MEDICA_EN"].get(m, ENL["MEDICA_T"][m]))}</a> ↗</li>' for m in med)
            box += f'<div class="box red-med"><h4>On Medicapedia</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox med"><p class="red-ey">History · Medicapedia</p><h2 class="red-h">The history of this condition</h2>'
                        f'<p>How it was described, who studied it and how its treatment has changed over the centuries, on Medicapedia, our sister encyclopedia of the history of medicine.</p><ul class="red-list">{lis}</ul></section>')
        else:
            lis = "".join(f'<li><a href="https://medicapedia.org/enf/{m}.html" target="_blank" rel="noopener">{esc(ENL["MEDICA_T"][m])}</a> ↗</li>' for m in med)
            box += f'<div class="box red-med"><h4>En Medicapedia</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox med"><p class="red-ey">Historia · Medicapedia</p><h2 class="red-h">La historia de esta enfermedad</h2>'
                        f'<p>Cómo se describió, quién la estudió y cómo ha cambiado su tratamiento a lo largo de los siglos, en Medicapedia, nuestra enciclopedia hermana de historia de la medicina.</p><ul class="red-list">{lis}</ul></section>')
    mf = ENL.get("MEDICA_F", {}).get(k, [])
    if mf and not en:
        lis = "".join(f'<li><a href="https://medicapedia.org/f/{m}.html" target="_blank" rel="noopener">{esc(ENL["MEDICA_FT"][m])}</a> ↗</li>' for m in mf)
        box += f'<div class="box red-med"><h4>Historia de los fármacos</h4><ul>{lis}</ul></div>'
        callout += (f'<section class="redbox med"><p class="red-ey">Historia · Medicapedia</p><h2 class="red-h">La historia de estos fármacos</h2>'
                    f'<p>Cómo se descubrió cada medicamento y cómo cambió el tratamiento, en Medicapedia, nuestra enciclopedia hermana de historia de la medicina.</p><ul class="red-list">{lis}</ul></section>')
    fa = ENL["FARMA"].get(k, [])
    if fa:
        if en:
            lis = "".join(f'<li><a href="https://farmacos.ai/en/drugs/{ENL["DRUG_EN"][m]}" target="_blank" rel="noopener">{esc(ENL["DRUG_EN_T"][ENL["DRUG_EN"][m]])}</a> ↗</li>' for m in fa)
            box += f'<div class="box red-fa"><h4>Drug pages on Farmacos.ai</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox fa"><p class="red-ey">Medicines · Farmacos.ai</p><h2 class="red-h">Drug information pages</h2>'
                        f'<p>What each medicine is for, how to take it, side effects and interactions, based on the official product information, on Farmacos.ai.</p><ul class="red-list">{lis}</ul></section>')
        else:
            lis = "".join(f'<li><a href="https://farmacos.ai/es/farmacos/{m}" target="_blank" rel="noopener">{esc(ENL["DRUG"][m])}</a> ↗</li>' for m in fa)
            box += f'<div class="box red-fa"><h4>Fichas en Farmacos.ai</h4><ul>{lis}</ul></div>'
            callout += (f'<section class="redbox fa"><p class="red-ey">Medicamentos · Farmacos.ai</p><h2 class="red-h">Fichas de los fármacos</h2>'
                        f'<p>Para qué sirve cada medicamento, cómo se toma, efectos adversos e interacciones, con la ficha técnica oficial, en Farmacos.ai.</p><ul class="red-list">{lis}</ul></section>')
    return box, callout


ES_OF_EN = {}


def en_links(text, es_sec):
    """Fichas inglesas escritas con rutas españolas: apuntan a la ficha inglesa si existe y, si no, a la española."""
    secs = {s[0] for s in SECTIONS["es"]} | {u for u, _ in EXTRA["es"]}

    def target(es_path):
        en = PAIR.get(es_path)
        top = es_path.split("/")[0]
        if en and (en.split("/")[0] in avail("en")):
            return "../../" + en
        return "../../../" + es_path

    def rep2(m):
        a, b, h = m.group(1), m.group(2), m.group(3) or ""
        if a not in secs:
            return m.group(0)
        return "](" + target(f"{a}/{b}/" if b else f"{a}/") + h + ")"

    text = re.sub(r"\]\(\.\./\.\./([a-z0-9-]+)/(?:([a-z0-9-]+)/)?(#[^)]*)?\)", rep2, text)
    text = re.sub(r"\]\(\.\./([a-z0-9-]+)/(#[^)]*)?\)", lambda m: "](" + target(f"{es_sec}/{m.group(1)}/") + (m.group(2) or "") + ")", text)
    return text


def to_en(text):
    """Convierte rutas relativas españolas (../enfermedades/asma/) a sus equivalentes ingleses, si existen."""
    def rep(m):
        pre, a, b = m.group(1), m.group(2), m.group(3)
        if b:
            en = PAIR.get(f"{a}/{b}/")
            return pre + en if en else m.group(0)
        en = PAIR.get(f"{a}/")
        return pre + en if en else m.group(0)
    return re.sub(r"((?:\.\./)+)([a-z0-9-]+)/(?:([a-z0-9-]+)/)?", rep, text)


def en_rel(rel):
    out = []
    for k in [x.strip() for x in rel.split(",") if x.strip()]:
        en = PAIR.get(k + "/")
        if en:
            out.append(en.rstrip("/"))
    return ", ".join(out)


def article_page(lang, sec, item, siblings, search, allitems):
    t = T[lang]
    if lang == "en" and not item.get("_mapped"):
        es_sec = ES_OF_EN.get(sec[0], sec[0])
        item["body"] = en_links(item["body"], es_sec)
        item["rel"] = en_rel(item.get("rel", ""))
        item["_mapped"] = True
    lp = "en/" if lang == "en" else ""
    path = f"{lp}{sec[0]}/{item['slug']}/"
    r = prefix(path)
    base = r + lp
    body_html = glos_link(md(item["body"], lang), lang, r + lp)
    red_box, red_call = red_links(lang, sec, item)
    if red_call:
        i = body_html.rfind('<h2 id="fuentes"')
        body_html = body_html[:i] + red_call + body_html[i:] if i >= 0 else body_html + red_call
    disc = f'<p class="disclaim">{t["disclaimer"]}</p>' if item.get("health") == "si" else ""
    if sec[0] in ("calculadoras", "calculators"):
        w = f'<div class="calc" data-calc="{int(item["num"])}" data-lang="{lang}"></div><script src="{r}assets/calc.js?v={V}" defer></script>'
        i = body_html.find("<h2")
        body_html = body_html[:i] + w + body_html[i:] if i >= 0 else w + body_html
    hero = ficha = ""
    if item.get("vida"):
        rows = ([("Vida", "vida"), ("País", "pais"), ("Campo", "campo"), ("Aportación clave", "aporte"), ("Reconocimientos", "premio")] if lang == "es" else
                [("Life", "vida"), ("Country", "pais"), ("Field", "campo"), ("Key contribution", "aporte"), ("Honours", "premio")])
        img = f'<img src="{isrc(item["img"])}" alt="{esc(item["title"])}" loading="lazy">' if has_img(item.get("img")) else ""
        cred = f'<p class="fcred">{credit(item["img"], lang)}</p>' if has_img(item.get("img")) else ""
        ficha = f'<div class="box ficha">{img}<h4>{esc(item["title"])}</h4><dl>' + "".join(f'<dt>{a}</dt><dd>{esc(item[k])}</dd>' for a, k in rows if item.get(k)) + f'</dl>{cred}</div>'
    elif item.get("img"):
        hero = figure(item["img"], item.get("img_alt", item["title"]), item.get("img_pie", ""), lang, "fig hero")
    # Barra lateral corta: primero las fichas del mismo grupo, como máximo 8, y un enlace al catálogo completo
    others = [s for s in siblings if s["slug"] != item["slug"]]
    same = [s for s in others if s.get("grupo") and s.get("grupo") == item.get("grupo")]
    pick = (same + [s for s in others if s not in same])[:8]
    sib = "".join(f'<li><a href="{base}{sec[0]}/{s["slug"]}/">{esc(s["title"])}</a></li>' for s in pick)
    if len(others) > len(pick):
        sib += f'<li class="all"><a href="{base}{sec[0]}/"><b>{"Ver las" if lang == "es" else "See all"} {len(siblings)} →</b></a></li>'
    crumbs = f'<nav class="crumbs" aria-label="breadcrumb"><a href="{base}">{t["home"]}</a> › <a href="{base}{sec[0]}/">{esc(sec[1])}</a></nav>'
    upd = item.get("updated", TODAY)
    byline = f'<p class="byline"><a href="{base}{PROJECT[lang][0][0]}/">{t["by"]}</a> · {t["upd"]}: <time datetime="{upd}">{fdate(upd, lang)}</time></p>'
    body = f"""<header class="phead wrap">{crumbs}<span class="eyebrow">{esc(sec[1])}</span><h1>{esc(item['title'])}</h1><p class="lead">{esc(item['desc'])}</p>{byline}</header>
<div class="wrap article{' has-ficha' if ficha else ''}"><article class="prose">{disc}{hero}{toc(body_html, lang)}{body_html}<p class="meta">{t['err']} <a href="mailto:{MAIL}">{MAIL}</a></p></article>
<aside class="aside">{ficha}{related(item, allitems, lang, base)}{red_box}<div class="box"><h4>{t['more']}: {esc(sec[1])}</h4><ul>{sib}</ul></div></aside></div>"""
    body = body.replace("@@R@@", r)
    ldtype = "MedicalWebPage" if item.get("health") == "si" else "Article"
    extra = {"headline": item["title"], "author": {"@type": "Person", "@id": SITE + "quien-esta-detras/#autor", "name": "Alejandro Rosàs", "url": SITE + "quien-esta-detras/",
             "jobTitle": "Médico de familia" if lang == "es" else "Family physician", "hasCredential": "Medicina Preventiva y Salud Pública"}, "datePublished": upd}
    if has_img(item.get("img")):
        extra["image"] = SITE + "assets/img/" + item["img"] + ".jpg"
    if ldtype == "MedicalWebPage" and item.get("revisado"):
        extra["lastReviewed"] = item["revisado"]  # solo si consta una revisión real en el campo «revisado»
    write(path, page(lang, path, item["title"], item["desc"], body, ldtype=ldtype, extra_ld=extra, og_type="article", alt=item.get("alt"),
                     og_img=item.get("img") if has_img(item.get("img")) else None))
    search.append({"t": item["title"], "d": item["desc"], "u": path[len(lp):], "k": sec[1] + (" · " + item["grupo"] if item.get("grupo") else ""), "h": " · ".join(strip_tags(x) for x in re.findall(r"<h[23][^>]*>(.*?)</h[23]>", body_html))[:400], "n": strip_tags(body_html.replace("@@R@@", ""))[:2000]})


# Mientras llega la foto propia de una guía, su tarjeta usa una foto local del mismo órgano.
CARD_FALLBACK = {"g-erge": "gastroscopia", "g-dispepsia": "aparato", "g-crohn": "delgado", "g-cu": "colon", "g-sii": "microbiota",
                 "g-estrenimiento": "c-fibra", "g-pancreatitis": "pancreas", "g-cdiff": "biopsia", "g-cirrosis": "higado",
                 "g-diarrea": "inmune", "g-diverticulitis": "capsula", "g-litiasis": "vesicula", "g-hepatitis": "higado",
                 "g-hp": "gastroscopia", "g-hda": "gastroscopia", "g-celiaca": "delgado", "g-cribado": "colon", "g-masld": "higado"}


def card_img(key, r, w=640, h=360):
    if key and not has_img(key) and has_img(CARD_FALLBACK.get(key)):
        key = CARD_FALLBACK[key]
    if not has_img(key):
        return ""
    return f'<span class="cimg"><img src="{isrc(key, r)}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async"></span>'


def section_index(lang, sec, items, search):
    t = T[lang]
    lp = "en/" if lang == "en" else ""
    path = f"{lp}{sec[0]}/"
    r = prefix(path)
    groups = {}
    order = []
    breves = [it for it in items if it.get("breve")]
    items_all, items = items, [it for it in items if not it.get("breve")]
    for it in items:
        g = it.get("grupo", "")
        if g not in groups:
            groups[g] = []; order.append(g)
        groups[g].append(it)

    def card(i, it):
        sub = f'<span class="tag">{esc(it["vida"])}</span>' if it.get("vida") else (f'<span class="tag">{esc(it["grupo"])}</span>' if it.get("grupo") else "")
        return f'<a class="card{" person" if it.get("vida") else ""}" href="./{it["slug"]}/">{card_img(it.get("img"), r)}{sub}<h3>{esc(it["title"])}</h3><p>{esc(it["desc"])}</p><span class="more">{t["read"]}</span></a>'
    if len(order) > 1 and sec[0] not in ("guias-de-actuacion", "treatment-guides"):
        chips = "".join(f'<a class="tchip" href="#{__import__("build_extra").slugify(g)}">{esc(g)} <small>{len(groups[g])}</small></a>' for g in order)
        grids = "".join(f'<h2 id="{__import__("build_extra").slugify(g)}" class="gh">{esc(g)}</h2><div class="grid">' + "".join(card(i, it) for i, it in enumerate(groups[g], 1)) + "</div>" for g in order)
        content = f'<div class="tchips" style="margin:0 0 18px">{chips}</div>{grids}'
    else:
        content = '<div class="grid">' + "".join(card(i, it) for i, it in enumerate(items, 1)) + "</div>"
    if breves:
        bh = "Guías breves" if lang == "es" else "Short guides"
        content += f'<h2 class="gh">{bh}</h2><p class="tchips">' + "".join(f'<a class="tchip" href="./{it["slug"]}/">{esc(it["title"])}</a>' for it in breves) + "</p>"
    items = items_all
    body = f"""<header class="phead wrap"><span class="eyebrow">{esc(sec[1])}</span><h1>{esc(sec[2])}</h1><p class="lead">{esc(sec[3])}</p></header>
<section class="wrap section" style="padding-top:0">{content}</section>"""
    write(path, page(lang, path, sec[2], sec[3], body, ldtype="CollectionPage", og_img=sec[4] if has_img(sec[4]) else None))
    search.append({"t": sec[2], "d": sec[3], "u": path[len(lp):], "k": sec[1], "n": " ".join(i["title"] for i in items)})


def topics_page(lang, allsec, search):
    lp = "en/" if lang == "en" else ""
    slug = "temas" if lang == "es" else "topics"
    path = f"{lp}{slug}/"
    r = prefix(path)
    title = "Todos los temas" if lang == "es" else "All topics"
    desc = ("Todas las secciones de Gynecolopedia: ginecología, obstetricia, fertilidad y salud reproductiva, atención integral, pruebas, tratamientos, fármacos, guías, novedades, personajes y preguntas frecuentes." if lang == "es"
            else "Every section of Gynecolopedia.")
    word = "artículos" if lang == "es" else "articles"
    cards = "".join(f'<a class="card" href="../{s[0]}/">{card_img(s[4], r)}<span class="tag">{esc(s[1])}</span><h3>{esc(s[2])}</h3><p>{esc(s[3])}</p><span class="more">{len(allsec.get(s[0], []))} {word} →</span></a>'
                    for s in SECTIONS[lang] if allsec.get(s[0]))
    body = f"""<header class="phead wrap"><span class="eyebrow">{"Mapa del sitio" if lang == "es" else "Site map"}</span><h1>{title}</h1><p class="lead">{desc}</p></header>
<section class="wrap section" style="padding-top:0"><div class="grid">{cards}</div></section>"""
    write(path, page(lang, path, title, desc, body, ldtype="CollectionPage"))
    search.append({"t": title, "d": desc, "u": path[len(lp):], "k": title, "n": ""})


def simple_page(lang, slug, search):
    lp = "en/" if lang == "en" else ""
    meta, body = read_md(os.path.join(SRC, lang, "pages", slug + ".md"))
    path = f"{lp}{slug}/"
    h = md(body, lang).replace("@@R@@", prefix(path))
    out = f"""<header class="phead wrap"><span class="eyebrow">{esc(meta.get('eyebrow', ''))}</span><h1>{esc(meta['title'])}</h1><p class="lead">{esc(meta['desc'])}</p></header>
<div class="wrap narrow prose">{h}</div>"""
    write(path, page(lang, path, meta["title"], meta["desc"], out))
    search.append({"t": meta["title"], "d": meta["desc"], "u": path[len(lp):], "k": meta.get("eyebrow", ""), "n": strip_tags(h)[:400]})
    return meta


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))
    if os.environ.get("GX_REMOTO") == "1" and os.path.isdir(os.path.join(ROOT, "_img")):
        shutil.copytree(os.path.join(ROOT, "_img"), os.path.join(OUT, "_img"))
    for f in os.listdir(os.path.join(ROOT, "static")):
        shutil.copy(os.path.join(ROOT, "static", f), OUT)
    import build_extra
    bd = os.path.join(SRC, "en", "blog")
    if os.path.isdir(bd):
        for fn in os.listdir(bd):
            if fn.endswith(".md"):
                m = re.search(r"^es:\s*(\S+)", open(os.path.join(bd, fn), encoding="utf-8").read().split("\n---", 1)[0], re.M)
                if m:
                    PAIR[f"blog/{m.group(1)}/"] = f"blog/{fn[11:-3]}/"
    for (a, *_), (b, *_) in zip(SECTIONS["es"], SECTIONS["en"]):
        ES_OF_EN[b] = a
        en_items = {i["num"]: i["slug"] for i in load_section("en", b)}
        for i in load_section("es", a):
            if i["num"] in en_items:
                PAIR[f"{a}/{i['slug']}/"] = f"{b}/{en_items[i['num']]}/"
    for lang in ("es", "en"):
        search = []
        allsec = {}
        allitems = []
        for sec in SECTIONS[lang]:
            allsec[sec[0]] = load_section(lang, sec[0])
            allitems += allsec[sec[0]]
        for sec in SECTIONS[lang]:
            items = allsec[sec[0]]
            if not items:
                continue
            section_index(lang, sec, items, search)
            for it in items:
                article_page(lang, sec, it, items, search, allitems)
        if any(allsec.values()):
            topics_page(lang, allsec, search)
        globals()["ALLSEC_ES" if lang == "es" else "ALLSEC_EN"] = allsec
        build_extra.build(lang, globals(), allsec, search)
        if lang == "es":
            SEARCH_ES = list(search)
        if lang == "en" and not any(allsec.values()):
            search = search + SEARCH_ES  # la edición inglesa busca también en los artículos en español
        with open(os.path.join(OUT, "assets", f"search-{lang}.json"), "w", encoding="utf-8") as f:
            json.dump(search, f, ensure_ascii=False)
    # Exámenes tipo test: 5 preguntas gratuitas (lote 1, nivel est) con el motor común de las pedias
    cfg = os.path.join(ROOT, "tools", "examenes", "gynecolopedia-5.json")
    pre = os.path.join(ROOT, "tools", "examenes", "prebuilt")
    if os.path.exists(os.path.join(SRC, "examenes.ok")) and not os.path.isdir(os.path.join(ROOT, "tools", "exam", "out")) and os.path.isdir(pre):
        # copia pública del código: las preguntas completas no están en el repo; se usan las páginas ya generadas
        shutil.copytree(os.path.join(pre, "examenes"), os.path.join(OUT, "examenes"))
        shutil.copytree(os.path.join(pre, "en", "exams"), os.path.join(OUT, "en", "exams"))
    elif os.path.exists(os.path.join(SRC, "examenes.ok")) and os.path.exists(cfg):
        import subprocess, tempfile
        c = open(cfg, encoding="utf-8").read().replace("@@OUT@@", OUT).replace("@@Q@@", os.path.join(ROOT, "tools", "exam", "out", "lote1"))
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as tf:
            tf.write(c)
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "examenes", "build_examen.py"), tf.name], check=True)
        os.unlink(tf.name)
    import hashlib
    LMF = os.path.join(ROOT, "tools", "lastmod.json")
    LM = json.load(open(LMF)) if os.path.exists(LMF) else {}
    def lastmod(u):
        h = open(os.path.join(OUT, u, "index.html"), encoding="utf-8").read()
        h = re.sub(r"<main.*?>|</main>", "", h)
        m = re.search(r"<main[^>]*>(.*)</main>", open(os.path.join(OUT, u, "index.html"), encoding="utf-8").read(), re.S)
        dig = hashlib.sha1((m.group(1) if m else h).encode()).hexdigest()
        old = LM.get(u)
        if not old or old[0] != dig:
            LM[u] = [dig, TODAY]
        return LM[u][1]
    urls = []
    for dp, dn, fn in os.walk(OUT):
        for f in fn:
            if f == "index.html":
                u_ = os.path.relpath(os.path.join(dp, f), OUT).replace("\\", "/")[:-10]
                if u_ not in ("buscar/", "en/search/"):
                    urls.append(u_)
    urls.sort(key=lambda u: (u.startswith("en/"), u.count("/"), u))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"<url><loc>{SITE}{u}</loc><lastmod>{lastmod(u)}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    json.dump(LM, open(LMF, "w"), indent=0, sort_keys=True)
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n")
    open(os.path.join(OUT, "5c2e9a71d4b84f0e8a3c6b19f27d40e1.txt"), "w").write("5c2e9a71d4b84f0e8a3c6b19f27d40e1")  # clave IndexNow
    print(len(urls), "páginas")


if __name__ == "__main__":
    main()
