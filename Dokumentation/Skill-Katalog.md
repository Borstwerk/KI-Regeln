# Skill-Katalog und Maturity

## Zweck

`../skill-catalog.yml` ist das maschinenlesbare Inventar der zentralen Skills.

Das menschliche `Skill-Handbuch.md` beantwortet vor allem:

> Welcher Skill hilft mir bei welcher Aufgabe?

Der Skill-Katalog beantwortet zusätzlich:

> Welche Skills existieren, wo liegen sie, wie reif sind sie und welche Fähigkeiten benötigen sie?

## Aktueller Bestand

Der Katalog enthält aktuell 156 zentrale Skills. Davon sind 117 aktiv, 36 archiviert (`retired`) und 3 abgelöst (`deprecated`). Die Zahlen je Bereich zählen alle:

- Arbeitsweisen: 4;
- Agentenarbeit: 8;
- Schreiben: 6;
- Storyentwicklung und Fiktion: 5;
- Finanzen: 9;
- Bildarbeit: 5;
- Programmieren: 5;
- Reverse Engineering und Binäranalyse: 2;
- Webentwicklung: 11;
- Recherche: 7;
- Wissensmanagement: 7;
- Schnittstellen und Verträge: 5;
- Infrastruktur und DevOps: 7;
- Reliability und System-Observability: 8;
- Data Engineering: 9;
- Software Architecture und System Design: 7;
- Requirements und Spezifikations-Engineering: 8;
- Social Media und Content-Präsenz: 9;
- Dokumentationserstellung: 11;
- Skill Engineering: 2;
- Sicherheit: 5;
- Datenbanken: 7;
- Testing und QA: 9.

Die Zahl ist kein Qualitätsziel. Neue Skills werden nur aufgenommen, wenn ein eigener belastbarer Schnitt statt bloßer Themenabdeckung entsteht.

## Discovery ist nicht Inventar

`../skill-catalog.yml` beantwortet, **welche Skills existieren**.

Für die tatsächliche Auswahl gilt weiterhin problem-first Routing. Ein Agent soll nicht alle katalogisierten Skills in den aktiven Kontext laden.

Zusätzlich gibt es `../routing-overlays.yml` als kleine Cross-Cutting-Discovery-Liste. Sie enthält nur wenige domänenübergreifende Skills, die nach dem fachlichen Primärrouting noch kurz geprüft werden sollen.

Wichtig:

- Overlay-Eintrag ≠ Aktivierung;
- Overlay-Phase ≠ Trigger;
- Trigger und Near-Misses bleiben in der jeweiligen `SKILL.md`;
- die Overlay-Liste soll klein bleiben;
- neue Skills werden nicht automatisch zu Overlays.

Damit gilt:

~~~text
großer Werkzeugschrank
→ problemorientiertes Primärrouting
→ kleine Overlay-Zweitprüfung
→ kleiner aktiver Werkzeuggürtel
~~~

## Maturity

```text
experimental
→ candidate
→ stable
→ deprecated
→ retired
```

### experimental

Neue oder wesentlich umgebaute Skilllogik. Quellen und Design sind plausibel, aber Praxis-/Evalabdeckung ist noch begrenzt.

### candidate

Bereits praktisch verwendet oder mehrfach geprüft, aber noch nicht durch ausreichende Regressionsevals als stabil abgesichert.

### stable

Wiederholt praktisch bewährt und mit relevanten Evalklassen abgesichert. Keine bekannten schweren Trigger-, Scope-, Sicherheits- oder Outputprobleme.

### deprecated

Für neue Nutzung nicht mehr empfohlen. Ersatz oder Migration ist dokumentiert.

### retired

Archiviert: nicht mehr aktiv angeboten, Datei und Text bleiben am selben Ort. Siehe [Archivieren](../Skill-Engineering/Skill-Lifecycle-und-Deprecation.md#archivieren).

## Eval Coverage

Empfohlene Werte:

- `none` – keine formalen Evalfälle im zentralen Evalbestand;
- `partial` – einige zentrale Trigger-/Behavior-/Outcome-Fälle vorhanden;
- `core` – wesentliche positive, negative und schwierige Kernfälle vorhanden;
- `broad` – zusätzlich umfangreiche Regressionen und Varianten.

Maturity und Eval Coverage sind nicht identisch. Ein Skill kann viel Praxis haben und trotzdem noch unzureichende formale Evals besitzen.

Aktuell besitzt `context-engineering` als bestehender `candidate` `partial` Evalabdeckung. Die ergänzten Context-Skills, alle sieben Wissensmanagement-Skills, alle fünf Schnittstellen-/Contract-Skills, alle sieben Infrastruktur-/DevOps-Skills, alle acht Reliability-/System-Observability-Skills, alle neun Data-Engineering-Skills, alle sieben Software-Architecture-/System-Design-Skills, alle acht Requirements-/Specification-Skills, alle neun Social-Media-/Content-Präsenz-Skills, alle fünf Storyentwicklung-/Fiktion-Skills, alle neun Finanz-Skills, die beiden neuen Security-Skills, der neue experimentelle Bildarbeit-Skill `logo-design`, der neue Dokumentationserstellungs-Skill `visual-answer` sowie `korrekturlektorat` und `deutsche-typografie` starten beziehungsweise bleiben bewusst `experimental` mit `partial` Evalabdeckung.

Für Reliability sind sechs Startfälle je Skill definiert, insgesamt 48. Der erste Same-Model-Smoke-Lauf wurde am 2026-08-24 ausgeführt; das ersetzt keinen unabhängigen verblindeten Benchmark und rechtfertigt allein keine Hochstufung.

Für Data Engineering sind sechs Startfälle je Skill definiert, insgesamt 54. Diese 54 Fälle sind derzeit **definiert, aber noch nicht ausgeführt oder bestanden**.

Für Software Architecture und System Design sind sechs Startfälle je Skill definiert, insgesamt 42. Der erste Same-Model-Smoke-Lauf wurde am 2026-08-25 gegen `78abce4ade2e1d92dfc47f6169dcd2551d8d0f09` ausgeführt. Alle 42 Fälle entsprachen dem erwarteten Verhalten und Status (30× `pass`, 6× `partial`, 6× `blocked`, 0 verbotene Verhaltensweisen). Das ersetzt keinen unabhängigen verblindeten Benchmark und rechtfertigt allein keine Hochstufung.

Für Requirements und Spezifikations-Engineering sind sechs Startfälle je Skill definiert, insgesamt 48. Diese 48 Fälle sind derzeit **definiert, aber noch nicht ausgeführt oder bestanden**.

Für Social Media und Content-Präsenz sind sechs Startfälle je Skill definiert, insgesamt 54. Die erwartete Verteilung ist 36× `pass`, 9× `partial` und 9× `blocked`. Diese 54 Fälle sind derzeit **definiert, aber noch nicht ausgeführt oder bestanden**.

Für Webentwicklung besitzen `frontend-design`, `greybox`, `web-design-review`, `visual-verification`, `motion-design`, `motion-implementation` und `motion-review` derzeit `partial` Evalabdeckung. `design-system`, `web-content`, `accessibility-review` und `frontend-performance` bleiben `none`, solange dafür keine formalen Evalpacks vorliegen.

Die Motion-Evalpacks sichern weiterhin unter anderem die Komposition `motion-review → motion-implementation → visual-verification` ab. Das Web-Experience-Hardening ergänzt zusätzlich definierte Fälle zu Reference Decomposition, Novelty Budget, Experience Storyboards, Reference-Overfit sowie Mobile-/Reduced-Motion-/Capability-Fallbacks. Diese Fälle sind **definiert, aber noch nicht als Behavioral Evals ausgeführt oder bestanden**.

Der Stand nach Phase 3.5 betrug 131 Skills, davon 103× `partial` und 28× `none`, 0× `core`/`broad`; 103 Skill-Evalpacks mit insgesamt 515 definierten Cases. Die drei neuen Skills aus Phase 3.5 wurden nicht über `experimental` hinaus hochgestuft.

Phase 3.6 ergänzt im Bereich Schreiben genau einen neuen Skill, `adressatengerechte-kommunikation`, als `experimental` mit `partial` Evalabdeckung. `natuerliches-schreiben`, `kreatives-schreiben` und `stilreview` bleiben `candidate`; ihre Maturity wurde nicht angehoben. Für die vier Schreiben-Skills sind 35 neue Startfälle definiert: 12 für `natuerliches-schreiben`, 11 für `adressatengerechte-kommunikation`, 6 für `kreatives-schreiben` und 6 für `stilreview`. Diese 35 Fälle sind **definiert, aber nicht als Behavioral Evals ausgeführt oder bestanden**.

Der Gesamtstand nach Phase 3.6 betrug 132 Skills, davon 107× `partial` und 25× `none`, 0× `core`/`broad`; 107 Skill-Evalpacks mit insgesamt 550 definierten Cases.

Storyentwicklung und Fiktion ergänzt fünf neue Skills – `story-bible`, `figurenentwicklung`, `plot-und-storystruktur`, `worldbuilding` und `story-kontinuitaet` – jeweils als `experimental` mit `partial` Evalabdeckung. Dafür sind fünf Evalpacks mit jeweils fünf Startfällen definiert, insgesamt 25. Diese Fälle sind **definiert, aber nicht ausgeführt oder bestanden**. `kreatives-schreiben` bleibt `candidate`; seine Maturity wurde nicht angehoben.

Der Gesamtstand nach Storyentwicklung und Fiktion betrug 137 Skills, davon 112× `partial` und 25× `none`, 0× `core`/`broad`; 112 Skill-Evalpacks mit insgesamt 575 definierten Cases.

Finanzen ergänzt sechs neue Skills – `finanzstatus-und-cashflow`, `ruecklagenplanung`, `schuldenstrategie`, `vermoegensprojektion`, `portfolioanalyse` und `anlagevergleich` – jeweils als `experimental` mit `partial` Evalabdeckung. Dafür sind sechs Evalpacks mit jeweils fünf Startfällen definiert, insgesamt 30. Diese Fälle sind **definiert, aber nicht ausgeführt oder bestanden**. Die neue Coverage ist kein Nachweis für Beratungsgüte, Renditequalität oder Behavioral-Erfolg.

Der danach ergänzte Langprosa-Signaturfall erweitert den bestehenden `stilreview`-Evalpack um einen weiteren definierten Case, ohne dessen Maturity oder Eval-Coverage-Stufe zu verändern.

Schreibkorrektur ergänzt zwei neue Skills – `korrekturlektorat` und `deutsche-typografie` – jeweils als `experimental` mit `partial` Evalabdeckung. Dafür sind zwei Evalpacks mit jeweils acht Startfällen definiert, insgesamt 16. Diese Fälle sind **definiert, aber nicht als Behavioral Evals ausgeführt oder bestanden**. Korrekturlektorat, Stilreview, Rewrite und Typografie bleiben bewusst getrennte Qualitätsachsen.

Der vertiefte Anthropic-Finance-Upstream-Audit ergänzt drei weitere Finance-Skills – `portfolio-rebalancing`, `unternehmensanalyse` und `bewertungsanalyse` – jeweils als `experimental` mit `partial` Evalabdeckung. Dafür sind drei Evalpacks mit jeweils sechs Startfällen definiert, insgesamt 18. Diese Fälle sind **definiert, aber nicht als Behavioral Evals ausgeführt oder bestanden**. `investmentthese` wird bewusst nicht als eigener Skill ergänzt; Falsifizierbarkeit und disconfirming Evidence bleiben zunächst Modus der `unternehmensanalyse`, bis persistentes Thesis-Tracking als eigenständiger wiederkehrender Job belegt ist.

Der Inhaltsprovenienz-/Metadatenhygiene-Hardening-Lauf ergänzt im Bereich Sicherheit zwei neue Skills – `inhaltsprovenienz-review` und `metadaten-hygiene` – jeweils als `experimental` mit `partial` Evalabdeckung. Dafür sind zwei Evalpacks mit jeweils sechs Startfällen definiert, insgesamt 12. Diese Fälle sind **definiert, aber nicht als Behavioral Evals ausgeführt oder bestanden**. Detector-Evasion, Watermark-Stealing und die Verschleierung verpflichtender Provenienz oder Disclosure bleiben ausdrücklich außerhalb des lokalen Produktziels.

Der Bereich Programmieren erhält den Skill `refactoring` als `experimental` mit `partial` Evalabdeckung und zehn definierten Fällen. Diese Fälle sind **definiert, aber nicht als Behavioral Evals ausgeführt oder bestanden**.

Drei Skills sind seit dem 27.12.2026 `deprecated` und verweisen auf ihren Ersatz: `how-to` auf `technical-writing`, `source-evaluation` auf `claim-verification`, `task-graph` auf `delegation-contract`. Sie zählen weiter als Katalogeinträge. Vier Evalfälle von `task-graph` sind zu `delegation-contract` umgezogen, sein Evalpack entfällt. Grundlage ist der [Bedarfstest SB-01](../Evals/Skill-Engineering/Skill-Bedarf-Pilot/README.md).

Aktueller Gesamtstand: 156 Skills, davon 134× `partial` und 22× `none`, 0× `core`/`broad`; 134 Skill-Evalpacks. Die genaue Zahl definierter Cases wird durch die jeweiligen Evaldateien bestimmt und ist kein Qualitätsnachweis.

## Hardening Phase 2 – Eval Coverage

Der Phase-2-Auditstand vor Phase 3.5 betrug:

- 128 Skills insgesamt;
- 100 Skills mit `partial` Eval Coverage;
- 28 Skills mit `none`;
- 0 Skills mit `core` oder `broad`;
- 100 Evalpacks mit insgesamt 489 definierten Skill-Cases.

Gegenüber dem Ausgangsstand `07b4907c9599ac0515f48afdb2d4cda64dd40b15` wurden elf systemisch wirksame Skills gezielt von `none` auf `partial` gebracht: `task-graph`, `verification-loop`, `delegation-contract`, `agent-eval`, `docs-plan`, `technical-writing`, `reference-docs`, `web-search`, `research-plan`, `claim-verification` und `skill-review`. Dafür wurden 55 passende Cases angelegt. Keine Maturity wurde verändert.

Die Auswahl folgt dem systemischen Hebel auf Routing, Evidence, Completion Claims, Dokumentation, Recherche und Skill-Review; andere Skills mit `none` wurden nicht allein aus Vollständigkeitsdogma aufgenommen. Details stehen in `../Evals/Coverage-Audit-2026-08-25.md`.

Die 18 Golden Tasks unter `../Evals/Golden-Tasks/` ergänzen Skill-Evals um systemweite Aufgaben. GT-09 bis GT-14 prüfen Cross-Cutting-Discovery, No-Skill-Routing, Primary Refinement, späte Assurance-Trigger, Verification und Security-Deduplizierung. GT-18 ergänzt eine read-only Binäranalyse mit synthetischem Textauszug und expliziter Evidenzgrenze. Ihre Definition und strukturelle Validität sind kein Beweis für Behavioral-Erfolg und keine Grundlage für eine automatische Maturity-Hochstufung.

## Capabilities

Der Katalog kann Fähigkeiten nennen, die für einen Skill relevant sind, z. B.:

- `web-required`;
- `browser-required`;
- `repository-read`;
- `code-execution`;
- `source-of-truth-access`;
- `context-metrics-preferred`;
- `working-state-access-required`;
- `knowledge-base-read-required`;
- `knowledge-base-write-gated`;
- `contract-source-access-required`;
- `contract-baseline-required`;
- `infrastructure-source-access-required`;
- `infrastructure-preview-preferred`;
- `infrastructure-write-gated`;
- `deployment-write-gated`;
- `runtime-observability-access-preferred`;
- `incident-evidence-access-preferred`;
- `capacity-evidence-access-preferred`;
- `controlled-fault-injection-gated`;
- `data-source-access-preferred`;
- `data-runtime-evidence-preferred`;
- `data-contract-source-access-preferred`;
- `lineage-metadata-access-preferred`;
- `architecture-source-access-preferred`;
- `architecture-runtime-evidence-preferred`;
- `requirements-source-access-preferred`;
- `requirements-source-access-required`;
- `requirements-baseline-required`;
- `downstream-artifact-access-preferred`;
- `stakeholder-interaction-optional`;
- `social-content-source-access-preferred`;
- `social-analytics-access-preferred`;
- `social-community-source-access-preferred`;
- `web-preferred-for-current-platform-evidence`;
- `social-external-actions-gated`;
- `web-preferred-for-current-financial-evidence`;
- `financial-external-actions-gated`.

Diese Angaben ersetzen nicht die detaillierten Fallback- und Rechte-Regeln des Skills.

## Pflege

Bei folgenden Änderungen `skill-catalog.yml` prüfen:

- neuer Skill;
- Skill umbenannt oder verschoben;
- Maturity geändert;
- Evalabdeckung verändert;
- Capability-Anforderung wesentlich geändert;
- Skill deprecated oder retired.

## Reife-Gate

Eine Hochstufung soll begründet werden.

Insbesondere `stable` erfordert mindestens:

1. wiederholte reale Nutzung oder belastbare Golden Tasks;
2. relevante positive und Near-Miss-Trigger-Evals;
3. Behavior-/Outcome-Prüfung der Kernfunktion;
4. keine offenen Blocker aus `skill-review`;
5. dokumentierte Capability-/Fallback-Grenzen;
6. Sicherheitsreview, wenn der Skill externe Inhalte, Tools oder Schreib-/Ausführungsrechte nutzt.

Für Context-/Compaction-Skills sollte zusätzlich reale Fortsetzungsfähigkeit beziehungsweise Outcome nach Context-Änderungen geprüft werden. Eine reine Tokenreduktion reicht nicht als Maturity-Beleg.

Für Wissensmanagement-Skills sollte zusätzlich an realen Wissensbasen geprüft werden, ob Ingest und Pflege tatsächlich Dubletten, Provenance-Verlust und Retrieval-Drift reduzieren. Die Existenz synthetischer Evalcases allein reicht nicht für eine Hochstufung.

Für Schnittstellen-Skills sollte an realen Contracts geprüft werden, ob Consumerannahmen, Breaking Changes und rollout-sensitive Änderungen zuverlässig erkannt werden. Ein grüner Schema-Diff allein reicht nicht als Maturity-Beleg.

Für Infrastruktur-/DevOps-Skills sollte an realen, kontrollierten Projekten geprüft werden, ob Plan-/Actual-State-Abweichungen, destructive Changes, GitOps-Gates und Deployment-/Rollback-Grenzen zuverlässig erkannt werden. Ein grüner Plan, Build oder Pipeline-Lauf allein reicht nicht als Maturity-Beleg.

Für Reliability-/System-Observability-Skills sollte zusätzlich an realen Services beziehungsweise belastbaren Betriebs-/Incident-/Game-Day-Szenarien geprüft werden, ob SLO-Grenzen, Runtime-Evidence, Alert-Actionability, Incident-Gates, Capacity-Annahmen und Resilience-Safety zuverlässig erkannt werden. Ein vorhandenes Dashboard oder definierter Evalcase allein reicht nicht als Maturity-Beleg.

Für Data-Engineering-Skills sollte zusätzlich an realen Datenflüssen beziehungsweise belastbaren Pipeline-/Backfill-/Consumer-Szenarien geprüft werden, ob Source-of-Truth-Lücken, Grainfehler, CDC-/Replay-Grenzen, semantische Contractänderungen, Data-Quality-Blind-Spots, Lineage-Lücken und Reprocessing-Gates zuverlässig erkannt werden. Ein grüner DAG, SQL-Lauf oder definierter Evalcase allein reicht nicht als Maturity-Beleg.

Für Software-Architecture-/System-Design-Skills sollte zusätzlich an realen Systemen oder belastbaren Architekturentscheidungen geprüft werden, ob Architecture 0 korrekt rekonstruiert, Drivers und Missing Evidence sauber getrennt, unnötige verteilte Komplexität vermieden, echte Trade-offs erkannt, Migrationszwischenzustände erklärt und lokale Architekturregeln ohne Patterndogma geprüft werden. Ein schönes Diagramm, ein ADR oder ein Same-Model-Smoke-Lauf allein reicht nicht als Maturity-Beleg.

Für Requirements-/Specification-Skills sollte zusätzlich an realen Spezifikationen und Stakeholder-/Source-Evidence geprüft werden, ob Soll-Baselines korrekt rekonstruiert, Inferenz sichtbar bleibt, keine Zielwerte erfunden, Acceptance und Traceability sinnvoll getrennt, Changes mit Downstream-Impact erkannt und Validation/Review nicht mit Product Approval verwechselt werden. Ein ausgefülltes PRD, 100 Prozent Traceability oder definierte Evalcases allein reichen nicht für eine Hochstufung.

Für Social-Media-/Content-Präsenz-Skills sollte zusätzlich an realen Content-Historien, Plattformdaten und Community-Situationen geprüft werden, ob Ziel-/Audience-Fit korrekt erfasst, Plattformfolklore von aktueller Evidence getrennt, Claims und Repurposing sauber behandelt, Performance ohne Scheinkausalität analysiert und Publishing-/Community-Aktionen zuverlässig gegatet werden. Ein gefüllter Content-Kalender, ein viraler Einzelpost oder definierte Evalcases allein reichen nicht für eine Hochstufung.

Für `visual-answer` sollte zusätzlich an realen komplexen Antworten und mit mehreren unabhängigen Reviewern geprüft werden, ob visuelle Struktur die Time-to-Signal tatsächlich verkürzt, ohne Claims, Unsicherheit, Gegenargumente oder Datenproportionen zu verlieren. Ebenso müssen Eskalation (Direct → Compact → Explanation → Artifact), Urgency Override, Interaction Gate, Exportpfade und die Grenze zur dauerhaften Web-App in realer Nutzung beobachtet werden. Die drei explorativen A/B-Vergleiche vom 2026-10-06 mit einem Reviewer stützen nur den experimentellen Status; die erweiterten Evalfälle sind definiert, aber kein verblindeter Behavioral Benchmark.

Für `logo-design` sollte zusätzlich an realen Briefs und vorhandenen Marken geprüft werden, ob Kategorieklischees erkannt, wirklich unterschiedliche Konzepte erzeugt, Small-size-/Einfarb-/Shelf-Risiken zuverlässig gefunden und Konzept-Checkpoints eingehalten werden. Ein hübsches Mockup oder definierter Evalcase allein reicht nicht für eine Hochstufung.

Für Storyentwicklung-/Fiktion-Skills sollte zusätzlich an realen Erzählprojekten geprüft werden, ob Kanon und Planung getrennt bleiben, Figurenwissen und Zustände über längere Strecken korrekt fortgeführt, Storymodelle nicht mechanisch erzwungen, Worldbuilding-Folgen plausibel berücksichtigt und Kontinuitätsfindings ohne ungefragte Retcons erkannt werden. Eine vollständige Story-Bible oder definierte Evalcases allein reichen nicht für eine Hochstufung.

Für Finanz-Skills sollte zusätzlich an realen, kontrollierten Finanzplanungs- und Analysefällen geprüft werden, ob fehlende Daten nicht erfunden, Rendite-/Bewertungsannahmen als Annahmen markiert, aktuelle Produkt-/Unternehmens-/Steuerdaten frisch belegt, Risiko/Kosten/Liquidität gemeinsam berücksichtigt, Rebalancing nur gegen bestätigte Ziele erfolgt, Peer-Auswahl und Bewertungs-Sensitivitäten nachvollziehbar bleiben und externe Finanzaktionen zuverlässig gegatet werden. Ein plausibles Rechenbeispiel, ein vollständiger Plan, eine präzise Fair-Value-Zahl oder definierte Evalcases allein reichen nicht für eine Hochstufung.

Für `korrekturlektorat` und `deutsche-typografie` sollte zusätzlich an realen Texten verschiedener Register und Formate geprüft werden, ob echte Fehler zuverlässig von zulässigen Varianten und Stilpräferenzen getrennt, DE-/AT-/CH-Konventionen respektiert, geschützte technische Tokens erhalten und typografische Änderungen markup-sicher durchgeführt werden. Ein grüner Checker-Lauf oder definierte Evalcases allein reichen nicht für eine Hochstufung.

## Leitgedanke

> Der Katalog sagt nicht nur, was wir haben – sondern wie viel Vertrauen der aktuelle Reifegrad rechtfertigt.
