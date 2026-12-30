# Skill Lifecycle und Deprecation

## Inhalt

- Zweck
- Empfohlene Reifestufen
- Änderungen nach Risiko
- Evidence-getriebene Verbesserung
- Deprecation
- Upstream ist nicht Lifecycle
- Leitgedanke

## Zweck

Skills verändern sich. Deshalb braucht ein Skill neben Inhalt auch einen nachvollziehbaren Reife- und Ablöseprozess.

## Empfohlene Reifestufen

```text
experimental
→ candidate
→ stable
→ deprecated
→ retired
```

### experimental

Neue Idee oder neuer Workflow. Quellen plausibel, aber wenig Praxis und wenige Evals.

### candidate

Mehrfach geprüft oder praktisch eingesetzt. Noch nicht vollständig stabilisiert.

### stable

Wiederholt eingesetzt, relevante Evals vorhanden, keine bekannten schweren Verhaltensprobleme.

### deprecated

Soll nicht mehr für neue Nutzung gewählt werden. Ersatz oder Migrationsweg ist benannt.

### retired

Archiviert: nicht mehr aktiv angeboten. Historie bleibt nachvollziehbar.

## Änderungen nach Risiko

### Redaktionell

- Tippfehler;
- bessere Formulierung ohne Verhaltensänderung;
- Links/Quellen aktualisieren.

Keine Maturity-Rückstufung nötig.

### Verhaltensändernd

- Trigger verändert;
- neue Pflichtgates;
- anderer Output;
- neue Toolrechte;
- neue Abhängigkeit.

Evals und Changelog prüfen.

### Brechend

- Skillverantwortung wesentlich geändert;
- bisherige Eingaben/Outputs inkompatibel;
- Rechte oder Sicherheitsmodell erheblich verändert.

Möglicherweise neuer Skill statt stiller Umdefinition.

## Evidence-getriebene Verbesserung

Wiederkehrende Fehler oder Eval-Funde dürfen Änderungen anstoßen, aber nicht automatisch den aktiven Skill umschreiben.

Empfohlenes Muster:

```text
beobachtete Failure-/Eval-Evidence
→ Ursache klassifizieren
→ Änderungshypothese
→ Candidate-Diff
→ Regression + unabhängige Evidence
→ Skill-/Security-Review
→ Human Gate
→ übernehmen / verwerfen
```

Dabei gilt:

- Development-Fälle, die zur Änderung geführt haben, sind danach keine unabhängige Held-out-Evidence;
- Benchmark- oder Evalverbesserung allein erhöht keine Maturity;
- automatische Mutation darf höchstens Änderungskandidaten erzeugen, nicht deren Freigabe;
- Verbesserung kann auch Vereinfachung, Löschung, Aufteilung oder Deprecation bedeuten.

Details stehen in `Evidence-getriebene-Skill-Verbesserung.md`.

## Deprecation

Ein deprecated Skill soll dokumentieren:

- warum er ersetzt wird;
- welchen Skill oder Workflow man stattdessen verwendet;
- ob lokale Projekte migriert werden müssen;
- ob es bekannte inkompatible Unterschiede gibt.

Der bisherige Text bleibt darunter im Abschnitt „Bisheriger Text“ stehen.

Nicht sofort löschen. Sonst verlieren Projekte Kontext darüber, warum eine ältere Skillreferenz nicht mehr empfohlen wird.

## Archivieren

Skills werden archiviert, nicht gelöscht. Archiviert heißt `retired`:

- **Datei und Text bleiben am selben Ort.** Links aus diesem Repository und aus anderen Projekten funktionieren weiter.
- **Der Skill sagt es selbst.** Am Anfang der `description` und unter der Überschrift steht, dass er archiviert ist, dazu der bisherige Status.
- **Der Katalog behält den Eintrag** mit `maturity: retired`. Die Routing-Suche lässt `retired` und `deprecated` aus.
- **Verweise bleiben stehen.** Workflows, Handbücher und Bereichsseiten, die den Skill nennen, tragen oben einen Hinweis.
- **Keine Pflicht zum Skill.** Nennt ein Workflow einen archivierten Skill als Schritt, bleibt der Schritt nötig; er wird ohne Skill bearbeitet.

Workflows werden genauso archiviert, sobald alle ihre Skills archiviert oder abgelöst sind: Hinweis oben in der Datei, Eintrag im `workflow-index.yml` unter `archived` statt `workflows`. Router und Suche lassen sie dann aus.

Zurückholen: Hinweise entfernen und im Katalog den bisherigen Status eintragen, beim Workflow den Eintrag zurück nach `workflows` verschieben.

## Upstream ist nicht Lifecycle

Ein externer Upstream kann sich verändern, ohne dass der lokale Skill automatisch seine Reifestufe ändert.

Lokale Maturity bewertet **unser tatsächliches Skillverhalten**.

## Leitgedanke

> Reife ist eine Aussage über erprobtes Verhalten – nicht über Alter, Dateigröße, Popularität oder einen einzelnen besseren Score.
