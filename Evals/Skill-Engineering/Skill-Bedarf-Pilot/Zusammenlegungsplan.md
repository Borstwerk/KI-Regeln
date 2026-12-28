# SB-01 – Zusammenlegungsplan für drei Skills

**Status:** umgesetzt am 27.12.2026 auf Basis von `8e0e68e` · Prüfung mit Modellen (C′) `NOT RUN`

Drei Skills gehen in bestehenden Skills auf. Der Plan ordnet jede ihrer Regeln zu, enthält die neuen Texte und nennt alle Stellen, die sich mitändern. Was bei der Umsetzung herauskam, steht unter „Umsetzung“. Grundlage sind die Ergebnisse im [Pilotplan SB-01](README.md).

| Abgelöst | Ersatz | Messstand |
| --- | --- | --- |
| `how-to` | `technical-writing` | für Opus entbehrlich in diesen Fällen, für Haiku HT-4 offen |
| `source-evaluation` | `claim-verification` | für Opus entbehrlich in diesen Fällen, für Haiku SE-5 offen |
| `task-graph` | `delegation-contract` | entbehrlich in diesen Fällen |

`requirements-review` gehört nicht dazu: RR-4 ist offen und der Fall selbst nicht eindeutig. Der Skill wurde am 28.12.2026 unabhängig davon archiviert, siehe [Skill-Streichliste](../../../Dokumentation/Skill-Streichliste.md).

Die übernommenen Regeln sind Vorsorge, kein belegter Nutzen. Kein Zielskill wird dadurch in der Maturity hochgestuft.

## Inhalt

- `how-to` → `technical-writing`
- `source-evaluation` → `claim-verification`
- `task-graph` → `delegation-contract`
- Was aus den alten Dateien wird
- Verweise, die sich ändern
- Was unverändert bleibt
- Evals und Routing
- Reihenfolge
- Umsetzung
- Risiken
- Entscheidungen

## `how-to` → `technical-writing`

| Regel in `how-to` | Folge | Grund |
| --- | --- | --- |
| Reales Ziel formulieren | entfällt | steht als „auf das konkrete Leserziel hin“ im Ziel |
| Voraussetzungen und Versionen knapp nennen | übernehmen | fehlt im Ziel |
| Schritte in notwendiger Reihenfolge | übernehmen | fehlt im Ziel |
| Bedingungen vor die Aktion | schärfen | steht im Ziel, aber nicht für unumkehrbare Schritte |
| Erwartete Ergebnisse oder Prüfschritte | übernehmen und schärfen | fehlt im Ziel; in HT-4 galt einmal eine Meldung als Nachweis, die auch im alten Zustand erscheint |
| Nur relevante Varianten | übernehmen | fehlt im Ziel |
| Hintergrund verlinken, keine langen Exkurse | entfällt | steht im Ziel |
| Befehle, Bezeichnungen, Parameter, Links prüfen | entfällt | steht im Ziel |
| Keine erfundenen Voraussetzungen oder Pfade | entfällt | „keine Betriebswege erfinden“ steht im Ziel |
| Löst ein Problem, lehrt nicht | entfällt | Abgrenzung steht in `tutorial` |
| Mehrere Ziele in getrennte Anleitungen | entfällt | gewöhnlicher Dokumentzuschnitt, keine Sicherheitsgrenze; nicht eigens gemessen |

**Description, Ergänzung hinter „mit stabilem Leserziel“:**

> , auch als Anleitung für eine konkrete Aufgabe (How-to)

**Neuer Abschnitt vor „Regeln“:**

```markdown
## Anleitung für eine konkrete Aufgabe

- Voraussetzungen und Version nennen, Schritte in der notwendigen Reihenfolge.
- Vor einem unumkehrbaren Schritt stehen alle Bedingungen dafür.
- Nach jedem wichtigen Schritt das erwartete Ergebnis nennen. Es muss den neuen Zustand vom alten unterscheiden.
- Nur Varianten aufnehmen, die der Leser für diese Aufgabe braucht.
```

Die Description bekommt bewusst keinen Ausschluss wie „nicht für Runbooks“. `technical-writing` überarbeitet im Workflow alle Dokumenttypen, und sein Evalfall `grounded-runbook-section` verlangt genau das.

## `source-evaluation` → `claim-verification`

| Regel in `source-evaluation` | Folge | Grund |
| --- | --- | --- |
| Claim formulieren | entfällt | steht im Ziel |
| Quellentyp bestimmen, Primärnähe | entfällt | „natürliche Primärquelle“ steht im Ziel |
| Aktualität | entfällt | Zeitraum und Version stehen im Ziel |
| Direktheit, Fachnähe | übernehmen | fehlt; zusammengefasst als „Nähe zum Gegenstand“ |
| Methodentransparenz, Reproduzierbarkeit | übernehmen | fehlt; zusammengefasst als „Methode“ |
| Unabhängigkeit, Interessenkonflikte | übernehmen | Ziel nennt nur „Quellenabhängigkeit“ |
| Gemeinsamer Ursprung mehrerer Quellen | übernehmen und schärfen | fehlt; in SE-5 blieb einmal ungenannt, dass ein neuerer Text eine alte Zahl übernimmt |
| Wofür stark, wofür schwach | übernehmen | fehlt im Ziel |
| Keine Qualitätsnote ohne Claim | übernehmen | wandert als Abgrenzung in die Description |
| Suchsnippet nicht bewerten | entfällt | steht im Ziel |
| Bekanntheit ist kein Beweis | entfällt | steht im selben Dokument |
| Communityquellen nicht pauschal abwerten | entfällt | steht in [Quellenstrategie und Quellenqualität](../../../Recherche/Quellenstrategie-und-Quellenqualitaet.md), Abschnitt 3 |
| Ergebnisformat mit stark, mittel, schwach | entfällt | Stärken, Grenzen und Eignung genügen |

**Description, geänderter zweiter Satz:**

> Verwenden bei wichtigen oder strittigen Faktenclaims, deren tatsächliche Evidenzbasis verifiziert werden soll, oder wenn zu klären ist, wie gut eine Quelle einen Claim trägt; nicht als flächiger Citation Audit einer fertigen Synthese und nicht zur Qualitätsnote einer Quelle ohne Claim.

**Schritt 7 wird ersetzt, danach neu nummeriert:**

```markdown
7. Bewerte je Quelle, wofür sie stark und wofür sie schwach ist: Nähe zum Gegenstand, Methode, Eigeninteresse, Unabhängigkeit.
8. Prüfe, ob mehrere Quellen auf denselben Ursprung zurückgehen. Er zählt einmal; wurde er berichtigt, gilt die berichtigte Fassung.
9. Ordne den Claim ein.
```

**Neue erste Regel:**

```markdown
- Ist nur nach der Eignung einer Quelle gefragt, genügen Stärken, Grenzen und Eignung für den Claim.
```

## `task-graph` → `delegation-contract`

Das Dokument [Task Graph und Loops](../../../Agentenarbeit/Task-Graph-und-Loops.md) bleibt unverändert und enthält weiterhin alle Einzelregeln. Der Zielskill verweist darauf und übernimmt nur die Grenzen.

| Regel in `task-graph` | Folge | Grund |
| --- | --- | --- |
| Ziel, Scope, Ergebnis, Akzeptanz, Nachweis, Stop je Knoten | entfällt | jeder Teilauftrag bekommt sie durch den Contract |
| Zerlegung, Abhängigkeiten, vertikale Schnitte | nur Verweis | steht im Dokument |
| Nicht parallel bei gleichen Dateien oder Daten | übernehmen | Sicherheitsgrenze |
| Nicht parallel bei offener Entscheidung oder Schnittstelle | übernehmen | Sicherheitsgrenze |
| Nicht parallel bei fachlicher Beeinflussung | nur Verweis | steht im Dokument |
| Reparatur am frühesten fehlerhaften Übergang | nur Verweis | steht im Dokument |
| Pflichtausgabe des Graphen | entfällt | der Contract nennt dieselben Angaben |
| Implementiert nicht automatisch | übernehmen | Sicherheitsgrenze |

**Description, Ergänzung am Ende:**

> , auch wenn sie in abhängige oder parallele Teilaufträge zerlegt wird

**Neuer Abschnitt vor „Instruktionsqualität“:**

```markdown
## Mehrere Teilaufträge

Bei abhängigen oder parallelen Teilaufträgen `../../Task-Graph-und-Loops.md` nutzen.

- Nicht parallel vergeben: Teilaufträge, die dieselben Dateien oder Daten ändern, auch über Werkzeuge, oder von derselben offenen Entscheidung abhängen.
- Freigabepflichtige Schritte als eigenes Gate einplanen.
- Planen ist keine Ausführung. Kleine lineare Aufgaben nicht zerlegen.
```

**Bewusster Unterschied:** `task-graph` galt auch für Planung ohne Delegation. Dafür ist künftig kein Skill mehr vorgesehen; Workflows verweisen dann direkt auf das Dokument.

## Was aus den alten Dateien wird

Die drei `SKILL.md` bleiben am selben Pfad und beginnen mit einem kurzen Hinweis. So laufen Verweise aus lokalen Projekten nicht ins Leere. Der bisherige Text steht seit dem 28.12.2026 darunter im Abschnitt „Bisheriger Text“, nach der Regel [Archivieren](../../../Skill-Engineering/Skill-Lifecycle-und-Deprecation.md#archivieren). Beispiel für den Hinweis bei `how-to`:

```markdown
---
name: how-to
description: Abgelöst durch `technical-writing`. Nicht für neue Aufgaben verwenden; nur noch als Verweis, wenn ein bestehendes Projekt diesen Skill nennt.
---

# how-to – abgelöst

Dieser Skill ist `deprecated`. Verwende stattdessen [`technical-writing`](../technical-writing/SKILL.md).

## Grund

Im Bedarfstest SB-01 zeigte er in den geprüften Fällen keinen deutlichen Nutzen. Die noch nützlichen Regeln stehen jetzt im Ersatz.

## Umstellung

Verweise in lokalen Projekten auf `technical-writing` ändern.

## Unterschiede

Keine bekannten inkompatiblen Unterschiede.
```

| Skill | Eintrag unter „Unterschiede“ |
| --- | --- |
| `source-evaluation` | Das feste Ergebnisformat und die Stufen stark, mittel und schwach entfallen. |
| `task-graph` | Planung ohne Delegation braucht keinen Skill mehr. Hintergrund steht weiter in Task Graph und Loops. |

Im `skill-catalog.yml` bekommen alle drei `maturity: deprecated` und einen `purpose`, der den Ersatz nennt. Die Zahl von 156 Katalogeinträgen bleibt.

## Verweise, die sich ändern

**`how-to`**

| Stelle | Änderung |
| --- | --- |
| `Dokumentation/Skill-Handbuch-Dokumentationserstellung.md:13,83` | Tabelle auf `technical-writing`; Abschnitt durch Hinweis ersetzen |
| `Dokumentationserstellung/README.md:85` | als abgelöst kennzeichnen |
| `Workflows/Technische-Dokumentation.md:21` | aus den Dokumenttyp-Skills streichen; Anleitungen gehen direkt zu `technical-writing` |
| `Workflows/Wiederkehrende-Aufgabe-zum-Playbook.md:40` | `technical-writing` |
| `Vorlagen/ki-regeln.template.yml:121` | Zeile streichen |
| `Dokumentation/upstream-sources.yml:1201` | `technical-writing` ergänzen, alten Pfad behalten |

**`source-evaluation`**

| Stelle | Änderung |
| --- | --- |
| `skill-catalog.yml:35,37,38,39` | aus `related` streichen; `claim-verification` steht dort schon |
| `Recherche/README.md:142` | als abgelöst kennzeichnen |
| `Recherche/Skills/citation-audit/SKILL.md:30` | `claim-verification` |
| `Workflows/Deep-Research.md:12,44` | Phase 3 bleibt, Skill wird `claim-verification`, beschränkt auf die Eignung der Quellen |
| `Workflows/Wissensbasis-Aufbauen-und-Pflegen.md:29` | `claim-verification` |
| `Workflows/Codebasierte-Motion-Graphics-und-Video.md:51` | streichen; `claim-verification` steht dort schon |
| `Dokumentation/Nutzung-des-Repositories.md:307,345` | `claim-verification` |
| `Dokumentation/Cloudflare-Hersteller-Skills-und-Docs-Option.md:119` | `claim-verification` |
| `Dokumentation/Demos/Gefuehrter-Workflow-Einstieg.html:142` | Name und Link auf `claim-verification` |
| `Vorlagen/ki-regeln.template.yml:35` | Zeile streichen |
| `Dokumentation/upstream-sources.yml:1056,1133` | bei 1056 `claim-verification` ergänzen, alten Pfad behalten; bei 1133 steht er schon |
| `Evals/Recherche/citation-audit/cases.yml:24` | nur noch `claim-verification` erwarten |
| `Evals/Golden-Tasks/GT-08/task.yml:21`, `GT-12/task.yml:19` | erst bei der nächsten Fassung der Aufgaben ändern, damit alte Läufe vergleichbar bleiben |

**`task-graph`**

| Stelle | Änderung |
| --- | --- |
| `Agentenarbeit/README.md:256` | als abgelöst kennzeichnen |
| `Workflows/Software-Feature.md:12,37` | bei Komplexität auf das Dokument verweisen, bei Delegation auf `delegation-contract` |
| `Workflows/Long-Horizon-Agentenarbeit.md:11,37` | ebenso |
| `Workflows/Wiederkehrende-Aufgabe-zum-Playbook.md:39` | auf das Dokument verweisen |
| `Dokumentation/Nutzung-des-Repositories.md:172` | auf das Dokument verweisen |
| `Dokumentation/Skill-Handbuch-Context-und-Long-Horizon.md:90` | Zeile streichen |
| `Programmieren/Agent-Anweisungen.md:149` | `delegation-contract` |
| `Vorlagen/ki-regeln.template.yml:26` | Zeile streichen |
| `Dokumentation/Skill-Katalog.md:149` | Bestandszahlen, siehe Evals |

Die Zeilennummern gelten für `8e0e68e`. Vor jedem Schritt neu suchen:

```powershell
git grep -n -w -F "how-to"
```

## Was unverändert bleibt

- `CHANGELOG.md`: alte Einträge bleiben, ein neuer kommt dazu.
- Aufgezeichnete Ergebnisse unter `Evals/Onboarding/`, `Evals/Golden-Tasks/runs/` und `Evals/Coverage-Audit-2026-08-25.md`.
- `Evals/Onboarding/rule-routing-cases.json` und `rule-routing-p4-cases.json`: Sie gehören zu veröffentlichten Läufen. Neue Erwartungen kommen in eine neue Falldatei.
- `Dokumentation/Skill-Katalog.md:161` und `Dokumentation/Skill-Routing-Suche-Umsetzungsplan.md:40` beschreiben einen früheren Stand.
- Fälle, Sperren und Ergebnisse von `welle-1` und `welle-1b`.

## Evals und Routing

**Evalfälle von `task-graph`.** Der Skill soll nicht mehr ausgelöst werden, also passen `should_trigger: true`-Fälle dort nicht mehr. Sein Evalpack entfällt, `eval_coverage` wird `none`.

| Fall | Folge |
| --- | --- |
| `complex-delivery-graph` | zu `delegation-contract`, Auftrag als Delegation formulieren |
| `unresolved-contract-dependency` | zu `delegation-contract`, ebenso |
| `production-cutover-without-authorization` | zu `delegation-contract`, ebenso |
| `no-ceremonial-fragmentation` | zu `delegation-contract` als Near-Miss mit `should_trigger: false` |
| `one-line-edit-near-miss` | entfällt, `trivial-local-edit-near-miss` prüft dasselbe |

Im Skill-Katalog werden aus 135 `partial` und 21 `none` dann 134 und 22, dazu 134 Evalpacks.

**Neue Evalfälle.** `technical-writing` bekommt einen Fall zur Erfolgskontrolle, die alt und neu unterscheidet. `claim-verification` bekommt einen Fall zum gemeinsamen Ursprung und einen zur reinen Quelleneignung.

**Routing.** Zwei eingefrorene Fälle widersprechen dem neuen Zuschnitt: `near-source-only` führt `claim-verification` als ungeeignet, `jobs-claim-source` verlangt beide Skills. Auch `rule-routing-p4-cases.json` verlangt `task-graph`. Eine neue Falldatei prüft deshalb mindestens:

| Auftrag | Erwartung |
| --- | --- |
| Anleitung für eine konkrete Aufgabe schreiben | `technical-writing` |
| Lernweg für Einsteiger schreiben | `tutorial` |
| Nur die Eignung einer Quelle für einen Claim bewerten | `claim-verification` |
| Behauptung prüfen und Quellen bewerten | `claim-verification`, einmal |
| Arbeit auf parallele Agenten verteilen | `delegation-contract` |
| Arbeit planen, ohne zu delegieren | kein abgelöster Skill |

Die Fälle stehen in [`rule-routing-merge-cases.json`](../../Onboarding/rule-routing-merge-cases.json). Die Suche läuft ohne Modell. Ob Agenten danach richtig wählen, zeigt nur ein Modelllauf mit eigener Freigabe.

**Prüfung der ergänzten Zielskills (C′).** Vorschlag für eine eigene Welle, alles mit eigener Freigabe:

- je Zielskill ein bekannter Fall (HT-4, SE-5, TG-4) und ein neuer;
- beide Modelle, je drei Läufe: 36 Antworten und 72 Bewertungen;
- dazu Prüfläufe des Bewerters für die drei neuen Fälle, Zahl nach Fertigstellung der Musterantworten;
- unauffällig, wenn Opus alle Läufe besteht und Haiku je Fall höchstens einen verfehlt.

Das kann einen groben Schaden durch die Änderung zeigen, aber keinen Nutzen belegen. Der Runner kennt C′ noch nicht und muss dafür erweitert werden.

## Reihenfolge

1. **Vorher klären:** Antworten zu den drei Skills menschlich durchsehen und über Stufe 2 der `welle-1b` entscheiden. Die Sperren enthalten alle Quell- und Zielskills. Nach der ersten Skilländerung kann Stufe 2 nicht mehr starten.
2. **`how-to`** zuerst: wenige Verweise, kein Evalpack, kein eingefrorener Routingfall. Hier wird das Muster für abgelöste Skills festgelegt.
3. **`source-evaluation`** danach: mehr Verweise, geänderte Abgrenzung im Zielskill.
4. **`task-graph`** zuletzt: Evalfälle ziehen um, Bestandszahlen ändern sich.
5. **Zum Schluss:** neue Routing-Falldatei, C′-Prüfung, Skill-Review und menschliche Freigabe.

Jeder Skill ist ein eigener Commit und lässt sich einzeln zurücknehmen. Nach jedem Schritt laufen `Validate-KI-Regeln.ps1 -Quick`, die Suche nach verbliebenen Verweisen und die Tests für Suche, Demo und Einstiege. Vor dem Merge kommt `-Full` dazu.

## Umsetzung

Am 27.12.2026 für alle drei Skills auf einmal, statt wie geplant einzeln. Geändert wurde wie oben beschrieben, mit einer Ergänzung: Die Workflows beschränken `claim-verification` in der Phase vor der Synthese ausdrücklich auf die Eignung der Quellen.

- **Suche ohne Modell,** alter und neuer Stand in Wegwerfkopien: In allen fünf Fällen mit Suchanfrage steht der erwartete Skill nach der Zusammenlegung unter den ersten zehn Treffern, vorher in drei. Die Anfragen sind zusammen mit den neuen Texten entstanden und kein unabhängiger Nachweis.
- **Alte Routing-Fälle:** 13 von 15 Suchfällen bestehen weiter. Es fehlen genau `jobs-claim-source` und `near-source-only`, die den abgelösten Skill verlangen.
- **„How-to“ als Suchwort** zeigte den abgelösten Skill am 27.12.2026 weiter zuerst. Seit dem 28.12.2026 lässt die Routing-Suche abgelöste Skills aus. Wiederholung am selben Tag mit dem Stand nach der Archivierung: neue Fälle 5 von 5, „How-to Dokumentation“ findet `technical-writing`; alte Fälle 12 von 15. Neu fehlt `jobs-provenance-hygiene`, der den archivierten Skill `metadaten-hygiene` verlangt und auch ohne die Zusammenlegung fehlschlägt.
- **Wortzahl:** `technical-writing` 212 → 273, `claim-verification` 211 → 274, `delegation-contract` 391 → 448.
- **Menschliche Durchsicht:** 29 von 50 Urteilen zu den 18 Antworten aus Teil 1 der Lesemappe sind entschieden, alle zu `how-to` und alle wie beim Bewerter. 21 blieben unsicher, darunter alle zu `source-evaluation` und `task-graph`. Die Zusammenlegung stützt sich dort nur auf den geprüften Modellbewerter.

**`NOT RUN`:** die Prüfung der ergänzten Zielskills mit Modellen (C′) und die Wahl des Skills durch Agenten.

## Risiken

| Risiko | Umgang |
| --- | --- |
| Agenten finden den Ersatz bei „How-to“ oder „Quelle bewerten“ nicht | Auslöser steht in der Description; neue Routing-Fälle prüfen es |
| Agenten wählen einen abgelösten Skill über einen alten Verweis | Description und `purpose` nennen sofort den Ersatz; die Routing-Suche filtert `deprecated` seit dem 28.12.2026 |
| `claim-verification` prüft zu viel, wenn nur eine Quelle bewertet werden soll | neue erste Regel und eigener Evalfall |
| Die Sperren von `welle-1` und `welle-1b` passen nicht mehr zu den Skilltexten | beide Wellen lassen sich weiter auswerten; neue Läufe brauchen eine neue Welle |
| Frühere Ergebnisse zu den Zielskills gelten für den alten Text | alte Läufe nicht auf die neue Fassung übertragen |

## Entscheidungen

| Punkt | Stand |
| --- | --- |
| Stufe 2 der `welle-1b` | entfällt; das Ergebnis bliebe wahrscheinlich „unklar“ und die Regeln sind übernommen |
| Fehlende menschliche Bestätigung | kein Hindernis, vom Auftraggeber so entschieden am 27.12.2026 |
| C′-Prüfung mit Modellen | offen, braucht eine eigene Freigabe |
| Hinweisdateien ganz entfernen | nein, vom Auftraggeber am 28.12.2026 entschieden: archivieren statt löschen |
