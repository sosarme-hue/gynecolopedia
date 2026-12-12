# Uso: vuelta.py <pedia> <salida_dir>  -> bloques.json + instalar.php + .htaccess para medicapedia.org/_<pedia>/
import sys, os, re, html, json, glob
from collections import defaultdict
P, OUT = sys.argv[1], sys.argv[2]; W = f"/tmp/w/{P}"
I = {
 "gynecolopedia": dict(dom="gynecolopedia.com", n="Gynecolopedia", c="#3f5a56", c2="#2b3e3b", dk="#9fd0c7", cl="gyn",
   es="ginecología y obstetricia", en="obstetrics and gynaecology", ca="ginecologia i obstetrícia"),
 "pediatripedia": dict(dom="pediatripedia.com", n="Pediatripedia", c="#286d70", c2="#1b4b4d", dk="#93d3d5", cl="ped",
   es="pediatría", en="paediatrics", ca="pediatria"),
 "oculopedia": dict(dom="oculopedia.com", n="Oculopedia", c="#204d77", c2="#163652", dk="#9cc4ea", cl="ocu",
   es="oftalmología", en="ophthalmology", ca="oftalmologia"),
 "oralpedia": dict(dom="oralpedia.org", n="Oralpedia", c="#086e65", c2="#054b45", dk="#8ad6cd", cl="ora",
   es="salud bucodental y odontología", en="oral health and dentistry", ca="salut bucodental i odontologia"),
 "epidemiopedia": dict(dom="epidemiopedia.com", n="Epidemiopedia", c="#255b8e", c2="#193f63", dk="#9cc2ea", cl="epi",
   es="epidemiología y salud pública", en="epidemiology and public health", ca="epidemiologia i salut pública",
   h_es="{t}: cifras, transmisión y prevención", h_en="{t}: figures, transmission and prevention", h_ca="{t}: xifres, transmissió i prevenció",
   p_es="Cuántas personas afecta hoy, cómo se transmite o qué la favorece, y cómo se vigila y se previene, con datos y fuentes actualizadas, en Epidemiopedia, nuestra enciclopedia hermana de epidemiología y salud pública.",
   p_en="How many people it affects today, how it spreads or what drives it, and how it is monitored and prevented, with up-to-date data and sources, in Epidemiopedia, our sister encyclopedia of epidemiology and public health.",
   p_ca="Quantes persones afecta avui, com es transmet o què la afavoreix, i com es vigila i es prevé, amb dades i fonts actualitzades, a Epidemiopedia, la nostra enciclopèdia germana d'epidemiologia i salut pública (en castellà)."),
 "geneticapedia": dict(dom="geneticapedia.com", n="Geneticapedia", c="#24448a", c2="#182f60", dk="#8fb0f0", cl="gen",
   es="genética humana", en="human genetics", ca="genètica humana",
   h_es="{t}: la genética hoy", h_en="{t}: the genetics today", h_ca="{t}: la genètica avui",
   p_es="Qué gen interviene, cómo se hereda, qué pruebas genéticas existen y qué tratamientos hay hoy, con fuentes actualizadas, en Geneticapedia, nuestra enciclopedia hermana de genética humana.",
   p_en="Which gene is involved, how it is inherited, which genetic tests exist and what treatments are available today, with up-to-date sources, in Geneticapedia, our sister encyclopedia of human genetics.",
   p_ca="Quin gen hi intervé, com s'hereta, quines proves genètiques hi ha i quins tractaments existeixen avui, amb fonts actualitzades, a Geneticapedia, la nostra enciclopèdia germana de genètica humana (en castellà)."),
 "gastroenteropedia": dict(dom="gastroenteropedia.com", n="Gastroenteropedia", c="#006d70", c2="#004b4d", dk="#86d4d6", cl="gas",
   es="aparato digestivo", en="gastroenterology and hepatology", ca="aparell digestiu"),
}[P]
x = I; N = x["n"]
TX = {
 "es": dict(ey=f"Hoy · {N}", h=x.get("h_es", "{t}: diagnóstico y tratamiento hoy"),
   p=x.get("p_es", f"Síntomas, pruebas, tratamientos actuales y qué preguntar en la consulta, con fuentes y guías actualizadas, en {N}, nuestra enciclopedia hermana de {x['es']}."),
   btn=f"Ver la ficha en {N} ↗"),
 "en": dict(ey=f"Today · {N}", h=x.get("h_en", "{t}: diagnosis and treatment today"),
   p=x.get("p_en", f"Symptoms, tests, current treatments and what to ask your doctor, with up-to-date sources and guidelines, in {N}, our sister encyclopedia of {x['en']}."),
   btn=f"Read it on {N} ↗"),
 "ca": dict(ey=f"Avui · {N}", h=x.get("h_ca", "{t}: diagnòstic i tractament avui"),
   p=x.get("p_ca", f"Símptomes, proves, tractaments actuals i què preguntar a la consulta, amb fonts i guies actualitzades, a {N}, la nostra enciclopèdia germana de {x['ca']} (en castellà)."),
   btn=f"Veure la fitxa a {N} (en castellà) ↗"),
}
cl, C, C2 = x["cl"], x["c"], x["c2"]
STY = (f'<style>.{cl}{{background:var(--papel);border:1px solid var(--linea);border-left:5px solid {C};border-radius:16px;padding:18px 22px;margin:26px 0;font-family:var(--ui)}}'
 f'.{cl} p.{cl}-ey{{margin:0;font:700 .78rem var(--ui);letter-spacing:.08em;text-transform:uppercase;color:{C}}}'
 f'.{cl} h2{{text-transform:none;letter-spacing:normal;margin:4px 0 6px;font:700 1.3rem var(--disp);color:var(--tinta)}}'
 f'.{cl} p{{margin:0 0 12px;color:var(--tenue);font-size:.98rem;line-height:1.55}}'
 f'.{cl}-btn{{display:inline-block;background:{C};color:#fff!important;padding:9px 16px;border-radius:999px;font:600 .95rem var(--ui);text-decoration:none!important;margin:0 6px 6px 0}}'
 f'.{cl}-btn:hover{{background:{C2}}}@media(prefers-color-scheme:dark){{.{cl} p.{cl}-ey{{color:{x["dk"]}}}}}</style>')
e = html.escape
def h1(s): m = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S); return html.unescape(re.sub("<[^>]+>", "", m.group(1))).strip()
rev = defaultdict(list)
for f in sorted(glob.glob(f"{W}/**/index.html", recursive=True)):
    rel = os.path.relpath(os.path.dirname(f), W)
    if rel.startswith("en/") or rel.startswith("en" + os.sep) or rel == "en": continue
    s = open(f, encoding="utf-8").read()
    secs = re.findall(r'<section class="redbox med">.*?</section>', s, re.S)
    sl = []
    for sec in secs:
        if "La historia de esta enfermedad" not in sec: continue
        sl += re.findall(r'medicapedia\.org/enf/([a-z0-9-]+)\.html', sec)
    if not sl: continue
    u = re.search(r'hreflang="en" href="(https://[^"]+)"', s)
    en_url = u.group(1) if u else None
    en_t = h1(open(f"{W}/{en_url.split('/', 3)[3].rstrip('/')}/index.html", encoding="utf-8").read()) if en_url else None
    item = dict(es=f"https://{x['dom']}/{rel}/", t_es=h1(s), en=en_url, t_en=en_t)
    for m in dict.fromkeys(sl): rev[m].append(item)
MT = {}
for l in open("/tmp/map/titles.tsv"):
    s_, L, t = l.rstrip("\n").split("\t"); MT.setdefault(s_, {})[L] = html.unescape(t)
PRE = {"es": "", "en": "en/", "ca": "ca/"}
Pg = {}
for lang, tx in TX.items():
    for m, its in sorted(rev.items()):
        def tt(it): return it["t_en"] if lang == "en" and it["t_en"] else it["t_es"]
        def uu(it): return it["en"] if lang == "en" and it["en"] else it["es"]
        if len(its) == 1: t = tt(its[0])
        else: t = MT.get(m, {}).get(lang) or MT.get(m, {}).get("es") or tt(its[0])
        btns = "".join(f'<a class="{cl}-btn" href="{e(uu(it))}" target="_blank" rel="noopener">{e(tx["btn"]) if len(its) == 1 else e(tt(it)) + " ↗"}</a>' for it in its)
        Pg[f"{PRE[lang]}enf/{m}.html"] = (f'<section class="{cl}" aria-label="{N}">{STY}<p class="{cl}-ey">{e(tx["ey"])}</p>'
            f'<h2>{e(tx["h"].format(t=t))}</h2><p>{e(tx["p"])}</p>{btns}</section>')
os.makedirs(OUT, exist_ok=True)
json.dump({"paginas": Pg}, open(f"{OUT}/bloques.json", "w"), ensure_ascii=False)
php = open("/tmp/tools/instalar.tpl.php", encoding="utf-8").read().replace("__N__", N).replace("__P__", P).replace("__T__", cl)
open(f"{OUT}/instalar.php", "w", encoding="utf-8").write(php)
open(f"{OUT}/.htaccess", "w").write('Options -Indexes\n<Files "bloques.json">\nRequire all denied\n</Files>\n')
print(P, len(Pg), "páginas;", len(rev), "enf;", sum(len(v) for v in rev.values()), "enlaces")
