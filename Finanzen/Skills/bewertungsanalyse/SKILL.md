---
name: bewertungsanalyse
description: Archiviert, nicht für neue Aufgaben wählen. Bewertet Unternehmen oder Beteiligungen mit passenden Methoden wie DCF und Comparable Companies über explizite, belegte Inputs, Annahmen, Peer-Auswahl und Sensitivitäten. Verwenden bei Fair-Value-, DCF-, Multiple- oder Bewertungsfragen; nicht für reine Unternehmensqualität, automatische Investmentempfehlungen oder ungeprüfte aktuelle Marktwerte.
---

# Bewertungsanalyse

> **Archiviert am 29.12.2026.** Nicht für neue Aufgaben wählen. Der Text bleibt zum Nachschlagen stehen, Links hierher bleiben gültig. Bisheriger Status: `experimental`. [Was Archivieren heißt](../../../Skill-Engineering/Skill-Lifecycle-und-Deprecation.md#archivieren)

Dieser Skill nutzt `../../Finanzplanung-Grundsaetze.md` und `../../Bewertungsanalyse.md`.

## Workflow

1. Bewertungsfrage, Stichtag, Objekt und verfügbare Evidence klären.
2. Geeignete Bewertungsmethode(n) nach Geschäftsmodell und Datenlage wählen und begründen.
3. Historische Daten, aktuelle Marktdaten, externe Forecasts, Nutzerannahmen und eigene Modellannahmen getrennt erfassen.
4. Bei DCF operative Treiber, Free Cash Flow, Diskontsatz, Terminalannahmen und Enterprise-to-Equity-Bridge transparent modellieren.
5. Bei Comparable Companies Peer-Gruppe und Kennzahlendefinitionen wirtschaftlich begründen.
6. Wertspanne statt nur eines Punktwerts zeigen.
7. Sensitivität gegenüber den wertbestimmenden Annahmen prüfen.
8. Unterschiede zwischen Methoden erklären statt sie durch einen mechanischen Durchschnitt zu verdecken.
9. Bewertung von Investmententscheidung und realer Ausführung trennen.

## Abgrenzung

Nicht verwenden für:

- Geschäftsmodell-/Qualitätsanalyse ohne Bewertungsauftrag → `unternehmensanalyse`;
- Vergleich konkreter Anlageprodukte → `anlagevergleich`;
- Portfolioallokation → `portfolioanalyse` beziehungsweise `portfolio-rebalancing`.

## Regeln

- Modellwert ≠ Marktpreis ≠ objektiver innerer Wert.
- Bewertung ≠ Unternehmensqualität ≠ Investmentempfehlung.
- Keine pauschalen WACC-, Terminal-Growth- oder Multiple-Defaults aus Modellgedächtnis als Wahrheit verwenden.
- Aktuelle Preise, Kapitalstruktur, Share Count und Peer-Multiples brauchen einen Stichtag und aktuelle Evidence.
- Peer-Auswahl nicht nach gewünschtem Ergebnis cherry-picken.
- Sensitivitätsanalyse ≠ Wahrscheinlichkeitsschätzung.
- Präzise Zahl ≠ präzise Erkenntnis.

## Ausgabe

Bewertungsfrage, Stichtag, Methodenwahl, Input-/Annahmentabelle, Modelllogik, Wertspanne je Methode, Sensitivitäten, zentrale Unsicherheiten, Missing Evidence und klare Aktionsgrenze.

## Leitfrage

> Welche Annahme trägt den ausgewiesenen Wert – und wie stark ändert sich das Ergebnis, wenn genau sie nicht hält?