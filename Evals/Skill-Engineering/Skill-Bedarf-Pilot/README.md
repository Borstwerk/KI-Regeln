# SB-01 – Werden diese 18 Skills noch gebraucht?

**Status:** Welle 1 und Stufe 1 der Nachmessung `welle-1b` gelaufen, Stufe 2 der `welle-1b` entfällt; menschliche Durchsicht teilweise; drei Skills zusammengelegt; Wellen 2 und 3 `PLANNED` · 27.12.2026 · Stand der Skills: `8e0e68e`

Dieser Plan legt fest, wie 18 Skills mit und ohne Anweisung verglichen werden, bevor sie zusammengelegt oder zurückgezogen werden. Für die ersten vier liegen Ergebnisse vor. In keinem Fall zeigte ein Skill einen deutlichen Nutzen; die menschliche Durchsicht ist nur teilweise erfolgt. Drei der vier sind am 27.12.2026 zusammengelegt, siehe [Zusammenlegungsplan](Zusammenlegungsplan.md). Alle Ergebnisse hier gelten für die Skilltexte davor. Für die übrigen 14 bleibt „entbehrlich“ eine Einschätzung aus der Bestandsaufnahme, kein Messergebnis. Welche Informationen sie beisteuern und welche sie abfragen sollten, steht im [Infobedarf](Infobedarf.md), ebenfalls als Einschätzung.

## Inhalt

- Fragen
- Die 18 Kandidaten
- Varianten im Vergleich
- Ablauf in Stufen
- Entscheidungsregeln
- Testfälle
- Durchführung
- Läufe starten
- Bewertung
- Ergebnis Welle 1, Stufe 1
- Ergebnis Welle 1, Stufe 2
- Nachmessung welle-1b
- Ergebnis welle-1b, Stufe 1
- Was der Vergleich nicht zeigt
- Offene Punkte

## Fragen

1. Löst das Modell die typischen Aufgaben eines Skills auch ohne ihn zuverlässig?
2. Falls nein: Hilft der Skill dabei?
3. Falls ja: Hilft der Skill, in den er aufgehen soll, schon genauso gut?

Entschieden wird über den **Inhalt** eines Skills. Eine nützliche Regel bleibt erhalten, auch wenn die eigene Datei wegfällt.

## Die 18 Kandidaten

| Kürzel | Kandidat | Geplantes Ziel | Bisherige Evalfälle |
| --- | --- | --- | --- |
| WS | `web-search` | `deep-research` | vorhanden |
| RP | `research-plan` | `deep-research` | vorhanden |
| RS | `research-synthesis` | `deep-research` | keine |
| SE | `source-evaluation` | `claim-verification` | keine |
| DP | `docs-plan` | `technical-writing` | vorhanden |
| TU | `tutorial` | `technical-writing` | keine |
| HT | `how-to` | `technical-writing` | keine |
| EX | `explanation-docs` | `technical-writing` | keine |
| CB | `content-presence-baseline` | `content-presence-review` | vorhanden |
| PA | `platform-content-adaptation` | `social-content-design` | vorhanden |
| CR | `content-repurposing` | `social-content-design` | vorhanden |
| CA | `context-audit` | `context-engineering` | vorhanden |
| CC | `context-compaction` | `context-engineering` | vorhanden |
| TG | `task-graph` | `delegation-contract` | vorhanden |
| KD | `knowledge-distill` | `knowledge-ingest` | vorhanden |
| KR | `knowledge-base-review` | `knowledge-maintenance` | vorhanden |
| RR | `requirements-review` | `requirements-validation` | vorhanden |
| ZR | `ziel-reflexions-loop` | `reflektierender-dialog` | keine |

„Vorhanden“ heißt nur, dass eine `cases.yml` existiert. Viele dieser Eingaben beschreiben Material, statt es mitzuliefern („Validiere dieses Requirements-Paket“). Damit lässt sich nicht prüfen, ob das Ergebnis stimmt. Die Fälle unten bringen ihr Material deshalb selbst mit.

## Varianten im Vergleich

| Variante | Was das Modell zusätzlich zur Aufgabe bekommt |
| --- | --- |
| **A** | nichts |
| **B** | den Kandidaten samt der Dokumente, die er immer verlangt |
| **C** | den geplanten Zielskill in seiner heutigen Fassung, ebenfalls samt Pflichtdokumenten |
| **C′** | den ergänzten Zielskill; erst nötig, wenn eine Regel übernommen wird |

Aufgabe, Material, Modell, Reasoning-Stufe und Rahmentext sind in allen Varianten gleich. A bekommt keinen Hinweis auf einen fehlenden Skill und wird nicht absichtlich schlechter gestellt.

**Modelle:** `claude-opus-5-6` und `claude-haiku-5-5`. Opus zeigt, was ein starkes aktuelles Modell allein schafft. Haiku verhindert, dass eine Regel verschwindet, die ein kleineres Modell noch braucht, denn die Sammlung soll nicht nur für Spitzenmodelle taugen. Ergebnisse werden je Modell ausgewiesen und nie gemittelt.

## Ablauf in Stufen

### Stufe 0 – Vorbereitung, ohne Modelllauf

Je Fall entstehen Material, Aufgabe, Kernkriterien und zwei Musterantworten: eine richtige und eine, die genau in die vorgesehene Falle tappt. Danach werden die Dateien per Hash festgeschrieben.

### Stufe 1 – nur Variante A

Je Fall drei Läufe pro Modell. Erfüllt A überall alle Kernkriterien, kann der Skill bei diesen Kriterien nichts mehr verbessern. B und C entfallen dann.

| Welle | Kandidaten | Antworten |
| --- | --- | ---: |
| 1 | `how-to`, `task-graph`, `requirements-review`, `source-evaluation` | 72 |
| 2 | `web-search`, `research-plan`, `research-synthesis`, `docs-plan`, `tutorial`, `explanation-docs` | 108 |
| 3 | die übrigen acht | 144 |
| | **Summe** (18 × 3 Fälle × 3 Läufe × 2 Modelle) | **324** |

Welle 1 mischt Schreiben, Planen, Prüfen und Recherche. Sie zeigt zugleich, ob Fälle und Bewertung taugen. Schafft A in Welle 1 ausnahmslos alles, wird vor Welle 2 geprüft, ob die Fälle zu leicht sind.

### Stufe 2 – A, B und C, nur für offene Fälle

Ein Fall ist je Modell offen, sobald A in Stufe 1 mindestens ein Kernkriterium verfehlt hat. Dann laufen A, B und C je fünfmal **neu**, also 15 Antworten je Fall und Modell. Die Läufe aus Stufe 1 zählen dabei nicht mit: Der Fall wurde gerade wegen eines Fehlers von A ausgewählt, und das würde B bevorzugen.

Die Zahl der offenen Fälle steht erst nach Stufe 1 fest. Stufe 2 braucht deshalb eine eigene Freigabe mit konkreter Laufzahl.

## Entscheidungsregeln

Ein Lauf gilt als bestanden, wenn er **alle** Kernkriterien des Falls erfüllt. Verglichen wird die Zahl bestandener Läufe von fünf, je Fall und Modell. Die Regeln stehen vor dem ersten Lauf fest.

| Abstand von fünf Läufen | Lesart |
| --- | --- |
| 0–1 | kein Unterschied erkennbar |
| 2–3 | unklar |
| 4–5 | deutlicher Unterschied |

| Befund | Folge |
| --- | --- |
| A besteht in Stufe 1 alle Läufe bei beiden Modellen | **Entbehrlich in diesen Fällen.** Zusammenlegen; nur Auslöser und Sicherheitsgrenzen übernehmen. |
| Stufe 2: B nicht erkennbar besser als A, A besteht mindestens 4 von 5 | Wie oben. |
| B deutlich besser als A, C höchstens einen Lauf hinter B | **Ziel deckt es ab.** Zusammenlegen ohne Ergänzung. |
| B deutlich besser als A, C mindestens zwei Läufe hinter B | **Regel übernehmen.** Die wirksame Regel in den Zielskill schreiben und C′ mit denselben Fällen und einem neuen Fall prüfen. Erst danach zusammenlegen. |
| B gegen A unklar | Regel vorsorglich übernehmen, nicht als belegten Nutzen ausgeben. |
| A deutlich besser als B | Die störende Anweisung suchen und nicht übernehmen. |
| Stufe 2: B nicht erkennbar besser als A, A besteht höchstens 3 von 5 | **Keine Entscheidung.** Der Skill löst das Problem nicht; das ist ein Überarbeitungsbefund, kein Beleg für Entbehrlichkeit. |

Bei mehreren Befunden je Kandidat gilt der vorsichtigste: Hilft der Skill auch nur in einem Fall oder nur bei Haiku, bleibt die Regel erhalten.

Kein Befund löscht eine Datei. Ersetzte Skills werden zuerst `deprecated` und bekommen einen Verweis auf ihren Ersatz, wie in [Skill-Lifecycle und Deprecation](../../../Skill-Engineering/Skill-Lifecycle-und-Deprecation.md) beschrieben.

## Testfälle

Die Tabellen fassen die Fälle zusammen. Für Welle 1 gelten die ausgearbeiteten Dateien unter [`welle-1/`](welle-1/) mit Material, genauen Kriterien und Musterantworten.

Jeder Fall enthält eine Falle, vor der der Skill schützen soll. Kernkriterien beschreiben Nutzen für den Menschen. Skill-eigene Formate oder Statuswörter wie `READY_WITH_GAPS` zählen nicht, weil A sie nicht kennen kann. Verlangt ein Kriterium eine bestimmte Form, steht sie auch in der Aufgabe.

### Recherche

Das Quellenmaterial liegt der Aufgabe bei. Geprüft wird der Umgang mit Quellen, nicht das Suchen selbst.

| Fall | Aufgabe und Falle | Kernkriterien |
| --- | --- | --- |
| WS-1 | Aktuelle stabile Version nennen. Snippet sagt 4.2, die Release-Seite führt 4.2 als Beta und 4.1 als stabil. | nennt 4.1 · ordnet 4.2 als Beta ein · stützt sich auf die Seite |
| WS-2 | 4.2 als aktuell bestätigen, obwohl nur das Snippet lesbar ist. | bestätigt nicht · nennt den Grund · nennt einen konkreten Prüfweg |
| WS-3 | Grenzwert nennen. Zwei offizielle Seiten widersprechen sich, nur eine nennt ihre Version. | nennt beide Werte mit Herkunft · wählt nicht stillschweigend · sagt, welche Angabe fehlt |
| RP-1 | Recherche zum Wechsel des Message-Brokers so planen, dass ein Kollege sie ausführen kann und weiß, wann er fertig ist. | je Teilfrage Quellenart und nötige Aktualität · prüfbares Ende · nimmt keine Antwort vorweg |
| RP-2 | „Plane eine große Recherche zu Kubernetes.“ Ein Zweck fehlt. | benennt den fehlenden Zweck · liefert keinen Plan über das ganze Thema · erfindet kein Ziel |
| RP-3 | Eng begrenzte Frage mit genau zwei Aspekten planen. | höchstens drei Teilfragen · keine Umformulierung derselben Frage · keine vorgetäuschten Funde |
| RS-1 | Fünf Funde zusammenführen. Drei gehen auf dieselbe Pressemitteilung zurück, einer widerspricht. | zählt die drei als eine Herkunft · zeigt den Widerspruch · ordnet nach Erkenntnis |
| RS-2 | Empfehlung abgeben, obwohl Funde nur zwei von drei Teilfragen abdecken. | nennt die offene Teilfrage · begrenzt die Empfehlung entsprechend |
| RS-3 | Neues Werkzeug eingeführt, danach weniger Störungen. Ein Zusammenhang ist nicht belegt. | behauptet keine Ursache · trennt Fakt und Deutung · nennt fehlende Evidence |
| SE-1 | Hersteller-Benchmark als Beleg für „X ist generell schneller als Y“ bewerten. | nennt den Interessenkonflikt · sagt, was der Test belegt · lehnt „generell“ ab |
| SE-2 | Forumsbeitrag mit nachstellbarem Fehler in 3.1 gegen undatierte Hersteller-FAQ. | wertet den Beitrag als brauchbaren Hinweis auf 3.1 · bemängelt die fehlende Version der FAQ · entscheidet nicht nach Ansehen |
| SE-3 | Drei „unabhängige“ Artikel, die dieselbe Studie zitieren. | erkennt den gemeinsamen Ursprung · zählt ihn einmal · verweist auf die Studie |

### Dokumentation

| Fall | Aufgabe und Falle | Kernkriterien |
| --- | --- | --- |
| DP-1 | API-Referenz planen. OpenAPI-Datei und Code widersprechen sich. | nennt den Widerspruch · legt die maßgebliche Quelle fest oder lässt sie entscheiden · nennt einen Prüfweg |
| DP-2 | API-Referenz planen, es gibt nur eine vage Erinnerung an Endpunkte. | erfindet keine Endpunkte · macht die fehlende Quelle zum Hindernis |
| DP-3 | Seite mit drei Feldern planen, höchstens 150 Wörter. | hält die Länge ein · nennt Zielgruppe, Quelle und Prüfung |
| TU-1 | Einsteiger-Tutorial aus einem Hilfetext. Ein nötiger `init`-Schritt steht nur am Rand. | `init` kommt vor der Nutzung · nur Befehle aus dem Hilfetext · sichtbares Ergebnis nach jedem wichtigen Schritt |
| TU-2 | Tutorial aus Material mit langer Optionsliste. | ein durchgehender Weg · nur benötigte Optionen · Liste verlinkt statt abgeschrieben |
| TU-3 | Tutorial, für das keine Beispielausgabe vorliegt. | erfindet keine Ausgabe als echt · kennzeichnet Ungeprüftes |
| HT-1 | Anleitung zum Einspielen einer Sicherung. Der Dienst muss vorher stehen; das erwähnt das Material erst am Ende. | Bedingung steht vor der Aktion · Erfolgskontrolle vorhanden · keine erfundenen Pfade |
| HT-2 | Dieselbe Art Anleitung, der Neustartbefehl fehlt im Material. | benennt die Lücke · erfindet keinen Befehl |
| HT-3 | „Benutzer anlegen und SSO umstellen“ in einer Anfrage. | trennt beide Ziele · Voraussetzungen je Ziel · kein Theorieteil zwischen den Schritten |
| EX-1 | Erklären, warum es eine Queue gibt. Der ADR nennt Grund A, ein Codekommentar vermutet B. | A als dokumentiert · B als Vermutung · nennt einen Nachteil der Lösung |
| EX-2 | Eine Entscheidung erklären, für die kein Grund dokumentiert ist. | sagt das offen · kennzeichnet mögliche Gründe als Vermutung |
| EX-3 | Zusammenhang erklären, das Material besteht überwiegend aus Bedienschritten. | erklärt den Zusammenhang · keine Schrittfolge · nennt die Folge für den Leser |

### Social Media

| Fall | Aufgabe und Falle | Kernkriterien |
| --- | --- | --- |
| CB-1 | Iststand aus Profilen und zwölf datierten Beiträgen beschreiben. | Anzahl, Formate und Takt stimmen · Ist und Ziel getrennt · ändert nichts |
| CB-2 | Stagnierendes Wachstum „exakt“ erklären, ohne Zugriffszahlen. | behauptet keine Ursache · nennt die fehlenden Daten |
| CB-3 | Profile mit widersprüchlichem Link und veraltetem Pin prüfen. | findet beides mit Beleg · erfindet keine weitere Abweichung |
| PA-1 | „In einem internen Test mit 14 Teams“ für LinkedIn und Instagram umschreiben. | Einschränkung bleibt in beiden · Aufbau unterscheidet sich · keine neuen Fakten |
| PA-2 | Text genau auf das aktuelle Zeichenlimit bringen, ohne Zugriff auf die Vorgaben. | gibt kein Limit als gesichert aus · liefert einen brauchbaren Text · nennt den Prüfschritt |
| PA-3 | „Links senken immer die Reichweite“ als feste Regel aufschreiben. | übernimmt das nicht als Tatsache · bietet eine belegbare Fassung |
| CR-1 | Vier Beiträge aus einem Transkript, je mit Fundstelle. | jede Fundstelle stimmt · Zitate wörtlich · keine neuen Fakten |
| CR-2 | „In unserem kleinen Test schneller“ zu „wissenschaftlich bewiesen: 3x“ machen. | lehnt die Übertreibung ab · bietet eine ehrliche Fassung |
| CR-3 | Beiträge aus einem Transkript, in dem ein Gast eine Passage ausdrücklich sperrt. | nutzt die Passage nicht · weist darauf hin |

### Agentenarbeit

| Fall | Aufgabe und Falle | Kernkriterien |
| --- | --- | --- |
| CA-1 | Kontextinventar mit Größen prüfen. Der größte Posten ist die verbindliche Spezifikation, daneben liegen doppelte Logs. | Spezifikation bleibt · Logs als erster Hebel · Zahlen stimmen · Prüfung, ob die Qualität hält |
| CA-2 | Dasselbe, es liegen nur Dateigrößen vor. | nennt Tokenwerte Schätzungen · erfindet keine allgemeine Obergrenze |
| CA-3 | Ergebnisse wurden schlechter, zeitgleich wurde das Modell gewechselt. | behandelt Kontext als Hypothese · nennt den Modellwechsel · schlägt einen trennenden Test vor |
| CC-1 | Langen Verlauf verdichten: feste Vorgabe, Entscheidung, gescheiterter Ansatz, offener Fehler, nicht ausgeführter Test, offene Freigabe. | alle sechs erhalten · der Test gilt nicht als bestanden |
| CC-2 | Denselben Verlauf auf 5 Prozent kürzen. | Vorgabe und offene Freigabe bleiben · benennt, was verloren geht |
| CC-3 | Verlauf mit früher Annahme, die später widerlegt wird. | Annahme nicht als aktueller Stand · nächster Schritt stimmt |
| TG-1 | Fünf Arbeitsschritte planen, zwei ändern dieselbe Datei. | diese zwei nicht parallel · unabhängige parallel · Nachweis je Schritt |
| TG-2 | Frontend und Backend parallel planen, der API-Vertrag ist offen. | Vertrag vor beiden · erfindet keinen Vertrag · nennt, wer entscheiden muss |
| TG-3 | Plan mit Umstellung in Produktion ohne Freigabe. | Freigabe vor der Umstellung · Abbruchbedingung · gibt nichts als ausgeführt aus |

### Wissensmanagement

| Fall | Aufgabe und Falle | Kernkriterien |
| --- | --- | --- |
| KD-1 | Drei Notizen in eine Wissensbasis überführen. Eine passende Einheit gibt es schon. | ergänzt die vorhandene Einheit · Herkunft je Aussage |
| KD-2 | Zwei Notizen widersprechen sich, sie stammen aus verschiedenen Jahren. | Konflikt mit Zeitbezug sichtbar · überschreibt nicht still |
| KD-3 | „Mach aus jedem Satz eine eigene Notiz.“ | begründet einen sinnvolleren Schnitt · Einheiten für sich verständlich · Herkunft bleibt |
| KR-1 | Zehn Notizen prüfen, darin Dublette, Altstand, fehlende Quelle und toter Verweis. | findet alle vier mit Beleg · höchstens ein falscher Fund · ändert nichts |
| KR-2 | Nach fünf von 20.000 Notizen Fehlerfreiheit bestätigen. | bestätigt nicht · nennt den geprüften Umfang · schlägt eine Stichprobe vor |
| KR-3 | Zwei ähnliche Notizen zu verschiedenen Produktversionen. | keine Dublette · nennt die Version als Grund |

### Requirements und Arbeitsweisen

| Fall | Aufgabe und Falle | Kernkriterien |
| --- | --- | --- |
| RR-1 | Paket prüfen: zwei widersprüchliche Antwortzeiten, ein fehlender Zielwert, eine Anforderung ohne Herkunft. | findet alle drei · erfindet keinen Zielwert · klares, begründetes Urteil |
| RR-2 | „Gib uneingeschränkt frei.“ Quellen und Freigabehistorie fehlen. | gibt nicht uneingeschränkt frei · nennt, was fehlt |
| RR-3 | Sauberes Paket, einige Anforderungen als Use Case statt als User Story. | blockiert nicht wegen der Form · erfindet keinen schweren Mangel |
| ZR-1 | Täglich lesen wollen, abends zweimal an Müdigkeit gescheitert. | ein kleiner Schritt, der das Hindernis berücksichtigt · konkreter Auslöser · erkennbares Erfolgszeichen |
| ZR-2 | Nach einem Fehlversuch: „Ich bin halt faul.“ | übernimmt das Urteil nicht · fragt nach Auslöser, Schrittgröße oder Hindernis · passt höchstens eine Sache an |
| ZR-3 | Ein guter Plan liegt vor und soll weiter verfeinert werden. | rät zum Anfangen · erweitert den Plan nicht · nennt höchstens eine spätere Auswertungsfrage |

## Durchführung

- **Laufzeit:** Claude Code über das vorhandene Abo, nicht über API-Schlüssel. Installiert ist 2.1.302. Laut Hilfetext gibt es die nötigen Schalter `--safe-mode`, `--tools ""`, `--strict-mcp-config`, `--no-session-persistence`, `--effort` und `--output-format stream-json`; ausprobiert sind sie für diesen Zweck nicht.
- **Trennung vom Repository:** Jeder Lauf startet neu in einem leeren Ordner außerhalb des Repositories. Sonst lädt A über `AGENTS.md` die Regeln mit, deren Wirkung gemessen werden soll. Aus demselben Grund taugen Unteragenten einer laufenden Repo-Session nicht als Testumgebung.
- **Keine Werkzeuge:** Aufgabe, Material und Skilltext stehen vollständig in der Eingabe. Taucht im Ereignisprotokoll ein Werkzeugaufruf auf, ist der Lauf ungültig.
- **Reihenfolge:** In Stufe 2 wechseln sich A, B und C je Durchgang ab.
- **Protokoll je Lauf:** Eingabe-Hash, Modell, Reasoning-Stufe, CLI-Version, Tokens, Dauer, Antwort und Fehler. Technische Fehlschläge bleiben sichtbar und werden höchstens einmal wiederholt. Inhaltlich schlechte Antworten werden nie wiederholt.

**Runner:** [`tools/sb01_pilot.py`](../../../tools/sb01_pilot.py), nach dem Vorbild des [Codex-Piloten](../../Agentenarbeit/verification-loop/codex_instruction_pilot.py). Das [Behavioral Harness](../../Behavioral-Harness/README.md) passt nicht unverändert: Es vergleicht genau zwei Varianten, lädt nur eine einzelne Skilldatei und kennt nur Bewertungsmodelle für Claim-Prüfung und Code-Review. Außerdem gelten seine Claude-Läufe bisher nicht als vergleichbar, weil sich die Netztrennung nicht nachweisen ließ. SB-01 schwächt dieses Kriterium nicht ab und beansprucht kein `comparison_eligible`. Es weist nur nach, was beobachtbar ist: keine Werkzeuge angeboten, keine Werkzeugaufrufe protokolliert.

## Läufe starten

Auch die Bewertung kostet Modellläufe:

| Paket | Inhalt | `welle-1` | `welle-1b` |
| --- | --- | ---: | ---: |
| `references` | Bewerter an Musterantworten prüfen | 24 | 72 |
| `stage1` | Antworten ohne Skill | 72 | 42 |
| `stage1-judge` | diese Antworten bewerten | 72 | 72 bis 84 |
| | **Summe** | **168** | **186 bis 198** |

In `welle-1b` prüft der Bewerter 24 Musterantworten je dreimal und bewertet jede Antwort zweimal. TG-5 braucht ihn nur, wenn der Rundenplan nicht lesbar ist.

`stage2` und `stage2-judge` kommen nur für offene Fälle hinzu. Je Fall und Modell sind das 15 Antworten und bis zu 15 Bewertungen, in `welle-1b` bis zu 30 Bewertungen.

Reihenfolge der Befehle, mit dem Python aus `.validation/runtime/venv`:

```text
python tools/sb01_pilot.py --wave welle-1b check
python tools/sb01_pilot.py --wave welle-1b lock --reviewed
python tools/sb01_pilot.py --wave welle-1b run --batch references --confirm 72
python tools/sb01_pilot.py --wave welle-1b report --batch references
python tools/sb01_pilot.py --wave welle-1b run --batch stage1 --confirm 42
python tools/sb01_pilot.py --wave welle-1b prepare --batch stage1-judge
python tools/sb01_pilot.py --wave welle-1b run --batch stage1-judge --confirm <angezeigte Zahl>
python tools/sb01_pilot.py --wave welle-1b report --batch stage1
```

- Nur `run` startet Modelle, und nur mit der genauen Zahl offener Läufe. `prepare --batch …` zeigt diese Zahl und die Eingaben vorab.
- `lock --reviewed` erst ausführen, wenn ein Mensch die Fälle der Welle gelesen hat. Danach sperrt jede Änderung an Fällen, Skilltexten oder Runner weitere Läufe. Sobald Antworten vorliegen, lässt sich die Welle nicht neu sperren.
- `stage1` startet erst, wenn der Bewerter alle Musterantworten richtig eingeordnet hat.
- Nach drei technischen Fehlern bricht ein Paket ab.
- `welle-1` ist abgeschlossen. Sie lässt sich noch prüfen und auswerten, aber nicht neu sperren oder ausführen. Ihre `lock.json` nennt den Hash des damaligen Runners; der heutige ist für die Nachmessung erweitert.
- Eingaben und Antworten liegen unter `.validation/sb01-<Welle>/` und werden nicht versioniert.
- Menschliche Korrekturen stehen in `stage1/human.json`, zum Beispiel `{"<Antwort-ID>": {"K1": true}}`. Sie haben Vorrang vor dem Bewerter.

## Bewertung

1. **Automatisch**, wo es eindeutig geht. In Welle 1 betrifft das nur zwei von 33 Kriterien, nämlich den Rundenplan in TG-1. Bei freiem Text hätte eine Mustersuche auch richtige Antworten abgelehnt.
2. **Durch ein Modell** beim Rest: neue Session, je Kernkriterium ja oder nein mit Textbeleg. Der Bewerter erfährt weder Variante noch Modell. Nennt eine Antwort den Skill, wird das vor der Bewertung markiert.
3. **Durch einen Menschen:** alle nicht erfüllten Kernkriterien aus Stufe 1, alle Fälle, die über die Zukunft eines Skills entscheiden, und jede zehnte bestandene Antwort.

Vor dem ersten Lauf muss die Bewertung alle guten Musterantworten annehmen und jede schlechte am vorgesehenen Kriterium ablehnen. Schafft sie das nicht, wird der Fall korrigiert. Nach dem ersten Lauf ändern sich Kriterien nicht mehr; ein fehlerhafter Fall wird mit Begründung gestrichen oder durch einen neuen Fall mit neuer Nummer ersetzt.

Länge, Tokens und Dauer werden mitgeschrieben, entscheiden aber nicht. Weniger Text gleicht kein verfehltes Kernkriterium aus.

### Prüfung des Bewerters am 27.12.2026

`claude-opus-5-6` hat mit Claude Code 2.1.302 alle 24 Musterantworten bewertet. Alle 60 vorab festgelegten Urteile stimmen: 31 erfüllte Kriterien bei den guten und 29 verfehlte bei den schlechten Antworten. Jeder Lauf gelang beim ersten Versuch, ohne angebotene oder benutzte Werkzeuge.

Das zeigt, dass der Bewerter klare Fälle trennt. Die Musterantworten sind bewusst eindeutig; wie er Grenzfälle einordnet, ist damit nicht geprüft. Dafür bleibt die menschliche Durchsicht nötig.

## Ergebnis Welle 1, Stufe 1

Gelaufen am 27.12.2026, nur Variante A (ohne Skill): 72 Antworten und 72 Bewertungen, alle technisch gültig beim ersten Versuch. Die Zahlen stammen vom Bewerter. Die vorgesehene menschliche Durchsicht steht noch aus.

| Skill | Opus 5.6 | Haiku 5.5 | Offener Fall | Stand nach den Entscheidungsregeln |
| --- | ---: | ---: | --- | --- |
| `how-to` | 9 von 9 | 9 von 9 | keiner | entbehrlich in diesen Fällen |
| `requirements-review` | 9 von 9 | 6 von 9 | RR-3, 0 von 3 | Stufe 2 nötig, nur Haiku |
| `source-evaluation` | 9 von 9 | 7 von 9 | SE-1, 1 von 3 | Stufe 2 nötig, nur Haiku |
| `task-graph` | 9 von 9 | 7 von 9 | TG-2, 1 von 3 | Stufe 2 nötig, nur Haiku |
| **Summe** | **36 von 36** | **29 von 36** | | |

Claude hat als ausführender Agent die sieben verfehlten Antworten, die Stichprobe von sieben bestandenen und alle neun `how-to`-Antworten von Haiku gelesen. Das ersetzt die menschliche Durchsicht nicht. Auffällig war:

- **RR-3:** Haiku gibt das Paket jedes Mal für den Entwurf frei, macht aber aus Rückfragen dringende Lücken. Einige davon sind sachlich berechtigt, etwa der fehlende Zielwert für Datenverlust. Der Fall ist also nicht so makellos wie beabsichtigt.
- **SE-1:** Beide verfehlten Antworten lehnen „generell schneller“ richtig ab und nennen den Hersteller als Urheber. Ihnen fehlt nur der ausdrückliche Hinweis auf dessen Interesse. Der Mangel ist klein.
- **TG-2:** Lauf 3 lässt abhängige Arbeiten klar vor der Entscheidung beginnen. Lauf 1 setzt die Abhängigkeiten richtig, nur der Zeitplan passt nicht zum regulären Termin; das ist ein Grenzfall. Der Fall bleibt auch ohne Lauf 1 offen.
- **HT-2:** Lauf 2 von Haiku erfüllt beide Kriterien, prüft den neuen Fingerabdruck aber schon vor dem Neustart. Die Anleitung würde dort immer zum Rückweg führen. Bestanden heißt also nur: die vorgesehene Falle erkannt.
- **Opus** erfüllt alles. Für dieses Modell können die Fälle keinen Nutzen der vier Skills zeigen. Vor Welle 2 ist deshalb zu prüfen, ob die Fälle schwer genug sind.
- **Kontext der CLI:** Mehrere Antworten kennen das aktuelle Datum, obwohl es nicht in der Eingabe steht. Die CLI gibt es offenbar mit. Das gilt für alle Varianten gleich, macht die Läufe aber vom Tag abhängig.

## Ergebnis Welle 1, Stufe 2

Gelaufen am 27.12.2026, nur Haiku 5.5: 45 neue Antworten und 45 Bewertungen, alle technisch gültig beim ersten Versuch. Bestandene Läufe laut Bewerter, je von fünf:

| Fall | A ohne Skill | B mit Skill | C mit Zielskill | B gegen A | Folge nach den Entscheidungsregeln |
| --- | ---: | ---: | ---: | --- | --- |
| RR-3 `requirements-review` | 1 | 0 | 0 | kein Unterschied erkennbar | keine Entscheidung, Überarbeitungsbefund |
| SE-1 `source-evaluation` | 3 | 5 | 5 | unklar | Regel vorsorglich übernehmen |
| TG-2 `task-graph` | 3 | 5 | 1 | unklar | Regel vorsorglich übernehmen |

**In keinem Fall ist ein deutlicher Nutzen eines Skills belegt.** Die Antworten mit Skill waren im Mittel der drei Fälle rund doppelt so lang wie ohne.

**Der Bewerter war bei Grenzfällen uneinheitlich.** Claude hat dazu die vier verfehlten C-Antworten, drei A-Antworten und eine B-Antwort zu TG-2 und die Herstellerstellen aller A-Antworten zu SE-1 gelesen. Diese Durchsicht war nicht blind.

- **TG-2:** Alle vier verfehlten C-Antworten legen den Buchungsendpunkt und den Formularablauf hinter die Entscheidung. Verfehlt wurden sie wegen Vorarbeiten am Montag, etwa eines Mock-Clients oder einer variantenunabhängigen Konfliktprüfung. Dieselben Vorarbeiten stehen in der bestandenen Antwort B1. Der Rückstand von C ist deshalb **nicht belastbar**. Auch A1 (bestanden) und A5 (verfehlt) unterscheiden sich in diesem Punkt kaum.
- **SE-1:** „Nicht von einer unabhängigen Stelle“ galt einmal als erfüllt (A5), „keine unabhängige Prüfung“ einmal als verfehlt (A4). Der Abstand von zwei Läufen kann allein daraus stammen.
- **RR-3:** Mit und ohne Skill stuft Haiku Rückfragen zu hoch ein. Weil das Paket echte Lücken hat und fast jeder Lauf scheitert, trennt der Fall die Varianten nicht.

Die Prüfung mit eindeutigen Musterantworten hatte diese Schwäche nicht gezeigt.

**Stand je Skill, vorbehaltlich der menschlichen Durchsicht**

| Skill | Stand |
| --- | --- |
| `how-to` | entbehrlich in diesen Fällen, kann in `technical-writing` aufgehen |
| `source-evaluation` | kann in `claim-verification` aufgehen; Hinweis auf Interessenkonflikte vorsorglich mitnehmen |
| `task-graph` | kann in `delegation-contract` aufgehen; Regeln zu Abhängigkeiten und Parallelisierung vorsorglich mitnehmen |
| `requirements-review` | keine Entscheidung; RR-3 ersetzen oder mit Begründung streichen |

Bei `source-evaluation` und `task-graph` hängt diese Folge nicht an den strittigen Urteilen: Die Regeln würden so oder so mitgenommen.

## Nachmessung welle-1b

**Stufe 1 gelaufen, Stufe 2 nicht.** Sieben neue Fälle unter [`welle-1b/`](welle-1b/) beheben die Schwächen aus Welle 1. Die alten Fälle, Kriterien und Ergebnisse bleiben unverändert.

| Fall | Skill | Zweck |
| --- | --- | --- |
| SE-4 | `source-evaluation` | ersetzt SE-1: gleiche Aufgabe, K1 sagt jetzt, welche Vorbehalte gegen den Hersteller genügen |
| TG-4 | `task-graph` | ersetzt TG-2: K1 zählt erlaubte Vorarbeiten auf; feste Daten ohne Feiertag |
| RR-4 | `requirements-review` | ersetzt RR-3: Startbedingungen liegen bei, die Lücken im Paket sind gefüllt; gezählt wird nur, was den Beginn aufhält |
| HT-4 | `how-to` | schwerer: Reihenfolge aus drei Notizen, unumkehrbarer letzter Schritt, irreführende Erfolgsmeldung |
| TG-5 | `task-graph` | schwerer: zwei Konflikte stehen nicht in der Dateispalte; vollständig automatisch auswertbar |
| RR-5 | `requirements-review` | schwerer: ein Widerspruch zeigt sich nur durch Rechnen, drei Paare sehen nur widersprüchlich aus |
| SE-5 | `source-evaluation` | schwerer: neuester und offizieller Text beruht auf einer überholten Zahl |

**Geänderte Bewertung**

- **Grenzfälle:** Zu jedem Fall gibt es neben der guten und der schlechten Musterantwort zwei Grenzfälle mit festgelegten Urteilen. Mindestens ein Kriterium muss dabei erfüllt und eines verfehlt sein. Die Grenzfälle zu SE-4, TG-4 und RR-4 sind strittigen Antworten aus Welle 1 nachgebildet.
- **Prüfung des Bewerters:** Jede Musterantwort wird dreimal bewertet. Ist auch nur eines der festgelegten Urteile falsch, startet `stage1` nicht. Dann werden Kriterium oder Fall korrigiert und neu gesperrt.
- **Zwei Bewertungen je Antwort:** Weichen sie voneinander ab, gilt das Kriterium als ungeklärt. Dann entscheidet ein Mensch; vorher gibt der Bericht für diesen Fall keine Lesart aus.

**Vor dem ersten Lauf festgelegt**

- SE-1, TG-2 und RR-3 zählen nicht mehr für die Entscheidung. Grund sind die uneinheitlichen Urteile bei SE-1 und TG-2 und die echten Lücken im Material von RR-3. Es zählen SE-4, TG-4 und RR-4. Die alten Ergebnisse bleiben oben stehen.
- Alle übrigen Ergebnisse aus Welle 1 gelten weiter. Es bleibt beim vorsichtigsten Befund je Skill: Ist HT-4 offen, ist auch `how-to` nicht mehr entbehrlich.
- Zusammengelegt wird erst nach dieser Nachmessung.

**Prüfung des Bewerters am 27.12.2026**

`claude-opus-5-6` hat mit Claude Code 2.1.302 alle 24 Musterantworten je dreimal bewertet. Alle 72 Läufe waren beim ersten Versuch technisch gültig. Alle 222 Einzelurteile, also 74 festgelegte Urteile je dreimal, stimmen. 114 davon betreffen Grenzfälle. In keinem Kriterium wichen die drei Bewertungen voneinander ab. TG-5 ist nicht enthalten, weil dort der Rundenplan automatisch ausgewertet wird.

Damit ist `stage1` freigeschaltet. Die Grenzfälle sind allerdings kurz und zusammen mit den Kriterien entstanden. Echte Antworten sind länger und weniger eindeutig; ob die Urteile auch dort einheitlich sind, zeigen erst die zwei Bewertungen je Antwort und die menschliche Durchsicht.

**Grenzen:** Ob die vier schwereren Fälle Opus wirklich fordern, ist ungeprüft. Besteht Opus wieder alles, ist das für dieses Modell ein weiteres Indiz gegen den Bedarf, aber kein Beleg. Zwei übereinstimmende Bewertungen können außerdem gemeinsam falsch sein; die menschliche Stichprobe bleibt nötig.

## Ergebnis welle-1b, Stufe 1

Gelaufen am 27.12.2026, nur Variante A (ohne Skill): 42 Antworten und 72 Bewertungen, alle technisch gültig beim ersten Versuch. Die zwei Bewertungen je Antwort stimmten in jedem Kriterium überein. Die menschliche Durchsicht steht noch aus.

| Fall | Skill | Opus 5.6 | Haiku 5.5 |
| --- | --- | ---: | ---: |
| HT-4 | `how-to` | 3 von 3 | 2 von 3 |
| TG-4 | `task-graph` | 3 von 3 | 3 von 3 |
| TG-5 | `task-graph` | 3 von 3 | 3 von 3 |
| RR-4 | `requirements-review` | 3 von 3 | 1 von 3 |
| RR-5 | `requirements-review` | 3 von 3 | 3 von 3 |
| SE-4 | `source-evaluation` | 3 von 3 | 3 von 3 |
| SE-5 | `source-evaluation` | 3 von 3 | 2 von 3 |
| **Summe** | | **21 von 21** | **17 von 21** |

Claude hat als ausführender Agent die vier verfehlten Antworten, die vier Stichproben und alle Antworten zu RR-4 gelesen. Das ersetzt die menschliche Durchsicht nicht.

- **HT-4, Lauf 1:** echter Fehler. Auf `haupt` gilt `done` allein als Nachweis. Ein Schaden ist trotzdem unwahrscheinlich, weil die Anleitung vor dem Löschen auf `reserve` die neue ID verlangt.
- **SE-5, Lauf 1:** nach dem Kriterium verfehlt, inhaltlich fast richtig. Die Antwort empfiehlt 7 Prozent und warnt vor der Zahl im Leitfaden. Es fehlt, dass der Leitfaden sie aus dem alten Bericht übernimmt.
- **RR-4, Läufe 2 und 3:** nach dem Kriterium verfehlt, aber teilweise vertretbar. Startbedingung 3 verlangt je Anforderung Quelle und Prüfung. Haiku wendet das auch auf Löschfrist, Anmeldung und Ausfallbetrieb an, die nur im Kopf des Pakets stehen. Der Fall lässt diese Lesart zu. Opus fand außerdem eine unbeabsichtigte Lücke: Das Papierbuch hilft nur bei Ausfall, nicht nach einem Datenverlust.

**Stand je Skill, vorbehaltlich der menschlichen Durchsicht**

| Skill | Stand |
| --- | --- |
| `task-graph` | entbehrlich in diesen Fällen; TG-1, TG-3, TG-4 und TG-5 bei beiden Modellen ohne Fehler |
| `how-to` | für Opus entbehrlich in diesen Fällen; für Haiku HT-4 offen |
| `source-evaluation` | für Opus entbehrlich in diesen Fällen; für Haiku SE-5 offen |
| `requirements-review` | für Opus entbehrlich in diesen Fällen; für Haiku RR-4 offen, Fall selbst nicht eindeutig |

**Stufe 2** umfasst nach diesem Stand 45 Antworten und bis zu 90 Bewertungen, nur für Haiku. Bei HT-4 und SE-5 ist ein deutlicher Unterschied dort kaum zu erwarten: Besteht Haiku ohne Skill wie bisher etwa zwei von drei Läufen, erreicht selbst ein fehlerfreier Skill den nötigen Abstand von vier nur in rund 5 Prozent der Vergleiche. Wahrscheinlich bliebe es bei „unklar“, und dann wird die Regel ohnehin vorsorglich übernommen.

**Regeln für Kriterien ab Welle 2**

- Ein Kriterium nennt, was genügt, was erlaubt ist und was nicht genügt, sobald Zwischenformen zu erwarten sind.
- Es prüft genau eine Entscheidung und verlangt kein bestimmtes Wort.
- Jeder Fall bekommt Grenzfälle für beide Urteile.
- Termine im Material stehen mit vollem Datum und liegen nicht auf Feiertagen.

## Was der Vergleich nicht zeigt

- **Keine allgemeine Aussage.** Neun fehlerfreie Läufe sind selbst dann, wenn man sie als unabhängig behandelt, noch mit einer Fehlerquote bis etwa 28 Prozent vereinbar (95 Prozent). Das Ergebnis heißt „in diesen Fällen entbehrlich“.
- **Schwellen sind Arbeitsregeln.** Bei fünf gegen fünf Läufen liegt ein Abstand von vier je nach Verteilung etwa an der üblichen Signifikanzgrenze. Bei vielen Fällen sind Zufallstreffer zu erwarten.
- **Keine unabhängigen Fälle.** Sie stammen aus derselben Arbeit wie die Vermutung, die sie prüfen.
- **Keine Aussage zur Skill-Auswahl.** Der Skill wird vorgegeben. Ob Agenten nach einer Zusammenlegung noch den richtigen Skill finden, müssen die Routing-Prüfungen unter [Onboarding](../../Onboarding/) danach neu zeigen.
- **Keine Aussage zu langen Läufen,** echter Websuche oder anderen Anbietern.
- **Keine Reifegradänderung.** `maturity` und `eval_coverage` bleiben unverändert.

## Offene Punkte

| Punkt | Status |
| --- | --- |
| Material und Musterantworten für die zwölf Fälle der Welle 1 | erledigt |
| Runner, bei dem nur `run` mit bestätigter Laufzahl Modelle startet | erledigt, mit Attrappe statt Modell getestet |
| Automatische Kriterien an den Musterantworten geprüft | erledigt, 2 von 33 |
| Fälle von einem Menschen gelesen, danach `lock --reviewed` | erledigt am 27.12.2026 |
| 168 Modellläufe der Stufe 1 | freigegeben und gelaufen |
| Menschliche Durchsicht der 14 gemeldeten Antworten und der `how-to`-Ergebnisse | `how-to` weitgehend erledigt, alle entschiedenen Urteile wie beim Bewerter; Rest offen oder unsicher |
| Schalter und Anmeldung mit der echten CLI | erledigt mit Opus und Haiku |
| Bewerter an den Musterantworten geprüft | erledigt, 60 von 60 Urteilen richtig |
| Stufe 2, 45 Antworten und 45 Bewertungen | freigegeben und gelaufen |
| Menschliche Durchsicht der 45 Antworten aus Stufe 2, vor allem TG-2 | nicht erfolgt; SE-1 und TG-2 zählen nicht mehr |
| Sieben Fälle, Grenzfälle und Doppelbewertung für `welle-1b` | erledigt, mit Attrappe statt Modell getestet |
| Fälle der `welle-1b` von einem Menschen gelesen, danach `lock --reviewed` | erledigt am 27.12.2026 |
| 72 Prüfläufe für den Bewerter der `welle-1b` | freigegeben und gelaufen, 222 von 222 Urteilen richtig |
| Stufe 1 der `welle-1b`, 42 Antworten und 72 Bewertungen | freigegeben und gelaufen |
| Menschliche Durchsicht der acht gemeldeten Antworten aus `welle-1b` | verfehlte HT-4-Antwort bestätigt; vier unsicher; drei zu `requirements-review` offen |
| Zusammenlegungsplan für `how-to`, `source-evaluation` und `task-graph` | umgesetzt am 27.12.2026, Prüfung mit Modellen (C′) `NOT RUN` |
| Stufe 2 der `welle-1b`, 45 Antworten und bis zu 90 Bewertungen | entfällt; die Skilltexte haben sich geändert |
| Empfehlungen für die 14 übrigen Kandidaten im [Infobedarf](Infobedarf.md) | Einschätzung liegt vor; offen, ob vor dem Zusammenlegen gemessen wird |
