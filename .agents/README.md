# Matt Pocock Skills für paleo-type

Explizit aufrufbare Arbeitsmethoden, angepasst aus [mattpocock/skills](https://github.com/mattpocock/skills/tree/688f28b1fffc493a91d0d92f4a41ec1a8a853194) (1.3.2, [MIT](LICENSE)). Umfang sind die 27 Einträge des [Plugin-Manifests](https://github.com/mattpocock/skills/blob/688f28b1fffc493a91d0d92f4a41ec1a8a853194/.claude-plugin/plugin.json). Experimentelle und sonstige Ordner außerhalb des Manifests gehören nicht dazu.

## Einstieg

1. [Leitziel](../GOVERNING_OBJECTIVE.md) und [AGENTS.md](../AGENTS.md) auf GitHub lesen. Über den [Leseweg](../README.md) die aktuelle Aufgabe und ihre geltenden Regeln, Daten und Zuständigkeiten bestimmen. Bei unklarem Ziel die betroffene Handlung anhalten.
2. Für ChatGPT Work und Codex gilt ausschließlich der autorisierte GitHub-Connector. Änderungen auf dem vorgesehenen Arbeitsbranch verifizieren. Prüfbelege aus GitHub dem genauen Commit zuordnen. Fehlende Ausführung offen ausweisen. Ein ausdrücklicher Aufruf ersetzt keine Freigabe.
3. Bei wissenschaftlicher Arbeit hat die [Fachmethodik](../methodology/historical-source-workflow.md) Vorrang. Ein Skill erzeugt weder Evidenz noch eine fachliche Abnahme. Für materielle Änderungen gilt [D-016](../methodology/maintenance.md).

## Auswahl und Bestand

Der [lokale Wegweiser](skills/methodenwahl/SKILL.md) prüft beim Einstieg und Wechsel die Passung. Er darf dafür gefunden werden. Die 27 Methoden unten bleiben einzeln auf ausdrücklichen Aufruf beschränkt. `savesax` und `methodenwahl` sind projektlokal. Im GitHub-Lesemodus genügt der Einstieg über [AGENTS.md](../AGENTS.md). Native Anzeige und Anwendung in Codex oder Claude Code sind separat im jeweiligen Host zu prüfen.

[Dateiabgleich](pocock.tsv) zum oben verlinkten Manifest, Blob `c4d506e7313e47a225263f8ea882f83b3dff1bf9`. Pfade beginnen mit dem Skillnamen. Die beiden Git-Blob-IDs erlauben den Vergleich von Vorlage und geprüfter Adaption. Ein Strich kennzeichnet eine ausgelassene Hilfe. Die 18 Auslassungen betreffen Ablauf- und Berichtsvorlagen, Skripte und fremde Ablage- oder Einrichtungswege. Keine verlinkte lokale Abhängigkeit fehlt. Die MIT-Lizenz bleibt unverändert. Bei Änderungen zuerst den betroffenen Inhalt und seine Verweise gegen die Vorlage und den Projektauftrag prüfen, dann nur die betroffenen Bindungen anpassen. Das gilt auch beim Zusammenführen offener Änderungen am Router.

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

[Leser](../tools/skill_reads.mjs) und [Gegenproben](../tests/skill_reads.mjs) präzisieren die [Verbraucherprobe](https://github.com/esany/paleo-type/tree/536fdde0caabe1c5a265640b66bc813d155d193d). Nur aus einer unabhängig geprüften Fassung in einen zugelassenen Host einbinden. Niemals Code des Prüfgegenstands zur eigenen Freigabe ausführen. Bis zur Einbindung über den autorisierten Connector dieselben Prüfungen von Hand vornehmen.

1. Für diesen Auftrag die Pflichtlektüre und aktuelle Zugriffsrechte klären. Der Host liefert `epoch()` mit demselben Symbol nur innerhalb einer gültigen Berechtigung für Auftrag, Rolle, Host und Generation. Bei Entzug sofort ungültig machen, bei Wechsel ein neues Symbol ausgeben. `gitBlob(text)` liefert synchron die Git-Blob-ID der vollständigen UTF-8-Bytes. Der Host besitzt beide Funktionen.
2. Einmal `const {bind, close} = skillReader(epoch, gitBlob)` anlegen. Pro frisch bestätigtem Stand den vollständigen GitHub-Baum `git/trees/<commit>?recursive=1` prüfen. Einen bereits für die Pflichtprüfung geladenen gültigen Baum am selben Commit mitverwenden. Vor einer neuen Revision immer neu binden. Bei Fehler oder Zugriffsverlust den Leser schließen. Eine abgewiesene Connector-Anfrage schließt ihn auch ohne Meldung des Hosts.
3. `const read = bind({repo, commit, result, inventory})` erhält die vollständige Baumantwort (aus `structuredContent.content` als JSON lesen) und die am Stand bestätigte [Solltabelle](pocock.tsv) mit `sha` und `content`. Die 27 Methoden müssen mit dem Katalog übereinstimmen. Hinzu kommen `methodenwahl` und `savesax`. Abweichungen vor einer Verwendung klären.
4. `await read(path, fetchFull)` nur bei Bedarf. Der Adapter liefert die strukturierte Antwort von `fetch_file` ohne Zeilenbegrenzung. Gleichzeitige optionale Abrufe teilen sich einen Aufruf. Pflichtlektüre mit `{fresh: true}`, Auswahlhilfe und Router stets frisch. Der Abruf erteilt keine Aufruferlaubnis. Bei Übergabe, Rollen- oder Rechtewechsel `close()` aufrufen. Keine Wiederverwendung von Live-Entscheidungen.
5. Für Vergleiche je Stand die Pflicht-, Baum- und Dateiabrufe getrennt zählen, einschließlich Fehlversuchen. Nutzbytes, Belege und Entscheidungen abgleichen. Ein zusätzlicher Vollbaum kann die Einsparung weniger Anleitungen aufheben. Ergebnisse gehören zur [Wirkungsprüfung](../engineering/evidence/audits/bug-intent-root-cause-wirknetz-plan-fit-audit-2026-10-07.md#abnahme-des-arbeitswegs).

## Zielhosts

Codex liest `.agents/skills`. Claude Code erreicht dieselben Dateien über [den relativen Verweis](../.claude/skills) und die Regeln über [CLAUDE.md](../CLAUDE.md). Bei einem gleichnamigen eingebauten Befehl die Herkunft prüfen. Pro Projektpfad Namen, Pfade, Rechte und Ladefehler mit dem aktiven Katalog vergleichen. Die Sichtbarkeit im Katalog belegt noch keine Anwendung.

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
