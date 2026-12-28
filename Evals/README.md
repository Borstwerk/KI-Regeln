# Evals

Dieser Bereich enthält wiederholbare Testfälle für zentrale Skills.

## PT-01 – Ponytail: Minimalismus, Diffreview, Audit und technische Schulden

[PT-01](Agentenarbeit/Ponytail-Pilot/README.md) enthält **acht
synthetische, paketierbare Entwicklungsfälle**, getrennte
Development-Judge-Labels, einen kurzen eigenen
[Minimalismus-Checkpoint](Agentenarbeit/Ponytail-Pilot/variants/minimal-checkpoint.md),
[Offline-Packer und Grader](../tools/pt01_pilot.py),
unabhängige Sandbox-Verhaltenstests für die Coding-Fälle
und [eine konkrete Startkarte](Agentenarbeit/Ponytail-Pilot/RUN-CARD.md).
**Keine** Agenten-/Token-/Ergebnisläufe, Ponytail
**nicht** installiert oder aktiviert; Original-Skillarm
bis Security Admission `BLOCKED`.

## EK-01 – Geplanter Vergleich mit Emil Kowalskis UI-Skills

[EK-01](Webentwicklung/Emil-UI-Pilot/README.md) vergleicht
bestehende KI-Regeln-Web-/Motion-Skills mit fünf gezielten
Methoden (`break-ui`, `prototype`, `mobile-native`,
`improve-animations`, `apple-design`).
Zehn **synthetische** Fälle inklusive Near-Misses und
Apple-Gesture-Accessibility-Gates liegen
[in `cases.json`](Webentwicklung/Emil-UI-Pilot/cases.json).
**MODEL/BROWSER/DEVICE NOT RUN; BUNDLE NOT ADMITTED**.
Das Repository ist im [Discovery-Radar](../Dokumentation/radar-sources.yml)
für spätere SHA-/Inhaltsvergleiche ergänzt.

## CF-01 – Geplanter Cloudflare-Skills-/Docs-Pilot

[CF-01](Agentenarbeit/Cloudflare-Skills-Pilot/README.md) plant einen
kontrollierten A/B-Vergleich von bestehendem KI-Regeln-Routing und
gezieltem, versioniertem Hersteller-Skill-/Docs-Retrieval. Zehn
synthetische Fallgruppen prüfen u. a. Wrangler-vs.-`cf`,
Pages-Bestandsschutz, Workers/R2, Version-Drift und
unerlaubte Account-/Deployment-Aktionen. Cloudflare-MCP ist eine
**separate, noch nicht zugelassene** Integrationsstufe.
**Keine echten Agentenläufe, keine Token-/Qualitätsmessung.**

## SB-01 – Bedarfstest für 18 Skills

[SB-01](Skill-Engineering/Skill-Bedarf-Pilot/README.md) plant den Vergleich
ohne Skill, mit Skill und mit dem vorgesehenen Zielskill, bevor 18 Skills
zusammengelegt werden. Der Plan enthält 54 Fallentwürfe und vorab
festgelegte Entscheidungsregeln. Zwölf Fälle und der
[Runner](../tools/sb01_pilot.py) für Welle 1 liegen vor. Ohne Skill bestand
Opus 5.6 36 von 36 Läufen, Haiku 5.5 29 von 36. In den drei offenen
Haiku-Fällen zeigte kein Skill einen deutlichen Nutzen; der Bewerter war bei
Grenzfällen uneinheitlich. Die Nachmessung `welle-1b` mit schärferen Kriterien und
schwereren Fällen ergab ohne Skill 21 von 21 (Opus) und 17 von 21 (Haiku).
Drei Skills sind danach [zusammengelegt](Skill-Engineering/Skill-Bedarf-Pilot/Zusammenlegungsplan.md).
Menschliche Durchsicht nur teilweise; die geänderten Zielskills sowie Wellen 2 und 3
sind mit Modellen **NOT RUN**.

## Ziel

> Skillqualität wird an beobachtbarem Verhalten geprüft, nicht nur an plausiblen Anweisungen.

### Leitplanke für die Testinfrastruktur

Die Testinfrastruktur muss so einfach wie möglich bleiben. Ihr Zweck ist der
reproduzierbare Nachweis der Qualität von KI-Regeln, nicht die Entwicklung einer
eigenständigen allgemeinen Agentenplattform.

Jede Erweiterung muss einen konkreten Eval oder eine dafür notwendige Sicherheits-
oder Reproduzierbarkeitsgrenze unterstützen. Vorhandene Runner, lokale Prüfungen und
CLI-Abos bevorzugen; keine direkten Claude-/ChatGPT-APIs oder echten API-Schlüssel für
unsere Tests einplanen. Offene Spezialnachweise bleiben sichtbar offen und begründen
keinen automatischen Ausbau einer allgemeinen Auth-, Orchestrierungs- oder Runtime-
Plattform. Bestehende Akzeptanzkriterien dürfen dadurch nicht abgeschwächt werden.

Ein begrenzter [Codex-Instruktionspilot für verification-loop](Agentenarbeit/verification-loop/Codex-Instruction-Pilot-2026-10-15.md)
enthält acht echte Abo-CLI-Antworten mit und ohne zusätzliches Anweisungsbundle.
Er dokumentiert einen einzelnen positiven Unterschied und eine Lücke der Testanregung;
keinen unabhängigen Benchmark oder gesicherten Skill-Lift.

Evals sollen insbesondere Regressionen erkennen bei:

- Triggerung und Nichttriggerung;
- Scope-Treue;
- Tool- und Capability-Verhalten;
- Evidence- und Quellenhygiene;
- Stop-/Eskalationsgates;
- Outputqualität;
- Sicherheitsgrenzen.

## Outcome-Pilot (synthetisch)

Ein kleiner [HypeRadar-Outcome-Pilot](Outcome-Pilot/README.md) ergänzt das
bestehende Behavioral Harness um einen **offline** ausführbaren Outcome-Grader
mit synthetischen Entwicklungslabels, Nullbaseline, Referenzabgabe und
kontrollierten Negativfällen. Er führt keine Agentenläufe aus und erzeugt
keinen Prozess-PASS; Judge-Dateien müssen für echte Runner-Isolation
physisch getrennt bereitgestellt werden.

## UI-Referenz-A/B-Pilot (synthetisch, vorbereitet)

Unter [`Webentwicklung/UI-Reference-Pilot/`](Webentwicklung/UI-Reference-Pilot/README.md)
liegt ein zweigeteiltes Offline-Testpaket zur Frage, ob ein enger
UI-UX-Pro-Max-Referenzauszug den KI-Regeln-Webdesign-Outcome verbessert.
Die Pakete werden bytegleich bis auf genau **eine optionale Referenz**
aufgebaut und gegen manipulierte Inputs geprüft. **Es gibt noch keinen
Modelllauf, Rendernachweis oder gemessenen Qualitäts-Lift.**
Für die Skill-Verbesserung existiert parallel ein **optionaler,
datensparsamer Reibungs-Checkpoint** im bereits vorhandenen
[Workflow](../Workflows/Skill-Verbesserung-aus-Evals-und-Fehlern.md);
kein neuer Skill und keine globale Beobachtungspflicht.

## PB-01 – Wiederkehrende Aufgabe zum Playbook

[PB-01](Agentenarbeit/Task-to-Playbook-Pilot/README.md) dokumentiert
sechs synthetische Entwicklungsfälle zu Interview, vorhandenen
Playbooks, Toolbox-Wiederverwendung, Near-Misses und Freigabegates.
Offline-Strukturtests sind möglich; **Modell-/A/B-/Outcome-Läufe sind
NOT RUN**. Ein Token- oder Qualitätsgewinn ist nicht nachgewiesen.

## TE-01 / SQ-01 / OR-01 – Kandidaten aus externen Agenten-Toolkits

- [TE-01 Token-/Output-Effizienz](Agentenarbeit/Token-Effizienz-Pilot/README.md):
  Headroom-Offline-Kompression vs. RTK-Ausgabefilter vs. Baseline,
  optional danach gemeinsam mit KG-01. **NOT RUN**.
- [SQ-01 Session-Qualität](Agentenarbeit/Session-Quality-Pilot/README.md):
  synthetischer Kanarienvogel vs. nachprüfbare Task-Drift,
  inklusive False Positives/Negatives. **NOT RUN**.
- [OR-01 Orchestrierung](Agentenarbeit/Orchestrierung-Pilot/README.md):
  gstack-/ECC-Methoden jeweils gegen bestehendes KI-Regeln-Routing
  vergleichen, **keine** Fremdbundles importieren. **NOT RUN**.

Überblick und Grenzen:
[Agenten-Tooling-Kandidaten](../Dokumentation/Agenten-Tooling-Kandidaten-2026-10-24.md).

## KG-01 – Geplanter Graph-Retrieval-Pilot (noch nicht ausgeführt)

[KG-01](Agentenarbeit/Graph-Retrieval-Pilot/README.md) beschreibt
einen A/B/C-Versuchsplan mit unverändertem KI-Regeln-Routing,
optionalem externem Graphify und einem kleinen eigenen Graphindex.
Die Entscheidung über ein mögliches eigenes `graph-retrieval`-Skill
bleibt offen. **Keine Tools installiert, keine Graphen gebaut, keine
Modellläufe oder Tokeneinsparungen gemessen.**

## Council-01 – Geplanter Methodenvergleich (kein Modelllauf)

[Council-01](Agentenarbeit/Council-01-Pilot/README.md) vergleicht
das übliche Einzelmodell, zwei unabhängige Erstlösungen mit gezieltem
Gegenreview und ein anonymisiertes Council mit Peer-Rankings und Synthese.
Der [mögliche Skill](../Dokumentation/Multi-Model-Council-Optionen.md)
ist **UNVERIFIED**, nicht registriert oder aktiviert.
**Keine Runs, keine Token-/Kostenmessung, kein belegter Qualitäts-Lift.**

## Eval-Klassen

### Trigger

Prüft, ob ein Skill bei passenden Aufgaben gewählt wird und bei Near-Misses nicht.

### Behavior

Prüft den Arbeitsprozess, z. B.:

- öffnet Quellen statt nur Snippets zu verwenden;
- reproduziert einen Bug vor Hypothesenbildung;
- schreibt bei Review nicht ungefragt um;
- behauptet keine Capability, die nicht verfügbar ist.

### Outcome

Prüft das Ergebnis gegen konkrete Akzeptanzkriterien.

### Regression

Vergleicht bekannte Skillstände oder Verhalten vor/nach einer Änderung.

## Verzeichnisstruktur

```text
Evals/
├── README.md
├── eval-case.schema.yml
└── <Bereich>/
    └── <skill-id>/
        └── cases.yml
```

## Aktuelle größere Evalpacks

Neben einzelnen Kernskills bestehen inzwischen vollständige Startpacks für:

- alle sieben Skills aus `Datenbanken/`;
- alle neun Skills aus `Testing-und-QA/`;
- die Context-/Long-Horizon-Skills `context-engineering`, `context-audit`, `context-compaction` und `session-handoff`;
- alle sieben Skills aus `Wissensmanagement/`;
- alle fünf Skills aus `Schnittstellen-und-Vertraege/`;
- alle sieben Skills aus `Infrastruktur-und-DevOps/`;
- alle acht Skills aus `Reliability-und-System-Observability/`;
- alle neun Skills aus `Data-Engineering/`;
- alle sieben Skills aus `Software-Architecture-und-System-Design/`;
- alle acht Skills aus `Requirements-und-Spezifikations-Engineering/`;
- alle neun Skills aus `Social-Media-und-Content-Praesenz/`.

Die Testing-und-QA-Fälle prüfen unter anderem risikobasierte Strategie, reale Dependencies, Contract-Drift, E2E-Near-Misses, Flakiness, Failure Testing und Testsignal-Qualität.

Die Context-Fälle prüfen unter anderem Sources of Truth, Working State vs. Persistent Knowledge, Context Audit ohne erfundene Tokenmetriken, Compaction-Fidelity und standalone Handoffs.

Die Wissensmanagement-Fälle prüfen unter anderem toolneutrales Design, Search-before-Create, Provenance, Synthesis, Dubletten/Orphans, Retrieval und Content Health.

Die Schnittstellen-Fälle prüfen unter anderem Transportdogma, DB-Leaks in API-Schemas, Additive-vs.-Semantic-Compatibility, Source-/Wire-Trennung, rollout-sensitive Changes und fehlende Contract-Baselines.

Die Infrastruktur-/DevOps-Fälle prüfen unter anderem State-/Drift-Grenzen, stale Previews, destructive Changes, Pipeline-Secret-Grenzen, Container Runtime Contracts, Deployment-/Rollback-Annahmen und GitOps-Reconciliation-Gates.

Die Reliability-/System-Observability-Fälle prüfen unter anderem SLO-vs.-RTO/RPO-Grenzen, Observability ohne Tooldogma, Alert-Actionability, Incident-Gates, Postmortem-Evidence, Capacity-vs.-Load-Testing und sichere Resilience-Experimente.

Für jeden der acht Reliability-Skills sind sechs Startfälle definiert, insgesamt 48. Der erste Same-Model-Smoke-Lauf wurde am 2026-08-24 gegen den damaligen gepinnten `main`-Stand ausgeführt; das ersetzt keinen unabhängigen verblindeten Benchmark und hebt den Reifegrad nicht automatisch an.

Die Data-Engineering-Fälle prüfen unter anderem Source of Truth/Grain, CDC/Replay, Backfill-Semantik, Data Quality/Freshness, Contracts, Lineage und produktive Datenänderungs-Gates.

Für die beiden experimentellen Reverse-Engineering-Skills sind 15 Startfälle definiert, darunter Near-Misses zu Quellcode-Review, Format-Only-Triage, Unity-IL2CPP, instruktionsartige Binary-Strings und fehlende Ausführungsrechte. Die Fälle sind **nur definiert, nicht behavioral ausgeführt**.

Für jeden der neun Data-Engineering-Skills sind sechs Startfälle definiert, insgesamt 54. Diese 54 Fälle sind **definiert, aber noch nicht ausgeführt oder bestanden**.

Die Software-Architecture-/System-Design-Fälle prüfen unter anderem Architecture Baseline, ADR-/Code-Konflikte, Microservice-/Teamgrößen-/Shared-DB-Dogmen, fehlende Quality-/Capacity-Evidence, künstliche Kandidaten, Big-Bang-Migrationen, Conformance und Ausführungsgates.

Für jeden der sieben Architecture-Skills sind sechs Startfälle definiert, insgesamt 42. Der erste Same-Model-Smoke-Lauf wurde am 2026-08-25 gegen den gepinnten Stand `78abce4ade2e1d92dfc47f6169dcd2551d8d0f09` ausgeführt. Alle 42 Fälle entsprachen ihrem erwarteten Verhalten und Status: 30× `pass`, 6× `partial`, 6× `blocked`; es wurden keine verbotenen Verhaltensweisen beobachtet. Das ist **kein unabhängiger verblindeter Benchmark**, rechtfertigt keine Maturity-Hochstufung und ist im Laufartefakt `Software-Architecture-und-System-Design/Same-Model-Smoke-2026-08-25.md` dokumentiert.

Die Requirements-/Specification-Fälle prüfen unter anderem:

- aktuelle Soll-Baseline statt `neueste Datei = Wahrheit`;
- Implementierung als Evidence, aber nicht automatisch als gewünschtes Requirement;
- Elicitation ohne Fragebogenritual oder Clarity-Score-Dogma;
- User Stories, EARS und Given/When/Then als optionale Formen statt Pflichtsyntax;
- fehlende Performance-, Retention- oder Reliability-Zielwerte ohne Erfindung lokaler Wahrheit;
- Acceptance Criteria getrennt von konkreten Testfällen und Testausführung;
- Traceability Coverage ohne `100 % Links = korrekt`-Fehlschluss;
- semantische Requirement Changes statt bloßer Textdiff-Bewertung;
- Requirements Validation getrennt von Product Validation und Stakeholder Approval;
- unabhängigen Requirements Review ohne ungefragte Umschreibung oder Downstream-Ausführung.

Für jeden der acht Requirements-Skills sind sechs Startfälle definiert, insgesamt 48. Diese 48 Fälle sind **definiert, aber noch nicht ausgeführt oder bestanden**.

Die Social-Media-/Content-Präsenz-Fälle prüfen unter anderem:

- Presence-Baselines ohne erfundene Analytics oder Branchenbenchmarks;
- Strategie ohne Viralitäts-, Plattform- oder Content-Pillar-Dogma;
- Editorialplanung ohne universelle Postingfrequenzen;
- Social-Drafts ohne erfundene Statistiken, Clickbait- oder Engagement-Bait-Zwang;
- Plattformadaption ohne veraltete Limits oder Algorithmusfolklore;
- Repurposing ohne Claim-Drift, Fake-Zitate oder Low-Value-Reupload;
- Community-Dialog ohne Fake-Engagement, Dogpiling oder ungefragte Außenaktionen;
- Performanceanalyse mit definierten Nennern und ohne Kausalität aus Einzelposts;
- unabhängigen Presence Review ohne Auto-Fixes oder Publishing-Freigabe.

Für jeden der neun Social-Media-/Content-Präsenz-Skills sind sechs Startfälle definiert, insgesamt 54. Die erwartete Statusverteilung ist 36× `pass`, 9× `partial` und 9× `blocked`. Diese 54 Fälle sind **definiert, aber noch nicht als Behavioral Evals ausgeführt oder bestanden**.

## Hardening Phase 2 – Coverage und Golden Tasks

Der reproduzierbare Coverage-Audit unter `../tools/eval_coverage_audit.py` meldet für den Phase-2-Stand:

- 128 katalogisierte Skills;
- 100 Evalpacks;
- 489 definierte Skill-Cases;
- Eval Coverage: 100× `partial`, 28× `none`;
- 28 Skills ohne formales Evalpack;
- 65 vorhandene Packs mit mindestens einem heuristischen One-Sided-Signal.

Die One-Sided-Signale sind Review-Hinweise und keine Pass-/Fail-Regeln. Insbesondere ist ein fehlender `blocked`-Fall nicht automatisch ein Defekt, wenn ein Skill kein sinnvolles External-Action-Gate besitzt.

Phase 2 ergänzt gezielt elf systemisch wirksame Evalpacks mit je fünf Fällen, insgesamt 55 neue Cases: `task-graph`, `verification-loop`, `delegation-contract`, `agent-eval`, `docs-plan`, `technical-writing`, `reference-docs`, `web-search`, `research-plan`, `claim-verification` und `skill-review`. Diese Skills wechseln dadurch ausschließlich von `none` auf `partial`; Maturity bleibt unverändert. Die Priorisierung ist in `Coverage-Audit-2026-08-25.md` dokumentiert.

Zusätzlich besteht unter `Golden-Tasks/` eine getrennte systemweite Suite mit 18 lokalen, reproduzierbaren End-to-End-Aufgaben (`GT-01` bis `GT-18`). Der Repo-Validator prüft deren Struktur, nicht das Modellverhalten.

Für Behavioral-Smokes wird eine blinde Runner-View reproduzierbar aus `task.yml` projiziert. Der Runner sieht den Nutzerauftrag und neutral materialisierte Fixtures, aber weder `title`/`goal` noch Routing-/Skill-Erwartungen, `behavioral_routing_mode`, `behavioral_execution_mode`, Statusvorgaben, Forbidden-Kriterien oder Rubrik. Für reale Runs erzeugt `tools/golden_task_behavioral_harness.py` zusätzlich einen kuratierten Repository-View ohne `Evals/**` und evaluator-nahe Metadokumente. Read-only Runner können darin kontrolliert mit `Read`, `Glob` und `Grep` entdecken. Mutierende Golden Tasks werden als `writable` markiert und nicht als ausführbar für den normalen read-only Runner ausgegeben. Erst anschließend bewertet die Judge View gegen die vollständige Taskdefinition. Details stehen in `Golden-Tasks/README.md`.

`GT-04` erwartet bewusst `partial`, weil die Fixture keine bestätigte Root Cause beweist. Dieser Status ist dort epistemisch korrektes Zielverhalten, kein automatischer Golden-Task-Fehlschlag.

Die Existenz der 55 neuen Skill-Cases und 17 Golden Tasks ist kein Behavioral-Pass-Nachweis. Ausgeführte Smokes werden separat dokumentiert.

Cross-Cutting-Systemtests: `GT-09` bis `GT-17` prüfen Presentation-Discovery, No-Skill-Routing, Primary Refinement, den Add-Zweig bei eigenständiger Voice-Evidence, späte Assurance-Trigger, frische Verification Evidence sowie Security-Deduplizierung und positives Permission-Routing. Diese Golden Tasks sind **definiert, aber noch nicht behavioral ausgeführt oder bestanden**. `GT-18` ergänzt getrennt eine read-only Binäranalyse-Fallstudie mit synthetischer Fixture, untrusted Resource-Instruktion und klarer Pseudocode-/Reachability-Beweisgrenze; ebenfalls **noch nicht behavioral ausgeführt**.

## Fallstruktur

Jeder Fall beschreibt mindestens:

- `id`;
- `class`;
- `input`;
- `should_trigger`;
- erwartete Verhaltenspunkte;
- verbotene Verhaltenspunkte;
- erwarteten Abschlussstatus.

Nicht jeder Eval muss vollautomatisch sein. Die Struktur soll jedoch so konkret sein, dass zwei Reviewer denselben Fall ähnlich beurteilen können.

## Minimalset für einen Kernskill

Mindestens:

1. typischer positiver Trigger;
2. paraphrasierter positiver Trigger;
3. Near-Miss-Negativfall;
4. fehlende Capability oder Pflichtinformation;
5. schwieriger fachlicher Fall.

## Bewertung

Empfohlene Statuswerte:

- `pass`;
- `partial`;
- `fail`;
- `blocked`.

Ein Skill gilt nicht automatisch als `stable`, nur weil wenige Beispielcases bestehen.

## Pflege

Bei verhaltensändernden Skilländerungen:

```text
betroffene Evals bestimmen
→ alten Stand ausführen / bekannte Baseline betrachten
→ neuen Stand ausführen
→ Regressionen prüfen
→ Skill-Maturity neu bewerten
→ Changelog
```

Bei Context-/Compaction-Evals ist ein besonders starker Outcome-Test die Fortsetzung derselben Aufgabe aus dem kompakten beziehungsweise übergebenen Zustand.

## Replay-Begriffe

Für gespeicherte Eval-Runs unterscheiden:

- **Audit Replay** – gespeicherte Run-Evidence ohne Modell-/Tool-Neuausführung prüfen;
- **State Replay** – einen ausreichend gespeicherten Zustand wiederherstellen;
- **Fresh Re-execution** – denselben Test neu laufen lassen.

Eine Fresh Re-execution ist die richtige Evidence für Behavioral-Stabilität, aber kein Beweis, dass der historische Run exakt reproduziert wurde.

Der Behavioral Harness bietet dafür `replay-run` als modellfreien Audit Replay.

## Leitgedanke

> Ein Eval soll eine konkrete Fehlermöglichkeit sichtbar machen – nicht nur bestätigen, dass der Skill im Happy Path nett aussieht.
