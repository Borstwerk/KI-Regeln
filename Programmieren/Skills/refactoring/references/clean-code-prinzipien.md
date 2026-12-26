# Clean-Code-Prinzipien als Suchfragen

## Inhalt

- Herkunft und Umgang
- Zuerst prüfen
- Struktur und Zuständigkeit
- Abhängigkeiten und Verträge
- Zurückhaltung
- Praktiken und wo sie hier geregelt sind
- Grade nicht als Reihenfolge verwenden

## Herkunft und Umgang

Die Auswahl folgt den Tugenden und Graden der Initiative [Clean Code Developer](https://clean-code-developer.de/). Suchfragen, Gegenanzeigen und Zuordnung sind eigene Formulierungen für die Arbeit mit KI-Agenten.

Ein Prinzip begründet eine **Frage** an den Code. Erst die Antwort mit einem konkreten Schaden begründet eine Änderung.

## Zuerst prüfen

Diese vier decken erfahrungsgemäß die meisten lohnenden Befunde ab.

| Prinzip | Suchfrage | Typischer Schritt | Lieber lassen, wenn |
|---|---|---|---|
| Einfach halten (KISS) | Kann jemand ohne Vorwissen sagen, was hier passiert? | Bedingung benennen, Verschachtelung auflösen, Umweg entfernen | die Fachregel selbst so verzweigt ist |
| Wiederholung vermeiden (DRY) | Müsste eine Regeländerung an mehreren Stellen erfolgen? | gemeinsame Regel an einen Ort | sich Stellen nur ähnlich sehen, aber aus verschiedenen Gründen ändern |
| Ablauf und Arbeit trennen (IOSP) | Mischt eine Methode eigene Logik mit Aufrufen anderer eigener Methoden? | Ablaufmethode, die nur aufruft, und Methoden, die nur rechnen oder entscheiden | die Methode kurz und auf einen Blick klar ist |
| Eine Abstraktionsebene (SLA) | Stehen Fachschritte neben Index- oder Zeichenkettenarbeit? | Details in benannte Methode herauslösen | der Name nur den Code nachspräche |

## Struktur und Zuständigkeit

| Prinzip | Suchfrage | Lieber lassen, wenn |
|---|---|---|
| Eine Verantwortung (SRP) | Gibt es zwei unabhängige Gründe, diese Einheit zu ändern? | es nur viele Zeilen für **einen** Grund sind |
| Belange trennen (SoC) | Sind Fachlogik, Darstellung, Speicherung oder Protokollierung verwoben? | die Trennung eine Schicht ohne eigene Aufgabe erzeugte |
| Namen und Konventionen | Sagt der Name das Falsche oder etwas anderes als das Fachmodell? | nur der eigene Geschmack abweicht |
| Richtig kommentieren | Erklärt der Kommentar das **Warum**? Wiederholt er nur den Code oder ist er veraltet? | er eine Regel, einen Sonderfall oder eine Entscheidung begründet |
| Entwurf und Code stimmen überein | Zeigt die Doku eine Struktur, die es nicht mehr gibt? | die Doku falsch ist; dann dort korrigieren |

## Abhängigkeiten und Verträge

| Prinzip | Suchfrage | Lieber lassen, wenn |
|---|---|---|
| Interna verbergen | Ist mehr sichtbar oder veränderbar als nötig? | die Oberfläche öffentlich zugesagt ist |
| Keine Überraschungen | Tut eine Abfrage nebenbei etwas? Wird ein Fehler still verschluckt? | die Korrektur Verhalten ändert; dann getrennt behandeln |
| Komposition vor Vererbung | Dient eine Basisklasse nur dem Teilen von Code? | das Framework Vererbung verlangt |
| Ersetzbarkeit (LSP) | Muss ein Aufrufer die konkrete Unterklasse kennen? | die Fallunterscheidung bewusst abgeschlossen ist |
| Schlanke Schnittstellen (ISP) | Hängen Aufrufer an Teilen, die sie nie nutzen? | es nur einen Aufrufer gibt |
| Umgekehrte Abhängigkeit (DIP) | Hängt Fachlogik unmittelbar an Datei, Uhr, Netz oder Oberfläche und ist deshalb nicht prüfbar? | es keine zweite Umsetzung und kein Testproblem gibt |
| Gesetz von Demeter | Greift Code durch mehrere fremde Objekte hindurch? | es reine Datenstrukturen sind |
| Sagen statt fragen | Holt Code Zustand, entscheidet und schreibt zurück? | es unveränderliche Daten sind |
| Offen/geschlossen (OCP) | Muss für jeden neuen Fall dieselbe Verzweigung an vielen Stellen wachsen? | es nur eine Stelle gibt; ein vollständiger `switch` ist oft klarer |

## Zurückhaltung

- **Nur Nötiges bauen (YAGNI):** Gibt es den zweiten Fall schon? Sonst keine Abstraktion, Option oder Schnittstelle auf Vorrat.
- **Nicht vorschnell optimieren:** Umbau für Geschwindigkeit nur mit Messung; dafür zuerst `diagnose`.
- **Pfadfinderregel:** Aufräumen nur **innerhalb** des freigegebenen Umfangs und als eigener Commit. Alles andere notieren. Ohne diese Grenze wird der Diff unprüfbar, besonders bei Agenten.
- **Fertig machen:** Ein halber Umbau mit altem und neuem Weg nebeneinander ist schlechter als keiner.

## Praktiken und wo sie hier geregelt sind

Diese Bausteine sind keine Befunde am Code. Sie gehören zu vorhandenen Skills und werden hier nicht wiederholt.

| Praktik | Zuständig |
|---|---|
| Unit-Tests, Test zuerst | `tdd`, `test-design` |
| Integrationstests, Testattrappen, Abdeckung | `test-strategy`, `test-design`, `test-suite-review` |
| Ursachen statt Symptome | `diagnose` |
| Reviews | `code-review` |
| CI, Auslieferung | `ci-pipeline-design`, `deployment-strategy` |
| Entwurf vor Umsetzung, Komponenten | `system-design`, `architecture-decomposition` |
| Fehler erfassen und auswerten | `incident-postmortem` |
| Versionsverwaltung, Aufgabenverfolgung, statische Analyse, in kleinen Schritten liefern | Projektregeln und `../../../Entwicklungsprozess.md` |
| Lesen, Austausch, tägliche Rückschau | persönliche Weiterbildung, kein Agentenauftrag |

## Grade nicht als Reihenfolge verwenden

Die Grade (rot, orange, gelb, grün, blau, weiß) ordnen einen **Lernweg für Menschen**. Sie sagen nicht, welcher Befund in einem Projekt am meisten schadet. Reihenfolge und Empfehlung kommen aus dem belegten Nutzen. Ein „Grad“ wird einem Projekt nicht zugesprochen.
