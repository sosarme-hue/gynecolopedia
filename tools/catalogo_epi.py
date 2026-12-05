#!/usr/bin/env python3
"""Genera CATALOGO.txt de Epidemiopedia. Formato: secES|secEN|nº|slugES|slugEN|TítuloES|TitleEN|grupoES|grupoEN|img"""
import os, re, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def slug(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("'", "").replace("’", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

S = []  # (secES, secEN, grupos: [(gES, gEN, [(tES, tEN), ...])])

S.append(("conceptos-y-metodos", "methods", [
 ("Fundamentos", "Foundations", [
  ("Qué es la epidemiología", "What is epidemiology"),
  ("Historia natural de la enfermedad", "Natural history of disease"),
  ("Causalidad y criterios de Bradford Hill", "Causation and the Bradford Hill criteria"),
  ("La tríada epidemiológica", "The epidemiological triad"),
  ("Determinantes de la salud", "Determinants of health"),
  ("Transición epidemiológica y demográfica", "Epidemiological and demographic transition")]),
 ("Medir la enfermedad", "Measuring disease", [
  ("Incidencia y prevalencia", "Incidence and prevalence"),
  ("Tasas de mortalidad y letalidad", "Mortality and case fatality rates"),
  ("Estandarización de tasas", "Standardisation of rates"),
  ("Años de vida ajustados por discapacidad (AVAD)", "Disability-adjusted life years (DALYs)"),
  ("Esperanza de vida", "Life expectancy"),
  ("Exceso de mortalidad", "Excess mortality")]),
 ("Medir la asociación", "Measuring association", [
  ("Riesgo relativo", "Relative risk"),
  ("Odds ratio", "Odds ratio"),
  ("Hazard ratio y análisis de supervivencia", "Hazard ratio and survival analysis"),
  ("Riesgo atribuible y fracción atribuible", "Attributable risk and attributable fraction"),
  ("Número necesario a tratar (NNT)", "Number needed to treat (NNT)"),
  ("Intervalos de confianza y valor p", "Confidence intervals and p-values")]),
 ("Diseños de estudio", "Study designs", [
  ("Estudios de cohortes", "Cohort studies"),
  ("Estudios de casos y controles", "Case-control studies"),
  ("Estudios transversales", "Cross-sectional studies"),
  ("Estudios ecológicos", "Ecological studies"),
  ("Ensayos clínicos aleatorizados", "Randomised controlled trials"),
  ("Revisiones sistemáticas y metaanálisis", "Systematic reviews and meta-analyses"),
  ("Pirámide de la evidencia y GRADE", "Evidence hierarchy and GRADE")]),
 ("Errores y validez", "Error and validity", [
  ("Sesgos en epidemiología", "Bias in epidemiology"),
  ("Confusión y modificación del efecto", "Confounding and effect modification"),
  ("Validez interna y externa", "Internal and external validity"),
  ("Correlación no es causalidad", "Correlation is not causation")]),
 ("Pruebas y cribado", "Tests and screening", [
  ("Sensibilidad y especificidad", "Sensitivity and specificity"),
  ("Valores predictivos y teorema de Bayes", "Predictive values and Bayes' theorem"),
  ("Criterios de un buen cribado", "Principles of screening"),
  ("Sobrediagnóstico", "Overdiagnosis")]),
 ("Dinámica de las infecciones", "Infection dynamics", [
  ("Número reproductivo básico (R0) y efectivo", "Basic and effective reproduction number"),
  ("Periodo de incubación e intervalo serial", "Incubation period and serial interval"),
  ("Cadena de transmisión", "Chain of infection"),
  ("Modelos epidemiológicos (SIR)", "Epidemic models (SIR)"),
  ("Inmunidad de grupo", "Herd immunity")]),
]))

S.append(("enfermedades", "diseases", [
 ("Respiratorias y de transmisión aérea", "Respiratory and airborne", [
  ("Gripe", "Influenza"), ("COVID-19", "COVID-19"), ("Virus respiratorio sincitial", "Respiratory syncytial virus"),
  ("Tuberculosis", "Tuberculosis"), ("Sarampión", "Measles"), ("Tos ferina", "Whooping cough"),
  ("Enfermedad meningocócica", "Meningococcal disease"), ("Enfermedad neumocócica", "Pneumococcal disease"),
  ("Legionelosis", "Legionnaires' disease"), ("Varicela y herpes zóster", "Chickenpox and shingles"),
  ("Difteria", "Diphtheria")]),
 ("Transmisión sexual y sanguínea", "Sexual and blood-borne", [
  ("VIH y sida", "HIV and AIDS"), ("Hepatitis B", "Hepatitis B"), ("Hepatitis C", "Hepatitis C"),
  ("Sífilis", "Syphilis"), ("Gonorrea y clamidia", "Gonorrhoea and chlamydia"), ("Virus del papiloma humano", "Human papillomavirus"),
  ("Mpox", "Mpox")]),
 ("Agua, alimentos y fecal-oral", "Water, food and faecal-oral", [
  ("Cólera", "Cholera"), ("Salmonelosis", "Salmonellosis"), ("Listeriosis", "Listeriosis"),
  ("Campilobacteriosis", "Campylobacteriosis"), ("Hepatitis A", "Hepatitis A"), ("Norovirus", "Norovirus"),
  ("Poliomielitis", "Poliomyelitis"), ("Fiebre tifoidea", "Typhoid fever")]),
 ("Vectores y zoonosis", "Vector-borne and zoonoses", [
  ("Malaria", "Malaria"), ("Dengue", "Dengue"), ("Zika", "Zika"), ("Chikungunya", "Chikungunya"),
  ("Fiebre amarilla", "Yellow fever"), ("Virus del Nilo Occidental", "West Nile virus"),
  ("Enfermedad de Lyme", "Lyme disease"), ("Leishmaniasis", "Leishmaniasis"), ("Enfermedad de Chagas", "Chagas disease"),
  ("Rabia", "Rabies"), ("Gripe aviar", "Avian influenza"), ("Enfermedad por el virus del Ébola", "Ebola virus disease"),
  ("Fiebre hemorrágica de Crimea-Congo", "Crimean-Congo haemorrhagic fever")]),
 ("Riesgos sanitarios globales", "Global health threats", [
  ("Resistencia a los antimicrobianos", "Antimicrobial resistance"), ("Infecciones relacionadas con la asistencia sanitaria", "Healthcare-associated infections")]),
 ("Enfermedades no transmisibles", "Non-communicable diseases", [
  ("Enfermedad cardiovascular", "Cardiovascular disease"), ("Cáncer", "Cancer"), ("Diabetes tipo 2", "Type 2 diabetes"),
  ("Obesidad", "Obesity"), ("Hipertensión arterial", "High blood pressure"), ("EPOC", "COPD"),
  ("Demencia", "Dementia"), ("Depresión y salud mental", "Depression and mental health"), ("Suicidio", "Suicide")]),
 ("Estilos de vida y entorno", "Lifestyle and environment", [
  ("Tabaquismo", "Smoking"), ("Alcohol", "Alcohol"), ("Sedentarismo", "Physical inactivity"),
  ("Contaminación del aire", "Air pollution"), ("Calor extremo y salud", "Extreme heat and health"),
  ("Lesiones por tráfico", "Road traffic injuries"), ("Violencia de género", "Gender-based violence"),
  ("Cambio climático y salud", "Climate change and health")]),
 ("Cardiovasculares, renales y metabólicas", "Cardiovascular, kidney and metabolic", [
  ("Cardiopatía isquémica", "Ischaemic heart disease"), ("Ictus", "Stroke"), ("Insuficiencia cardiaca", "Heart failure"),
  ("Fibrilación auricular", "Atrial fibrillation"), ("Hipercolesterolemia", "High cholesterol"), ("Enfermedad renal crónica", "Chronic kidney disease"),
  ("Diabetes tipo 1", "Type 1 diabetes"), ("Hígado graso", "Fatty liver disease"), ("Cirrosis hepática", "Liver cirrhosis")]),
 ("Cánceres", "Cancers", [
  ("Cáncer de pulmón", "Lung cancer"), ("Cáncer de mama", "Breast cancer"), ("Cáncer colorrectal", "Colorectal cancer"),
  ("Cáncer de próstata", "Prostate cancer"), ("Cáncer de estómago", "Stomach cancer"), ("Cáncer de hígado", "Liver cancer"),
  ("Cáncer de páncreas", "Pancreatic cancer"), ("Leucemias y linfomas", "Leukaemias and lymphomas"),
  ("Melanoma y cáncer de piel", "Melanoma and skin cancer"), ("Cáncer infantil", "Childhood cancer")]),
 ("Respiratorias crónicas y alergias", "Chronic respiratory disease and allergy", [
  ("Asma", "Asthma"), ("Alergias y rinitis alérgica", "Allergies and allergic rhinitis")]),
 ("Salud mental y neurológica", "Mental and neurological health", [
  ("Trastornos de ansiedad", "Anxiety disorders"), ("Esquizofrenia", "Schizophrenia"), ("Trastorno bipolar", "Bipolar disorder"),
  ("Trastorno del espectro autista", "Autism spectrum disorder"), ("TDAH", "ADHD"), ("Drogas y sobredosis por opioides", "Drugs and opioid overdose"),
  ("Epilepsia", "Epilepsy"), ("Migraña", "Migraine"), ("Enfermedad de Parkinson", "Parkinson's disease"), ("Esclerosis múltiple", "Multiple sclerosis")]),
 ("Musculoesqueléticas, sensoriales y bucodentales", "Musculoskeletal, sensory and oral", [
  ("Artrosis", "Osteoarthritis"), ("Dolor lumbar", "Low back pain"), ("Osteoporosis y fractura de cadera", "Osteoporosis and hip fracture"),
  ("Artritis reumatoide", "Rheumatoid arthritis"), ("Pérdida de audición", "Hearing loss"), ("Ceguera y discapacidad visual", "Blindness and visual impairment"),
  ("Caries y enfermedad periodontal", "Tooth decay and gum disease")]),
 ("Digestivas", "Digestive", [
  ("Enfermedad inflamatoria intestinal", "Inflammatory bowel disease"), ("Enfermedad celíaca", "Coeliac disease"), ("Infección por Helicobacter pylori", "Helicobacter pylori infection")]),
 ("Otras infecciones frecuentes", "Other common infections", [
  ("Neumonía", "Pneumonia"), ("Infección urinaria", "Urinary tract infection"), ("Gastroenteritis aguda y rotavirus", "Acute gastroenteritis and rotavirus"),
  ("Sepsis", "Sepsis"), ("Parotiditis", "Mumps"), ("Rubéola", "Rubella"), ("Tétanos", "Tetanus"), ("Brucelosis", "Brucellosis"),
  ("Hepatitis E", "Hepatitis E"), ("Toxoplasmosis", "Toxoplasmosis"), ("Sarna", "Scabies"), ("Helmintiasis transmitidas por el suelo", "Soil-transmitted helminth infections")]),
 ("Salud materno-infantil", "Maternal and child health", [
  ("Mortalidad materna", "Maternal mortality"), ("Prematuridad y bajo peso al nacer", "Preterm birth and low birth weight"),
  ("Desnutrición infantil", "Child undernutrition"), ("Anemia ferropénica", "Iron-deficiency anaemia"), ("Muerte súbita del lactante", "Sudden infant death")]),
 ("Lesiones", "Injuries", [
  ("Caídas en personas mayores", "Falls in older people"), ("Ahogamientos", "Drowning")]),
]))

S.append(("brotes-y-pandemias", "outbreaks", [
 ("Antes del siglo XX", "Before 1900", [
  ("Plaga de Justiniano", "Plague of Justinian"), ("La peste negra", "The Black Death"),
  ("Viruela en América", "Smallpox in the Americas"), ("Fiebre amarilla en Barcelona (1821)", "Yellow fever in Barcelona (1821)"),
  ("El cólera de Broad Street (1854)", "The Broad Street cholera outbreak (1854)"), ("La fiebre puerperal en Viena", "Puerperal fever in Vienna")]),
 ("Siglo XX", "20th century", [
  ("Gripe de 1918", "The 1918 influenza pandemic"), ("Mary Mallon, «María Tifoidea»", "Mary Mallon, 'Typhoid Mary'"),
  ("Polio en el siglo XX", "Polio in the 20th century"), ("Erradicación de la viruela", "Smallpox eradication"),
  ("Síndrome del aceite tóxico (1981)", "Toxic oil syndrome (1981)"), ("La epidemia de VIH", "The HIV epidemic"),
  ("Encefalopatía espongiforme bovina", "Mad cow disease (BSE)")]),
 ("Siglo XXI", "21st century", [
  ("SARS (2003)", "SARS (2003)"), ("Gripe A H1N1 (2009)", "H1N1 influenza (2009)"),
  ("Ébola en África Occidental (2014-2016)", "Ebola in West Africa (2014-2016)"), ("Zika y microcefalia (2015-2016)", "Zika and microcephaly (2015-2016)"),
  ("Pandemia de COVID-19", "The COVID-19 pandemic"), ("Mpox (2022)", "Mpox (2022)"),
  ("Brote de E. coli en Alemania (2011)", "E. coli outbreak in Germany (2011)")]),
]))

S.append(("vigilancia-y-control", "surveillance", [
 ("Vigilancia", "Surveillance", [
  ("Vigilancia epidemiológica", "Public health surveillance"), ("Enfermedades de declaración obligatoria", "Notifiable diseases"),
  ("Vigilancia de aguas residuales", "Wastewater surveillance"), ("Vigilancia sindrómica y centinela", "Syndromic and sentinel surveillance"),
  ("Vigilancia genómica", "Genomic surveillance"), ("Registros de cáncer y de mortalidad", "Cancer and mortality registries")]),
 ("Responder a un brote", "Outbreak response", [
  ("Investigación de un brote paso a paso", "Investigating an outbreak step by step"), ("La curva epidémica", "The epidemic curve"),
  ("Estudio de contactos", "Contact tracing"), ("Aislamiento y cuarentena", "Isolation and quarantine"),
  ("Medidas no farmacológicas", "Non-pharmaceutical interventions"), ("Comunicación de riesgos", "Risk communication")]),
 ("Organización", "Organisation", [
  ("Reglamento Sanitario Internacional", "International Health Regulations"), ("Una sola salud (One Health)", "One Health"),
  ("Organismos de salud pública", "Public health agencies"), ("Preparación ante pandemias", "Pandemic preparedness")]),
]))

S.append(("vacunas", "vaccines", [
 ("Cómo funcionan", "How they work", [
  ("Cómo funciona una vacuna", "How a vaccine works"), ("Tipos de vacunas", "Types of vaccines"),
  ("Vacunas de ARNm", "mRNA vaccines"), ("Eficacia y efectividad vacunal", "Vaccine efficacy and effectiveness"),
  ("Seguridad y farmacovigilancia de vacunas", "Vaccine safety and pharmacovigilance")]),
 ("Calendarios", "Schedules", [
  ("Calendario de vacunación infantil", "Childhood immunisation schedule"), ("Vacunación del adulto", "Adult vaccination"),
  ("Vacunación en el embarazo", "Vaccination in pregnancy"), ("Vacunas del viajero", "Travel vaccines")]),
 ("Vacunas concretas", "Specific vaccines", [
  ("Vacuna de la gripe", "Flu vaccine"), ("Vacuna triple vírica", "MMR vaccine"), ("Vacuna del VPH", "HPV vaccine"),
  ("Vacunas frente al neumococo", "Pneumococcal vaccines"), ("Vacunas frente al VRS", "RSV vaccines")]),
 ("Sociedad", "Society", [
  ("Reticencia vacunal", "Vaccine hesitancy"), ("Mitos sobre las vacunas", "Vaccine myths")]),
]))

S.append(("prevencion-y-salud-publica", "prevention", [
 ("Prevenir", "Prevention", [
  ("Niveles de prevención", "Levels of prevention"), ("Paradoja de la prevención de Rose", "Rose's prevention paradox"),
  ("Promoción de la salud", "Health promotion"), ("Higiene de manos", "Hand hygiene")]),
 ("Cribados poblacionales", "Population screening", [
  ("Cribado de cáncer de mama", "Breast cancer screening"), ("Cribado de cáncer colorrectal", "Bowel cancer screening"),
  ("Cribado de cáncer de cuello uterino", "Cervical cancer screening"), ("Cribado neonatal", "Newborn screening"),
  ("Cribado de cáncer de pulmón", "Lung cancer screening")]),
 ("Equidad y políticas", "Equity and policy", [
  ("Desigualdades sociales en salud", "Health inequalities"), ("Salud en todas las políticas", "Health in all policies"),
  ("Salud global", "Global health"), ("Seguridad alimentaria", "Food safety"), ("Salud laboral", "Occupational health")]),
]))

S.append(("calculadoras", "calculators", [
 ("Herramientas", "Tools", [
  ("Calculadora de tabla 2×2", "2×2 table calculator"), ("Calculadora de sensibilidad, especificidad y valores predictivos", "Sensitivity, specificity and predictive value calculator"),
  ("Calculadora de tasas estandarizadas", "Standardised rate calculator"), ("Calculadora de tamaño muestral", "Sample size calculator"),
  ("Calculadora de NNT", "NNT calculator"), ("Simulador SIR de una epidemia", "SIR epidemic simulator"),
  ("Calculadora de inmunidad de grupo", "Herd immunity threshold calculator"), ("Calculadora de intervalos de confianza", "Confidence interval calculator")]),
]))

S.append(("guias-y-recursos", "guidelines", [
 ("Guías de comunicación científica", "Reporting guidelines", [
  ("STROBE", "STROBE"), ("CONSORT", "CONSORT"), ("PRISMA", "PRISMA"), ("STARD", "STARD")]),
 ("Organismos y datos", "Agencies and data", [
  ("Organización Mundial de la Salud", "World Health Organization"), ("ECDC", "ECDC"), ("CDC", "CDC"),
  ("Centro Nacional de Epidemiología y RENAVE", "Spain's National Centre of Epidemiology and RENAVE"),
  ("Carga mundial de enfermedad (GBD)", "Global Burden of Disease (GBD)"), ("Fuentes de datos abiertos de salud", "Open health data sources")]),
]))

S.append(("personajes", "people", [
 ("Pioneros", "Pioneers", [
  ("Hipócrates", "Hippocrates"), ("John Graunt", "John Graunt"), ("James Lind", "James Lind"), ("Edward Jenner", "Edward Jenner"),
  ("Ignaz Semmelweis", "Ignaz Semmelweis"), ("John Snow", "John Snow"), ("William Farr", "William Farr"),
  ("Florence Nightingale", "Florence Nightingale"), ("Robert Koch", "Robert Koch"), ("Louis Pasteur", "Louis Pasteur"),
  ("Jaume Ferran i Clua", "Jaume Ferran i Clua"), ("Richard Doll y Austin Bradford Hill", "Richard Doll and Austin Bradford Hill"),
  ("Geoffrey Rose", "Geoffrey Rose"), ("Donald A. Henderson", "Donald A. Henderson"), ("Hans Rosling", "Hans Rosling")]),
]))

S.append(("novedades", "advances", [
 ("Avances", "Advances", [
  ("Vigilancia de aguas residuales tras la COVID-19", "Wastewater surveillance after COVID-19"),
  ("Gripe aviar H5N1 en mamíferos", "H5N1 bird flu in mammals"),
  ("Vacunas frente al VRS en mayores y lactantes", "RSV vaccines for older adults and infants"),
  ("Lenacapavir y la prevención del VIH", "Lenacapavir and HIV prevention"),
  ("Nuevas vacunas contra la malaria", "New malaria vaccines"),
  ("Dengue en Europa", "Dengue in Europe"),
  ("Inteligencia artificial en epidemiología", "Artificial intelligence in epidemiology"),
  ("El Acuerdo de la OMS sobre Pandemias", "The WHO Pandemic Agreement")]),
]))

S.append(("preguntas-frecuentes", "faq", [
 ("Dudas", "Questions", [
  ("¿Qué diferencia hay entre epidemia, pandemia y endemia?", "What is the difference between an epidemic, a pandemic and an endemic disease?"),
  ("¿Qué significa que un riesgo se duplique?", "What does it mean when a risk doubles?"),
  ("¿Por qué un estudio dice una cosa y otro la contraria?", "Why does one study say one thing and another the opposite?"),
  ("¿Cuándo hay que hacer cuarentena?", "When do you need to quarantine?"),
  ("¿Por qué hay que vacunarse de la gripe cada año?", "Why do you need a flu jab every year?"),
  ("¿Un positivo en un cribado significa que tengo la enfermedad?", "Does a positive screening test mean I have the disease?"),
  ("¿Por qué vuelve el sarampión?", "Why is measles coming back?"),
  ("¿Qué es una enfermedad de declaración obligatoria?", "What is a notifiable disease?"),
  ("¿Cómo se trabaja como epidemiólogo?", "How do you become an epidemiologist?"),
  ("¿Qué es la próxima «enfermedad X»?", "What is 'Disease X'?")]),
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
dup = [k for k, v in Counter((r[0], r[3]) for r in rows).items() if v > 1]; print("dup", dup)
