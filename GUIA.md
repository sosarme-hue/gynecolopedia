# Guía de redacción de Gynecolopedia

Gynecolopedia (gynecolopedia.com) es una enciclopedia de **ginecología y obstetricia** en castellano y en inglés, con el mismo protagonismo para las dos: salud ginecológica a lo largo de la vida, embarazo, parto y puerperio, fertilidad y anticoncepción, menopausia, pruebas, tratamientos, fármacos, guías, novedades, historia y personajes. Es gemela de Rheumatopedia, Epidemiopedia, Cardiolopedia, Neurolopedia, Hormonapedia, Oncolopedia y Pulmonopedia. Autor: **Alejandro Rosàs, médico de familia** con más de 38 años en atención primaria (escribe con la voz de un clínico de primaria que conoce bien la especialidad y deriva cuando toca; nunca se presenta como ginecólogo). Público: estudiantes de medicina, enfermería y matronas (EIR), residentes (MIR), profesionales de atención primaria y pacientes y familias con curiosidad; lenguaje claro pero riguroso, sin infantilizar. Castellano de España. Hoy es **5 de diciembre de 2026**.

Lema: «Conocimiento para cada etapa de la vida.» Principios que la web repite: **información que acompaña, atención centrada en la persona**; la web **no diagnostica ni interpreta síntomas, pruebas o ecografías**; distingue siempre **cribado** de **diagnóstico**; explica **indicaciones, alternativas, riesgos y seguimiento**, pero **sin pautas ni dosis individualizadas**; respeta consentimiento, intimidad y diversidad; cada cifra lleva su **año y su fuente**.

Alex pide **máxima calidad científica**: contenidos muy completos, con **fuentes actuales (2024-2026), fiables y contrastadas**.

**Textos propios.** Redacta de cero; no copies ni parafrasees textos de ninguna web.

El catálogo completo (sección, número, slugs, títulos, grupos e imagen) está en `/home/user/work/gyn/CATALOGO.txt`. **Solo enlaza a fichas del catálogo.**

Modelos del formato (de la gemela Pulmonopedia; léelos antes de empezar: tono, densidad de datos y estructura son el modelo, el contenido debe ser nuevo):
- Enfermedad: `/home/user/work/gyn/tools/EJEMPLO-pulmo-enfermedad.md` (y su versión inglesa `EJEMPLO-pulmo-enfermedad-EN.md`)
- Prueba: `tools/EJEMPLO-pulmo-prueba.md` · Fármaco: `tools/EJEMPLO-pulmo-farmaco.md` · Guía: `tools/EJEMPLO-pulmo-guia.md` · Novedad: `tools/EJEMPLO-pulmo-novedad.md` · Personaje: `tools/EJEMPLO-pulmo-personaje.md`

## Secciones

| ES | EN | Qué contiene |
|---|---|---|
| ginecologia | gynaecology | Menstruación y endocrinología, útero y ovarios, infecciones, oncología, suelo pélvico, etapas vitales, menopausia, mama y otros temas |
| obstetricia | obstetrics | Preconcepción y embarazo normal, medicina fetal, complicaciones maternas y de la placenta, parto, puerperio y urgencias |
| salud-reproductiva | reproductive-health | Anticoncepción, fertilidad y reproducción asistida, genética reproductiva |
| atencion-integral | comprehensive-care | Prevención y atención integral, cirugía y recuperación, aprendizaje y práctica profesional |
| pruebas | tests | Pruebas de cribado y diagnósticas |
| tratamientos | treatments | Tratamientos, procedimientos y rehabilitación |
| farmacos | drugs | Fármacos y grupos de fármacos |
| guias | guidelines | Sociedades científicas, guías y programas |
| novedades | advances | Avances recientes con sus estudios |
| historia | history | Historia de la especialidad |
| personajes | people | Personas que marcaron la especialidad |
| preguntas-frecuentes | faq | Dudas habituales |

## Dónde se guarda cada ficha

- Castellano: `/home/user/work/gyn/src/es/<sección ES>/<nº>-<slug ES>.md`
- Inglés: `/home/user/work/gyn/src/en/<sección EN>/<nº>-<slug EN>.md` (mismo número que la española).

Ejemplo: `src/es/ginecologia/09-endometriosis.md` y `src/en/gynaecology/09-endometriosis.md`.

Crea las carpetas si no existen. No toques ningún otro archivo. No ejecutes el generador (`build.py`) ni uses `/mnt/project-files`.

## Cabecera (front matter)

Exactamente así, una clave por línea, sin comillas, sin líneas en blanco dentro:

```
---
title: Endometriosis
desc: Una o dos frases (máx. ~260 caracteres) que resumen la ficha; salen en las tarjetas, en Google y en el buscador.
img: gineco-endometriosis
img_alt: Texto alternativo breve de la imagen
img_pie: Pie de foto de una frase, genérico.
health: si
grupo: Útero, ovarios y dolor pélvico
rel: ginecologia/adenomiosis, ginecologia/dolor-pelvico-cronico, farmacos/dienogest, salud-reproductiva/fertilidad-y-endometriosis
---
```

- `title`: el del catálogo (puedes acortarlo ligeramente). `img`: la clave del catálogo, tal cual. `img_alt` e `img_pie`: genéricos y prudentes.
- `health: si` en todas las fichas salvo personajes e historia.
- `grupo`: el del catálogo, en el idioma de la ficha.
- `rel`: 3 a 6 fichas relacionadas, siempre con la **ruta española** `sección-es/slug-es`, también en las fichas inglesas.
- Personajes: en vez de `img_alt`/`img_pie`/`health`, usan `vida` (p. ej. `1818–1865`), `pais`, `campo`, `aporte` (una frase corta), `premio` (o `—`) e `img`. Mira el ejemplo de personaje.

## Recuadro «En resumen» (obligatorio en ginecología, obstetricia, salud reproductiva y novedades; recomendable en el resto)

Justo después de la cabecera, antes del primer `##`:

```
**En resumen**

- **Qué es:** …
- **Cuánto afecta:** … (cifra clave con año y fuente)
- **Síntomas o cómo se detecta:** …
- **Tratamiento y seguimiento:** …
```

En inglés: `**In brief**` con `What it is`, `How common it is`, `Symptoms or how it is found`, `Treatment and follow-up`. En pruebas: Para qué sirve · Cómo se hace · Qué significa el resultado · Limitaciones. En tratamientos y fármacos: Qué es · Para qué se usa · Beneficios y riesgos · Alternativas. En novedades: Qué es · Qué ha demostrado · Estado actual · Qué falta por saber. En historia: Qué pasó · Cuándo y dónde · Quiénes · Qué cambió.

## Enlaces internos

- En el cuerpo, rutas relativas a la **versión española**, también en las fichas inglesas (el generador las convierte):
  - misma sección: `[adenomiosis](../adenomiosis/)`
  - otra sección: `[histeroscopia diagnóstica](../../pruebas/histeroscopia-diagnostica/)`
- Entre 8 y 18 enlaces internos por ficha, donde ayuden. Nunca a fichas que no estén en el catálogo.
- Conecta siempre: **problema ↔ prueba ↔ tratamiento ↔ fármaco ↔ guía ↔ historia/personaje ↔ pregunta frecuente**, y ginecología ↔ obstetricia ↔ fertilidad cuando proceda (endometriosis y fertilidad, SOP y diabetes gestacional, cesárea previa y acretismo…).
- **No** enlaces a Medicapedia, Farmacos.ai ni otras pedias: el generador añade esos recuadros solo.
- Enlaces externos solo a fuentes fiables: SEGO, ACOG, RCOG, FIGO, NICE, OMS/WHO, ESHRE, ESGO, ESMO, IMS/NAMS (The Menopause Society), BMS, ISSHP, ISUOG, Ministerio de Sanidad, AEMPS, EMA, FDA, CDC, ECDC, INE, Cochrane, PubMed, DOI, revistas (Lancet, NEJM, BMJ, Obstet Gynecol, AJOG, BJOG, Hum Reprod, Fertil Steril, Ultrasound Obstet Gynecol).

## Estructura y extensión

`##` para secciones y `###` para subsecciones. Tablas en Markdown cuando ayuden (cifras, comparaciones de métodos, criterios diagnósticos, eficacia de anticonceptivos con el índice de Pearl, calendarios, cronologías). Negritas para las ideas clave. La última sección es siempre `## Fuentes` (en inglés `## Sources`), lista numerada.

Cajas destacadas: un párrafo que empiece por `**Señales de alarma**`, `**Acude a urgencias**`, `**Importante**` (en inglés `**Warning signs**`, `**Act immediately**`, `**Important**`) se muestra como recuadro. En problemas de salud y en obstetricia incluye cuándo consultar y cuándo ir a urgencias o llamar al **112** (sangrado abundante, dolor abdominal intenso, fiebre alta tras el parto o un aborto, cefalea intensa con visión borrosa en el embarazo, disminución de los movimientos fetales, pérdida de líquido amniótico, síntomas de embarazo ectópico, torsión).

Extensión de la ficha española (la inglesa, equivalente y completa, no un resumen):

- **Ginecología y obstetricia (problemas de salud): 1.600-2.400 palabras.** En resumen · Qué es (y anatomía o fisiología necesaria) · Cuánto afecta (mundo, Europa y España, con año y fuente) · Causas y factores de riesgo · Síntomas · Diagnóstico (con criterios y pruebas, enlazadas) y diagnóstico diferencial · Tratamiento (opciones con su eficacia y riesgos, sin dosis individualizadas) · Embarazo, fertilidad o lactancia cuando aplique · Seguimiento y pronóstico · Señales de alarma / cuándo consultar · Mitos y realidades · Preguntas para la consulta · Fuentes.
- **Salud reproductiva y atención integral: 1.300-2.100 palabras**, con tablas de eficacia o de opciones cuando proceda.
- **Pruebas: 1.100-1.800 palabras.** Para qué sirve · Cribado o diagnóstico · Cómo se prepara y cómo se hace · Qué se siente · Resultados y su interpretación general (tabla) · Sensibilidad, especificidad y limitaciones · Riesgos · Fuentes.
- **Tratamientos y fármacos: 1.100-1.900 palabras.** Qué es · Indicaciones · Cómo actúa · Eficacia (con estudios y cifras) · Efectos adversos y contraindicaciones · Embarazo y lactancia · Alternativas · Situación en España (AEMPS, financiación) cuando la sepas con seguridad · Fuentes. Sin dosis individualizadas.
- **Guías: 900-1.500 palabras.** Quién la publica, edición vigente y año, recomendaciones clave (tabla), cómo usarla, diferencias entre sociedades, enlaces oficiales.
- **Novedades: 1.000-1.600 palabras.** Estudios clave (nombre, año, revista, población, resultado con cifras) · Estado actual **solo con lo que sepas con seguridad**, con mes y año · Límites · Qué falta por saber.
- **Historia: 1.200-1.900 palabras.** En resumen · Contexto · Cronología (tabla) · Protagonistas · Qué cambió para las mujeres y la práctica clínica · Sombras (cuando las haya: experimentación sin consentimiento, esterilizaciones forzosas, etc., contadas con respeto) · Legado hoy · Fuentes (historia de la medicina contrastada: revistas, libros, museos, Wellcome Collection).
- **Personajes: 700-1.100 palabras.** Quién fue · Su gran aportación · Otras aportaciones · Anécdotas verificadas y mitos desmontados · Controversias éticas si las hubo (p. ej. Sims) · Su legado hoy · Fuentes.
- **Preguntas frecuentes: 600-1.000 palabras**, empezando por la respuesta corta.

## Rigor: fuentes actuales (2024-2026)

**Cada ficha (salvo personajes e historia) debe citar al menos dos fuentes de 2024, 2025 o 2026.** Usa la búsqueda web con moderación (unas 3-6 búsquedas por ficha) para comprobar cifras recientes y lo que dudes. Si no puedes comprobar algo, no lo inventes: cítalo de forma menos detallada o quítalo.

Referencias de partida (comprueba la edición vigente):
- **España:** protocolos y guías de la SEGO (Progresos de Obstetricia y Ginecología), Ministerio de Sanidad (Estrategia de Atención al Parto Normal, programas de cribado poblacional de cáncer de cuello de útero con prueba de VPH, calendario de vacunación 2026), AEMPS, INE (nacimientos y mortalidad materna), Registro de la Sociedad Española de Fertilidad (SEF), AECC.
- **Internacional:** ACOG Practice Bulletins y Committee Opinions, RCOG Green-top Guidelines, NICE (antenatal care NG201, intrapartum care NG235, heavy menstrual bleeding NG88, endometriosis NG73, menopause NG23 actualizada en 2024, fertility CG156), OMS (recomendaciones de atención prenatal y parto, Global Strategy for cervical cancer elimination), FIGO, ESHRE (guías de endometriosis 2022, SOP internacional 2023, pérdida gestacional recurrente 2022), ESGO/ESMO, ISSHP, ISUOG, The Menopause Society (posición sobre terapia hormonal 2022 y no hormonal 2023), IARC/GLOBOCAN 2022, Cochrane.
- **Libros:** Williams Obstetrics (edición vigente; comprueba el número de edición antes de citarla), Berek & Novak's Gynecology, Speroff's Clinical Gynecologic Endocrinology and Infertility.
- Cifras con su fuente y año en el propio texto. No inventes cifras, estudios, DOI ni URL. Si no estás seguro del DOI, cita sin DOI.
- Distingue lo establecido, lo que está en investigación y la desinformación (mitos sobre el DIU, la píldora, las vacunas en el embarazo, «detox» vaginales, etc.).
- Nunca des consejo médico individual ni dosis personalizadas. Emergencias: **112** en España (en inglés: «112 in Europe, or your local emergency number»).
- Lenguaje respetuoso, inclusivo y sin estigma: «mujeres y personas con útero» cuando proceda, sin forzarlo en cada frase; «interrupción voluntaria del embarazo»; evita culpabilizar (pérdida gestacional, infertilidad, obesidad).
- Inglés británico (gynaecology, oedema, haemorrhage, anaemia, paediatric, tumour, centre, foetal → **fetal**, oestrogen, caesarean), mismo contenido y profundidad que la española, adaptando lo que sea solo de España (menciona la cifra española y añade, si la sabes, la del Reino Unido, con NHS/NICE/ONS).

## Imágenes

No hace falta buscar imágenes. Deja `img_alt` e `img_pie` genéricos.

## Al terminar

Ejecuta `python3 /home/user/work/gyn/tools/check.py <tus archivos .md>`: comprueba la pareja ES/EN, la cabecera, que los enlaces `../` apuntan a slugs del catálogo, el recuadro «En resumen» y que la ficha termina con `## Fuentes` / `## Sources`, y cuenta las palabras. Corrige lo que señale. Responde con una lista breve de los archivos creados, el número de palabras de cada ficha española y cualquier dato que no pudiste verificar.
