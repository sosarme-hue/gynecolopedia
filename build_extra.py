"""Gynecolopedia · páginas especiales: portada, páginas del proyecto, congresos y 404."""
import html, json, os, re, unicodedata

esc = html.escape
ROOT = os.path.dirname(os.path.abspath(__file__))


def slugify(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def catalogo():
    rows = []
    for line in open(os.path.join(ROOT, "CATALOGO.txt"), encoding="utf-8"):
        if "|" in line and not line.startswith("#"):
            rows.append(line.rstrip("\n").split("|"))
    return rows


def build(lang, g, allsec, search):
    for slug, _ in g["PROJECT"][lang]:
        if os.path.exists(os.path.join(g["SRC"], lang, "pages", slug + ".md")):
            g["simple_page"](lang, slug, search)
    congresos(lang, g, search)
    blog(lang, g, search)
    es_ = lang == "es"
    sp = "buscar/" if es_ else "en/search/"
    body = ('<header class="phead wrap"><span class="eyebrow">' + ("Buscador" if es_ else "Search") + '</span><h1>' + ("Buscar en Gynecolopedia" if es_ else "Search Gynecolopedia") + '</h1>'
            '<p class="lead">' + ("Escribe una enfermedad, una prueba, un tratamiento o una sigla (SOP, VPH, FIV, DIU, THM…). Busca en títulos, apartados y texto de todas las fichas, y tolera faltas de ortografía." if es_ else "Type a condition, a test, a treatment or an acronym (PCOS, HPV, IVF, IUD, HRT…). It searches titles, headings and text of every article and tolerates typos.") + '</p></header>'
            '<section class="wrap section srch-page"><div id="srch-page"><noscript>' + ("El buscador necesita JavaScript." if es_ else "The search needs JavaScript.") + '</noscript></div></section>')
    g["write"](sp, g["page"](lang, sp, "Buscar" if es_ else "Search", "Buscador de Gynecolopedia" if es_ else "Search Gynecolopedia", body, alt=("en/search/" if es_ else "buscar/")))
    home(lang, g, allsec)
    if lang == "es":
        t = g["T"]["es"]
        out = ('<header class="phead wrap"><span class="eyebrow">404</span><h1>Página no encontrada</h1>'
               '<p class="lead">La dirección no existe o ha cambiado. Puedes volver a la portada o buscar en todos los temas.</p>'
               '<p><a class="btn primary" href="/">Volver a la portada</a></p></header>')
        h = g["page"]("es", "404.html", "Página no encontrada", "La página que buscas no existe.", out)
        h = h.replace('href="./', 'href="/').replace('src="./', 'src="/')
        g["write"]("404.html", h)


def _urls(lang, g, ses, sles_by_num):
    """Devuelve {num: url relativa desde la portada de ese idioma} para las fichas que existen."""
    es_items = {i["num"]: i["slug"] for i in g["ALLSEC_ES"].get(ses, [])}
    sen = dict((a[0], b[0]) for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"]["en"]))[ses]
    out = {}
    for num, slug in es_items.items():
        if lang == "es":
            out[num] = f"{ses}/{slug}/"
        else:
            en = g["PAIR"].get(f"{ses}/{slug}/")
            out[num] = en if en else f"../{ses}/{slug}/"
    return out


HOME = {
    "es": dict(
        title="Gynecolopedia · Ginecología y obstetricia",
        desc="Ginecología y obstetricia con el mismo protagonismo: salud ginecológica, fertilidad, anticoncepción, embarazo, parto y puerperio, menopausia, pruebas, tratamientos y guías, con fuentes científicas actuales. Español e inglés.",
        top="Una mirada completa a la especialidad", topr="Medpedia · Ginecología y obstetricia",
        eyebrow="Conocimiento para cada etapa de la vida",
        h1="Ginecología, obstetricia<br>y salud reproductiva",
        lead="Ginecología y obstetricia, con el mismo protagonismo. Un portal que conecta salud ginecológica, fertilidad, embarazo, parto y puerperio con pruebas, tratamientos y fuentes científicas.",
        ph="Buscar una enfermedad, una prueba o un tratamiento…", go="Buscar",
        edition="Profesionales, estudiantes y pacientes<br>Español · English",
        meta="@N@ fichas · @A@ áreas · fuentes de 2024-2026",
        core="Área principal", g_p="Ciclo menstrual, patología pélvica, oncología, menopausia y salud sexual.", g_a="Explorar ginecología",
        o_p="Preconcepción, embarazo normal y de alto riesgo, medicina fetal, parto y puerperio.", o_a="Explorar obstetricia",
        fb_e="Un área que conecta ambas especialidades", fb_h="Fertilidad, anticoncepción y salud reproductiva", fb_a="Explorar reproducción",
        al_h="Información que acompaña; atención centrada en la persona.",
        al_p="Gynecolopedia organiza conocimiento y recursos. No realiza diagnósticos ni interpreta síntomas, pruebas o ecografías. Las decisiones requieren valoración clínica y contexto individual.",
        areas={"ginecologia": ("Salud ginecológica a lo largo de la vida", "Bloques para organizar menstruación, patología benigna, infecciones, oncología, suelo pélvico, etapas vitales, menopausia y mama."),
               "obstetricia": ("Embarazo · Medicina fetal · Parto · Puerperio", "Una sección completa y del mismo tamaño que ginecología: desde la preconcepción hasta el seguimiento posparto, incluyendo gestaciones de alto riesgo y complicaciones."),
               "salud-reproductiva": ("Anticoncepción · Fertilidad · Genética", "Un puente entre ginecología y obstetricia, con decisiones reproductivas informadas, estudio de la fertilidad y reproducción asistida."),
               "atencion-integral": ("Más allá de las tres áreas", "Prevención, cirugía y cuidados integrales conectan ginecología, obstetricia y reproducción. La práctica incluye coordinación con matronas, enfermería, atención primaria y otras especialidades.")},
        conn_h="Una especialidad<br>conectada.",
        dx_e="Diagnóstico", dx_h="Explorar, estudiar<br>y comprender.", dx_p="Exploración, ecografía, cribado, diagnóstico prenatal y laboratorio. Cada ficha distingue las pruebas de cribado de las diagnósticas y explica su finalidad y sus limitaciones.",
        tx_e="Tratamiento y rehabilitación", tx_h="De la indicación<br>a la recuperación.", tx_p="Fármacos, dispositivos, cirugía y terapias de rehabilitación: indicaciones, alternativas, riesgos y seguimiento, con bibliografía. Sin pautas ni dosis individualizadas.",
        dr_a="Fichas de fármacos →",
        gd_e="Biblioteca científica", gd_h="Guías y fuentes<br>para consultar.", gd_p="Sociedades y organismos de referencia. Comprueba en cada documento su fecha, su población y sus posibles actualizaciones.", gd_a="Todas las guías →",
        ext=[("SEGO · Protocolos", "Sociedad Española de Ginecología y Obstetricia.", "https://sego.es/"),
             ("RCOG · Guidance", "Guías de obstetricia y ginecología del Reino Unido.", "https://www.rcog.org.uk/guidance/"),
             ("OMS / WHO · Salud materna", "Recomendaciones sobre embarazo, parto y posparto.", "https://www.who.int/health-topics/maternal-health"),
             ("NICE · Antenatal care", "Guía sobre atención prenatal.", "https://www.nice.org.uk/guidance/ng201")],
        ed_e="Del índice al artículo", ed_h="Un modelo editorial<br>para cada tema.",
        steps=[("Comprender", "Definición, anatomía, epidemiología y mecanismos."), ("Evaluar", "Síntomas, exploración, diagnóstico diferencial y pruebas."),
               ("Tratar y acompañar", "Opciones terapéuticas, rehabilitación, seguimiento y educación."), ("Documentar y revisar", "Autoría, referencias recientes y fecha de actualización visibles.")],
        pc_e="Preparar la consulta", pc_h="Mejor información.<br>Mejor conversación.", pc_p="Una lista práctica para ordenar lo que quieres comentar. No se guarda ni se envía ningún dato.",
        checks=["Cuándo empezó el problema y cómo ha cambiado", "Síntomas y situaciones que lo empeoran o alivian", "Medicamentos, alergias y antecedentes relevantes", "Informes y pruebas anteriores disponibles", "Preguntas y prioridades para la consulta"],
        pc_n="de 5 puntos preparados",
        nov_e="Novedades", nov_h="Lo último", nov_a="Todas las novedades →",
        ppl_e="Personajes", ppl_h="Las personas detrás de la especialidad", ppl_a="Ver todos los personajes →",
        blog_e="Blog", blog_h="Cada semana, una entrada nueva", blog_a="Todas las entradas →",
        lc_e="Aprender y conectar", lc_h="Matronas, enfermería y atención primaria",
        lc_p="La continuidad asistencial conecta ginecología y obstetricia con matronas, enfermería, atención primaria, fisioterapia de suelo pélvico, psicología, neonatología y otras especialidades. La atención debe respetar preferencias, consentimiento e intimidad.",
        lc=[("Enfermeria.si", "Enciclopedia de enfermería de la misma red.", "https://enfermeria.si"), ("Medpedia", "Exámenes y todas las especialidades médicas.", "https://medpedia.net"),
            ("Oncolopedia", "Cáncer de mama, ovario, endometrio y cuello de útero en profundidad.", "https://oncolopedia.com"), ("Hormonapedia", "Endocrinología: tiroides, hipófisis y ovario.", "https://hormonapedia.com")],
        author_e="Quién escribe", author_h="Escrita por un médico de familia",
        author_p="Alejandro Rosàs es médico de familia, con más de 38 años en atención primaria. Cada ficha cita sus fuentes (SEGO, ACOG, RCOG, FIGO, NICE, OMS, revistas científicas) y lleva su fecha de actualización.",
        author_a="Quién está detrás →", ed_a="Enfoque editorial →", n="fichas"),
    "en": dict(
        title="Gynecolopedia · Obstetrics and gynaecology",
        desc="Obstetrics and gynaecology with equal prominence: gynaecological health, fertility, contraception, pregnancy, birth and the postnatal period, menopause, tests, treatments and guidelines, with up-to-date scientific sources. Spanish and English.",
        top="A comprehensive view of the specialty", topr="Medpedia · Obstetrics & Gynaecology",
        eyebrow="Knowledge for every stage of life",
        h1="Obstetrics, gynaecology<br>and reproductive health",
        lead="Gynaecology and obstetrics, with equal prominence. A portal connecting gynaecological health, fertility, pregnancy, birth and postpartum care with investigations, treatments and scientific sources.",
        ph="Search for a condition, test or treatment…", go="Search",
        edition="Professionals, students and patients<br>English · Español",
        meta="@N@ articles · @A@ areas · sources from 2024-2026",
        core="Core specialty", g_p="Menstrual health, pelvic disorders, oncology, menopause and sexual health.", g_a="Explore gynaecology",
        o_p="Preconception, routine and high-risk pregnancy, fetal medicine, birth and postpartum care.", o_a="Explore obstetrics",
        fb_e="Connecting both specialties", fb_h="Fertility, contraception and reproductive health", fb_a="Explore reproductive care",
        al_h="Information that supports person-centred care.",
        al_p="Gynecolopedia organises knowledge and resources. It does not diagnose or interpret symptoms, tests or scans. Decisions require clinical assessment and individual context.",
        areas={"ginecologia": ("Gynaecological health throughout life", "Blocks covering menstruation, benign conditions, infections, oncology, pelvic floor, life stages, menopause and the breast."),
               "obstetricia": ("Pregnancy · Fetal medicine · Birth · Postpartum", "A full section matching gynaecology in size: from preconception to postpartum follow-up, including high-risk pregnancies and complications."),
               "salud-reproductiva": ("Contraception · Fertility · Genetics", "A bridge between gynaecology and obstetrics, with informed reproductive decisions, fertility investigations and assisted reproduction."),
               "atencion-integral": ("Beyond the three areas", "Prevention, surgery and comprehensive care link gynaecology, obstetrics and reproduction. Practice includes working with midwives, nurses, primary care and other specialties.")},
        conn_h="A connected<br>specialty.",
        dx_e="Diagnosis", dx_h="Examine, investigate<br>and understand.", dx_p="Examination, ultrasound, screening, prenatal diagnosis and laboratory tests. Each article separates screening from diagnostic tests and explains their purpose and limits.",
        tx_e="Treatment and rehabilitation", tx_h="From indication<br>to recovery.", tx_p="Medicines, devices, surgery and rehabilitation: indications, alternatives, risks and follow-up, with references. No individual regimens or doses.",
        dr_a="Drug articles →",
        gd_e="Scientific library", gd_h="Guidelines and sources<br>to consult.", gd_p="Reference societies and agencies. Check each document's date, population and any updates.", gd_a="All guidelines →",
        ext=[("SEGO · Protocols", "Spanish Society of Gynaecology and Obstetrics.", "https://sego.es/"),
             ("RCOG · Guidance", "UK obstetrics and gynaecology guidelines.", "https://www.rcog.org.uk/guidance/"),
             ("WHO · Maternal health", "Recommendations on pregnancy, birth and the postnatal period.", "https://www.who.int/health-topics/maternal-health"),
             ("NICE · Antenatal care", "Guideline on antenatal care.", "https://www.nice.org.uk/guidance/ng201")],
        ed_e="From index to article", ed_h="An editorial model<br>for every topic.",
        steps=[("Understand", "Definition, anatomy, epidemiology and mechanisms."), ("Assess", "Symptoms, examination, differential diagnosis and tests."),
               ("Treat and support", "Treatment options, rehabilitation, follow-up and education."), ("Document and review", "Authorship, recent references and a visible update date.")],
        pc_e="Prepare for your appointment", pc_h="Better information.<br>Better conversations.", pc_p="A practical list to organise what you want to discuss. Nothing is stored or sent.",
        checks=["When the problem started and how it has changed", "Symptoms and what makes them better or worse", "Medicines, allergies and relevant history", "Previous reports and test results", "Questions and priorities for the appointment"],
        pc_n="of 5 points ready",
        nov_e="Advances", nov_h="What's new", nov_a="All advances →",
        ppl_e="People", ppl_h="The people behind the specialty", ppl_a="See all the people →",
        blog_e="Blog", blog_h="A new post every week", blog_a="All posts →",
        lc_e="Learn and connect", lc_h="Midwives, nurses and primary care",
        lc_p="Continuity of care links obstetrics and gynaecology with midwives, nurses, primary care, pelvic floor physiotherapy, psychology, neonatology and other specialties. Care should respect preferences, consent and privacy.",
        lc=[("Enfermeria.si", "Nursing encyclopedia in the same network.", "https://enfermeria.si"), ("Medpedia", "Exams and every medical specialty.", "https://medpedia.net"),
            ("Oncolopedia", "Breast, ovarian, endometrial and cervical cancer in depth.", "https://oncolopedia.com"), ("Hormonapedia", "Endocrinology: thyroid, pituitary and ovary.", "https://hormonapedia.com")],
        author_e="Who writes it", author_h="Written by a family physician",
        author_p="Alejandro Rosàs is a family physician with over 38 years in primary care. Every article cites its sources (SEGO, ACOG, RCOG, FIGO, NICE, WHO, scientific journals) and shows when it was last updated.",
        author_a="About →", ed_a="Editorial approach →", n="articles"),
}
PPL = [5, 8, 9, 10, 13, 15]
FACES = ["person-trotula-de-salerno", "person-ambroise-pare", "person-ignaz-semmelweis", "person-george-papanicolaou", "person-virginia-apgar", "person-catherine-hamlin"]
HP_BIG = ["histor-las-parteras-y-la-historia-", "histor-el-forceps-un-secreto-de-fa"]   # Semmelweis, Papanicolaou, Apgar, Donald, Steptoe y Edwards, Hamlin
AREA_CLS = {"ginecologia": "g", "obstetricia": "o", "salud-reproductiva": "f", "atencion-integral": "a"}


def home(lang, g, allsec):
    esc_ = g["esc"]; h = HOME[lang]; es = lang == "es"
    lp = "en/" if lang == "en" else ""
    path = lp
    r = g["prefix"](path) if path else "./"
    S_EN = dict((a[0], b[0]) for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"]["en"]))
    S_TITLE = {s[0]: s[2] for s in g["SECTIONS"][lang]}
    cat = catalogo()

    def sec_of(ses):
        return ses if es else S_EN[ses]

    def url_of(ses, num):
        sec = sec_of(ses)
        for it in allsec.get(sec, []):
            if it["num"] == num:
                return f'{sec}/{it["slug"]}/', it
        return None, None

    def topic(row):
        u, it = url_of(row[0], row[2])
        t = row[5] if es else row[6]
        return f'<a class="gh-topic" href="{u}">{esc_(t)}</a>' if u else f'<span class="gh-topic off">{esc_(t)}</span>'

    def groups(ses):
        order, by = [], {}
        for row in cat:
            if row[0] != ses:
                continue
            k = row[7] if es else row[8]
            if k not in by:
                order.append(k); by[k] = []
            by[k].append(row)
        return [(k, by[k]) for k in order]

    nall = sum(len(v) for v in allsec.values())
    meta = h["meta"].replace("@N@", str(nall)).replace("@A@", "3")
    HK = "portada-nacimiento-de-cesar"
    HCAP = {"es": "Miniatura medieval que representa el nacimiento legendario de Julio César por cesárea («Les Faits des Romains», Biblioteca Nacional de Francia).",
            "en": "Medieval miniature depicting the legendary birth of Julius Caesar by caesarean section ('Les Faits des Romains', National Library of France)."}[lang]
    HALT = {"es": "Miniatura medieval: varias mujeres sacan a un niño del vientre de su madre tendida", "en": "Medieval miniature: women lift a child from the womb of his mother, lying down"}[lang]
    hfig = (f'<figure class="gh-hfig"><img src="{g["isrc"](HK, r)}" alt="{esc_(HALT)}" width="{g["IMG"][HK]["w"]}" height="{g["IMG"][HK]["h"]}" decoding="async">'
            f'<figcaption>{esc_(HCAP)} {g["credit"](HK, lang)}</figcaption></figure>') if g["has_img"](HK) else ""
    hero = (f'<div class="gh-top"><div class="wrap"><span>{esc_(h["top"])}</span><span>{esc_(h["topr"])}</span></div></div>'
            f'<section class="wrap gh-hero"><div class="gh-hgrid"><div><span class="eyebrow">{esc_(h["eyebrow"])}</span><h1>{h["h1"]}</h1><p class="lead">{esc_(h["lead"])}</p></div>{hfig}</div>'
            f'<div class="gh-hb"><form class="search" id="hero-search" role="search"><input id="hero-q" type="search" placeholder="{esc_(h["ph"])}" aria-label="{esc_(h["go"])}" autocomplete="off"><button type="submit">{esc_(h["go"])}</button></form>'
            f'<p class="gh-ed">{h["edition"]}</p></div><p class="gh-meta">{esc_(meta)}</p>'
            f'<div class="gh-portals"><a class="gh-portal g" href="{sec_of("ginecologia")}/" data-letter="G"><div><span class="eyebrow">{esc_(h["core"])}</span><h2>{esc_(S_TITLE[sec_of("ginecologia")])}</h2><p>{esc_(h["g_p"])}</p></div><strong>{esc_(h["g_a"])}</strong></a>'
            f'<a class="gh-portal o" href="{sec_of("obstetricia")}/" data-letter="O"><div><span class="eyebrow">{esc_(h["core"])}</span><h2>{esc_(S_TITLE[sec_of("obstetricia")])}</h2><p>{esc_(h["o_p"])}</p></div><strong>{esc_(h["o_a"])}</strong></a></div>'
            f'<div class="gh-fb"><div><span class="eyebrow">{esc_(h["fb_e"])}</span><h3>{esc_(h["fb_h"])}</h3></div><a class="btn primary" href="{sec_of("salud-reproductiva")}/">{esc_(h["fb_a"])}</a></div>'
            f'<div class="gh-alert"><strong>{esc_(h["al_h"])}</strong><p>{esc_(h["al_p"])}</p></div></section>')

    def area(ses, anchor, dark=False):
        lab, intro = h["areas"][ses]
        cards = []
        for gname, rows in groups(ses):
            cards.append(f'<div class="gh-card"><h3>{esc_(gname)}</h3><div class="gh-topics">{"".join(topic(x) for x in rows)}</div></div>')
        title = h["conn_h"] if dark else esc_(S_TITLE[sec_of(ses)])
        more = f'<p class="gh-more"><a href="{sec_of(ses)}/">{esc_(S_TITLE[sec_of(ses)])} →</a></p>'
        return (f'<section class="gh-area {AREA_CLS[ses]}{" dark" if dark else ""}" id="{anchor}"><div class="wrap"><div class="gh-at"><div><span class="gh-al">{esc_(lab)}</span><h2>{title}</h2></div><p>{esc_(intro)}</p></div>'
                f'<div class="gh-grid">{"".join(cards)}</div>{more}</div></section>')

    def flat(ses, e, hh, pp, extra=""):
        rows = [x for x in cat if x[0] == ses]
        return (f'<section class="gh-area plain" id="{ses}"><div class="wrap"><div class="gh-at"><div><span class="gh-al">{esc_(e)}</span><h2>{hh}</h2></div><p>{esc_(pp)}</p></div>'
                f'<div class="gh-card"><div class="gh-topics c3">{"".join(topic(x) for x in rows)}</div></div>{extra}</div></section>')

    areas = area("ginecologia", "ginecologia") + area("obstetricia", "obstetricia") + area("salud-reproductiva", "reproduccion") + area("atencion-integral", "integral", dark=True)
    dx = flat("pruebas", h["dx_e"], h["dx_h"], h["dx_p"])
    tx = flat("tratamientos", h["tx_e"], h["tx_h"], h["tx_p"], f'<p class="gh-more"><a href="{sec_of("farmacos")}/">{esc_(h["dr_a"])}</a></p>')

    ex_href = "examenes/" if es else "exams/"
    MP = {"es": ("Aprende haciendo exámenes · Medpedia", "Estudia ginecología y obstetricia con 1.000 preguntas tipo test",
                 "Prueba 5 preguntas gratis aquí, sin registrarte. En Medpedia tienes los 5 exámenes completos de ginecología y obstetricia, de 200 preguntas cada uno, con la explicación de cada respuesta, las fichas para repasar y el resultado en PDF. La suscripción anual de 45 € incluye todas las especialidades de la red de enciclopedias médicas.",
                 "Ver los exámenes completos en Medpedia ↗", "Probar 5 preguntas gratis", "Sin promesas de acreditación oficial. Las preguntas no sustituyen el temario de MIR, EIR ni de otros exámenes."),
          "en": ("Learn by doing exams · Medpedia", "Study obstetrics and gynaecology with 1,000 multiple-choice questions",
                 "Try 5 free questions here, no sign-up needed. Medpedia has the 5 full obstetrics and gynaecology exams, 200 questions each, with an explanation for every answer, the articles to revise and a PDF result. The €45 annual subscription covers every specialty in the medical encyclopedia network.",
                 "See the full exams on Medpedia ↗", "Try 5 free questions", "No claim of official accreditation. Questions do not replace the syllabus of MIR, EIR or other examinations.")}[lang]
    free = f'<a class="btn primary mpfree" href="{ex_href}">{esc_(MP[4])}</a> '
    mp = (f'<section class="wrap section"><div class="mpband"><div><span class="eyebrow">{esc_(MP[0])}</span><h2>{esc_(MP[1])}</h2><p>{esc_(MP[2])}</p>'
          f'<p class="mpbtns">{free}<a class="btn mpgo" href="https://medpedia.net/cuenta/?banco=ginecologia" target="_blank" rel="noopener">{esc_(MP[3])}</a></p>'
          f'<p class="mini">{esc_(MP[5])}</p></div></div></section>')

    gsec = sec_of("guias")
    gl = "".join(f'<a class="gh-res" href="{gsec}/{it["slug"]}/"><strong>{esc_(it["title"])}</strong><span>{esc_(it["desc"])}</span></a>' for it in allsec.get(gsec, [])[:6])
    gl += "".join(f'<a class="gh-res" href="{u}" target="_blank" rel="noopener"><strong>{esc_(a)} ↗</strong><span>{esc_(b)}</span></a>' for a, b, u in h["ext"])
    guides = (f'<section class="gh-area plain" id="guias"><div class="wrap"><div class="gh-at"><div><span class="gh-al">{esc_(h["gd_e"])}</span><h2>{h["gd_h"]}</h2></div><p>{esc_(h["gd_p"])}</p></div>'
              f'<div class="gh-res2">{gl}</div><p class="gh-more"><a href="{gsec}/">{esc_(h["gd_a"])}</a></p></div></section>')
    steps = "".join(f'<div class="gh-step"><strong>{esc_(a)}</strong><p>{esc_(b)}</p></div>' for a, b in h["steps"])
    checks = "".join(f'<label class="gh-check"><input type="checkbox"> {esc_(c)}</label>' for c in h["checks"])
    pc_js = ("<script>(function(){var b=document.getElementById('gh-pc');if(!b)return;var o=document.getElementById('gh-pcn');"
             "b.addEventListener('change',function(){o.textContent=b.querySelectorAll('input:checked').length;});})();</script>")
    edit = (f'<section class="gh-area plain"><div class="wrap gh-two"><div><span class="gh-al">{esc_(h["ed_e"])}</span><h2>{h["ed_h"]}</h2>{steps}</div>'
            f'<div><span class="gh-al">{esc_(h["pc_e"])}</span><h2>{h["pc_h"]}</h2><p>{esc_(h["pc_p"])}</p><div id="gh-pc">{checks}</div><p class="gh-meta" role="status" aria-live="polite"><span id="gh-pcn">0</span> {esc_(h["pc_n"])}</p></div></div>{pc_js}</section>')

    def mini(ses, nums):
        out = []
        sec = sec_of(ses)
        for it in allsec.get(sec, []):
            if int(it["num"]) in nums:
                sub = it.get("vida") or it.get("grupo", "")
                ci = g["card_img"](it.get("img"), r) if ses == "personajes" else ""
                out.append(f'<a class="card{" person" if ses == "personajes" else ""}" href="{sec}/{it["slug"]}/">{ci}<span class="tag">{esc_(sub)}</span><h3>{esc_(it["title"])}</h3><p>{esc_(it["desc"])}</p></a>')
        return "".join(out)
    nov = mini("novedades", [1, 2, 3, 4, 5, 6])
    nov = f'<section class="wrap section"><div class="shead"><span class="eyebrow">{esc_(h["nov_e"])}</span><h2>{esc_(h["nov_h"])}</h2></div><div class="grid">{nov}</div><p><a href="{sec_of("novedades")}/">{esc_(h["nov_a"])}</a></p></section>' if nov else ""
    HP = {"es": ("Historia y personajes", "La historia de la ginecología y la obstetricia",
                 "De Sorano de Éfeso y las parteras a la cesárea segura, la citología, la píldora y la FIV, en 15 temas.",
                 "Ver la historia →", "Las personas detrás de la especialidad",
                 "Quienes cambiaron la salud de las mujeres: Trotula, Paré, Semmelweis, Papanicolaou, Apgar, Sanger, Hamlin…",
                 "Conocer a los personajes →"),
          "en": ("History and people", "The history of obstetrics and gynaecology",
                 "From Soranus of Ephesus and the midwives to safe caesarean birth, the smear test, the pill and IVF, in 15 topics.",
                 "Read the history →", "The people behind the specialty",
                 "Those who changed women's health: Trotula, Paré, Semmelweis, Papanicolaou, Apgar, Sanger, Hamlin…",
                 "Meet the people →")}[lang]
    faces = "".join(f'<img src="{g["isrc"](k, r)}" alt="" loading="lazy">' for k in FACES if g["has_img"](k))
    big = next((k for k in HP_BIG if g["has_img"](k)), None)
    bigimg = f'<img class="hpbig" src="{g["isrc"](big, r)}" alt="" loading="lazy">' if big else ""
    ppl = (f'<section class="wrap section"><div class="shead"><span class="eyebrow">{esc_(HP[0])}</span></div><div class="hpgrid">'
           f'<a class="hpcard" href="{sec_of("historia")}/">{bigimg}<h3>{esc_(HP[1])}</h3><p>{esc_(HP[2])}</p><span class="more">{esc_(HP[3])}</span></a>'
           f'<a class="hpcard" href="{sec_of("personajes")}/"><span class="faces">{faces}</span><h3>{esc_(HP[4])}</h3><p>{esc_(HP[5])}</p><span class="more">{esc_(HP[6])}</span></a>'
           f'</div></section>')
    posts = blog_posts(lang, g)[:3]
    bl = "".join(f'<a class="card post" href="blog/{p["slug"]}/"><span class="tag">{g["fdate"](p["date"], lang)}</span><h3>{esc_(p["title"])}</h3><p>{esc_(p["desc"])}</p></a>' for p in posts)
    bl = f'<section class="wrap section"><div class="shead"><span class="eyebrow">{esc_(h["blog_e"])}</span><h2>{esc_(h["blog_h"])}</h2></div><div class="grid">{bl}</div><p><a href="blog/">{esc_(h["blog_a"])}</a></p></section>' if bl else ""
    lc = "".join(f'<a class="gh-res" href="{u}" target="_blank" rel="noopener"><strong>{esc_(a)} ↗</strong><span>{esc_(b)}</span></a>' for a, b, u in h["lc"])
    who = (f'<div><span class="gh-al">{esc_(h["author_e"])}</span><h2>{esc_(h["author_h"])}</h2><p>{esc_(h["author_p"])}</p>'
           f'<p><a href="{g["PROJECT"][lang][0][0]}/">{esc_(h["author_a"])}</a> · <a href="{g["PROJECT"][lang][1][0]}/">{esc_(h["ed_a"])}</a></p></div>')
    learn = (f'<section class="gh-area plain"><div class="wrap gh-two"><div><span class="gh-al">{esc_(h["lc_e"])}</span><h2>{esc_(h["lc_h"])}</h2><p>{esc_(h["lc_p"])}</p><div class="gh-res2 one">{lc}</div></div>{who}</div></section>')
    # «Qué necesitas consultar»: accesos por tipo de contenido; los listados completos quedan en cada sección
    NEED = {"es": ("Qué necesitas consultar", "Elige por dónde empezar", "Los listados completos están en cada sección y en «Todos los temas».", "Todos los temas →", "temas", "{n} temas →"),
            "en": ("What do you need?", "Choose where to start", "The full lists are on each section page and in “All topics”.", "All topics →", "topics", "{n} topics →")}[lang]
    NEED_S = {"es": {"preguntas-frecuentes": "Dudas y síntomas", "ginecologia": "Enfermedades ginecológicas", "obstetricia": "Embarazo, parto y posparto", "pruebas": "Pruebas", "tratamientos": "Tratamientos", "farmacos": "Fármacos", "guias": "Guías", "atencion-integral": "Prevención y cirugía"},
              "en": {"preguntas-frecuentes": "Questions and symptoms", "ginecologia": "Gynaecological conditions", "obstetricia": "Pregnancy, birth and after", "pruebas": "Tests", "tratamientos": "Treatments", "farmacos": "Drugs", "guias": "Guidelines", "atencion-integral": "Prevention and surgery"}}[lang]
    SD = {s[0]: s[3] for s in g["SECTIONS"][lang]}
    def short(t, n=150):
        return t if len(t) <= n else t[:n].rsplit(" ", 1)[0].rstrip(",;:") + "…"
    nc = "".join(f'<a class="card" href="{sec_of(k)}/"><span class="tag">{esc_(lab)}</span><h3>{esc_(S_TITLE[sec_of(k)])}</h3><p>{esc_(short(SD[sec_of(k)]))}</p><span class="more">{esc_(NEED[5].format(n=len(allsec.get(sec_of(k), []))))}</span></a>' for k, lab in NEED_S.items())
    need = (f'<section class="wrap section" id="consultar"><div class="shead"><span class="eyebrow">{esc_(NEED[0])}</span><h2>{esc_(NEED[1])}</h2><p>{esc_(NEED[2])}</p></div>'
            f'<div class="grid">{nc}</div><p><a href="{"temas" if es else "topics"}/">{esc_(NEED[3])}</a></p></section>')
    FEAT = [("ginecologia", 9), ("ginecologia", 5), ("ginecologia", 43), ("ginecologia", 25), ("obstetricia", 18), ("obstetricia", 19), ("obstetricia", 41), ("salud-reproductiva", 25), ("salud-reproductiva", 15)]
    fc = []
    for ses_, num_ in FEAT:
        u_, it_ = url_of(ses_, f"{num_:02d}")
        if u_:
            fc.append(f'<a class="card" href="{u_}"><span class="tag">{esc_(S_TITLE[sec_of(ses_)])}</span><h3>{esc_(it_["title"])}</h3><p>{esc_(short(it_["desc"], 130))}</p></a>')
    FT = {"es": ("Temas destacados", "Lo más consultado"), "en": ("Featured topics", "Most consulted")}[lang]
    feat = f'<section class="wrap section"><div class="shead"><span class="eyebrow">{esc_(FT[0])}</span><h2>{esc_(FT[1])}</h2></div><div class="grid">{"".join(fc)}</div></section>' if fc else ""
    body = hero + need + feat + nov + bl + mp + ppl + edit + learn
    html_ = g["page"](lang, path, h["title"], h["desc"], body, full_title=True)
    g["write"](path, html_)


# ---------- Congresos / Congresses ----------
MES = {"es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
       "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}
TIPO = {"es": {"internacional": "Internacional", "europeo": "Europa", "americano": "América", "nacional": "Nacional", "asia-pacifico": "Asia-Pacífico", "especializado": "Especializado"},
        "en": {"internacional": "International", "europeo": "Europe", "americano": "Americas", "nacional": "National", "asia-pacifico": "Asia-Pacific", "especializado": "Specialist"}}


def _fechas(lang, a, b):
    import datetime as dt
    if not a:
        return "Fecha por anunciar" if lang == "es" else "Dates to be announced"
    A = dt.date.fromisoformat(a); B = dt.date.fromisoformat(b or a)
    m = MES[lang]
    if lang == "es":
        if A == B: return f"{A.day} de {m[A.month-1]} de {A.year}"
        if A.month == B.month and A.year == B.year: return f"{A.day}-{B.day} de {m[A.month-1]} de {A.year}"
        if A.year == B.year: return f"{A.day} de {m[A.month-1]} - {B.day} de {m[B.month-1]} de {A.year}"
        return f"{A.day} de {m[A.month-1]} de {A.year} - {B.day} de {m[B.month-1]} de {B.year}"
    if A == B: return f"{A.day} {m[A.month-1]} {A.year}"
    if A.month == B.month and A.year == B.year: return f"{A.day}-{B.day} {m[A.month-1]} {A.year}"
    if A.year == B.year: return f"{A.day} {m[A.month-1]} - {B.day} {m[B.month-1]} {A.year}"
    return f"{A.day} {m[A.month-1]} {A.year} - {B.day} {m[B.month-1]} {B.year}"


# Campos que Google pide en Event (Search Console, 17-12-2026): description, image, performer y offers.
MESES_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
MESES_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def _f(iso, es):
    y, m, d = int(iso[:4]), int(iso[5:7]), int(iso[8:10])
    return f"{d} de {MESES_ES[m-1]} de {y}" if es else f"{d} {MESES_EN[m-1]} {y}"


def completar_evento(it, lang, img, tema=""):
    """Añade a un Event los campos que pide Google sin inventar datos (no hay precio: solo el enlace de inscripción)."""
    es = lang == "es"
    url = it.get("url") or ""
    if not url:
        it.pop("url", None)
    org = dict(it.get("organizer") or {})
    if not org.get("url"):
        org.pop("url", None)
    if org.get("name"):
        it["organizer"] = org
    else:
        it.pop("organizer", None)
    loc = it.get("location") or {}
    lugar = loc.get("address") if isinstance(loc.get("address"), str) else loc.get("name", "")
    a, b = it.get("startDate", ""), it.get("endDate") or it.get("startDate", "")
    if a:
        if a == b:
            fe = f"el {_f(a, es)}" if es else f"on {_f(a, es)}"
        elif a[:7] == b[:7]:
            fe = f"del {int(a[8:10])} al {_f(b, es)}" if es else f"{int(a[8:10])}-{_f(b, es)}"
        elif a[:4] == b[:4]:
            fe = f"del {_f(a, es)[:-8]} al {_f(b, es)}" if es else f"{_f(a, es)[:-5]} - {_f(b, es)}"
        else:
            fe = f"del {_f(a, es)} al {_f(b, es)}" if es else f"{_f(a, es)} - {_f(b, es)}"
    else:
        fe = ""
    if not it.get("description"):
        if es:
            t = "Congreso" + (f" organizado por {org['name']}" if org.get("name") else "") + (f" en {lugar}" if lugar else "") + (f", {fe}" if fe else "") + "."
            if tema:
                t += f" Tema: {tema}."
            t += " Fechas, programa e inscripción en la web oficial."
        else:
            t = "Congress" + (f" organised by {org['name']}" if org.get("name") else "") + (f" in {lugar}" if lugar else "") + (f", {fe}" if fe else "") + "."
            if tema:
                t += f" Topic: {tema}."
            t += " Dates, programme and registration on the official website."
        it["description"] = t
    if img and not it.get("image"):
        it["image"] = [img]
    if org.get("name") and not it.get("performer"):
        it["performer"] = {"@type": "Organization", "name": org["name"]}
    if url and not it.get("offers"):
        it["offers"] = {"@type": "Offer", "url": url}
    return it


def congresos(lang, g, search):
    import datetime as dt
    f = os.path.join(g["SRC"], "eventos.json")
    if not os.path.exists(f):
        return
    esc = g["esc"]
    ev = json.load(open(f, encoding="utf-8"))
    hoy = g["TODAY"]
    ev = [e for e in ev if not e.get("fin") or e["fin"] >= hoy]
    ev.sort(key=lambda e: (e.get("inicio") or "9999", e["nombre"]))
    lp = "en/" if lang == "en" else ""
    path = lp + ("congresos/" if lang == "es" else "congresses/")
    es = lang == "es"
    title = "Congresos de ginecología y obstetricia" if es else "Obstetrics and gynaecology congresses"
    desc = ("Calendario de congresos y reuniones de ginecología, obstetricia, medicina materno-fetal, reproducción, menopausia y oncología ginecológica: SEGO, FIGO, ESHRE, ISUOG, ESGO, RCOG, ACOG y otros. Se actualiza cada semana."
            if es else "Calendar of obstetrics, gynaecology, maternal-fetal medicine, reproduction, menopause and gynaecological oncology congresses: SEGO, FIGO, ESHRE, ISUOG, ESGO, RCOG, ACOG and others. Updated every week.")
    tipos = []
    cards, ld, cur = [], [], None
    for i, e in enumerate(ev):
        t = e.get("tipo", "internacional")
        if t not in tipos: tipos.append(t)
        ym = (e.get("inicio") or "")[:7]
        if ym != cur:
            cur = ym
            if ym:
                y, mth = int(ym[:4]), int(ym[5:7])
                h = (f"{MES[lang][mth-1].capitalize()} {y}" if es else f"{MES[lang][mth-1]} {y}")
            else:
                h = "Fecha por anunciar" if es else "Dates to be announced"
            cards.append(f'<h2 class="ev-mes" data-ym="{ym}">{esc(h)}</h2>')
        lugar = ", ".join(x for x in [e.get("ciudad", ""), e.get("pais_" + lang, "")] if x)
        tema = e.get("tema_" + lang, "")
        mod = e.get("modalidad", "")
        modl = {"presencial": ("Presencial", "In person"), "híbrido": ("Híbrido", "Hybrid"), "hibrido": ("Híbrido", "Hybrid"), "online": ("En línea", "Online")}.get(mod, ("", ""))[0 if es else 1]
        aviso = "" if e.get("verificado", True) else (' <span class="ev-tag">' + ("pendiente de confirmar" if es else "to be confirmed") + "</span>")
        cards.append(f'''<article class="card ev" data-fin="{e.get('fin') or ''}" data-ym="{ym}" data-tipo="{t}">
<p class="ev-fecha">{esc(_fechas(lang, e.get('inicio'), e.get('fin')))}{aviso}</p>
<h3>{f'<a href="{esc(e["url"])}" rel="noopener" target="_blank">{esc(e["nombre"])}</a>' if e.get("url") else esc(e["nombre"])}</h3>
<p class="ev-meta">{esc(e.get('org', ''))}{' · ' if e.get('org') and lugar else ''}{esc(lugar)}{' · ' + modl if modl else ''} · <span class="ev-tipo">{esc(TIPO[lang].get(t, t))}</span></p>
{f'<p class="ev-tema">{esc(tema)}</p>' if tema else ''}</article>''')
        if e.get("inicio"):
            ld.append({"@type": "Event", "name": e["nombre"], "startDate": e["inicio"], "endDate": e.get("fin") or e["inicio"],
                       "eventAttendanceMode": "https://schema.org/" + ("MixedEventAttendanceMode" if mod.startswith("h") else "OnlineEventAttendanceMode" if mod == "online" else "OfflineEventAttendanceMode"),
                       "eventStatus": "https://schema.org/EventScheduled", "url": e.get("url") or "",
                       "location": {"@type": "Place", "name": lugar or e["nombre"], "address": lugar or ""},
                       "organizer": {"@type": "Organization", "name": e.get("org", ""), "url": e.get("url") or ""}})
            completar_evento(ld[-1], lang, "https://gynecolopedia.com/assets/og-gynecolopedia.jpg", e.get("tema_" + lang, ""))
    orden = ["internacional", "europeo", "americano", "asia-pacifico", "nacional", "especializado"]
    tipos.sort(key=lambda t: orden.index(t) if t in orden else 99)
    chips = '<button class="chip ev-f on" data-t="">' + ("Todos" if es else "All") + "</button>" + "".join(
        f'<button class="chip ev-f" data-t="{t}">{esc(TIPO[lang].get(t, t))}</button>' for t in tipos)
    upd = g["TODAY"]
    nota = (f"Fechas tomadas de las webs oficiales de cada congreso; las marcadas «pendiente de confirmar» proceden de otras fuentes. La lista se revisa cada semana (última revisión: {_fechas('es', upd, upd)}). Confirma siempre fechas, sede e inscripción en la web del congreso. Gynecolopedia no organiza ni patrocina estos eventos."
            if es else f"Dates taken from each congress's official website; those marked «to be confirmed» come from other sources. The list is reviewed every week (last review: {_fechas('en', upd, upd)}). Always confirm dates, venue and registration on the congress website. Gynecolopedia does not organise or sponsor these events.")
    body = f'''<header class="phead wrap"><span class="eyebrow">{"Agenda" if es else "Calendar"}</span><h1>{esc(title)}</h1><p class="lead">{esc(desc)}</p></header>
<style>.ev-filtros{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}}.ev-f{{font:inherit;font-size:14px;font-weight:600;padding:7px 14px;border-radius:999px;border:1px solid var(--line);background:var(--card,#fff);color:var(--ink);cursor:pointer}}.ev-f.on{{background:var(--accent);color:#fff;border-color:var(--accent)}}.ev-mes{{font-size:22px;margin:28px 0 12px}}.ev{{margin:0 0 12px;padding:18px 20px}}.ev h3{{margin:4px 0 6px;font-size:20px}}.ev-fecha{{margin:0;font-weight:700;color:var(--gold);font-size:14px;letter-spacing:.3px}}.ev-meta,.ev-tema{{margin:0;color:var(--muted,#55706b);font-size:15px}}.ev-tema{{margin-top:6px}}.ev-tag{{font-weight:600;color:#8a5a14;background:#f6ecd9;border-radius:8px;padding:1px 8px;font-size:12px;margin-left:6px}}</style>
<section class="wrap narrow section" style="padding-top:0">
<div class="ev-filtros" role="group" aria-label="{"Filtrar por ámbito" if es else "Filter by scope"}">{chips}</div>
<div id="ev-lista">{"".join(cards)}</div>
<p class="mini" id="ev-vacio" hidden>{"No hay congresos próximos en este filtro." if es else "No upcoming congresses for this filter."}</p>
<p class="mini" style="margin-top:24px">{esc(nota)}</p>
</section>
<script>(function(){{var hoy=new Date().toISOString().slice(0,10),t='';function f(){{var vis={{}},n=0;document.querySelectorAll('.ev').forEach(function(a){{var ok=(!a.dataset.fin||a.dataset.fin>=hoy)&&(!t||a.dataset.tipo===t);a.hidden=!ok;if(ok){{vis[a.dataset.ym]=1;n++;}}}});document.querySelectorAll('.ev-mes').forEach(function(h){{h.hidden=!vis[h.dataset.ym];}});document.getElementById('ev-vacio').hidden=n>0;}}document.querySelectorAll('.ev-f').forEach(function(b){{b.addEventListener('click',function(){{t=b.dataset.t;document.querySelectorAll('.ev-f').forEach(function(x){{x.classList.toggle('on',x===b);}});f();}});}});f();}})();</script>'''
    extra = {"mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": x} for i, x in enumerate(ld)]}}
    html_ = g["page"](lang, path, title, desc, body, ldtype="CollectionPage", extra_ld=extra)
    g["write"](path, html_)
    search.append({"t": title, "d": desc, "u": path[len(lp):], "k": "congresos eventos ginecología obstetricia" if es else "congresses events obstetrics gynaecology", "n": " ".join(e["nombre"] for e in ev)[:400]})


# ---------- Blog: src/<lang>/blog/AAAA-MM-DD-slug.md (nunca se borran entradas; la más reciente primero) ----------
def blog_posts(lang, g):
    d = os.path.join(g["SRC"], lang, "blog")
    out = []
    if not os.path.isdir(d):
        return out
    for fn in sorted(os.listdir(d), reverse=True):
        m = re.match(r"(\d{4}-\d{2}-\d{2})-(.+)\.md$", fn)
        if not m:
            continue
        meta, body = g["read_md"](os.path.join(d, fn))
        meta.update(date=m.group(1), slug=m.group(2), body=body)
        if meta.get("date") <= __import__("datetime").date.today().isoformat() or os.environ.get("BLOG_FUTURO") == "1":
            out.append(meta)
    return out


def blog(lang, g, search):
    posts = blog_posts(lang, g)
    if not posts:
        return
    es = lang == "es"
    lp = "" if es else "en/"
    t = g["T"][lang]
    cards = []
    for p in posts:
        path = f"{lp}blog/{p['slug']}/"
        r = g["prefix"](path)
        src_ = p["body"] if es else g["en_links"](p["body"], "blog")
        body = g["md"](src_, lang)
        fig = ""
        if p.get("img") and g["has_img"](p["img"]):
            fig = g["figure"](p["img"], p.get("img_alt", p["title"]), p.get("img_pie", ""), lang, "fig hero")
        disc = f'<p class="disclaim">{t["disclaimer"]}</p>' if p.get("health") == "si" else ""
        fd = g["fdate"](p["date"], lang)
        head = (f'<header class="phead wrap"><nav class="crumbs" aria-label="breadcrumb"><a href="{r}{lp}">{"Inicio" if es else "Home"}</a> › <a href="../">Blog</a></nav>'
                f'<span class="eyebrow">Blog · <time datetime="{p["date"]}">{fd}</time></span><h1>{esc(p["title"])}</h1><p class="lead">{esc(p["desc"])}</p>'
                f'<p class="byline"><a href="{r}{lp}{g["PROJECT"][lang][0][0]}/">{esc(t["by"])}</a></p></header>')
        html_ = head + f'<div class="wrap article"><article class="prose">{disc}{fig}{body}</article></div>'
        html_ = html_.replace("@@R@@", r)
        g["write"](path + "index.html", g["page"](lang, path, p["title"], p["desc"], html_, ldtype="BlogPosting", og_type="article",
                   extra_ld={"datePublished": p["date"], "headline": p["title"], "author": {"@type": "Person", "name": "Alejandro Rosàs"}},
                   og_img=p.get("img") if p.get("img") and g["has_img"](p["img"]) else None))
        search.append({"t": p["title"], "d": p["desc"], "u": path[len(lp):], "k": "Blog", "n": g["strip_tags"](html_)[:1200]})
        img = f'<span class="cimg"><img src="../{"../" if not es else ""}assets/img/{p["img"]}.jpg" alt="" width="640" height="360" loading="lazy" decoding="async"></span>' if p.get("img") and g["has_img"](p["img"]) else ""
        cards.append(f'<a class="card post" href="./{p["slug"]}/">{img}<span class="tag"><time datetime="{p["date"]}">{fd}</time></span><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">{"Leer →" if es else "Read →"}</span></a>')
    path = f"{lp}blog/"
    title = "Blog de Gynecolopedia" if es else "Gynecolopedia blog"
    desc = ("Una entrada nueva cada semana: estudios recientes explicados, novedades en anticoncepción, embarazo, fertilidad y menopausia, mitos frecuentes e historia de la ginecología y la obstetricia. Las entradas antiguas se quedan siempre."
            if es else "A new post every week: recent studies explained, news in contraception, pregnancy, fertility and menopause, common myths and the history of obstetrics and gynaecology. Older posts always stay.")
    body = (f'<header class="phead wrap"><span class="eyebrow">Blog</span><h1>{title}</h1><p class="lead">{desc}</p><p><a href="./feed.xml">RSS</a></p></header>'
            f'<section class="wrap section" style="padding-top:0"><div class="grid">{"".join(cards)}</div></section>')
    g["write"](path + "index.html", g["page"](lang, path, title, desc, body, alt=("en/blog/" if es else "blog/")))
    site = g["SITE"]
    items = "".join(f'<item><title>{esc(p["title"])}</title><link>{site}{lp}blog/{p["slug"]}/</link><guid>{site}{lp}blog/{p["slug"]}/</guid><pubDate>{p["date"]}</pubDate><description>{esc(p["desc"])}</description></item>' for p in posts[:30])
    rss = f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{title}</title><link>{site}{lp}blog/</link><description>{esc(desc)}</description><language>{lang}</language>{items}</channel></rss>'
    os.makedirs(os.path.join(g["OUT"], path), exist_ok=True)
    open(os.path.join(g["OUT"], path, "feed.xml"), "w", encoding="utf-8").write(rss)


