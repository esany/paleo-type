# Matt Pocock Skills für paleo-type

Explizit aufrufbare Arbeitsmethoden, angepasst aus [mattpocock/skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194) (1.3.2, [MIT](LICENSE)). Umfang sind die 27 Einträge des [Plugin-Manifests](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/.claude-plugin/plugin.json). Experimentelle und sonstige Ordner außerhalb des Manifests gehören nicht dazu.

## Einstieg

1. [Leitziel](../GOVERNING_OBJECTIVE.md) und [AGENTS.md](../AGENTS.md) auf GitHub lesen. Über den [Leseweg](../README.md) die aktuelle Aufgabe und ihre geltenden Regeln, Daten und Zuständigkeiten bestimmen. Bei unklarem Ziel die betroffene Handlung anhalten.
2. Für ChatGPT Work und Codex gilt ausschließlich der autorisierte GitHub-Connector. Änderungen auf dem vorgesehenen Arbeitsbranch verifizieren. Prüfbelege aus GitHub dem genauen Commit zuordnen. Fehlende Ausführung offen ausweisen. Ein ausdrücklicher Aufruf ersetzt keine Freigabe.
3. Bei wissenschaftlicher Arbeit hat die [Fachmethodik](../methodology/historical-source-workflow.md) Vorrang. Ein Skill erzeugt weder Evidenz noch eine fachliche Abnahme. Für materielle Änderungen gilt [D-016](../methodology/maintenance.md).

## Issue tracker

GitHub Issues und Pull Requests in esany/paleo-type dienen der Arbeitsverwaltung. Nummer, Art, Zielbranch und aktuelle Fassung prüfen. Auftrag und Abhängigkeiten über die zuständigen Dateien und [Workflow](../methodology/workflow.md) auflösen. Forschungsstand und Priorität haben eigene Eigentümer. Keine automatische Veröffentlichung.

## Triage labels

Die fünf Zustände aus dem Original sind Vorschläge für die Einschätzung im Gespräch. Bestehende Zuweisungen und ihre Bedeutung stehen im [Spickzettel](../SPICKZETTEL.md). Ein Modellhinweis belegt keine Ausführungsreife. Eine offene Fachfrage ist keine Entscheidung des Eigentümers. Keine Gleichsetzung mit GitHub-Labels und keine automatische Zustandsänderung.

## Domain docs

Begriffe je Kontext nach [D-019](../DECISIONS.md), Fachmethodik und zuständigem Vertrag lesen. Architektur und laufende Änderungen über [Engineering-Konfiguration](../engineering/configuration.json) auflösen. Kein zweites Glossar, keine zweite Entscheidungsablage.

## Verwendung

Beispiel für einen ausdrücklich begrenzten Aufruf im Chat

> Nutze code-review in esany/paleo-type für den genannten PR. Prüfe Auftrag und Standards getrennt. Nur lesen.

Wenn der Host den Skill nicht anbietet, die verlinkte SKILL.md über GitHub lesen. Diese Installation ist eine projektspezifische Adaption. Die Texte sind teilweise gekürzt und für die vorhandenen Zuständigkeiten neu gefasst. Setup prüft nur, Wizard begleitet manuelle Schritte im Gespräch. Shell-Vorlagen, Zugangsdaten, lokales Git, automatische Delegation und fremde Ablagestrukturen entfallen. Kein automatisches Update. Bei einem Upgrade Manifest und Methoden gegen den verlinkten Commit vergleichen und die Anpassungen erneut prüfen.

## GitHub-Abrufe bei der Methodenwahl

[Connector-Leser](../tools/skill_reads.mjs) · [Gegenproben](../tests/skill_reads.mjs). Ohne geprüfte Hosteinbindung dieselben Schritte manuell anwenden. Keinen Code aus dem Prüfgegenstand laden und ausführen.

| Schritt | Bindung und Grenze |
|---|---|
| Auswahl | Pflichtlektüre frisch lesen, Host und Auftrag prüfen. Soll aus der Tabelle unten und den projektlokalen Ergänzungen (einschließlich `savesax`). Bei Abweichung betroffene Methode klären. |
| Bestand | Pro Auftrag und Zugriffskontext einmal `bind = skillReader()`. Je bestätigter Revision einen vollständigen Baum über `git/trees/<commit>?recursive=1` abrufen. `read = bind({repo, commit, result, expected})` erhält die Antwort und die Sollnamen. |
| Bedarf | Nur einschlägige Anleitungen, Richtlinien und benötigte Hilfen mit `await read(path, fetchFull)` laden. `fetchFull` liefert die strukturierte GitHub-Antwort von `fetch_file` ohne Zeilenbegrenzung. Gleiche laufende Abrufe teilen. Pflichtabrufe mit `{fresh: true}`, Router immer frisch. |
| Wechsel | Bei jeder Revision erneut binden. Bei Rechte-, Rollen-, Host- oder Auftragswechsel und Übergabe Leser verwerfen. Ein Treffer liefert nur Dateitext. Auswahl, Freigaben, Live-Daten und Nachweise separat prüfen. |

**Messprobe** · Je zweimal [Ausgangsstand](https://github.com/esany/paleo-type/tree/4826c0c256253a6496da0d5bbd68f50d8d73a728) und [Folgestand](https://github.com/esany/paleo-type/tree/2ada7f5915c26243550af3053abbcb2ed3f2e63b). Unter `skills/` jeweils `tdd/SKILL.md`, `tdd/agents/openai.yaml`, `savesax/agents/openai.yaml` lesen. Nur die TDD-Anleitung ändert sich. Soll bei gleicher Pfad-, Commit- und Blobzuordnung **3 + 0 + 1 + 0** Dateiabrufe statt 12. Baum und Pflichtlektüre getrennt zählen. Jede ausgelassene Änderung widerlegt den Gewinn.

## Methoden

| Skill | Einsatz |
|---|---|
| [ask-matt](skills/ask-matt/SKILL.md) | Find the right skill or workflow |
| [code-review](skills/code-review/SKILL.md) | Review a diff on standards and spec |
| [codebase-design](skills/codebase-design/SKILL.md) | Vocabulary for deep-module design |
| [diagnosing-bugs](skills/diagnosing-bugs/SKILL.md) | Diagnose hard bugs and regressions |
| [domain-modeling](skills/domain-modeling/SKILL.md) | Build and sharpen a domain model |
| [grill-me](skills/grill-me/SKILL.md) | Sharpen a plan through interview |
| [grill-with-docs](skills/grill-with-docs/SKILL.md) | Interview with existing documentation and domain owners |
| [grilling](skills/grilling/SKILL.md) | Stress-test thinking a round of questions at a time |
| [handoff](skills/handoff/SKILL.md) | Check restartability from a remote branch and its owners |
| [implement-spec](skills/implement-spec/SKILL.md) | Work through authorized slices of a specification |
| [implement](skills/implement/SKILL.md) | Build work from a spec or tickets |
| [improve-codebase-architecture](skills/improve-codebase-architecture/SKILL.md) | Find and grill architecture improvements |
| [pr](skills/pr/SKILL.md) | Write a PR body that's fast to review |
| [prototype](skills/prototype/SKILL.md) | Prototype to answer a design question |
| [research](skills/research/SKILL.md) | Investigate an engineering question against primary sources |
| [retro](skills/retro/SKILL.md) | Conduct a retrospective on a coding session. |
| [setup-matt-pocock-skills](skills/setup-matt-pocock-skills/SKILL.md) | Verify the existing integration without changing settings |
| [tdd](skills/tdd/SKILL.md) | Test-driven red-green-refactor |
| [teach](skills/teach/SKILL.md) | Teach through a worked example and recall in chat |
| [to-questionnaire](skills/to-questionnaire/SKILL.md) | Draft questions in chat without sending them |
| [to-spec](skills/to-spec/SKILL.md) | Draft a bounded specification with acceptance criteria |
| [to-tickets](skills/to-tickets/SKILL.md) | Draft testable vertical slices and their dependencies |
| [triage](skills/triage/SKILL.md) | Classify an issue without changing its state |
| [wait-what](skills/wait-what/SKILL.md) | Re-pitch that: simpler, with the context I'm missing |
| [wayfinder](skills/wayfinder/SKILL.md) | Map decisions and dependencies from existing owners |
| [wizard](skills/wizard/SKILL.md) | Guide a human-only step without shell scripts or secrets |
| [writing-for-agents](skills/writing-for-agents/SKILL.md) | Write documents agents consume |
