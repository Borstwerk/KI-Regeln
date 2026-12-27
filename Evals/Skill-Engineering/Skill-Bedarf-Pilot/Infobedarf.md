# SB-01 – Welche Informationen steuern die 14 übrigen Skills bei?

**Status:** Einschätzung nach dem Lesen, **kein Messergebnis** · Modellläufe `NOT RUN` · 27.12.2026 · Stand der Skills: `db0a727`

Der [Pilotplan SB-01](README.md) nennt 18 Kandidaten. Vier sind gemessen: `how-to`, `source-evaluation`, `task-graph` und `requirements-review`. Hier geht es um die anderen 14 und um eine andere Frage: Was muss ein Agent wissen, damit die Aufgabe gelingt, und liefert der Skill das?

**Kurz gesagt**

- **Keiner der 14 Skills enthält eine Tatsache, die ein aktuelles Modell nicht wissen kann.** Das ist so gewollt: Konkrete Wahrheit soll laut [`AGENTS.md`](../../../AGENTS.md) im Projekt bleiben.
- Ihr möglicher Wert liegt deshalb in drei Dingen: Grenzen setzen, auf Fallen hinweisen und die richtigen Angaben abfragen.
- **Beim Abfragen sind sie schwach.** Fünf der 14 fragen gar nichts Lokales ab. Die übrigen nennen Stichworte wie „Marke“ oder „Quellen“, aber keiner sagt, wo die Angabe im Projekt steht.
- **Empfehlung:** zehn zusammenlegen, zwei kürzen, zwei erst messen. Unverändert bleibt keiner.

Diese Datei ändert keinen Skill und keinen Reifegrad.

## Inhalt

- Übersicht
- So wurde zugeordnet
- Was allen fehlt
- Recherche
- Dokumentation
- Social Media
- Agentenarbeit
- Wissensmanagement
- Arbeitsweisen
- Reihenfolge für die nächsten Schritte
- Grenzen dieser Prüfung

## Übersicht

| Kandidat | Empfehlung (Einschätzung) | Ziel | Wichtigste Angabe, die heute nicht abgefragt wird |
| --- | --- | --- | --- |
| `web-search` | erst messen | offen, `deep-research` passt schlecht | welche Version oder Umgebung beim Nutzer gilt |
| `research-plan` | zusammenlegen | `deep-research` | was schon bekannt oder entschieden ist |
| `research-synthesis` | zusammenlegen | `deep-research` | wonach entschieden wird und was am meisten zählt |
| `docs-plan` | kürzen | bleibt | welche Quelle bei einem Widerspruch gilt |
| `tutorial` | zusammenlegen | `technical-writing` | wo Einsteiger bisher hängen bleiben |
| `explanation-docs` | zusammenlegen | `technical-writing` | wo Entscheidungsgründe stehen oder wer sie kennt |
| `content-presence-baseline` | zusammenlegen | `content-presence-review` | Sondereffekte wie bezahlte Reichweite oder gelöschte Beiträge |
| `platform-content-adaptation` | zusammenlegen | `social-content-design` | Beispiele für den eigenen Ton |
| `content-repurposing` | zusammenlegen | `social-content-design` | was gesperrt ist und wer zugestimmt hat |
| `context-audit` | zusammenlegen | `context-engineering` | was sich zeitgleich geändert hat und was nicht gekürzt werden darf |
| `context-compaction` | erst messen | offen, eher `session-handoff` | welche Vorgaben auf keinen Fall verloren gehen dürfen |
| `knowledge-distill` | zusammenlegen | `knowledge-ingest` | wie eine Notiz in dieser Wissensbasis aussehen muss |
| `knowledge-base-review` | kürzen | bleibt | wofür die Wissensbasis da ist und wie viel geprüft werden soll |
| `ziel-reflexions-loop` | zusammenlegen | `reflektierender-dialog` | was schon versucht wurde und wie es ausging |

Bei vier Skills weicht die Empfehlung vom bisher geplanten Ziel ab: `web-search`, `docs-plan`, `context-compaction` und `knowledge-base-review`. Die Gründe stehen beim jeweiligen Skill.

**Zahl der Regeln je Art**

| Kandidat | Ziel | Lokales Wissen | Grenzen | Fallen | Handwerk | Summe |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `web-search` | 3 | 0 | 3 | 3 | 5 | 14 |
| `research-plan` | 3 | 2 | 3 | 0 | 7 | 15 |
| `research-synthesis` | 3 | 1 | 4 | 2 | 6 | 16 |
| `docs-plan` | 2 | 4 | 1 | 0 | 6 | 13 |
| `tutorial` | 2 | 1 | 1 | 2 | 7 | 13 |
| `explanation-docs` | 2 | 0 | 4 | 0 | 6 | 12 |
| `content-presence-baseline` | 1 | 3 | 5 | 0 | 2 | 11 |
| `platform-content-adaptation` | 0 | 2 | 2 | 4 | 2 | 10 |
| `content-repurposing` | 1 | 0 | 3 | 1 | 4 | 9 |
| `context-audit` | 3 | 1 | 3 | 2 | 7 | 16 |
| `context-compaction` | 5 | 0 | 4 | 1 | 5 | 15 |
| `knowledge-distill` | 2 | 2 | 2 | 0 | 3 | 9 |
| `knowledge-base-review` | 1 | 0 | 2 | 0 | 1 | 4 |
| `ziel-reflexions-loop` | 2 | 3 | 4 | 0 | 7 | 16 |
| **Summe** | **30** | **19** | **41** | **15** | **68** | **173** |

Die Zahlen zeigen, woraus ein Skill besteht. Sie sagen nicht, wie gut oder wichtig er ist.

## So wurde zugeordnet

| Art | Frage |
| --- | --- |
| **Ziel** | Woran erkennt man, dass die Aufgabe erledigt ist? |
| **Lokales Wissen** | Was wissen nur Projekt oder Nutzer? Es zählt schon, wenn der Skill danach fragt. |
| **Grenzen** | Was darf der Agent nicht, wann muss er stoppen oder nachfragen? |
| **Fallen** | Was sieht man dem Material nicht an? |
| **Handwerk** | Was kann ein aktuelles Modell vermutlich ohne Anweisung? |

- Zahlen in Klammern sind Zeilen der jeweiligen `SKILL.md`. Jede Regel steht genau einmal in der Tabelle.
- Eine zusammengehörige Liste zählt als eine Regel. Listen, die das Ergebnis beschreiben, zählen als Ziel.
- Nicht gezählt sind Description, Zweck, Auslöser („Verwenden wenn“) und Leitsätze, weil sie Regeln nur wiederholen oder die Auswahl des Skills betreffen.
- „Grenze“ oder „Falle“ heißt nicht, dass ein Modell daran scheitert. Im Pilot hielt Opus 5.6 vergleichbare Grenzen auch ohne Skill ein.
- Vier Kandidaten verlangen zusätzliche Dokumente. Diese bleiben in jedem Fall bestehen; was sie beitragen, steht beim Skill.

## Was allen fehlt

**1. Der Ort der Angaben.** Für Social Media gibt es im [Projektmanifest](../../../Vorlagen/ki-regeln.template.yml) bereits den Block `content_presence_context` (Zeile 258–267) mit Zielen, Zielgruppen, Tonfall, Plattformrollen, Rechten und Freigaben. Kein einziger Skill verweist darauf. Ähnliche Blöcke gibt es für Requirements (234) und Architektur (246), aber keine für Dokumentation, Recherche und Wissensbasis.

**2. Was passiert, wenn die Angabe fehlt.** Nur wenige Skills sagen das, zum Beispiel `docs-plan` (41) und `platform-content-adaptation` (25). Ein gutes Muster steht in [`prompt-engineering`](../../../Arbeitsweisen/Skills/prompt-engineering/SKILL.md) (22–28): erforderliche und optionale Angaben trennen, Fehlendes als Platzhalter oder Rückfrage behandeln, nur entscheidende Fragen stellen.

**3. Vorschlag für einen kurzen Baustein** in den verbleibenden Skills:

```markdown
## Angaben aus dem Projekt

Zuerst im Auftrag, dann in den Projektregeln oder im Projektmanifest nachsehen.
Nur fragen, wenn die Antwort das Ergebnis ändert. Fehlt sie weiter, als offen nennen.

- <Angabe 1>
- <Angabe 2>
```

Ob Agenten das Manifest von sich aus lesen, ist nicht geprüft. Der Baustein muss den Ort deshalb ausdrücklich nennen.

## Recherche

### `web-search`: erst messen

[Skill](../../../Recherche/Skills/web-search/SKILL.md) · geplantes Ziel: [`deep-research`](../../../Recherche/Skills/deep-research/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | knapp antworten und belegen (20); Stopp, sobald die Frage beantwortet ist (32); Antwort, Einordnung, Quellen, Unsicherheit (36–39) |
| Lokales Wissen | keine |
| Grenzen | nicht unnötig Deep Research starten (25); keine Quelle aus der Erinnerung erfinden (26); Widerspruch nachprüfen oder benennen (28) |
| Fallen | Suchtreffer sind nur Hinweise (17); Datum, Version und Zusammenhang prüfen (19); „nicht gefunden“ ist nicht „existiert nicht“ (27) |
| Handwerk | Frage formulieren (14); Aktualität und Primärquelle bestimmen (15); wenige gezielte Suchen (16); Quelle öffnen (18); Primärquelle bevorzugen (24) |

**Begründung:** Die Fallen sind allgemein bekannt und stehen auch in [Web-Sicherheit und Retrieval](../../../Recherche/Web-Sicherheit-und-Retrieval.md) (66–75) und in `claim-verification` (44, 46). Der Skill könnte also ganz entfallen. Gegen `deep-research` als Ziel spricht: Dieser Skill gilt für „größere Research-Aufträge“ (3), `web-search` soll genau das vermeiden (25). Nach einer Zusammenlegung könnten kleine Fragen eine große Recherche auslösen. WS-1 bis WS-3 klären, ob ein Ersatz überhaupt nötig ist. Echte Suche prüfen sie allerdings nicht, weil das Material beiliegt.

**Sollte abfragen:** Version, Land oder Umgebung, für die die Antwort gelten soll; Quellen, die im Projekt als verbindlich gelten; was nicht in eine Suchanfrage darf.

### `research-plan`: zusammenlegen mit `deep-research`

[Skill](../../../Recherche/Skills/research-plan/SKILL.md) · Ziel: [`deep-research`](../../../Recherche/Skills/deep-research/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | festlegen, woran ausreichende Abdeckung erkennbar ist (20); Angaben je Teilfrage (25–32); Stopp, sobald gezielt gesucht werden kann (44) |
| Lokales Wissen | Hauptfrage und Entscheidungszweck klären (14); nötige Aktualität festlegen (19) |
| Grenzen | markieren, was nicht dazugehört (21); nicht suchen, bevor die Hauptfrage klar ist (36); die gewünschte Antwort nicht vorwegnehmen (40) |
| Fallen | keine |
| Handwerk | Recherche-Art wählen (15); Teilfragen bilden (16); andere Blickwinkel ergänzen (17); Quellenarten zuordnen (18); verschiedene Blickwinkel statt Umformulierungen (37); Plan darf sich ändern (38); kleine Fragen nicht zerlegen (39) |

**Begründung:** `deep-research` setzt Hauptfrage, Plan, Aktualität und Umfang bereits voraus (14–17), sagt aber nicht, was zu tun ist, wenn sie fehlen. Genau diese Lücke füllt `research-plan`. Beides gehört in einen Skill.

**Mitnehmen:** Zweck klären, bevor gesucht wird (14, 36); Kriterium für ausreichende Abdeckung je Teilfrage (20); Antwort nicht vorwegnehmen (40). Dazu ein Satz: Ist nur ein Plan bestellt, wird nicht recherchiert.

**Sollte abfragen:** was schon bekannt, geprüft oder entschieden ist; wer mit dem Ergebnis entscheidet und bis wann; harte Ausschlüsse wie Budget, Land oder Anbieter; interne Quellen.

### `research-synthesis`: zusammenlegen mit `deep-research`

[Skill](../../../Recherche/Skills/research-synthesis/SKILL.md) · Ziel: [`deep-research`](../../../Recherche/Skills/deep-research/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | Abdeckung bewerten (30); Lücken für die Nachrecherche markieren (31); Erkenntnisse, Unsicherheiten, Konflikte, Lücken und Quellen sichtbar (52–58) |
| Lokales Wissen | Funde, Belege und Hauptfrage müssen vorliegen (14–16) |
| Grenzen | Widersprüche sichtbar lassen (28); Fazit erst bei ausreichender Abdeckung (32); keine Gegenposition unterschlagen (37); Empfehlung nicht als Fakt darstellen (38) |
| Fallen | Zusammenhang belegt oder nur plausibel? (29); wiederholte Quellen nicht mehrfach zählen (40) |
| Handwerk | nach Erkenntnis ordnen (20); Fakt, Deutung und Konflikt trennen (21–26); übereinstimmende Belege zusammenfassen (27); nicht Quelle für Quelle aufzählen (36); Wichtiges vor Vollständigkeit (39); passende Form wählen (44–50) |

**Begründung:** `deep-research` prüft Unabhängigkeit (27) und Abdeckung (28), glättet keine Widersprüche (38) und verlangt fast dasselbe Ergebnis (54–62). Danach übergibt es an `research-synthesis` (30), obwohl kaum noch etwas Neues kommt.

**Mitnehmen:** Empfehlung als Empfehlung kennzeichnen (38); nur plausible Zusammenhänge so benennen (29); kein Fazit über offene Lücken hinweg (32).

**Zu beachten:** `deep-research` ist im Katalog als `web-required` eingetragen. Zusammenführen geht aber auch ohne Web, wenn die Funde schon vorliegen. Description und Eintrag müssen das künftig erlauben. Fünf Skills verweisen im Katalog auf `research-synthesis`, unter anderem `unternehmensanalyse` und `knowledge-synthesis`.

**Sollte abfragen:** Kriterien der Entscheidung und ihr Gewicht; ob eine Empfehlung gewünscht ist; wer das Ergebnis liest; welche Unsicherheit noch vertretbar ist.

## Dokumentation

### `docs-plan`: kürzen

[Skill](../../../Dokumentationserstellung/Skills/docs-plan/SKILL.md) · geplantes Ziel: [`technical-writing`](../../../Dokumentationserstellung/Skills/technical-writing/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | festlegen, wie Beispiele, Links und Fakten geprüft werden (20); Inhalt des Kurzplans (25–35) |
| Lokales Wissen | Leser und Situation (14); Vorwissen und gewünschtes Ergebnis (15); maßgebliche Quellen (18); Zuständige und Anlass für Änderungen (21) |
| Grenzen | fehlende Quelle sichtbar machen, nicht auffüllen (41) |
| Fallen | keine |
| Handwerk | Dokumentart wählen (16); Lernen, Tun, Nachschlagen oder Verstehen zuordnen (17); Gliederung planen (19); Aufbau nicht aus Gewohnheit wählen (39); Dokumentart und Zweck getrennt entscheiden (40); Kleines nicht überplanen (42) |

**Begründung:** Von allen 14 fragt dieser Skill am meisten Lokales ab. `technical-writing` setzt diese Angaben voraus (14–16), sammelt sie aber nicht ein. Außerdem steht `docs-plan` im [Ablauf für Dokumentation](../../../Workflows/Technische-Dokumentation.md) (10–14) ganz vorn, auch vor `readme`, `adr`, `runbook` und `reference-docs`. In `technical-writing` käme die Abfrage für diese vier zu spät.

**Bleiben sollte** ein kurzer Fragebogen: 14, 15, 18, 20, 21 und 41, ergänzt um die Fragen unten. Das Handwerk kann entfallen; es steht in [Dokumenttypen und Diátaxis](../../../Dokumentationserstellung/Dokumenttypen-und-Diataxis.md).

**Sollte abfragen:**

- Welche Quelle gilt, wenn sich zwei widersprechen? Die [Vorrangregel](../../../Dokumentationserstellung/Source-of-Truth-und-Fachkorrektheit.md) „muss lokal definiert werden“ (66), aber kein Schritt fragt danach.
- Für welche Version gilt das Dokument, wo erscheint es und ist es öffentlich oder intern?
- Gibt es feste Begriffe, und wer gibt das Dokument frei?

### `tutorial`: zusammenlegen mit `technical-writing`

[Skill](../../../Dokumentationserstellung/Skills/tutorial/SKILL.md) · Ziel: [`technical-writing`](../../../Dokumentationserstellung/Skills/technical-writing/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | sichtbares Ergebnis nach wichtigen Schritten (18); die Zielgruppe schafft es ohne weitere Hilfe (32) |
| Lokales Wissen | Lernziel und Zielgruppe (14) |
| Grenzen | selbst durchspielen oder Ungeprüftes kennzeichnen (21) |
| Fallen | keine Zwischenschritte auslassen, die nur dem Autor selbstverständlich sind (27); Beispiele müssen zum aktuellen Stand passen (28) |
| Handwerk | nur nötige Voraussetzungen (15); ein kleiner durchgehender Weg (16); konkrete Schritte (17); Erklärungen begrenzen (19); Hintergrund verlinken (20); Lernen durch Tun (25); keine lange Referenz im Lernweg (26) |

**Begründung:** `technical-writing` verlangt seit der Aufnahme von `how-to` Voraussetzungen, Reihenfolge und erwartete Ergebnisse (32–34). Auch ungeprüfte Beispiele muss es kennzeichnen (42). Es fehlt nur das Eigene am Lernen.

**Mitnehmen:** ein durchgehender Weg zum ersten Erfolg (16); selbstverständliche Zwischenschritte ausschreiben (27); fertig, wenn die Zielgruppe es ohne Hilfe schafft (32).

**Sollte abfragen:** wo Einsteiger erfahrungsgemäß scheitern; Ausgangszustand des Rechners oder Kontos; ob es eine Umgebung zum Durchspielen gibt; ob am Ende etwas aufgeräumt werden muss oder Kosten entstehen. Vorwissen, Zugang und Ausgangszustand stehen schon in der [Vorlage](../../../Dokumentationserstellung/Vorlagen/Tutorial.template.md) (9–11), auf die der Skill nicht verweist.

### `explanation-docs`: zusammenlegen mit `technical-writing`

[Skill](../../../Dokumentationserstellung/Skills/explanation-docs/SKILL.md) · Ziel: [`technical-writing`](../../../Dokumentationserstellung/Skills/technical-writing/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | Verständnisfrage festlegen (14); der Leser kann Zusammenhang und Folgen wiedergeben (31) |
| Lokales Wissen | keine |
| Grenzen | Fakt und Deutung trennen (18); Aussagen zu Architektur und Geschichte prüfen (20); keine nachträglich erfundene Begründung (26); nicht dokumentierte Gründe kennzeichnen (27) |
| Fallen | keine |
| Handwerk | mit Kontext beginnen (15); Kern erklären (16); Alternativen zeigen (17); Schritte verlinken (19); „Warum“ beantworten (24); keine versteckte Anleitung (25) |

**Begründung:** Der wertvolle Teil ist eine einzige Grenze: keine Gründe erfinden. Code und Diagramme zeigen, *was* gebaut wurde, aber selten *warum*. `technical-writing` verbietet erfundene Funktionen, Parameter, Befehle und Betriebswege (39), aber keine erfundenen Gründe.

**Mitnehmen:** 26 und 27 als eine Regel; dazu: erklären statt anleiten (25).

**Sollte abfragen:** wo Entscheidungen festgehalten sind; wer den Grund noch kennt; welche Alternativen verworfen wurden; ob die Entscheidung noch gilt. Heute fragt der Skill nichts davon, obwohl genau das die Aufgabe entscheidet.

## Social Media

Alle drei Kandidaten sollten auf `content_presence_context` verweisen, auch wenn sie im Ziel aufgehen.

### `content-presence-baseline`: zusammenlegen mit `content-presence-review`

[Skill](../../../Social-Media-und-Content-Praesenz/Skills/content-presence-baseline/SKILL.md) · Ziel: [`content-presence-review`](../../../Social-Media-und-Content-Praesenz/Skills/content-presence-review/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | Übersicht, belegter Iststand, Zahlen mit Lücken, Abweichungen (23–26) |
| Lokales Wissen | Ziele, Zielgruppe, Marke und Konten bestimmen (14); Profile, Links und bisherige Beiträge lesen (15); vorhandene Zahlen getrennt festhalten (17) |
| Grenzen | Ist, Soll, Annahme und fehlenden Beleg trennen (18); keine Änderungen (27); kein Vergleich ohne Quelle (31); keine Ursache ohne Zahlen (32); nichts automatisch ändern (33) |
| Fallen | keine |
| Handwerk | Themen, Formate und Takt erfassen (16); Abweichungen und offene Fragen ordnen (19) |

**Begründung:** Beide Skills lesen nur, nutzen dasselbe Material und ersetzen fehlende Zahlen nicht (Ziel: 27, 33). Der Unterschied: Der eine beschreibt, der andere urteilt.

**Mitnehmen:** Auf Wunsch nur den Iststand liefern, ohne Urteil; Ist, Soll und Annahme trennen (18); kein Vergleich ohne Quelle (31). Sonst bekommt jemand, der nur eine Bestandsaufnahme will, ein `BLOCKED`.

**Sollte abfragen:** welche Konten dazugehören, auch stillgelegte und persönliche; welcher Zeitraum zählt; bezahlte Reichweite, Kampagnen und gelöschte Beiträge, die man dem Profil nicht ansieht; wer Zugriff auf die Zahlen hat.

### `platform-content-adaptation`: zusammenlegen mit `social-content-design`

[Skill](../../../Social-Media-und-Content-Praesenz/Skills/platform-content-adaptation/SKILL.md) · Ziel: [`social-content-design`](../../../Social-Media-und-Content-Praesenz/Skills/social-content-design/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | keine |
| Lokales Wissen | Zielplattform und ihre Rolle (15); gegen Tonfall, Marke und Barrierefreiheit prüfen (19) |
| Grenzen | unveränderliche Aussagen markieren (14); unbekanntes Limit prüfen oder als ungeprüft nennen (25) |
| Fallen | aktuelle technische Limits prüfen (16); Gepflogenheiten ändern sich (18); keine Postingzeiten oder Hashtagzahlen aus der Erinnerung (23); keine Aussagen zum Ranking ohne aktuellen Beleg (24) |
| Handwerk | Länge, Aufbau und Einstieg neu wählen (17); nicht überall denselben Text verwenden (26) |

**Begründung:** Hier ist der Anteil an Fallen am größten. Zeichenlimits und Ranking ändern sich, und ein Modell merkt nicht, dass sein Wissen veraltet ist. Der Skill liefert die aktuellen Werte nicht, er schickt nur zum Nachsehen. Dafür genügen im Ziel zwei Sätze. Woran man eine gelungene Fassung erkennt, sagt der Skill nicht.

**Mitnehmen:** Aussage und Einschränkungen bleiben in jeder Fassung gleich (14); Limits und Plattformregeln aktuell prüfen, sonst als ungeprüft nennen (16, 23–25 zusammengefasst).

**Sollte abfragen:** zwei bis drei eigene Beiträge als Muster für den Ton; Pflichthinweise und Regeln für Links; ob ein Bildtext nötig ist; welche Plattformen wirklich genutzt werden.

### `content-repurposing`: zusammenlegen mit `social-content-design`

[Skill](../../../Social-Media-und-Content-Praesenz/Skills/content-repurposing/SKILL.md) · Ziel: [`social-content-design`](../../../Social-Media-und-Content-Praesenz/Skills/social-content-design/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | Zuordnung, Entwürfe, Quellenbezug und Risiken (25) |
| Lokales Wissen | keine |
| Grenzen | Kontext ergänzen, aber keine Fakten erfinden (19); Herkunft und Kennzeichnung erhalten (20); Veröffentlichung getrennt freigeben (21) |
| Fallen | Aussagen, Zitate, Zahlen und Rechte prüfen (16) |
| Handwerk | Quelle direkt lesen (14); tragfähige Aussagen auswählen (15); nach Aussage und Medium wählen (17); neu aufbauen statt kopieren (18) |

**Begründung:** Das Ziel verbietet schon erfundene Zahlen und Zitate (25), markiert Rechte und Kennzeichnung (21) und veröffentlicht nichts (27). Es fehlen der Weg zurück zur Quelle und die Sperren.

**Mitnehmen:** jede Ableitung nennt ihre Fundstelle (20, 25); Zitate bleiben wörtlich; gesperrte Stellen nicht verwenden; fremde Inhalte nicht leicht verändert als eigene ausgeben (Description, 3).

**Zu beachten:** Der Kandidat gilt auch für Newsletter und Blog, das Ziel nur für Social Media. Entweder wird die Description erweitert, oder diese Fälle gehen an die Schreib-Skills.

**Sollte abfragen:** ob Gäste, Kunden oder Mitarbeitende zugestimmt haben; was vertraulich oder gesperrt ist; ob Sponsoring im Spiel war; was daraus schon veröffentlicht wurde. Rechte und Zustimmung sieht man einem Transkript meist nicht an. „Rechte prüfen“ (16) hilft nur, wenn jemand diese Angabe liefert.

## Agentenarbeit

### `context-audit`: zusammenlegen mit `context-engineering`

[Skill](../../../Agentenarbeit/Skills/context-audit/SKILL.md) · Ziel: [`context-engineering`](../../../Agentenarbeit/Skills/context-engineering/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | Vergleich vorher und nachher festlegen (41); Inventar, größte Posten, Vorschläge, Messplan (45–50); klar ist, was reduziert und wie die Qualität geprüft wird (62) |
| Lokales Wissen | Aufgabe, Kontextquellen, Werkzeuge, Messwerte und beobachtete Fehler erfassen (21–30) |
| Grenzen | Dateigröße nur als Schätzung ausgeben (55); sensible Inhalte nicht unnötig kopieren (57); Beobachtung und Vermutung trennen (58) |
| Fallen | keine allgemeingültigen Token-Grenzen (54); weniger Tokens heißt nicht bessere Qualität (56) |
| Handwerk | Inventar erstellen (34); Anteile bestimmen (35); nach Bedeutung und Aktualität prüfen (36); Dubletten und Altstände markieren (37); später Ladbares erkennen (38); Verdichtung oder Übergabe erkennen (39); nach Wirkung ordnen (40) |

**Begründung:** Das Ziel deckt vieles ab: Dubletten und Altstände (29), keine Einsparung ohne Qualitätsprüfung (42), sensible Daten (44) und Angaben des Anbieters (45). Die drei Pflichtdokumente liefern den Hintergrund. Sie sollten im Ziel nur gelesen werden, wenn ein Problem untersucht wird.

**Mitnehmen:** Vergleich vorher und nachher (41, 62); Schätzung kennzeichnen (55); Beobachtung und Vermutung trennen (58); keine erfundenen Grenzwerte (54).

**Zu beachten:** `AGENTS.md` (49) nennt den Skill namentlich und ist der Einstieg für jeden Agenten. Der Satz muss sich mitändern.

**Sollte abfragen:** was sich zur selben Zeit geändert hat, etwa Modell, Werkzeuge oder Aufgabe; welche Teile verbindlich sind und bleiben müssen; woran man merkt, dass die Qualität gleich geblieben ist. Den ersten Punkt nennt nur [Context Rot und Signalqualität](../../../Agentenarbeit/Context-Rot-und-Signalqualitaet.md) (70), nicht der Skill.

### `context-compaction`: erst messen

[Skill](../../../Agentenarbeit/Skills/context-compaction/SKILL.md) · geplantes Ziel: [`context-engineering`](../../../Agentenarbeit/Skills/context-engineering/SKILL.md), besser passt [`session-handoff`](../../../Agentenarbeit/Skills/session-handoff/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | sammeln, was erhalten bleiben muss (22); Verlustprüfung (26); möglichst Fortsetzung testen (27); Vorgaben, Entscheidungen, Blocker, Fehlversuche, Quellen, Belege, Freigaben, nächster Schritt (31–38); angeben, was erhalten und entfernt wurde (51–56) |
| Lokales Wissen | keine |
| Grenzen | Fakt, Vermutung und Altstand trennen (25); nicht ausgeführte Prüfungen nicht als bestanden melden (44); Vermutungen nicht zu Fakten machen (45); Rohstand nicht nur zum Sparen löschen (46) |
| Fallen | auch eine eingebaute Verdichtung der Laufzeit muss geprüft werden (47) |
| Handwerk | Stand und nächsten Schritt bestimmen (21); Überflüssiges erkennen (23); Kurzfassung erstellen (24); nicht maximal kürzen (42); erst Vollständigkeit, dann Kürze (43) |

**Begründung:** Ein Fehler fällt hier nicht auf. Geht eine offene Freigabe oder ein nicht gelaufener Test verloren, arbeitet der Agent einfach weiter. Deshalb rate ich, CC-1 bis CC-3 zu messen, bevor etwas wegfällt.

**Zum Ziel:** `session-handoff` verlangt fast dieselbe Liste (33–44) und dieselben Grenzen zu Freigaben, Vermutungen und Tests (48–51). Es fehlen dort nur feste Vorgaben als eigener Punkt und die Angabe, was entfernt wurde. In `context-engineering` steht die Liste nicht im Skill selbst, nur im [Pflichtdokument](../../../Agentenarbeit/Context-Engineering.md) (118–132). Im Vergleich sollte als Variante C deshalb `session-handoff` laufen.

**Sollte abfragen:** welche Vorgaben auf keinen Fall verloren gehen dürfen; ob und wo der volle Verlauf aufbewahrt werden darf (46 setzt das voraus, fragt aber nicht); ob derselbe Agent weiterarbeitet oder ein anderer.

## Wissensmanagement

### `knowledge-distill`: zusammenlegen mit `knowledge-ingest`

[Skill](../../../Wissensmanagement/Skills/knowledge-distill/SKILL.md) · Ziel: [`knowledge-ingest`](../../../Wissensmanagement/Skills/knowledge-ingest/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | Aussagen mit ihrer Herkunft verbinden (17); die Basis ist besser nutzbar, nicht nur größer (29) |
| Lokales Wissen | Quellen und Herkunft lesen (12); vorhandene passende Einheiten suchen (14) |
| Grenzen | Belegtes, Deutung und Schlussfolgerung trennen (16); Konflikte sichtbar markieren (19) |
| Fallen | keine |
| Handwerk | wiederverwendbare Aussagen bestimmen (13); sinnvolle Größe wählen (15); lieber ergänzen als neu anlegen (18) |

**Begründung:** Wer eine Quelle aufnimmt, muss sie auch verdichten. Der [Ablauf](../../../Workflows/Wissensbasis-Aufbauen-und-Pflegen.md) (13–14, 31–32) ruft beide Skills immer direkt nacheinander auf. Suchen vor dem Anlegen, Herkunft und Widersprüche stehen schon im Ziel (14–17, 25).

**Mitnehmen:** Einheiten für sich verständlich, aber nicht zerstückelt (15), mit Verweis auf [Wissenseinheiten und Granularität](../../../Wissensmanagement/Wissenseinheiten-und-Granularitaet.md); Belegtes und Schlussfolgerung trennen (16).

**Sollte abfragen:** Aufbau, Pflichtfelder, Benennung und Ablageort einer Notiz; welche Quelle bei Konflikten Vorrang hat; was nicht gespeichert werden darf; ob direkt geschrieben werden darf oder ein Vorschlag genügt. Ohne die ersten vier Angaben passt auch eine gute Notiz nicht in den Bestand.

### `knowledge-base-review`: kürzen

[Skill](../../../Wissensmanagement/Skills/knowledge-base-review/SKILL.md) · geplantes Ziel: [`knowledge-maintenance`](../../../Wissensmanagement/Skills/knowledge-maintenance/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | Urteil, Funde, Stärken, Reparaturpakete, Lücken, freigabepflichtige Schritte (31–36) |
| Lokales Wissen | keine |
| Grenzen | nur lesen, wenn nichts anderes beauftragt ist (10); Funde belegen, Stichprobe nicht als Vollprüfung ausgeben (27) |
| Fallen | keine |
| Handwerk | zehn Prüfbereiche (14–23) |

**Begründung:** Die zehn Prüfbereiche sind Handwerk; das meiste davon steht auch in [Qualität, Dubletten, Orphans und Drift](../../../Wissensmanagement/Qualitaet-Dubletten-Orphans-und-Drift.md) (7–18). Wichtig sind nur die beiden Grenzen. Gerade die erste wäre im Ziel schlecht aufgehoben: `knowledge-maintenance` darf reparieren (16), dieser Skill soll nur lesen. Aus „prüfe bitte“ sollte nicht durch eine Zusammenlegung „prüfe und ändere“ werden. Außerdem trennt die Sammlung auch sonst Prüfen und Ändern, etwa bei `docs-review`.

**Bleiben sollten:** 10, 27 und das Ergebnis (31–36), ein Verweis auf das Dokument statt der Liste und die Fragen unten.

**Sollte abfragen:** wofür die Wissensbasis da ist und wer sie nutzt; Umfang und gewünschte Stichprobe; vereinbarter Aufbau; sensible Bereiche; ab wann ein Eintrag als veraltet gilt. Ohne Zweck lässt sich kein Gesamturteil begründen.

## Arbeitsweisen

### `ziel-reflexions-loop`: zusammenlegen mit `reflektierender-dialog`

[Skill](../../../Arbeitsweisen/Skills/ziel-reflexions-loop/SKILL.md) · Ziel: [`reflektierender-dialog`](../../../Arbeitsweisen/Skills/reflektierender-dialog/SKILL.md)

| Art | Regeln |
| --- | --- |
| Ziel | vorher festlegen, woran ein Nutzen erkennbar wäre (21); Ziel, Hindernis, nächster Versuch, Kriterium, Frage für später (80–87) |
| Lokales Wissen | Ziel oder Richtung klären (16); persönliche Bedeutung (17); tatsächliches Hindernis (18) |
| Grenzen | Durchführung nicht zerreden (22); aus einem Fehlversuch keine Charaktereigenschaft ableiten (51); nicht weiter planen, wenn ein Versuch klar ist (64); keine künstliche Motivation oder Gewissheit (89) |
| Fallen | keine |
| Handwerk | kleinen Schritt wählen (19); Wenn-Dann-Plan (20); vier Fragen zur Auswertung (23–27); vereinfachen, verstärken oder verwerfen (28); Format mit Beispielen (32–45); Fragen nach einem Fehlversuch (53–60); Begleitung verringern (68–76) |

**Begründung:** Über Ziel, Bedeutung und Hindernis weiß nur der Mensch Bescheid; der Skill fragt richtig danach. Wenn-Dann-Pläne sind bekanntes Handwerk und stehen ausführlich in [Zielarbeit und Umsetzung](../../../Arbeitsweisen/Zielarbeit-und-Umsetzung.md) (62–83). Das Ziel hat dieselben Grenzen gegen vorschnelle Urteile (57–62) und kennt den kleinen nächsten Versuch (29).

**Mitnehmen:** Erfolgszeichen vorher festlegen (21); anfangen statt weiter planen (64); nach einem Fehlversuch Plan und Hindernis prüfen, nicht die Person (51). Dazu ein Verweis auf das Dokument, wenn es um Umsetzung geht. Wer schon weiß, was er will, soll nicht erst in ein Reflexionsgespräch geführt werden.

**Zu beachten:** Der Description fehlt ein „Verwenden bei“. Agenten finden den Skill dadurch vermutlich schlechter.

**Sollte abfragen:** was schon versucht wurde und wie es ausging; wie viel Zeit und Kraft realistisch da sind; wann ausgewertet wird. Schritt 8 (23–27) setzt voraus, dass der Agent den letzten Versuch kennt. In einem neuen Gespräch tut er das nicht. Er muss also fragen, und ob etwas gespeichert wird, entscheidet der Mensch.

## Reihenfolge für die nächsten Schritte

Jeder Schritt ist ein eigener Auftrag mit eigener Freigabe.

1. **Entscheiden:** Reicht diese Prüfung für die zehn Zusammenlegungen, oder wird vorher gemessen? Der Pilotplan sieht bisher eine Messung vor. Wird vorher gemessen, rückt Schritt 5 für alle betroffenen Skills nach vorn.
2. **Angaben ergänzen.** Den vorhandenen Block `content_presence_context` in den Social-Media-Skills nennen. Blöcke für Dokumentation, Recherche und Wissensbasis im Projektmanifest vorschlagen. Das hilft auch dann, wenn kein Skill wegfällt.
3. **Social Media zusammenlegen:** erst `platform-content-adaptation` und `content-repurposing`, dann `content-presence-baseline`. Hier gibt es den Ort für die Angaben schon.
4. **Dokumentation:** `docs-plan` zum Fragebogen kürzen, danach `tutorial` und `explanation-docs` zusammenlegen.
5. **Messen:** Fälle für `web-search` und `context-compaction` ausarbeiten und Stufe 1 laufen lassen. Das muss vor Schritt 6 geschehen: Die Sperrdatei einer Welle enthält auch die Zielskills, und jede Änderung daran stoppt weitere Läufe.
6. **Recherche und Kontext:** `research-plan` und `research-synthesis` gemeinsam in `deep-research`, `context-audit` in `context-engineering`.
7. **Wissensmanagement:** `knowledge-distill` zusammenlegen, `knowledge-base-review` kürzen.
8. **Zuletzt** `ziel-reflexions-loop`. Beide Skills haben noch keine Evalfälle; ZR-1 bis ZR-3 sollten vorher ausgearbeitet werden.

Für jede Zusammenlegung gilt das Muster aus dem [Zusammenlegungsplan](Zusammenlegungsplan.md): alte Datei als Hinweis behalten, Verweise und Evalfälle umziehen, Suche prüfen.

**Aufwand für Schritt 5**, gerechnet wie in `welle-1b` mit drei Fällen je Skill, drei Läufen, zwei Modellen, zwei Bewertungen je Antwort und zwölf Prüfläufen des Bewerters je Fall:

| Umfang | Antworten | Bewertungen | Prüfläufe des Bewerters | Summe |
| --- | ---: | ---: | ---: | ---: |
| nur die zwei Kandidaten „erst messen“ | 36 | 72 | 72 | 180 |
| alle 14 | 252 | 504 | 504 | 1260 |

Eine Stufe 2 käme jeweils dazu. Der Runner kennt bisher nur `welle-1` und `welle-1b` und müsste erweitert werden.

## Grenzen dieser Prüfung

- **Nichts davon ist gemessen.** „Handwerk“ heißt: Das kann ein aktuelles Modell vermutlich. Für kleinere Modelle ist das unsicherer; Haiku 5.5 verfehlte im Pilot einzelne Fälle, die Opus 5.6 bestand.
- **Ein Prüfer, ein Durchgang.** Claude hat die Regeln allein zugeordnet. Manche passen zu zwei Arten, zum Beispiel Grenze und Falle. Eine zweite Person käme bei einzelnen Regeln zu anderen Zahlen.
- **Die fehlenden Angaben sind Vorschläge.** Sie stammen aus den Skills, ihren Dokumenten und den Aufgaben, nicht aus beobachteten Fehlern in echten Projekten.
- **Kein Urteil über die Auswahl.** Ob Agenten nach einer Zusammenlegung den richtigen Skill finden, müssen Routing-Prüfungen zeigen.
- `maturity` und `eval_coverage` bleiben unverändert.
