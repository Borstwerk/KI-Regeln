# Skill-Streichliste

**Stand:** 30.12.2026 · **Status:** Es wird **archiviert, nicht gelöscht**, und die Links bleiben gültig. Umgesetzt sind 71 Archivierungen (36 Skills, die kein durchsuchtes Projekt nennt, und 35, die nur eines nennt), drei Zusammenlegungen und elf archivierte Workflows. Alles andere ist noch ein Vorschlag.

Das Repository entstand, als Modelle noch mehr Anleitung brauchten. Diese Liste schlägt für jeden der 156 Skills vor, was mit ihm geschehen soll.

| Vorschlag | Skills |
| --- | ---: |
| behalten | 23 |
| in einen anderen Skill übernehmen | 38 (3 davon erledigt) |
| archivieren | 95 (71 davon erledigt) |

## Wann ein Skill bleibt

Ein Skill bleibt nur, wenn er mindestens eines davon enthält und tatsächlich benutzt wird:

1. eine Vorliebe oder Entscheidung des Nutzers;
2. eine Grenze oder Freigabe;
3. eine Falle, die nachweislich vorkam;
4. einen festen Ablauf, der wirklich so benutzt wird.

Allgemeines Fachwissen allein reicht nicht, das bringt ein aktuelles Modell mit.

## Was bleibt

| Skill | Übernimmt den Kern aus |
| --- | --- |
| [`session-handoff`](../Agentenarbeit/Skills/session-handoff/SKILL.md) | `context-engineering`, `context-audit`, `context-compaction` |
| [`verification-loop`](../Agentenarbeit/Skills/verification-loop/SKILL.md) | `agent-eval` |
| [`delegation-contract`](../Agentenarbeit/Skills/delegation-contract/SKILL.md) | `task-graph`, `acceptance-criteria-design` |
| [`natuerliches-schreiben`](../Schreiben/Skills/natuerliches-schreiben/SKILL.md) | `adressatengerechte-kommunikation` |
| [`kreatives-schreiben`](../Schreiben/Skills/kreatives-schreiben/SKILL.md) | `figurenentwicklung`, `plot-und-storystruktur`, `worldbuilding` |
| [`stilreview`](../Schreiben/Skills/stilreview/SKILL.md) | – |
| [`korrekturlektorat`](../Schreiben/Skills/korrekturlektorat/SKILL.md) | `deutsche-typografie` |
| [`story-kontinuitaet`](../Storyentwicklung-und-Fiktion/Skills/story-kontinuitaet/SKILL.md) | `story-bible` |
| [`bild-prebrief`](../Bildarbeit/Skills/bild-prebrief/SKILL.md) | `entitaetsbibel`, `serien-kontinuitaetscheck`, `bildreview` |
| [`code-review`](../Programmieren/Skills/code-review/SKILL.md) | – |
| [`diagnose`](../Programmieren/Skills/diagnose/SKILL.md) | – |
| [`domain-modeling`](../Programmieren/Skills/domain-modeling/SKILL.md) | – |
| [`tdd`](../Programmieren/Skills/tdd/SKILL.md) | – |
| [`refactoring`](../Programmieren/Skills/refactoring/SKILL.md) | – |
| [`frontend-design`](../Webentwicklung/Skills/frontend-design/SKILL.md) | `design-system`, `greybox`, `web-content` |
| [`visual-verification`](../Webentwicklung/Skills/visual-verification/SKILL.md) | `web-design-review`, `accessibility-review`, `frontend-performance` |
| [`motion-design`](../Webentwicklung/Skills/motion-design/SKILL.md) | `motion-implementation`, `motion-review` |
| [`claim-verification`](../Recherche/Skills/claim-verification/SKILL.md) | `research-plan`, `source-evaluation`, `citation-audit` |
| [`technical-writing`](../Dokumentationserstellung/Skills/technical-writing/SKILL.md) | `docs-plan`, `readme`, `tutorial`, `how-to`, `reference-docs`, `explanation-docs`, `adr`, `runbook`, `docs-review` |
| [`visual-answer`](../Dokumentationserstellung/Skills/visual-answer/SKILL.md) | – |
| [`skill-security-review`](../Sicherheit/Skills/skill-security-review/SKILL.md) | `prompt-injection-review` |
| [`tool-permission-review`](../Sicherheit/Skills/tool-permission-review/SKILL.md) | – |
| [`test-design`](../Testing-und-QA/Skills/test-design/SKILL.md) | `test-strategy`, `failure-testing` |

## Was Archivieren heißt

- **Der Text bleibt vollständig erhalten**, am selben Ort. Links aus anderen Projekten und innerhalb des Repositories funktionieren weiter.
- **Oben steht ein Hinweis:** archiviert, nicht für neue Aufgaben wählen, wenn vorhanden mit dem Skill, der übernimmt.
- **Der Katalog führt den Skill als `retired`.** Die Routing-Suche lässt ihn aus. Handbücher und Workflows, die ihn nennen, tragen oben einen Hinweis.
- **Zurückholen ist einfach:** Hinweis entfernen und den alten Stand im Katalog wiederherstellen.

Dasselbe gilt für Skills, deren Kern ein anderer übernimmt; sie heißen im Katalog `deprecated`. Die verbindliche Regel steht unter [Archivieren](../Skill-Engineering/Skill-Lifecycle-und-Deprecation.md#archivieren).


## Woher die Zahlen kommen

Die Spalte „Repos“ zählt, in wie vielen von 34 durchsuchten eigenen Repositories der Skill vorkommt: eingebaut, in Arbeitsergebnissen genannt oder in einer Auswahl- oder Planliste. 48 Skills kommen in drei oder mehr Repos vor, 72 in einem oder zwei, 36 in keinem.

Das sagen die Zahlen nicht:

- **Genannt heißt nicht nützlich.** Viele Projektregeln verlangen das Nachschlagen in KI-Regeln. Ein einzelnes Projekt hat 47 Skills auf einmal übernommen.
- **Nur der aktuelle Stand zählt.** Andere Branches und ältere Stände wurden nicht durchsucht.
- **Häufige Wörter sind unscharf.** Bei Namen wie `adr`, `tdd` oder `readme` zählen nur eindeutig markierte Stellen. `readme` wurde von Hand nachgetragen.
- **Die Gründe sind eine Einschätzung.** Sie stützen sich auf Zweck, Umfang und Vorkommen, nicht auf eine vollständige Lektüre oder Messung jedes Skills. Gemessen sind bisher nur vier Skills im Pilot SB-01, der mit [PR 123](https://github.com/Borstwerk/KI-Regeln/pull/123) noch auf Übernahme wartet.

## Die Liste

Ein Pfeil (→) nennt den Skill, der den brauchbaren Kern übernimmt.

### Arbeitsweisen

0 von 4 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `reflektierender-dialog` | 0 | **archiviert** | Nirgends genannt; ein Gespräch zum Ordnen von Gedanken führt ein aktuelles Modell auf Zuruf. |
| `entscheidungsunterstuetzung` | 1 | **archiviert** | Optionen, Kriterien und Gegenargumente liefert ein Modell ohne Anleitung; was zählt, sind deine Kriterien. |
| `ziel-reflexions-loop` | 1 | **archiviert** | Nur einmal als Orientierung verlinkt; der Ablauf gehört in das Projekt, das ihn nutzt. |
| `prompt-engineering` | 1 | **archiviert** | Allgemeines Handwerk, das aktuelle Modelle beherrschen; das Wichtigste für Aufträge steht in `delegation-contract`. |

### Agentenarbeit

3 von 8 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `context-engineering` | 4 | → `session-handoff` | Kontext klein halten steht schon als Grundregel in `AGENTS.md`; übrig bleibt die Trennung von Arbeitsstand und Quellen. |
| `context-audit` | 3 | → `session-handoff` | Nur bei aufgeblähtem Kontext nötig; ein kurzer Prüfabschnitt reicht. |
| `context-compaction` | 2 | → `session-handoff` | Lange Verläufe fassen die Werkzeuge heute selbst zusammen; wichtig bleibt, was dabei nicht verloren gehen darf. |
| `session-handoff` | 5 | **behalten** | Übergaben an andere Sitzungen und Modelle kommen in deinen Projekten ständig vor und brauchen eine feste Form. |
| `task-graph` | 6 | → `delegation-contract` (**erledigt**) | Schon in PR 123 vorgesehen; Reihenfolge und Abhängigkeiten sind ein Teil des Auftrags. |
| `verification-loop` | 9 | **behalten** | Zweithäufigste Nennung; hält fest, wann etwas als geprüft gilt und dass Schwellen nicht nachträglich gelockert werden. |
| `delegation-contract` | 8 | **behalten** | Legt Umfang, Rechte, Abnahme und Stopp fest, also Grenzen, die ein Modell nicht erraten kann. |
| `agent-eval` | 3 | → `verification-loop` | Der brauchbare Kern ist der Vergleich mit und ohne Hilfe; dafür reicht ein Abschnitt. |

### Schreiben

4 von 6 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `natuerliches-schreiben` | 5 | **behalten** | In fünf Repos für deutsche Texte genutzt; trägt deine Vorgaben zu Ton und eigener Stimme. |
| `adressatengerechte-kommunikation` | 5 | → `natuerliches-schreiben` | Empfänger, Beziehung und gewünschte Reaktion sind wenige Fragen vor dem Schreiben. |
| `kreatives-schreiben` | 3 | **behalten** | Trägt klare Vorgaben für erzählende Texte, etwa „Szene vor Erklärung“; in drei Repos genannt. |
| `stilreview` | 4 | **behalten** | Hier ist eine Wirkung belegt: In einem Projekt führte der Abgleich mit dem Skill zu drei Korrekturen. |
| `korrekturlektorat` | 3 | **behalten** | Setzt eine klare Grenze: Fehler beheben, ohne Inhalt und Stimme umzuschreiben. |
| `deutsche-typografie` | 4 | → `korrekturlektorat` | Anführungszeichen und Striche werden im selben Durchgang geprüft; die Tabelle der Konventionen bleibt erhalten. |

### Storyentwicklung und Fiktion

1 von 5 bleibt.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `story-bible` | 4 | → `story-kontinuitaet` | Der Kanon ist die Grundlage der Kontinuitätsprüfung; beides wird immer zusammen gebraucht. |
| `figurenentwicklung` | 3 | → `kreatives-schreiben` | Figurenhandwerk beherrschen Modelle; die Figuren selbst stehen in den Projektdateien. |
| `plot-und-storystruktur` | 3 | → `kreatives-schreiben` | Allgemeine Dramaturgie; nur die Prüffragen zu Setup und Payoff lohnen sich. |
| `worldbuilding` | 2 | → `kreatives-schreiben` | Das Weltwissen liegt im Projekt; die eine nützliche Regel ist der Blick auf Folgen für die Geschichte. |
| `story-kontinuitaet` | 4 | **behalten** | Fester, lesender Prüfablauf mit Belegen aus dem Text, in vier Repos genannt. |

### Finanzen

0 von 9 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `finanzstatus-und-cashflow` | 1 | **archiviert** | Nur in einer Auswahlliste genannt; hier zählen deine Zahlen, nicht die Methode. |
| `ruecklagenplanung` | 1 | **archiviert** | Nur in einer Auswahlliste genannt; allgemein bekannte Faustregeln. |
| `schuldenstrategie` | 1 | **archiviert** | Nur in einer Auswahlliste genannt; der Vergleich von Zinsen und Laufzeiten braucht keinen Skill. |
| `vermoegensprojektion` | 1 | **archiviert** | Eine Rechnung mit Annahmen, die ein Modell direkt ausführen kann. |
| `portfolioanalyse` | 2 | archivieren | Bekannte Prüfpunkte; die Grenze „Analyse ist keine Handelsfreigabe“ gehört in die Projektregeln. |
| `portfolio-rebalancing` | 2 | archivieren | Nur in Auswahllisten genannt; hängt ganz an deiner Zielaufteilung. |
| `anlagevergleich` | 2 | archivieren | Standardkriterien; wo er eingebaut ist, bleibt die Kopie im Projekt nutzbar. |
| `unternehmensanalyse` | 1 | **archiviert** | Nur in einer Auswahlliste genannt; allgemeines Fachwissen. |
| `bewertungsanalyse` | 1 | **archiviert** | Nur in einer Auswahlliste genannt; Bewertungsverfahren kennt das Modell. |

### Bildarbeit

1 von 5 bleibt.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `bild-prebrief` | 2 | **behalten** | Ausnahme trotz nur zwei Repos: Die Bild-Skills wurden dort zusammen als ein Ablauf genutzt. |
| `entitaetsbibel` | 2 | → `bild-prebrief` | Merkmale wiederkehrender Figuren gehören in den Brief jeder Bildserie. |
| `serien-kontinuitaetscheck` | 1 | → `bild-prebrief` | Letzter Schritt desselben Ablaufs: die fertigen Bilder gegen den Brief halten. |
| `bildreview` | 2 | → `bild-prebrief` | Die Einteilung in behalten, nacharbeiten, neu bauen ist nützlich, braucht aber nur wenige Zeilen. |
| `logo-design` | 0 | **archiviert** | Nirgends genannt. |

### Reverse Engineering und Binaeranalyse

0 von 2 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `binary-triage` | 0 | **archiviert** | Nirgends genannt; Spezialgebiet ohne Projekt. |
| `binary-analysis` | 1 | **archiviert** | Nur einmal genannt; bei Bedarf aus dem Archiv holen. |

### Programmieren

5 von 5 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `code-review` | 11 | **behalten** | Häufigste Nennung, in mehreren Projekten fest eingebaut oder angepasst. |
| `diagnose` | 7 | **behalten** | Verlangt, den Fehler erst nachzustellen und dann zu beheben; in mehreren Projekten eingebaut. |
| `domain-modeling` | 4 | **behalten** | In vier Repos eingebaut oder angepasst; klärt Begriffe, bevor Code entsteht. |
| `tdd` | 6 | **behalten** | In vier Repos eingebaut oder angepasst; fester Ablauf in kleinen Schritten. |
| `refactoring` | 2 | **behalten** | Ausnahme trotz nur zwei Repos: frisch erstellt, in beiden eingebaut, und „kein Umbau nötig“ ist ein gültiges Ergebnis. |

### Webentwicklung

3 von 11 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `frontend-design` | 5 | **behalten** | Dient in fünf Repos als Einstieg in die Gestaltung; hier sollten vor allem deine Vorlieben stehen. |
| `design-system` | 6 | → `frontend-design` | Oft genannt, aber fast immer zusammen mit `frontend-design`; die konkreten Werte gehören ins Projekt. |
| `greybox` | 4 | → `frontend-design` | Aufbau vor Aussehen klären ist der erste Schritt der Gestaltung, kein eigener Skill. |
| `web-content` | 4 | → `frontend-design` | Der Kern „keine Fülltexte, nichts Erfundenes“ passt in zwei Sätze. |
| `web-design-review` | 5 | → `visual-verification` | Beides prüft die fertige Seite im Browser; ein Durchgang genügt. |
| `accessibility-review` | 6 | → `visual-verification` | Tastatur, Kontrast und Semantik werden Pflichtpunkte derselben Prüfung. |
| `frontend-performance` | 3 | → `visual-verification` | Der Kern „erst messen, dann ändern“ reicht als Prüfpunkt. |
| `visual-verification` | 7 | **behalten** | In sieben Repos genannt; verlangt den Blick auf die echte Seite in mehreren Größen. |
| `motion-design` | 5 | **behalten** | In fünf Repos genannt; verlangt als Erstes, den Zweck einer Bewegung zu benennen. |
| `motion-implementation` | 4 | → `motion-design` | Mit 186 Zeilen lang; die Technik kennt das Modell, übrig bleiben wenige Vorgaben wie die ruhige Variante. |
| `motion-review` | 3 | → `motion-design` | Mit 203 Zeilen lang; prüft dieselben Vorgaben, die `motion-design` festlegt. |

### Recherche

1 von 7 bleibt.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `web-search` | 2 | archivieren | Suchen können die Werkzeuge selbst; SB-01 wollte vorher messen, die Nennungen stehen aber nur in Auswahllisten. |
| `research-plan` | 4 | → `claim-verification` | Fragen und Quellenarten vorab festlegen ist der erste Schritt der Recherche. |
| `deep-research` | 2 | archivieren | Mehrstufige Recherche bringen aktuelle Werkzeuge eingebaut mit. |
| `source-evaluation` | 5 | → `claim-verification` (**erledigt**) | Schon in PR 123 vorgesehen; Quellen werden immer für eine bestimmte Aussage bewertet. |
| `claim-verification` | 6 | **behalten** | In sechs Repos genannt; verlangt ein klares Urteil je Aussage, auch „nicht belegt“. |
| `research-synthesis` | 1 | **archiviert** | Zusammenführen und Widersprüche nennen kann das Modell; nur ein Repo nutzt ihn. |
| `citation-audit` | 6 | → `claim-verification` | Oft im selben Atemzug genannt; prüft, ob die Quelle die Aussage wirklich trägt. |

### Wissensmanagement

0 von 7 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `knowledge-base-design` | 1 | archivieren | Nur in einer Auswahlliste; der Aufbau einer Wissensbasis wird einmal entschieden und dann dort festgehalten. |
| `knowledge-ingest` | 1 | archivieren | Nur in einem Repo, dort schon durch eine kurze eigene Fassung ergänzt. |
| `knowledge-distill` | 2 | archivieren | Fast nur in einem Repo benutzt; die Form der Notizen steht dort in den Projektregeln. |
| `knowledge-synthesis` | 1 | archivieren | Nur in einem Repo benutzt; gehört in dessen eigene Regeln. |
| `knowledge-maintenance` | 2 | archivieren | Im Hauptprojekt schon durch eine kurze eigene Fassung ergänzt. |
| `knowledge-query` | 1 | archivieren | Nur in einem Repo, dort schon durch eine eigene Fassung ergänzt. |
| `knowledge-base-review` | 1 | archivieren | Nur in einer Auswahlliste; SB-01 wollte kürzen, für den Rest fehlt aber der Nutzer. |

### Schnittstellen und Vertraege

0 von 5 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `interface-design` | 1 | **archiviert** | Nur in einem Projekt genannt; allgemeines Fachwissen. |
| `http-api-design` | 0 | **archiviert** | Nirgends genannt. |
| `event-contract-design` | 0 | **archiviert** | Nirgends genannt. |
| `contract-change-review` | 1 | **archiviert** | Nur einmal genannt; allgemeines Fachwissen. |
| `interface-review` | 0 | **archiviert** | Nirgends genannt. |

### Infrastruktur und DevOps

0 von 7 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `infrastructure-as-code` | 0 | **archiviert** | Nirgends genannt. |
| `infrastructure-change-review` | 0 | **archiviert** | Nirgends genannt. |
| `ci-pipeline-design` | 1 | **archiviert** | Nur in einem Plan genannt. |
| `container-build` | 0 | **archiviert** | Nirgends genannt. |
| `deployment-strategy` | 3 | archivieren | Zweifelsfall: in drei Repos genannt, aber ohne passendes Ziel; Rückweg und Abbruch gehören in die Regeln dieser Projekte. |
| `gitops-design` | 0 | **archiviert** | Nirgends genannt. |
| `infrastructure-review` | 0 | **archiviert** | Nirgends genannt. |

### Reliability und System Observability

0 von 8 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `slo-design` | 1 | **archiviert** | Nur in einer Auswahlliste; für große Dienste gedacht. |
| `system-observability-design` | 1 | **archiviert** | Nur einmal genannt; allgemeines Fachwissen. |
| `alert-design` | 1 | **archiviert** | Nur in einem Repo; allgemeines Betriebswissen. |
| `incident-response` | 2 | archivieren | Bei einer echten Störung hilft die Anleitung des betroffenen Systems, nicht die allgemeine Methode. |
| `incident-postmortem` | 1 | **archiviert** | Nur einmal genannt; bekannte Gliederung. |
| `capacity-planning` | 1 | **archiviert** | Nur einmal genannt; allgemeines Fachwissen. |
| `resilience-experiment` | 0 | **archiviert** | Nirgends genannt. |
| `reliability-review` | 1 | **archiviert** | Nur in einem Repo; eine lange allgemeine Checkliste. |

### Dokumentationserstellung

2 von 11 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `docs-plan` | 2 | → `technical-writing` | Leser, Zweck und maßgebliche Quelle sind drei Fragen am Anfang; SB-01 wollte ihn gekürzt behalten. |
| `technical-writing` | 5 | **behalten** | Wird der eine Skill für Dokumentation, mit kurzen Abschnitten je Textart. |
| `readme` | 1 | → `technical-writing` | Als Textart ein kurzer Abschnitt; das Wort war nicht sauber zählbar, eine Nutzung ist belegt. |
| `tutorial` | 1 | → `technical-writing` | Wird eine Textart; die Regel, nach wichtigen Schritten ein sichtbares Ergebnis zu nennen, erhalten. |
| `how-to` | 3 | → `technical-writing` (**erledigt**) | Schon in PR 123 vorgesehen; im Vergleich SB-01 kam das stärkere Modell ohne Skill aus. |
| `reference-docs` | 4 | → `technical-writing` | Wird eine Textart; die Bindung an die echte Quelle erhalten. |
| `explanation-docs` | 3 | → `technical-writing` | Wird eine Textart; ein Satz zum Zweck genügt. |
| `adr` | 2 | → `technical-writing` | Eine kurze Vorlage für Entscheidungen reicht; wo er eingebaut ist, bleibt die Kopie. |
| `runbook` | 2 | → `technical-writing` | Wird eine Textart mit eigenen Punkten: Abbruch, Rückweg, sichtbares Ergebnis je Schritt. |
| `docs-review` | 5 | → `technical-writing` | Abgleich mit Code und Quellen wird der Prüfabschnitt desselben Skills. |
| `visual-answer` | 4 | **behalten** | Bildet deine Vorliebe ab, wann sich eine visuelle Antwort lohnt und wann nicht. |

### Skill Engineering

0 von 2 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `skill-authoring` | 1 | **archiviert** | Mit wenigen Skills überflüssig; Claude bringt ein eigenes Werkzeug zum Erstellen mit. |
| `skill-review` | 1 | **archiviert** | Mit wenigen Skills reicht das Behaltekriterium oben in dieser Liste. |

### Sicherheit

2 von 5 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `skill-security-review` | 5 | **behalten** | Freigabegrenze für fremde Skills und Pakete; in fünf Repos genannt. |
| `prompt-injection-review` | 3 | → `skill-security-review` | Fremde Inhalte und fremde Pakete werfen dieselbe Vertrauensfrage auf. |
| `tool-permission-review` | 5 | **behalten** | Freigabegrenze für Rechte, etwa erst nur Lesen; in fünf Repos genannt. |
| `inhaltsprovenienz-review` | 1 | **archiviert** | Nur einmal genannt; Spezialfall. |
| `metadaten-hygiene` | 0 | **archiviert** | Nirgends genannt; zurückholen, falls du ihn vor Veröffentlichungen brauchst. |

### Datenbanken

0 von 7 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `database-design` | 1 | **archiviert** | Nur in einer Auswahlliste; allgemeines Fachwissen. |
| `database-query-review` | 1 | archivieren | Nur in einem Repo, dort aber oft benutzt und bereits durch eine kurze eigene Fassung ergänzt. |
| `query-performance` | 1 | **archiviert** | Nur in einer Auswahlliste; entscheidend sind echte Messwerte. |
| `schema-migration` | 2 | archivieren | In zwei Repos genannt; Rückweg und Sicherung gehören in deren Projektregeln. |
| `transaction-review` | 2 | archivieren | In zwei Repos genannt; allgemeines Datenbankwissen. |
| `database-operations` | 1 | **archiviert** | Nur einmal genannt; die Freigabegrenze vor Eingriffen gehört in die Projektregeln. |
| `database-review` | 1 | **archiviert** | Nur in einer Auswahlliste; Sammelcheckliste. |

### Testing und QA

1 von 9 bleibt.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `test-strategy` | 3 | → `test-design` | Erst entscheiden, was wie geprüft wird, dann Fälle ableiten: ein Ablauf. |
| `test-design` | 6 | **behalten** | In sechs Repos genannt; leitet Testfälle aus Risiken und Grenzen ab. |
| `integration-testing` | 2 | archivieren | In zwei Repos genannt; allgemeines Handwerk. |
| `contract-testing` | 2 | archivieren | In zwei Repos genannt; allgemeines Handwerk. |
| `e2e-testing` | 0 | **archiviert** | Nirgends genannt. |
| `flaky-test-diagnosis` | 0 | **archiviert** | Nirgends genannt; ein Fall für `diagnose`. |
| `failure-testing` | 2 | → `test-design` | Zeitüberschreitung, Wiederholung und Wiederanlauf sind gute Testfälle, die leicht vergessen werden. |
| `exploratory-testing` | 1 | **archiviert** | Nur einmal genannt. |
| `test-suite-review` | 2 | archivieren | In zwei Repos genannt; Tests „prüfen, nicht nur zählen“ verlangt schon `code-review`. |

### Data Engineering

0 von 9 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `data-pipeline-design` | 0 | **archiviert** | Nirgends genannt. |
| `data-ingestion-design` | 1 | **archiviert** | Nur in einem Repo und nur in Plänen genannt. |
| `data-transformation-design` | 0 | **archiviert** | Nirgends genannt. |
| `analytical-data-modeling` | 0 | **archiviert** | Nirgends genannt. |
| `data-quality-design` | 1 | **archiviert** | Nur in einem Repo; die Kopie dort bleibt nutzbar. |
| `data-contract-design` | 1 | **archiviert** | Nur in einem Repo genannt. |
| `data-lineage-analysis` | 1 | **archiviert** | Nur in einem Repo und nur in Plänen genannt. |
| `data-orchestration-design` | 0 | **archiviert** | Nirgends genannt. |
| `data-engineering-review` | 1 | **archiviert** | Nur einmal genannt; lange Sammelcheckliste. |

### Software Architecture und System Design

0 von 7 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `architecture-baseline` | 2 | archivieren | Nur in Planlisten genannt; eine Bestandsaufnahme macht das Modell auf Zuruf. |
| `system-design` | 2 | archivieren | In zwei Repos genannt; allgemeines Fachwissen, die Vorgaben stehen im Projekt. |
| `architecture-decomposition` | 0 | **archiviert** | Nirgends genannt. |
| `architecture-tradeoff-analysis` | 2 | archivieren | In zwei Repos genannt; Varianten abwägen kann das Modell, die Gewichtung kommt von dir. |
| `architecture-evolution` | 2 | archivieren | In zwei Repos genannt; Umbau in kleinen Schritten deckt für Code `refactoring` ab. |
| `architecture-conformance-review` | 1 | **archiviert** | Nur in einem Repo; den Abgleich mit Entscheidungen übernimmt `code-review`. |
| `architecture-review` | 0 | **archiviert** | Nirgends genannt. |

### Requirements und Spezifikations Engineering

0 von 8 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `requirements-baseline` | 0 | **archiviert** | Nirgends genannt. |
| `requirements-elicitation` | 1 | **archiviert** | Nur in einer Auswahlliste; Rückfragen stellt das Modell selbst. |
| `requirements-specification` | 0 | **archiviert** | Nirgends genannt. |
| `acceptance-criteria-design` | 2 | → `delegation-contract` | Beobachtbare Abnahme ist bereits Teil jedes guten Auftrags. |
| `requirements-traceability` | 0 | **archiviert** | Nirgends genannt. |
| `requirements-change-analysis` | 0 | **archiviert** | Nirgends genannt. |
| `requirements-validation` | 0 | **archiviert** | Nirgends genannt. |
| `requirements-review` | 0 | **archiviert** | Nirgends genannt; in SB-01 gemessen. |

### Social Media und Content Praesenz

0 von 9 bleiben.

| Skill | Repos | Vorschlag | Warum |
| --- | ---: | --- | --- |
| `content-presence-baseline` | 0 | **archiviert** | Nirgends genannt. |
| `social-content-strategy` | 0 | **archiviert** | Nirgends genannt. |
| `editorial-planning` | 0 | **archiviert** | Nirgends genannt. |
| `social-content-design` | 0 | **archiviert** | Nirgends genannt; bei Bedarf hilft eine Seite mit deinem Ton mehr als neun Skills. |
| `platform-content-adaptation` | 0 | **archiviert** | Nirgends genannt. |
| `content-repurposing` | 0 | **archiviert** | Nirgends genannt. |
| `community-engagement` | 0 | **archiviert** | Nirgends genannt; öffentliche Antworten brauchen ohnehin deine Freigabe. |
| `content-performance-analysis` | 0 | **archiviert** | Nirgends genannt. |
| `content-presence-review` | 0 | **archiviert** | Nirgends genannt. |

## Unsichere Fälle

- **`deployment-strategy`** kommt in drei Repos vor und soll trotzdem weg, weil kein passender Skill übrig bleibt.
- **`knowledge-*` und `database-query-review`** werden vor allem in einem Projekt benutzt. Beim Archivieren mit den kurzen Fassungen dort abgleichen, damit nichts verloren geht.
- **`metadaten-hygiene`** ist archiviert, weil ihn kein Projekt nennt. Vor Veröffentlichungen könnte er trotzdem nützlich sein; dann zurückholen.
- **Kleinere Modelle** profitieren stärker von Checklisten. Wer sie weiter einsetzt, verliert durch die Kürzung mehr.

## Nächste Schritte

Erledigt:

- Die 36 nirgends genannten und 35 nur in einem Projekt genannte Skills sind archiviert, Suche, Handbücher und Workflows angepasst.
- `how-to`, `source-evaluation` und `task-graph` sind in anderen Skills aufgegangen ([PR 123](https://github.com/Borstwerk/KI-Regeln/pull/123)). Ihr bisheriger Text steht weiter in der jeweiligen Datei.
- Elf Workflows, deren Skills alle archiviert oder abgelöst sind, sind ebenfalls archiviert.

Offen:

1. **Je ein Bereich pro Änderung.** Kern übernehmen, dann den alten Skill als abgelöst kennzeichnen und seinen Text stehen lassen.
2. **Workflows mitziehen.** Mindestens 36 der 39 aktiven Workflows nennen einen Skill, der nicht bleiben soll. Nennt einer nur noch archivierte oder abgelöste Skills, wird er auch archiviert.
