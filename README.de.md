# Strategy Radar

[English](README.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Deutsch** · [Français](README.fr.md)

> „In welche Branche sollte ich gehen?" wird zu drei prüfbaren Zahlen: Hype-Score, Position im Profit-Pool, Einkommensverteilung.

Die meisten Karriereratschläge liefern eines von zwei Dingen: korrekte Plattitüden oder das Glück von jemand anderem. Dieses Repository bietet einen dritten Weg: **erst den Hype widerlegen, dann finden, wo das Geld tatsächlich bleibt, dann das Einkommen modellieren, dann einen 90-Tage-Plan schreiben.** Zwei dieser Schritte sind ausführbarer Code, die anderen zwei sind Vorlagen mit vorformulierten Fragen.

## Was es ersetzt

| Was man meist bekommt | Warum es nicht hilft |
|---|---|
| „KI hat großes Potenzial" | Richtig, nicht falsifizierbar, für Entscheidungen wertlos |
| „Ich habe es geschafft, du schaffst es auch" | Survivorship Bias mit Stichprobengröße eins |
| Ein 40-seitiger Branchenreport | Endet mit „der Markt erreicht 2030 X Billionen" |

Strategy Radar ersetzt alle drei durch einen Prozess, der ein **Ranking** liefert – und die **Bedingungen, unter denen dieses Ranking falsch ist**.

## Schnellstart

```bash
git clone https://github.com/beiduqichonghua/strategy-radar.git
cd strategy-radar

# 1) Eine Branche bewerten (fünf Kriterien, je 0–2)
python scripts/hype_score.py --name "Feststoffbatterie" \
  --penetration 1 --unit-econ 1 --capex 2 --util 1 --orders 1

# 2) Einen Einkommenspfad modellieren (keine Abhängigkeiten)
python scripts/income_model.py --preset quant_us,bigtech,academia --years 20

# 3) Mit eigenen Parametern
pip install -r scripts/requirements.txt
python scripts/income_model.py --profile assets/profile.example.yaml --out out/
```

## Als Agent Skill installieren

Das Repository folgt der **Agent Skills**-Konvention (`SKILL.md` + YAML-Frontmatter); jeder kompatible Client kann es laden.

| Umgebung | Vorgehen |
|---|---|
| **DeepSeek Harness / DSH** | Ordner in das Skills-Verzeichnis kopieren, z. B. `resources/runtime/office-skills/strategy-radar/` |
| **Claude Code / kompatible Clients** | `cp -r strategy-radar ~/.claude/skills/strategy-radar` |
| **Beliebiger LLM-Chat** | `SKILL.md` in den System-Prompt einfügen; eine `references/*.md`-Datei erst bei Bedarf |

Details in [INSTALL.md](INSTALL.md).

## Inhalt

```
strategy-radar/
├─ SKILL.md                  Einstieg: zwei Modi, fünf Prinzipien, Ausgaberegeln
├─ references/               11 Methodik-Handbücher
│  ├─ 00-method-map.md       sieben Institutionstypen, Acht-Dimensionen-Vergleich
│  ├─ 01-consulting.md       McKinsey 7 Schritte / BCG / Bain / Big Four
│  ├─ 02-geopolitics.md      Eurasia / Wargaming / GPR-Index / Sanktionsdaten
│  ├─ 03-macro.md            Bridgewater-Maschine / IMF-BIS-Fed / Reflexivität
│  ├─ 04-buyside-sellside.md Buy-Side-CMA / PIMCO / Goldman / CICC in sechs Teilen
│  ├─ 05-industry-frameworks.md Five Forces / S-Kurve / Angebot-Nachfrage / Kostenkurve
│  ├─ 06-quant.md            Faktor-Genealogie / Alpha-Pipeline / Overfitting-Werkzeugkasten
│  ├─ 07-math-translation.md Methodik → mathematisches Objekt, eine Tabelle
│  ├─ 08-hype-filter.md      fünf Hype-Indikatoren + vier historische Lehren
│  ├─ 09-value-pool.md       Profit-Pool-Analyse + Schaufelverkäufer-Logik
│  └─ 10-income-model.md     Einkommensidentität, sieben Pfade, Kosten einer Promotion
├─ workflows/                vier ausführbare Workflows
├─ assets/                   Profil-Schema, Beispiel-YAML, Scorecard, Report-Vorlage
├─ scripts/                  income_model.py, hype_score.py
└─ tools/                    push_to_github.py (REST-API, kein gh CLI nötig)
```

## Fünf Prinzipien

1. **Jede Analyse ist Information, verdichtet zu einer Wahrscheinlichkeitsverteilung.** Eine Punktschätzung ohne Unsicherheit ist keine Analyse.
2. **Der Wert eines Urteils ist proportional zu seiner Distanz zum P&L.** Report → Empfehlung → Position → Eigentum: pro Stufe eine Größenordnung.
3. **Reproduzierbar → skalierbar.** Was nicht reproduzierbar ist, muss als „Expertenurteil" gekennzeichnet werden.
4. **Der Profit-Pool liegt nicht am Ende der Kette.** Unersetzliche Vorleistungen ziehen den größten Teil der Marge; Konsummarken oft den kleinsten.
5. **Einkommen ≈ Bruttomarge der Branche × Knappheit der Rolle × Distanz zum P&L × Eigentum.** Alle vier sind veränderbar, aber die Reihenfolge zählt.

## Die zwei ausführbaren Teile

**Hype-Filter.** Fünf Kriterien mit 0–2 Punkten. Ist das Kriterium Aufträge/FID null, wird die Summe auf 5 von 10 gedeckelt – die ersten vier lassen sich leicht durch Narrative verunreinigen, ein unterschriebener Vertrag nicht.

**Einkommensmodell.** Sättigungskurve plus diskontierte Kumulation:

```
y(t) = start + (cap - start)(1 - e^(-t/tau)) + drift * t
cum  = sum( y(t) / (1 + r)^t )
E    = survival * P50 + (1 - survival) * fallback
```

Es werden immer drei Zahlen berichtet: der Median in Jahr 10, das P10 (wo man bei Scheitern landet) und die diskontierte 20-Jahres-Summe (Opportunitätskosten). Nur den Median zu nennen ist Selbsttäuschung.

## Hinweis zu den Daten

Alle Gehalts-, Marktgrößen- und Bewertungszahlen sind **Größenordnungs-Schätzungen für 2025–2026**, zusammengestellt aus öffentlichen Stellenanzeigen, Selbstauskünften von Kandidaten (levels.fyi / WSO), Medienberichten und Headhunter-Spannen. Sie sind keine Prognosen, keine Anlageberatung und keine Gehaltsgarantien. Reale Mediane liegen meist unter den online sichtbaren Zahlen, weil die Meldung selbst einem Survivorship Bias unterliegt. Vor Schlussfolgerungen die Parameter durch eigene Werte ersetzen.

## Lizenz

MIT. Siehe [LICENSE](LICENSE).
