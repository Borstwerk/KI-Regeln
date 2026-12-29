# Workflow: Unternehmens- und Investmentanalyse

> **Archiviert:** `unternehmensanalyse`, `bewertungsanalyse`. Nicht mehr wählen; wo der Text einen davon nennt, den Schritt ohne Skill bearbeiten. [Was das heißt](../Skill-Engineering/Skill-Lifecycle-und-Deprecation.md#archivieren)

## Zweck

Ein wiederholbarer Ablauf, um ein Unternehmen zuerst wirtschaftlich zu verstehen, anschließend optional zu bewerten und die Ergebnisse erst danach in einen konkreten Anlage- oder Portfolio-Kontext einzuordnen.

Der Workflow verhindert insbesondere die Kurzschlüsse:

```text
interessantes Unternehmen
≠ automatisch gute Anlage

gute Unternehmensqualität
≠ automatisch günstige Bewertung

günstige Bewertung
≠ automatisch passendes Portfolio

Analyse
≠ Kauf-/Verkaufsauftrag
```

## Wann verwenden

- Fundamentalanalyse eines börsennotierten oder privaten Unternehmens;
- Earnings-/Quartalsupdate mit These-Einordnung;
- DCF-/Multiple-/Peer-Bewertung im Anschluss an die Fundamentalanalyse;
- Prüfung, ob eine vorhandene Investmentthese noch trägt;
- Einordnung eines Unternehmens oder Wertpapiers in einen bestehenden Anlagekontext.

Für einen reinen ETF-/Fonds-/Produktvergleich direkt `anlagevergleich` verwenden.

## Ablauf

### 1. Frage und Datenstand

Klären:

- Welches Unternehmen / welche Beteiligung?
- Was soll entschieden oder verstanden werden?
- Welcher Stichtag ist relevant?
- Welche Primärquellen und aktuellen Finanzdaten sind verfügbar?
- Welche Jurisdiktion / Rechnungslegung ist relevant?

### 2. Unternehmen verstehen

`unternehmensanalyse`

Ergebnis:

- Geschäftsmodell und Economics;
- relevante Finanztrends;
- Wettbewerb und Positionierung;
- Kapitalallokation;
- Risiken / Abhängigkeiten;
- optional aktuelle Earnings-Deltas;
- Missing Evidence.

Ohne belastbare Unternehmensbasis keine scheinpräzise Bewertung.

### 3. These strukturieren oder aktualisieren

Optional innerhalb von `unternehmensanalyse`:

```text
Kernthese
→ tragende Pfeiler
→ bestätigende Evidence
→ disconfirming Evidence
→ Invalidation Conditions
→ relevante zukünftige Ereignisse
```

Die These muss falsifizierbar bleiben. Ein einzelnes positives Quartal ersetzt keine These-Prüfung.

### 4. Bewertung

Optional `bewertungsanalyse`.

Je nach Geschäftsmodell und Datenlage geeignete Methode(n) wählen, zum Beispiel:

- DCF;
- Comparable Companies;
- Precedent Transactions;
- Asset-/Substanzwert;
- methodische Triangulation.

Inputs, Annahmen und Sensitivitäten explizit halten. Keine universellen WACC-, Terminal-Growth- oder Multiple-Defaults erfinden.

### 5. Konkrete Anlageoption vergleichen

Optional `anlagevergleich`, wenn die Entscheidung zwischen konkreten Anlageprodukten, Vehikeln oder Alternativen liegt.

Unternehmensanalyse und Bewertung liefern dabei Evidence, ersetzen aber nicht die Produktmerkmale wie Kosten, Liquidität, Struktur oder steuerliche Behandlung.

### 6. Portfolio-Kontext

Optional:

- `portfolioanalyse` für Read-only-Struktur-/Risiko-/Overlap-Fragen;
- `portfolio-rebalancing` nur bei explizitem Änderungsauftrag gegen eine bestätigte Zielallokation.

Eine attraktive Einzelanalyse ist kein Grund, Konzentrations- oder Liquiditätsrisiken des Gesamtportfolios zu ignorieren.

### 7. Synthese

Ergebnis mindestens trennen in:

```text
belegte Fakten
Interpretationen
Modellannahmen
Bewertungsspannen
These / Gegenargumente
Portfolio-/Produkt-Trade-offs
Missing Evidence
```

### 8. Human Gate

Der Workflow autorisiert keine:

- Kauf-/Verkaufsorder;
- Konto-/Depotänderung;
- Überweisung;
- Vertragsänderung;
- sonstige externe Finanzaktion.

Vor realer Ausführung bleibt eine separate lokale Freigabe erforderlich.

## Completion

Abgeschlossen ist der Workflow, wenn:

- Datenstand und Quellen sichtbar sind;
- Unternehmensfakten von Interpretation getrennt sind;
- Bewertung nur auf expliziten Inputs/Annahmen beruht;
- Sensitivitäten und Gegenargumente sichtbar sind;
- Produkt-/Portfoliofragen nur soweit für den Auftrag relevant einbezogen wurden;
- Missing Evidence nicht durch plausible Zahlen ersetzt wurde;
- reale Finanzaktionen separat gegatet bleiben.

## Leitgedanke

> Erst verstehen, dann bewerten, dann in den Anlagekontext einordnen – nie alles zu einer einzigen „Kaufen oder nicht?“-Zahl zusammenpressen.