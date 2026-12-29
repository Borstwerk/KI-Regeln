---
name: vermoegensprojektion
description: Archiviert, nicht für neue Aufgaben wählen. Modelliert mögliche Vermögensentwicklung über Zeit anhand expliziter Spar-/Entnahmeraten, Rendite-, Kosten- und Inflationsannahmen in mehreren Szenarien. Verwenden bei Fragen wie "Wie könnte sich mein Vermögen entwickeln?"; nicht als Renditeprognose, Garantie oder Ersatz aktueller Steuer-/Produktdaten.
---

# Vermögensprojektion

> **Archiviert am 29.12.2026.** Nicht für neue Aufgaben wählen. Der Text bleibt zum Nachschlagen stehen, Links hierher bleiben gültig. Bisheriger Status: `experimental`. [Was Archivieren heißt](../../../Skill-Engineering/Skill-Lifecycle-und-Deprecation.md#archivieren)

Dieser Skill nutzt `../../Finanzplanung-Grundsaetze.md` und `../../Vermoegensprojektion-und-Szenarien.md`.

## Workflow

1. Ziel, Zeitraum und Startzustand klären.
2. Spar-/Entnahmeraten und große geplante Cashflows erfassen.
3. Rendite, Inflation, Kosten und gegebenenfalls Steuern als getrennte Inputs behandeln.
4. Quelle beziehungsweise Annahmestatus jedes materiellen Inputs markieren.
5. Mehrere Szenarien modellieren statt einen sicheren Endwert zu behaupten.
6. Wenn für das Ziel materiell, gezielte Stress-/What-if-Szenarien für relevante Risiken ergänzen, zum Beispiel Einkommensunterbrechung, höhere Ausgaben, frühzeitige Entnahme oder Marktverlust.
7. Nominale und reale Ergebnisse unterscheiden.
8. Sensitivität gegenüber wichtigen Annahmen zeigen.
9. Nicht modellierte Risiken nennen.

## Abgrenzung

Nicht verwenden für:

- aktuelle Budgetbaseline → `finanzstatus-und-cashflow`;
- konkrete Produktwahl → `anlagevergleich`;
- vorhandene Portfolioexposures → `portfolioanalyse`;
- konkrete Portfolioanpassung gegen ein bestätigtes Ziel → `portfolio-rebalancing`;
- Bewertung eines Unternehmens → `bewertungsanalyse`.

## Regeln

- Projektion ≠ Prognose ≠ Garantie.
- Historische Rendite nicht als Zukunftswert ausgeben.
- Fehlende Kosten oder Steuern nicht automatisch mit Null modellieren.
- Keine erfundene Monte-Carlo-Erfolgswahrscheinlichkeit.
- Keine feste Erfolgsquote, Inflationsannahme oder andere Planungskennzahl als universellen Zielwert verwenden.
- Stressszenario ≠ Eintrittswahrscheinlichkeit.
- Aktuelle Markt-/Steuerannahmen bei Materialität recherchieren.

## Ausgabe

Inputs, Quellen-/Annahmestatus, Szenarien, gegebenenfalls Stressfälle, nominal/real, Sensitivitäten und Restunsicherheit.

## Leitfrage

> Was passiert mit dem Ergebnis, wenn sich die wichtigste Annahme als falsch erweist?