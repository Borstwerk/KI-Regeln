---
name: refactoring
description: Bewertet und überarbeitet bestehenden Quellcode bei unverändertem Verhalten - Nutzen belegen, Verhalten absichern, in kleinen Schritten umbauen, Gleichheit nachweisen. Verwenden, wenn vorhandener Code aufgeräumt, zerlegt, entflochten, vereinfacht oder nach Clean-Code-Prinzipien geprüft werden soll. Nicht für neue Funktionen, Fehlersuche, Reviews eines Diffs oder den Zuschnitt von Modulen und Services.
---

# Refactoring

## Ziel

Bestehenden Code leichter verständlich und änderbar machen, **ohne sein beobachtbares Verhalten zu ändern**, und beides belegen.

Prinzipien sind dabei Suchfragen, keine Punkteliste. „Hier lohnt sich kein Umbau“ ist ein vollwertiges Ergebnis.

## Zwei Betriebsarten

| Auftrag | Betriebsart | Darf Code ändern? |
|---|---|---|
| „Wie steht es um die Codequalität?“, „Was sollten wir aufräumen?“ | **Bewerten**: Schritte 1 und 2, dann Ausgabe | nein |
| „Räum X auf“, „Zerleg diese Klasse“, freigegebener Umbauplan | **Umbauen**: alle Schritte | nur im freigegebenen Umfang |

Verlangt das Projekt für größere Änderungen einen freigegebenen Plan, gilt das auch hier. Ist die Betriebsart unklar, bewerten und den Vorschlag vorlegen.

## Eingaben

- **Nötig:** Zugriff auf den Code und der betroffene Bereich.
- **Selbst ermitteln:** Projektregeln, gültige Entscheidungen, vorhandene Tests, Änderungshistorie, Aufrufer.
- **Für den Umbau zusätzlich:** eine Möglichkeit, Build und Tests auszuführen.

## 1. Nutzen belegen

Für jede Stelle muss mindestens einer dieser Gründe konkret zutreffen:

- eine **anstehende Änderung** wird dadurch nachweislich einfacher;
- die Stelle ist **kompliziert und wird oft geändert** (Historie auswerten, nicht schätzen; `git log -L` zeigt sie auch für einzelne Methoden);
- dieselbe Fachregel steht an **mehreren Stellen**, die auseinanderlaufen können;
- eine wichtige Eigenschaft ist wegen der Struktur **nicht prüfbar**;
- es gab **Fehler oder Missverständnisse**, die auf die Struktur zurückgehen;
- der Code ist nachweislich **unbenutzt**.

Zeilenzahl, Kennzahl, Geschmack oder „Prinzip X verletzt“ allein genügen nicht. Selten geänderter, funktionierender Code bleibt, wie er ist.

## 2. Befunde aufnehmen

Den Code tatsächlich lesen, dazu Aufrufer und Tests. Die Prinzipien stehen mit Suchfragen und Gegenanzeigen in [`references/clean-code-prinzipien.md`](references/clean-code-prinzipien.md); bei einer Bewertung oder einem größeren Umbau vorher lesen.

Je Befund festhalten: Fundstelle, konkreter Schaden, betroffenes Prinzip, kleinster hilfreicher Schritt, Empfehlung.

Widersprechen sich Prinzipien, gilt diese Reihenfolge:

1. Verhalten und Prüfungen bleiben gleich.
2. Projektentscheidungen und vorhandener Stil.
3. Verständlichkeit: die einfachere Lösung gewinnt.
4. Eine Verantwortung und eine Abstraktionsebene je Einheit.
5. Keine Wiederholung – aber nur, wenn die Stellen aus **demselben Grund** geändert würden.
6. Erweiterbarkeit – nur für einen Fall, den es schon gibt.

## 3. Verhalten absichern

Vor der ersten Änderung:

1. Ausgangsstand festhalten, Build und Tests grün ausführen. Ist etwas rot, zuerst klären.
2. **Vertrag benennen:** Was darf sich nicht ändern? Neben Rückgabewerten auch öffentliche Schnittstellen, gespeicherte Formate, Fehlercodes und Meldungstexte, Reihenfolgen, Rundung, Nebenwirkungen, Protokolleinträge und Rechte.
3. Prüfen, ob Tests diesen Vertrag wirklich schützen: eine Regel im betroffenen Bereich kurz absichtlich falsch machen. Bleibt alles grün, fehlt das Netz. Ein Übersetzungsfehler zählt nicht als erkannte Probe; rot werden muss ein Test.
4. Lücken **vorher** mit Tests schließen, die das heutige Verhalten festhalten, auch wenn es merkwürdig ist. Eigener Commit.
5. Lässt sich das Verhalten nicht absichern, nur mechanische, werkzeuggestützte Schritte ausführen oder anhalten.

## 4. In kleinen Schritten umbauen

- **Eine Art von Änderung je Schritt:** umbenennen, verschieben, herauslösen, zusammenführen oder entfernen.
- **Erst verschieben, dann verändern.** Ein reiner Umzug bleibt im Diff als solcher erkennbar.
- Refactoring-Werkzeuge der Sprache bevorzugen. Kein blindes Suchen und Ersetzen: Es trifft auch Zeichenketten, Pfade, Bindungen und gleichnamige Fremdbegriffe.
- Nach jedem Schritt bauen und die betroffenen Tests ausführen. Jeder Commit ist grün und einzeln rücknehmbar.
- Ist ein Schritt rot und die Ursache nicht sofort klar: zurücknehmen und kleiner schneiden, nicht weiterreparieren.
- Kommentare, die einen **Grund** nennen, wandern mit der Regel mit.
- Fällt ein Fehler auf, **nicht still mitbeheben**. Festhalten, melden und getrennt behandeln.
- Außerhalb des Umfangs Gefundenes notieren, nicht nebenbei aufräumen.

## 5. Gleichheit nachweisen

- Vollständige passende Tests, Build, Format und Analyse grün.
- **Keine Erwartung in bestehenden Tests geändert.** Angepasste Namen, Orte oder Aufrufe einzeln begründen. Muss ein erwartetes Ergebnis geändert werden, war es kein Refactoring.
- Die Proben aus Schritt 3 nach dem Umbau wiederholen: Dieselben Regeln müssen weiterhin geschützt sein.
- Wo es feste Ausgaben gibt, vorher und nachher vergleichen.
- Den gesamten Diff lesen: verschobene Bedingungen, vertauschte Reihenfolge, verlorene Sonderfälle, geänderte Sichtbarkeit.
- Prüfen, ob der Nutzen aus Schritt 1 eingetreten ist. Kennzahlen sind Hinweise, kein Beweis.

## Anhalten und nachfragen

- Verhalten, öffentliche Schnittstelle oder gespeichertes Format müsste sich ändern;
- eine gültige Architekturentscheidung stünde im Weg;
- eine neue Abhängigkeit, Schicht oder ein Framework wäre nötig;
- der Umbau wächst über den freigegebenen Umfang hinaus;
- der erwartete Nutzen bestätigt sich nicht. Dann den Umbau verwerfen, statt ihn zu rechtfertigen.

## Wenn etwas fehlt

- **Keine Ausführung möglich:** nur bewerten oder einen Plan liefern. Gleichheit nicht behaupten, sondern als `UNVERIFIED` ausweisen.
- **Keine Historie:** Änderungshäufigkeit als unbekannt nennen.
- **Keine Tests:** Schritt 3.4 ist dann der erste Teil der Arbeit.

## Ausgabe

**Bewerten**, nach Nutzen sortiert:

```text
Fundstelle | Schaden heute | Prinzip | kleinster Schritt | Empfehlung
```

Empfehlung ist genau eine von: **jetzt**, **bei der nächsten Änderung dort**, **so lassen**. Dazu, was schon gut ist und was nicht geprüft wurde.

**Umbauen:**

```text
Grund und Umfang
Vertrag, der gleich blieb
Schritte / Commits
Nachweis: Tests, Proben, Vergleiche
Geänderte Tests mit Begründung
Gefundene Fehler und offene Punkte
Nicht geprüft
```

## Abgrenzung

- `tdd`: neues oder geändertes Verhalten umsetzen.
- `diagnose`: Ursache eines Fehlers oder einer Langsamkeit finden.
- `code-review`: einen vorhandenen Diff prüfen, auch den dieses Umbaus.
- `domain-modeling`: Fachbegriffe klären, bevor Code nach ihnen benannt wird.
- `architecture-decomposition`: Grenzen zwischen Modulen, Systemen und Services.
