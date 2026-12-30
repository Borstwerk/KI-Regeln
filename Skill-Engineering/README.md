# Skill Engineering

> **Archiviert:** `skill-authoring`, `skill-review`. Nicht mehr wählen; wo der Text einen davon nennt, den Schritt ohne Skill bearbeiten. [Was das heißt](Skill-Lifecycle-und-Deprecation.md#archivieren)

Dieser Bereich beschreibt, wie wiederverwendbare KI-Skills entworfen, strukturiert, geprüft, kombiniert und über ihren Lebenszyklus gepflegt werden.

## Einstieg nach Arbeitsfrage

| Typische Frage | Passender Einstieg | Abgrenzung |
| --- | --- | --- |
| „Ich möchte einen Skill neu erstellen oder strukturell überarbeiten.“ | [Skill entwerfen oder überarbeiten](Skills/skill-authoring/SKILL.md) | Wiederverwendbare Arbeitsdisziplin; nur lokal geltende Projektanweisungen bleiben im Projekt. |
| „Ist dieser Skill klar geschnitten und überprüfbar?“ | [Unabhängiger Skill-Review](Skills/skill-review/SKILL.md) | Prüft den bestehenden Skill; ein Review ist kein automatischer Rewrite. |
| „Ein Skill scheitert wiederholt. Wie verbessere ich ihn anhand der Evidence?“ | [Workflow: Skill-Verbesserung aus Evals und Fehlern](../Workflows/Skill-Verbesserung-aus-Evals-und-Fehlern.md) | Erst Ursache und Baseline klären; ein einzelner unspezifischer Modellfehler begründet noch keinen Skill-Edit. |
| „Darf ein fremdes Skill-Paket verwendet werden, oder geht es um einen eigenständigen MCP-Server?“ | [Sicherheitszuständigkeit nach Objekttyp](../Sicherheit/MCP-und-externe-Tools.md#ownership-nach-objekttyp) | Skill-Bundle-Admission und eigenständiges Tool-Rechtedesign sind verschiedene Prüfaufträge. |

Diese Verweise sind Orientierung. Die kanonischen Descriptions, Router und Freigaberegeln entscheiden über die konkrete Verwendung.

## Grundsatz

> Ein Skill ist eine begrenzte Arbeitsdisziplin mit klarer Aktivierungslogik, klaren Grenzen und überprüfbarem Ergebnis.

Ein guter Skill soll:

- genau genug triggern, ohne angrenzende Aufgaben zu kapern;
- nur den Kontext laden, den er wirklich braucht;
- Anforderungen und lokale Projektwahrheit nicht ersetzen;
- benötigte Fähigkeiten und Fallbacks transparent machen;
- ein prüfbares Ergebnis erzeugen;
- mit anderen Skills kombinierbar bleiben;
- unabhängig review- und evaluierbar sein;
- einen nachvollziehbaren Lifecycle besitzen.

## Dateien

- `Skill-Schnitt-und-Verantwortung.md` – wann etwas ein eigener Skill sein sollte;
- `Skill-Struktur-und-Progressive-Disclosure.md` – Aufbau und kontextsparende Struktur;
- `Trigger-und-Description-Design.md` – Aktivierungslogik und Near-Miss-Abgrenzung;
- `Cross-Cutting-Skill-Discovery.md` – zweiter Routing-Pass für wenige domänenübergreifende Skills, ohne Triggerduplikation;
- `Inputs-Outputs-und-Vertraege.md` – erwartete Eingaben, Ausgaben und Evidence;
- `Toolanforderungen-und-Fallbacks.md` – Capabilities, Rechte und degradierte Betriebsmodi;
- `Agent-Tool-Vertraege.md` – maschinenlesbare Auswahl-, Output-, Failure-, Retry- und Acceptance-Verträge für wiederverwendbare Agententools;
- `Skill-Redundanz-und-Kontextkosten.md` – report-only Wort-/Absatz-Duplikatkandidaten plus semantischer Review ohne automatisches Kürzen;
- `Plugin-App-und-Capability-Routing.md` – Auswahl zwischen nativen Fähigkeiten, verbundenen Plugins/Apps, Plugin-Discovery und manuellen Fallbacks;
- `Portabler-Skill-Kern-und-Runtime-Adapter.md` – Trennung fachlicher Skilllogik von client-/modell-/runtime-spezifischer Konfiguration;
- `Skill-Komposition-und-Abhaengigkeiten.md` – Beziehungen zwischen Skills;
- `Skill-Review-und-Evals.md` – Review- und Evaluationsregeln;
- `Skill-Lifecycle-und-Deprecation.md` – Reife, Änderung und Ablösung;
- `Evidence-getriebene-Skill-Verbesserung.md` – kontrollierte Verbesserung aus Failure-/Eval-Evidence ohne autonome Selbstfreigabe;
- `Quellen-und-Inspirationen.md` – externe Grundlagen und Abgrenzung;
- `Skills/skill-authoring/SKILL.md` – operativer Skill zum Erstellen/Überarbeiten von Skills;
- `Skills/skill-review/SKILL.md` – unabhängiger Review eines Skills.

## Empfohlener Prozess

```text
Bedarf erkennen
→ Skill-Grenze bestimmen
→ Trigger und Near-Misses definieren
→ prüfen, ob der Skill als seltener Cross-Cutting-Overlay-Kandidat statt nur als Domänenskill entdeckt werden muss
→ Inputs / Outputs / Evidence festlegen
→ Capabilities + Fallbacks definieren
→ bei wiederverwendbaren Tools Auswahl-, Output-, Failure- und Verification-Vertrag definieren
→ mögliche native / Plugin- / App-Runtime getrennt vom fachlichen Kern routen
→ Freiheitsgrad je wesentlichem Schritt nach Fragilität und Variabilität wählen
→ SKILL.md kompakt schreiben
→ References / Scripts nur bei Bedarf ergänzen und navigierbar halten
→ Script-Abhängigkeiten explizit machen
→ Review
→ Evals über die tatsächlich vorgesehenen Modell-/Runtime-Ziele planen
→ Maturity festlegen
→ veröffentlichen / verwenden
→ beobachten
→ Failure-/Eval-Evidence bei Bedarf kontrolliert auswerten
→ weiterentwickeln / deprecaten
```

## Leitgedanke

> Gute Skills machen Agenten nicht nur fähiger, sondern ihr Verhalten vorhersagbarer und prüfbarer.
