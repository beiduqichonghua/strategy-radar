# Strategy Radar

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Deutsch](README.de.md) · [Français](README.fr.md)

> Convierte «¿a qué sector debería entrar?» en tres números verificables: una puntuación de hype, la posición en el pool de beneficios y una distribución de ingresos.

Casi todos los consejos de carrera te dan una de dos cosas: obviedades correctas o la suerte de otra persona. Este repositorio ofrece una tercera vía: **primero refutar el hype, después localizar dónde se queda el dinero, luego modelar los ingresos y por último escribir un plan de 90 días.** Dos de esos pasos son código ejecutable; los otros dos son plantillas con las preguntas ya escritas.

## Qué sustituye

| Lo que sueles recibir | Por qué no sirve |
|---|---|
| «La IA tiene mucho futuro» | Correcto, no falsable e inservible para decidir |
| «Yo lo logré, tú también puedes» | Sesgo de supervivencia con muestra de tamaño uno |
| Un informe sectorial de 40 páginas | Termina con «el mercado alcanzará X billones en 2030» |

Strategy Radar los reemplaza por un proceso que produce un **ranking** y también **las condiciones bajo las cuales ese ranking es erróneo**.

## Inicio rápido

```bash
git clone https://github.com/beiduqichonghua/strategy-radar.git
cd strategy-radar

# 1) Puntuar un sector (cinco criterios, 0–2 cada uno)
python scripts/hype_score.py --name "batería de estado sólido" \
  --penetration 1 --unit-econ 1 --capex 2 --util 1 --orders 1

# 2) Modelar una trayectoria de ingresos (sin dependencias)
python scripts/income_model.py --preset quant_us,bigtech,academia --years 20

# 3) Con tus propios parámetros
pip install -r scripts/requirements.txt
python scripts/income_model.py --profile assets/profile.example.yaml --out out/
```

## Instalar como Agent Skill

El repositorio sigue la convención **Agent Skills** (`SKILL.md` + frontmatter YAML), así que cualquier cliente compatible puede cargarlo.

| Entorno | Cómo |
|---|---|
| **DeepSeek Harness / DSH** | copia la carpeta al directorio de skills, p. ej. `resources/runtime/office-skills/strategy-radar/` |
| **Claude Code / clientes compatibles** | `cp -r strategy-radar ~/.claude/skills/strategy-radar` |
| **Cualquier chat con LLM** | pega `SKILL.md` en el prompt de sistema; pega un archivo `references/*.md` solo cuando se cite |

Detalles en [INSTALL.md](INSTALL.md).

## Contenido

```
strategy-radar/
├─ SKILL.md                  entrada: dos modos, cinco principios, reglas de salida
├─ references/               11 manuales de metodología
│  ├─ 00-method-map.md       siete tipos de institución, comparación en ocho ejes
│  ├─ 01-consulting.md       McKinsey 7 pasos / BCG / Bain / Big Four
│  ├─ 02-geopolitics.md      Eurasia / juegos de guerra / índice GPR / sanciones
│  ├─ 03-macro.md            la máquina de Bridgewater / IMF-BIS-Fed / reflexividad
│  ├─ 04-buyside-sellside.md CMA de compra / PIMCO / Goldman / CICC en seis partes
│  ├─ 05-industry-frameworks.md cinco fuerzas / curva S / oferta-demanda / curva de costes
│  ├─ 06-quant.md            linaje de factores / pipeline alfa / caja de sobreajuste
│  ├─ 07-math-translation.md metodología → objeto matemático, una tabla
│  ├─ 08-hype-filter.md      cinco indicadores de hype + cuatro lecciones históricas
│  ├─ 09-value-pool.md       análisis del pool de beneficios + lógica del pico y pala
│  └─ 10-income-model.md     identidad del ingreso, siete rutas, coste de un doctorado
├─ workflows/                cuatro flujos ejecutables
├─ assets/                   esquema de perfil, YAML de ejemplo, scorecard, plantilla
├─ scripts/                  income_model.py, hype_score.py
└─ tools/                    push_to_github.py (API REST, sin gh CLI)
```

## Cinco principios

1. **Todo análisis es información comprimida en una distribución de probabilidad.** Una estimación puntual sin incertidumbre no es un análisis.
2. **El valor de un juicio es proporcional a su distancia al P&L.** Informe → recomendación → posición → propiedad: un orden de magnitud por escalón.
3. **Reproducible → escalable.** Lo que no se puede reproducir debe etiquetarse como «juicio experto».
4. **El pool de beneficios no está al final de la cadena.** Los insumos irremplazables capturan la mayor parte del margen; las marcas de consumo, a menudo la menor.
5. **Ingreso ≈ margen bruto del sector × escasez del puesto × distancia al P&L × propiedad.** Los cuatro se pueden cambiar, pero el orden importa.

## Las dos piezas ejecutables

**Filtro de hype.** Cinco criterios puntuados de 0 a 2. Si el criterio de pedidos/FID es cero, el total se limita a 5 sobre 10: los cuatro primeros se contaminan fácilmente con narrativa, un contrato firmado no.

**Modelo de ingresos.** Curva de saturación más acumulación descontada:

```
y(t) = start + (cap - start)(1 - e^(-t/tau)) + drift * t
cum  = sum( y(t) / (1 + r)^t )
E    = survival * P50 + (1 - survival) * fallback
```

Siempre reporta tres números: la mediana del año 10, el P10 (dónde caes si fracasas) y el total descontado a 20 años (el coste de oportunidad). Reportar solo la mediana es autoengaño.

## Aviso sobre los datos

Todas las cifras de salario, tamaño de mercado y valoración son **estimaciones de orden de magnitud 2025–2026**, elaboradas a partir de ofertas públicas, autoinformes de candidatos (levels.fyi / WSO), prensa y rangos de headhunters. No son previsiones, ni asesoramiento de inversión, ni garantías salariales. Las medianas reales suelen ser más bajas que lo que se ve en internet, porque el reporte tiene sesgo de supervivencia. Sustituye los parámetros por los tuyos antes de concluir.

## Licencia

MIT. Ver [LICENSE](LICENSE).
