---
name: unternehmensanalyse
description: Archiviert, nicht für neue Aufgaben wählen. Analysiert ein Unternehmen anhand aktueller Primärquellen auf Geschäftsmodell, Economics, finanzielle Entwicklung, Wettbewerb, Risiken, Kapitalallokation und eine optional falsifizierbare Investmentthese. Verwenden bei "Analysiere Unternehmen X", Fundamentalanalyse oder Earnings-Update; nicht für reine Fair-Value-Berechnung, Produktvergleich oder automatische Buy/Hold/Sell-Entscheidungen.
---

# Unternehmensanalyse

> **Archiviert am 29.12.2026.** Nicht für neue Aufgaben wählen. Der Text bleibt zum Nachschlagen stehen, Links hierher bleiben gültig. Bisheriger Status: `experimental`. [Was Archivieren heißt](../../../Skill-Engineering/Skill-Lifecycle-und-Deprecation.md#archivieren)

Dieser Skill nutzt `../../Finanzplanung-Grundsaetze.md` und `../../Unternehmensanalyse.md`.

## Workflow

1. Analysefrage, Unternehmen und Stichtag klären.
2. Aktuelle Primärquellen und belastbare Finanzdaten identifizieren.
3. Geschäftsmodell, Umsatz-/Ertragsmechanik und zentrale Abhängigkeiten erfassen.
4. Relevante Finanztrends und sektorspezifische Kennzahlen periodenkonsistent analysieren.
5. Wettbewerb, Positionierung, Kapitalallokation und Risiken nur soweit belegt prüfen.
6. Fakten, Managementaussagen, externe Einschätzungen und eigene Interpretation getrennt halten.
7. Bei Earnings-Updates aktuelle Ergebnisse gegen belegte Vorperiode, Guidance oder Erwartungen abgleichen.
8. Optional eine falsifizierbare These mit Gegenbelegen und Invalidation Conditions strukturieren.
9. Für die quantitative Wertfrage separat zu `bewertungsanalyse` routen.

## Abgrenzung

Nicht verwenden für:

- DCF, Multiples oder Fair-Value-Spannen als Hauptauftrag → `bewertungsanalyse`;
- Vergleich konkreter ETFs/Fonds/Anlageprodukte → `anlagevergleich`;
- vorhandenes Gesamtportfolio → `portfolioanalyse`;
- Rebalancing gegen Zielallokation → `portfolio-rebalancing`.

## Regeln

- Unternehmensfakt ≠ Managementaussage ≠ Analysteninterpretation ≠ Modellannahme.
- Unternehmensqualität ≠ günstige Bewertung.
- Ein Beat/Miss braucht eine belastbare Erwartungsquelle.
- Marketingbegriffe nicht ungeprüft als Wettbewerbsvorteil behandeln.
- Perioden, Währungen und Kennzahlendefinitionen konsistent halten.
- Disconfirming Evidence genauso ernst nehmen wie bestätigende Evidence.
- Analyse ≠ Buy/Hold/Sell-Automatismus ≠ Trade-Autorisierung.

## Ausgabe

Datenstand, Geschäftsmodell/Economics, relevante Finanztrends, Wettbewerb/Positionierung, Risiken, optional Earnings-Delta, optional These-Scorecard, Missing Evidence und offene Bewertungsfragen.

## Leitfrage

> Welche wirtschaftlichen Treiber sind belegt – und welche Teile der Geschichte hängen nur an Interpretation?