# Dokumentation

Dieser Bereich erklärt, wie das Repository praktisch verwendet, gepflegt und verstanden wird.

Er richtet sich vor allem an Menschen, die:

- das Repository neu kennenlernen;
- verstehen möchten, was einzelne Skills bedeuten;
- Regeln in eigene Projekte übernehmen wollen;
- den Bestand regelmäßig auf Aktualität prüfen möchten;
- nachvollziehen möchten, welche externen Skills und Quellen aktiv beobachtet werden;
- neue externe Kandidaten und Trends systematisch beobachten möchten;
- Reifegrad und Evalabdeckung von Skills einschätzen möchten.

## Externe Auffindbarkeit: XERJ Corpus Hub (29.10.2026)

- [XERJ-Kandidatenstatus, Quellen- und Lizenzprüfung](XERJ-Corpus-Hub-2026-10-29.md):
  Eintrag `borstwerk--ki-regeln` ist **draft**, noch kein bestätigter Live-Corpus; der alte Pin meldet `NOASSERTION`. Keine neuen Skills oder automatische Runtime.

## Ponytail – Externe Coding-/Review-Skills (27.10.2026)

- [Quell-, Benchmark- und Hook-Vorprüfung](Reviews/Ponytail-2026-10-27.md):
  `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt`;
  **PARTIAL REVIEW / NOT ADMITTED**.
- [PT-01 Vier-Spuren-Pilot](../Evals/Agentenarbeit/Ponytail-Pilot/README.md):
  KI-Regeln-Baseline vs. kleiner eigener Checkpoint vs.
  nach gesonderter Freigabe originaler Skilltext.
  Acht synthetische Runner-Aufgaben, Offline-Grader,
  Sandbox-Behavior-Oracles; **NOT RUN**.
- [Startkarte für Codex/Claude](../Evals/Agentenarbeit/Ponytail-Pilot/RUN-CARD.md):
  kleinstmöglicher kontrollierter A/B-Einstieg ohne
  globale Plugins/Hooks.

## Design-Engineering-Kandidaten von Emil Kowalski (27.10.2026)

- [EK-01 Quellenabgleich und Apple-Design-Abgrenzung](Emil-Kowalski-UI-Skills-Optionen.md):
  15 Skills aus [emilkowalski/skills](https://github.com/emilkowalski/skills),
  insbesondere `break-ui`, `prototype`, `mobile-native`,
  `improve-animations` und `apple-design`.
  **RESEARCH / NOT ADMITTED**; vorhandener Motion-Upstream
  wird nicht doppelt angelegt.
- [EK-01 A–E Pilotplan](../Evals/Webentwicklung/Emil-UI-Pilot/README.md)
  mit zehn synthetischen Development-Fällen und einem separaten
  Apple-Gesten-/Interruptibility-Vergleich: **PLANNED / NOT RUN**.
- Der bestehende [Skill-Discovery-Radar](radar-sources.yml)
  beobachtet nun das Gesamt-Repository wöchentlich auf
  Änderungen; keine automatische Adoption oder Installation.

## Offizielle Hersteller-Skills als optionale Referenz (25.10.2026)

- [Cloudflare-Hersteller-Skills und Agent-friendly Docs](Cloudflare-Hersteller-Skills-und-Docs-Option.md):
  19 offizielle Skills, `llms.txt`/`index.md`, optionale Vendor-Referenzschicht;
  **CANDIDATE**, kein Import oder globaler Skill.
- [Cloudflare Bundle-/MCP-Vorprüfung](Reviews/Cloudflare-Skills-2026-10-25.md):
  Trennung von Dokumentationsabruf, Skill-Bundle und Remote-MCP-
  Kontozugriff; **NOT ADMITTED**.
- [CF-01 Vergleichspilot](../Evals/Agentenarbeit/Cloudflare-Skills-Pilot/README.md):
  KI-Regeln mit/ohne gezielt geladenen Hersteller-Skill,
  MCP als separates Gate; **NOT RUN**.

## Agenten-Tooling-Kandidaten (24.10.2026)

[Headroom, RTK, Session-Kanarienvogel, gstack und ECC](Agenten-Tooling-Kandidaten-2026-10-24.md)
sind als **ungeprüfte Integrations-/Methodenkandidaten** registriert.
Drei getrennte geplante Vergleiche:
[TE-01](../Evals/Agentenarbeit/Token-Effizienz-Pilot/README.md),
[SQ-01](../Evals/Agentenarbeit/Session-Quality-Pilot/README.md),
[OR-01](../Evals/Agentenarbeit/Orchestrierung-Pilot/README.md).
Keine Runtime installiert und kein neuer Skill registriert.

## Neue Methoden- und Architekturkandidaten

- [LLM Council – ungeprüfter Skill-Kandidat und externe Projektoption](Multi-Model-Council-Optionen.md): `multi-model-deliberation` nur als Idee; **kein installierter oder registrierter Skill**.
- [Karpathy LLM Council – Quell-/Risiko-Vorprüfung](Reviews/Karpathy-LLM-Council-2026-10-21.md): beobachtetes Drei-Stufen-Prinzip; **NOT ADMITTED / NOT RUN**.
- [Council-01 Methodenvergleich](../Evals/Agentenarbeit/Council-01-Pilot/README.md): Einzelmodell vs. unabhängiger Zwei-Modell-Review vs. Council-Synthese; **PLANNED**.

## Neue Architektur-/Retrieval-Kandidaten

- [Wissensgraph-Retrieval: Graphify und native KI-Regeln-Lösung](Knowledge-Graph-Retrieval-Optionen.md) – zwei ausdrücklich offene Wege einschließlich möglichem eigenem Skill; nur als Idee geplant, kein Routing- oder Runtime-Change.
- [Graphify – Read-only Vorprüfung und Admission-Grenzen](Reviews/Graphify-Labs-graphify-2026-10-17.md) – Upstream-/Sicherheits- und Benchmarksichtung, nicht installiert.
- [KG-01 Dreifachpilot](../Evals/Agentenarbeit/Graph-Retrieval-Pilot/README.md) – kontrollierter A/B/C-Vergleich, bisher NOT RUN.

## Inhalte

- `Nutzung-des-Repositories.md` – erklärt, wie das Repository in echten Projekten eingesetzt wird;
- `ChatGPT-Funktionen-und-Lernwerkzeuge.md` – aktuelle produktseitige Lernfunktionen, UI-Shortcuts und deren Verifikationsstatus, getrennt von KI-Regeln-Skills;
- `ChatGPT-Plugins-und-Apps.md` – erklärt Plugin-/App-Klassen, Beispiele, Verfügbarkeitsgrenzen und das lokale Routing zwischen nativen Capabilities, externen Integrationen und Fallbacks;
- `Allgemeine-Prompt-Shortcuts.md` – kuratierter Katalog mit 100 nicht-offiziellen Prompt-Shortcuts für Schreiben, Lernen, Formatierung, Entscheidungen, Denksysteme, Coding und Alltag;
- `Bild-und-Medien-Prompt-Shortcuts.md` – kuratierter Katalog mit 220 nicht-offiziellen Prompt-Shortcuts für Bild-, Social-, Marken-, Bearbeitungs- und toolabhängige Videoaufgaben;
- `Skill-Handbuch.md` – erklärt die allgemeinen Skills in verständlicher Sprache;
- `Skill-Handbuch-Context-und-Long-Horizon.md` – erklärt Context Engineering, Context Audit, Compaction und Session-Handoffs für längere Agentenläufe;
- `Skill-Handbuch-Wissensmanagement.md` – erklärt Design, Ingest, Distillation, Synthese, Query, Maintenance und Review persistenter Wissensbasen;
- `Skill-Handbuch-Schnittstellen-und-Vertraege.md` – erklärt Interface Design, HTTP-/Event-Contracts, Compatibility Change Review und Interface Review;
- `Skill-Handbuch-Infrastruktur-und-DevOps.md` – erklärt Infrastructure as Code, Change Review, CI, Container Builds, Deploymentstrategien, GitOps und Infrastrukturreview;
- `Skill-Handbuch-Reliability-und-System-Observability.md` – erklärt SLO Design, System-Observability, Alerting, Incident Response, Postmortems, Capacity, Resilience-Experimente und Reliability Review;
- `Skill-Handbuch-Data-Engineering.md` – erklärt Pipeline Design, Ingestion, Transformation, analytische Modellierung, Data Quality, Data Contracts, Lineage, Orchestrierung und Data-Engineering-Review;
- `Skill-Handbuch-Software-Architecture-und-System-Design.md` – erklärt Architecture Baseline, System Design, Dekomposition, Trade-off-Analyse, Evolution, Conformance und Architecture Review;
- `Skill-Handbuch-Requirements-und-Spezifikations-Engineering.md` – erklärt Requirements Baseline, Elicitation, Specification, Acceptance Criteria, Traceability, Change Analysis, Validation und Requirements Review;
- `Skill-Handbuch-Social-Media-und-Content-Praesenz.md` – erklärt Presence Baseline, Social Content Strategy, Editorialplanung, Social Content Design, Plattformadaption, Repurposing, Community Engagement, Performanceanalyse und Presence Review;
- `Skill-Handbuch-Dokumentationserstellung.md` – erklärt die Skills des Bereichs `Dokumentationserstellung/`;
- `Skill-Handbuch-Datenbanken.md` – erklärt die engine-neutralen Datenbank-Skills und ihre Abgrenzung;
- `Skill-Handbuch-Testing-und-QA.md` – erklärt Teststrategie, Testdesign, Integration, Contracts, E2E, Flakiness, Failure Testing und Test-Suite-Review;
- `Skill-Handbuch-Meta-und-Sicherheit.md` – erklärt Skill-Engineering- und Security-Skills;
- `Skill-Katalog.md` – erklärt Maturity und den maschinenlesbaren Skill-Katalog;
- `../skill-catalog.yml` – Inventar der zentralen Skills mit Reifegrad und Evalabdeckung;
- `../Evals/` – wiederholbare Trigger-, Behavior-, Outcome- und Regressionsevals;
- `../Workflows/` – Recipes für wiederkehrende Skill-Ketten;
- [`Skill-Streichliste.md`](Skill-Streichliste.md) – welche Skills bleiben, zusammengelegt oder archiviert werden; 36 sind archiviert und drei zusammengelegt, der Rest ist ein Vorschlag;
- `Pflege-und-Aktualisierung.md` – beschreibt Pflegeprozess, Review-Rhythmus und den Umgang mit neuen Quellen und Entwicklungen;
- `Quellenregister.md` – erklärt Quellenklassen, Discovery, Monitoring-Arten und den Umgang mit veränderlichen Upstreams;
- `radar-sources.yml` – maschinenlesbare Discovery-only-Liste für wiederkehrende Trend-/Skill-/Methodensuche; Radarquellen sind noch keine lokalen Abhängigkeiten;
- `upstream-sources.yml` – maschinenlesbare Liste aktiv beobachteter Upstreams mit Monitoring-Modus, Cadence, geprüftem SHA/Stand und lokalem Einfluss;
- `Upstream-Audit-2026-08-23.md` – dokumentiert den ersten vollständigen Audit der damaligen Fachbereiche;
- `Upstream-Audit-2026-08-23-Ergaenzung.md` – ergänzt den Audit um Skill Engineering, Sicherheit, Evals und Workflows.

## Grundsatz

> Allgemeine Arbeitsweise zentral, konkrete Wahrheit lokal.

Das Repository liefert wiederverwendbare Methoden. Projektziele, Stakeholder-/Requirements-Quellen, Fachlogik, Kanon, Architektur, Marken-/Audience-Wahrheit, reale Plattformaccounts, Content-Ziele und lokale Anforderungen bleiben im jeweiligen Projekt.

## Skills und Reife

Ein Skill besitzt neben seiner fachlichen Beschreibung einen expliziten Reifegrad:

```text
experimental
→ candidate
→ stable
→ deprecated
→ retired
```

`stable` ist kein Standardwert. Die Einstufung soll durch reale Nutzung, passende Evals und – bei relevanten Capabilities – Security Review gestützt sein.

## Quellen, Radar und Upstreams

Fachbereiche besitzen eigene `Quellen-und-Inspirationen.md`-Dateien. Sie beantworten:

> Welche externen Konzepte haben diesen Bereich beeinflusst?

`radar-sources.yml` beantwortet davor die Discovery-Frage:

> Wo suchen wir regelmäßig nach neuen Skills, Methoden, Spezifikationen oder relevanten Entwicklungen?

Das zentrale Quellenregister und `upstream-sources.yml` beantworten anschließend:

> Welche veränderlichen Quellen beobachten wir aktiv, weil sie bereits konkreten lokalen Einfluss haben?

Aktuell gibt es für aktive Upstreams zwei Monitoring-Arten:

- `exact-sha` für konkrete GitHub-Dateien;
- `semantic-review` für lebende Web- und Produktdokumentation.

Zusätzlich unterscheiden wir zwischen monatlich und quartalsweise zu prüfenden Quellen.

Dabei gilt:

> Discovery ≠ Adoption.

> Upstream-Änderung = Review-Signal, nicht automatischer Sync.

## Für Einsteiger

Der kürzeste Weg ist der [deutsche Schnellstart](../START-HIER.md) oder der [englische Quickstart](../START-HERE.md). Danach nur die für deine Aufgabe relevanten Quellen lesen. Die folgende Fachdateiliste weiter oben ist **Nachschlagewerk, keine 19-Schritte-Pflichtlektüre**.

Empfohlene Reihenfolge:

1. [Praxisbeispiele](../PRAXISBEISPIELE.md) für konkrete Situationen.
2. [Nutzung des Repositories](Nutzung-des-Repositories.md), wenn du es in ein Projekt integrieren willst.
3. [Skill-Handbuch](Skill-Handbuch.md) für fachliches Routing; [Skill-Katalog](Skill-Katalog.md) für Reife und Evalabdeckung.
4. Danach **nur den passenden Fachbereich** aus der obigen Liste öffnen.

Für die Pflege der internationalen Einstiege gilt [Public-Entrypoints-und-Sprachpflege.md](Public-Entrypoints-und-Sprachpflege.md).
