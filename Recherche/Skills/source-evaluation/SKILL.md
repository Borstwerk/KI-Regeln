---
name: source-evaluation
description: Abgelöst durch `claim-verification`. Nicht für neue Aufgaben verwenden; nur noch als Verweis, wenn ein bestehendes Projekt diesen Skill nennt.
---

# source-evaluation – abgelöst

Dieser Skill ist `deprecated`. Verwende stattdessen [`claim-verification`](../claim-verification/SKILL.md).

## Grund

Im Bedarfstest SB-01 zeigte er in den geprüften Fällen keinen deutlichen Nutzen. Die noch nützlichen Regeln stehen jetzt im Ersatz.

## Umstellung

Verweise in lokalen Projekten auf `claim-verification` ändern.

## Unterschiede

Das feste Ergebnisformat und die Stufen stark, mittel und schwach entfallen.

## Bisheriger Text

Nur zum Nachschlagen, nicht mehr anwenden. Bisheriger Status: `experimental`. Bisherige Beschreibung:

> Bewertet eine Quelle bezogen auf einen konkreten Claim nach Direktheit, Aktualität, Primärnähe, Fachnähe, Methodentransparenz und Unabhängigkeit. Verwenden bei Research-Claims, wenn die Eignung oder Stärke einer konkreten Quelle eingeordnet werden muss; nicht zur vollständigen Wahrheitsprüfung des Claims und nicht als Citation Audit einer fertigen Synthese.

### Zweck

Eine Quelle für einen konkreten Claim bewerten.

### Vorgehen

1. Formuliere den Claim, für den die Quelle relevant sein soll.
2. Bestimme den Quellentyp: Primärquelle, Sekundärquelle, Community, Datenquelle, Opinion oder Aggregator.
3. Prüfe:
   - Direktheit;
   - Aktualität;
   - Primärnähe;
   - Fachnähe;
   - Methodentransparenz;
   - Unabhängigkeit;
   - mögliche Interessenkonflikte;
   - Reproduzierbarkeit.
4. Prüfe, ob mehrere vermeintlich unabhängige Quellen denselben Ursprung besitzen.
5. Ordne ein, wofür die Quelle stark und wofür sie schwach ist.

### Ergebnisformat

- Claim;
- Quelle;
- Quellentyp;
- Stärken;
- Einschränkungen;
- Unabhängigkeit;
- Aktualität;
- Eignung: stark / mittel / schwach für diesen Claim.

### Regeln

- Keine pauschale Qualitätsnote ohne Bezug zum Claim.
- Bekanntheit ist kein Beweis für Eignung.
- Communityquellen nicht pauschal abwerten; ihren Evidenztyp korrekt einordnen.
- Suchsnippet nicht als eigentliche Quelle bewerten.

### Leitgedanke

> Quellenqualität ist eine Beziehung zwischen Claim und Quelle, keine allgemeine Sternebewertung.
