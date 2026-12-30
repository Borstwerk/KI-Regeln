# Workflows / Recipes

Workflows beschreiben wiederkehrende Kombinationen mehrerer Skills.

## Unterschied

```text
Skill
→ Wie erledige ich eine begrenzte Arbeitsdisziplin?

Workflow
→ Welche Skills werden für ein größeres Ziel in welcher Reihenfolge kombiniert?
```

Ein Workflow ist deshalb **kein neuer Mega-Skill**.

## Workflow beitragen

Prüfe zuerst im [Workflow-Index](../workflow-index.yml), ob ein vorhandener Ablauf
den Bedarf bereits abdeckt. Für einen neuen Workflow:

1. Den Ablauf in einer Markdown-Datei unter `Workflows/` beschreiben.
2. Diese Datei im [Workflow-Index](../workflow-index.yml) registrieren.
3. Vom Repository-Root `.\Validate-KI-Regeln.ps1 -Quick` ausführen;
   Details und breitere Prüfstände stehen im [Local Validation Harness](../Dokumentation/Local-Validation-Harness.md).
4. Einen Pull Request nach `main` mit den ausgeführten Nachweisen erstellen und
   den fachlichen Review abwarten.

Der verbindliche Beitrags- und Reviewweg steht in [CONTRIBUTING.md](../CONTRIBUTING.md).

## Grundregeln

- lokale Projektanforderungen bleiben Source of Truth;
- nur die wirklich benötigten Skills aktivieren;
- zwischen Phasen klare Handoffs und Evidence verwenden;
- unabhängige Review-/Verification-Schritte nicht mit Erzeugung vermischen;
- Human Gates nicht durch Workflow-Automatik überspringen;
- fehlende Capabilities über die Fallbackregeln der beteiligten Skills behandeln;
- Workflows dürfen projektspezifisch verkürzt oder erweitert werden.

## Enthaltene Recipes

- `Deep-Research.md`
- `Technische-Dokumentation.md`
- `Website-Neuentwicklung.md`
- `Bestehende-Website-Review.md`
- `Software-Feature.md`
- `Bugdiagnose.md`
- `Bildserie.md`
- `Datenbank-Aenderung.md`
- `Teststrategie-und-QA.md`
- `Long-Horizon-Agentenarbeit.md`
- `Wiederkehrende-Aufgabe-zum-Playbook.md` – wiederkehrende menschliche Arbeit interviewen, Toolbox wiederverwenden und objektiv verifizieren (kein neuer Skill)
- `Wissensbasis-Aufbauen-und-Pflegen.md`
- `Schnittstellenvertrag-Entwerfen-und-Aendern.md`
- `Infrastruktur-Aenderung.md`
- `Build-Deploy-und-Promotion.md`
- `Produktionsincident.md`
- `Post-Incident-Learning.md`
- `Resilience-Game-Day.md`
- `Operational-Readiness-Review.md`
- `Datenqualitaetsstoerung-und-Reconciliation.md`
- `Architektur-Baseline-und-Systemdesign.md`
- `Architekturentscheidung-und-Tradeoff.md`
- `Systemgrenze-und-Dekomposition.md`
- `Evolutionaere-Architekturaenderung.md`
- `Architektur-Readiness-Review.md`
- `Requirements-Baseline-und-Spezifikation.md`
- `Requirements-Elicitation-und-Klaerung.md`
- `Acceptance-Traceability-und-Handoff.md`
- `Requirements-Change-und-Impact.md`
- `Requirements-Readiness-Review.md`
- `Editorialplan-und-Content-Produktion.md`

## Archiviert

Nur zum Nachschlagen, nicht mehr wählen. [Was Archivieren heißt](../Skill-Engineering/Skill-Lifecycle-und-Deprecation.md#archivieren)

- `Backfill-und-Reprocessing.md`
- `Binaerdatei-verstehen.md`
- `Community-Engagement-und-Eskalation.md`
- `Content-Performance-und-Readiness-Review.md`
- `Content-Praesenz-Baseline-und-Strategie.md`
- `Cross-Platform-Adaption-und-Repurposing.md`
- `Data-Engineering-Readiness-Review.md`
- `Data-Pipeline-Baseline-und-Design.md`
- `Inhaltsprovenienz-und-Metadatenhygiene.md`
- `Neue-Datenquelle-und-Ingestion.md`
- `Reliability-Baseline-und-SLOs.md`

## Workflow-Handoff

Zwischen Phasen möglichst weitergeben:

- Ziel / Auftrag;
- relevanten Scope;
- gültige Projektregeln;
- erzeugte Artefakte;
- Evidence;
- offene Unsicherheiten;
- Gate-/Freigabestatus;
- erwarteten nächsten Output.

Bei einem echten Session-/Agentenwechsel kann dafür der Skill `session-handoff` verwendet werden. Ein Workflow-Handoff bleibt trotzdem ein Arbeitsartefakt und keine neue kanonische Projektwahrheit.

## Anpassung

Ein Workflow ist ein empfohlenes Muster, keine starre Prozesspflicht.

Kleine Aufgaben dürfen Schritte auslassen, wenn deren Schutzfunktion für die konkrete Aufgabe nicht benötigt wird.

Riskante oder komplexe Aufgaben dürfen zusätzliche Gates und Reviews ergänzen.

## Leitgedanke

> Skills bleiben klein. Workflows machen aus ihnen einen nachvollziehbaren Produktionsprozess.
