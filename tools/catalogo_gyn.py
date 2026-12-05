#!/usr/bin/env python3
"""Genera CATALOGO.txt de Gynecolopedia. Formato: secES|secEN|nº|slugES|slugEN|TítuloES|TitleEN|grupoES|grupoEN|img"""
import os, re, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def slug(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("'", "").replace("’", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")
S = []
import json
A = json.load(open(os.path.join(ROOT, "tools", "alex-gyn", "alex-data.json")))
def alex(area):
    return [(g["es"], g["en"], [tuple(t) for t in g["topics"]]) for g in A["D"] if g["area"] == area]
S.append(("ginecologia", "gynaecology", alex("ginecologia") + [
 ("Menopausia en detalle", "Menopause in depth", [
  ("Sofocos y síntomas vasomotores", "Hot flushes and vasomotor symptoms"),
  ("Terapia hormonal de la menopausia", "Menopausal hormone therapy"),
  ("Menopausia precoz y quirúrgica", "Early and surgical menopause"),
  ("Salud cardiovascular de la mujer tras la menopausia", "Women's heart health after menopause"),
  ("Sueño, ánimo y memoria en la menopausia", "Sleep, mood and memory in menopause")]),
 ("Mama y más oncología", "Breast and more oncology", [
  ("Cáncer de mama", "Breast cancer"),
  ("Cribado del cáncer de mama", "Breast cancer screening"),
  ("Dolor mamario", "Breast pain"),
  ("Bultos benignos de mama y fibroadenoma", "Benign breast lumps and fibroadenoma"),
  ("Secreción por el pezón", "Nipple discharge"),
  ("Sarcomas uterinos", "Uterine sarcomas"),
  ("Tumores borderline de ovario", "Borderline ovarian tumours"),
  ("Síndrome de Lynch y cáncer de endometrio", "Lynch syndrome and endometrial cancer")]),
 ("Otros temas ginecológicos", "Other gynaecological topics", [
  ("Ciclo menstrual normal", "The normal menstrual cycle"),
  ("Sangrado después de la menopausia", "Postmenopausal bleeding"),
  ("Hiperprolactinemia", "Hyperprolactinaemia"),
  ("Hirsutismo", "Hirsutism"),
  ("Clamidia", "Chlamydia"),
  ("Gonorrea", "Gonorrhoea"),
  ("Sífilis", "Syphilis"),
  ("Herpes genital", "Genital herpes"),
  ("Infección urinaria en la mujer", "Urinary tract infection in women"),
  ("Mutilación genital femenina", "Female genital mutilation"),
  ("Salud ginecológica de las personas trans", "Gynaecological care for trans people")]),
]))
S.append(("obstetricia", "obstetrics", alex("obstetricia") + [
 ("Otros temas de obstetricia", "Other obstetric topics", [
  ("Estreptococo del grupo B", "Group B streptococcus"),
  ("Incompatibilidad Rh", "Rhesus disease"),
  ("Tiroides y embarazo", "Thyroid disease in pregnancy"),
  ("Presentación de nalgas y versión externa", "Breech presentation and external cephalic version"),
  ("Muerte fetal anteparto", "Stillbirth"),
  ("Cáncer y embarazo", "Cancer in pregnancy"),
  ("Mortalidad materna", "Maternal mortality")]),
]))
S.append(("salud-reproductiva", "reproductive-health", alex("reproduccion") + [
 ("Más sobre anticoncepción y fertilidad", "More on contraception and fertility", [
  ("Cómo elegir un anticonceptivo", "Choosing contraception"),
  ("Inyección anticonceptiva", "Contraceptive injection"),
  ("Métodos basados en el conocimiento de la fertilidad", "Fertility awareness methods"),
  ("Anticoncepción y riesgo de trombosis", "Contraception and blood clot risk"),
  ("Infertilidad: cuándo consultar", "Infertility: when to seek help"),
  ("Vitrificación de óvulos", "Egg freezing"),
  ("Reproducción asistida en España: ley y acceso", "Assisted reproduction in Spain: law and access")]),
]))
S.append(("atencion-integral", "comprehensive-care", alex("transversal")))
S.append(("pruebas", "tests", [("Pruebas", "Tests", [tuple(t) for t in A["T"]] + [
  ("Beta-hCG", "Beta-hCG"),
  ("Marcador CA-125", "CA-125 blood test"),
  ("Mamografía y ecografía mamaria", "Mammogram and breast ultrasound")])]))
S.append(("tratamientos", "treatments", [("Tratamientos", "Treatments", [tuple(t) for t in A["R"]] + [
  ("Ablación endometrial", "Endometrial ablation"),
  ("Conización", "Cone biopsy (LLETZ)"),
  ("Embolización de miomas", "Uterine fibroid embolisation"),
  ("Legrado y aspiración uterina", "Uterine evacuation"),
  ("Cirugía robótica en ginecología", "Robotic surgery in gynaecology"),
  ("Láser vaginal: qué dice la evidencia", "Vaginal laser: what the evidence says")])]))
S.append(("farmacos", "drugs", [
 ("Fármacos", "Drugs", [
  ("Anticonceptivos hormonales", "Hormonal contraceptives"),
  ("Estrógenos y progestágenos en la menopausia", "Oestrogens and progestogens in menopause"),
  ("Tibolona", "Tibolone"),
  ("Fezolinetant y elinzanetant", "Fezolinetant and elinzanetant"),
  ("Ospemifeno y prasterona", "Ospemifene and prasterone"),
  ("Análogos de la GnRH y relugolix", "GnRH analogues and relugolix"),
  ("Dienogest", "Dienogest"),
  ("Ácido tranexámico", "Tranexamic acid"),
  ("Letrozol y citrato de clomifeno", "Letrozole and clomifene"),
  ("Gonadotropinas", "Gonadotrophins"),
  ("Oxitocina y carbetocina", "Oxytocin and carbetocin"),
  ("Misoprostol y mifepristona", "Misoprostol and mifepristone"),
  ("Sulfato de magnesio", "Magnesium sulfate"),
  ("Aspirina para prevenir la preeclampsia", "Aspirin to prevent pre-eclampsia"),
  ("Progesterona en el embarazo", "Progesterone in pregnancy"),
  ("Inhibidores de PARP", "PARP inhibitors"),
  ("Tamoxifeno e inhibidores de la aromatasa", "Tamoxifen and aromatase inhibitors")]),
]))
S.append(("guias", "guidelines", [
 ("Sociedades y guías", "Societies and guidelines", [
  ("SEGO y sus protocolos", "SEGO (Spanish Society of Gynaecology and Obstetrics)"),
  ("ACOG", "ACOG"),
  ("RCOG Green-top Guidelines", "RCOG Green-top Guidelines"),
  ("FIGO", "FIGO"),
  ("Guías NICE de salud de la mujer", "NICE guidelines on women's health"),
  ("Recomendaciones de la OMS sobre embarazo y parto", "WHO recommendations on pregnancy and childbirth"),
  ("ESHRE (fertilidad)", "ESHRE (fertility)"),
  ("ESGO (oncología ginecológica)", "ESGO (gynaecological oncology)"),
  ("Estrategia de Atención al Parto Normal", "Spain's Normal Birth Care Strategy"),
  ("Cribados poblacionales del cáncer en España", "Population cancer screening in Spain")]),
]))
S.append(("novedades", "advances", [
 ("Novedades", "Advances", [
  ("Vacuna del VPH en dosis única", "Single-dose HPV vaccination"),
  ("Autotoma para el cribado del VPH", "HPV self-sampling"),
  ("Fármacos no hormonales para los sofocos", "Non-hormonal drugs for hot flushes"),
  ("Nuevos tratamientos orales para miomas y endometriosis", "New oral treatments for fibroids and endometriosis"),
  ("Diagnóstico de la endometriosis sin cirugía", "Diagnosing endometriosis without surgery"),
  ("Cribado de preeclampsia en el primer trimestre", "First-trimester pre-eclampsia screening"),
  ("Trasplante de útero", "Uterus transplantation"),
  ("Inteligencia artificial en ginecología y obstetricia", "Artificial intelligence in obstetrics and gynaecology")]),
]))
S.append(("historia", "history", [
 ("De la Antigüedad al siglo XIX", "From antiquity to the 19th century", [
  ("Historia de la ginecología y la obstetricia", "History of obstetrics and gynaecology"),
  ("Las parteras y la historia de la matronería", "Midwives and the history of midwifery"),
  ("Historia de la cesárea", "History of caesarean section"),
  ("El fórceps: un secreto de familia", "The forceps: a family secret"),
  ("La fiebre puerperal y el lavado de manos", "Puerperal fever and handwashing"),
  ("La anestesia en el parto", "Anaesthesia in childbirth")]),
 ("Siglo XX", "The 20th century", [
  ("La citología que salvó millones de vidas", "The smear test that saved millions of lives"),
  ("La ecografía obstétrica", "Obstetric ultrasound"),
  ("La píldora anticonceptiva", "The contraceptive pill"),
  ("El primer bebé probeta", "The first IVF baby"),
  ("La talidomida y los fármacos en el embarazo", "Thalidomide and medicines in pregnancy"),
  ("El descenso de la mortalidad materna", "The fall in maternal mortality")]),
 ("Siglo XXI", "The 21st century", [
  ("El VPH y la vacuna contra el cáncer de cuello de útero", "HPV and the cervical cancer vaccine"),
  ("La terapia hormonal tras el estudio WHI", "Hormone therapy after the WHI study"),
  ("Historia de la ginecología en España", "History of obstetrics and gynaecology in Spain")]),
]))
S.append(("personajes", "people", [
 ("Personajes", "People", [
  ("Soranos de Éfeso", "Soranus of Ephesus"),
  ("Trotula de Salerno", "Trota of Salerno"),
  ("Ambroise Paré", "Ambroise Paré"),
  ("La familia Chamberlen y el fórceps", "The Chamberlen family and the forceps"),
  ("Ignaz Semmelweis", "Ignaz Semmelweis"),
  ("James Young Simpson", "James Young Simpson"),
  ("J. Marion Sims y las mujeres esclavizadas", "J. Marion Sims and the enslaved women"),
  ("George Papanicolaou", "George Papanicolaou"),
  ("Virginia Apgar", "Virginia Apgar"),
  ("Ian Donald", "Ian Donald"),
  ("Margaret Sanger", "Margaret Sanger"),
  ("Gregory Pincus y la píldora", "Gregory Pincus and the pill"),
  ("Patrick Steptoe y Robert Edwards", "Patrick Steptoe and Robert Edwards"),
  ("Harald zur Hausen", "Harald zur Hausen"),
  ("Catherine Hamlin", "Catherine Hamlin")]),
]))
S.append(("preguntas-frecuentes", "faq", [
 ("Dudas", "Questions", [
  ("¿Cada cuánto hay que ir al ginecólogo?", "How often should you see a gynaecologist?"),
  ("¿Es normal que la regla duela tanto?", "Is it normal for periods to hurt this much?"),
  ("¿Engorda la píldora?", "Does the pill make you gain weight?"),
  ("¿Hasta qué edad se puede tener hijos?", "Up to what age can you have children?"),
  ("¿Se puede hacer ejercicio en el embarazo?", "Can you exercise during pregnancy?"),
  ("¿La terapia hormonal de la menopausia produce cáncer?", "Does menopausal hormone therapy cause cancer?"),
  ("¿Qué significa un VPH positivo?", "What does a positive HPV test mean?"),
  ("¿Cuándo hay que ir a urgencias en el embarazo?", "When should you go to A&E in pregnancy?"),
  ("¿Es seguro el DIU si no he tenido hijos?", "Is an IUD safe if you have never given birth?"),
  ("¿Qué pruebas se hacen antes de buscar un embarazo?", "What tests should you have before trying for a baby?"),
  ("¿Cuánto se tarda en recuperarse de una cesárea?", "How long does it take to recover from a caesarean?"),
  ("¿Cómo se trabaja como ginecólogo o matrona?", "How do you become a gynaecologist or midwife?")]),
]))
rows = []
for se, sn, grupos in S:
    n = 0
    for ges, gen, items in grupos:
        for tes, ten in items:
            n += 1
            s_es = slug(re.sub(r"\s*\((?!\d).*?\)", "", tes)) or slug(tes)
            s_en = slug(re.sub(r"\s*\((?!\d).*?\)", "", ten)) or slug(ten)
            rows.append((se, sn, f"{n:02d}", s_es, s_en, tes, ten, ges, gen, f"{se[:6]}-{s_es}"[:34]))
out = ["# sección ES | sección EN | nº | slug ES | slug EN | Título ES | Title EN | grupo ES | grupo EN | img"]
cur = None
for r in rows:
    if r[0] != cur:
        cur = r[0]; out.append(f"## {r[0].upper()} ({r[0]} / {r[1]})")
    out.append("|".join(r))
open(os.path.join(ROOT, "CATALOGO.txt"), "w").write("\n".join(out) + "\n")
from collections import Counter
print(Counter(r[0] for r in rows), len(rows))
print("dup", [k for k, v in Counter((r[0], r[3]) for r in rows).items() if v > 1], [k for k, v in Counter((r[1], r[4]) for r in rows).items() if v > 1])
