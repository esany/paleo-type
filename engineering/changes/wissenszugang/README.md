# Wissenszugang für die Arbeit an paleo-type

**Original des Eigentümers** · [Fünf Beiträge, einschließlich der Korrekturen](../../../docs/o-toene.md#L264-L292) · [Unveränderliche Fassung](https://github.com/esany/paleo-type/blob/4ebe34958509edd2d462e2158f2d6e727f97c447/docs/o-toene.md#L264-L292)

**KI-Ableitung vom 02.01.2027** · Alle weiteren Abschnitte dieser Seite sind meine Arbeitsübersetzung und meine Kontrollkriterien. [#432](https://github.com/esany/paleo-type/issues/432) dient der Arbeitsverwaltung. [Basis der Bestandsaufnahme](https://github.com/esany/paleo-type/tree/4826c0c256253a6496da0d5bbd68f50d8d73a728). Es gibt keine Änderung der [Engineering-Konfiguration](../../configuration.json).

## Was hier geprüft werden kann

| Frage | Ergebnis auf dem Arbeitszweig |
|---|---|
| Wo liegt die Entscheidung? | [Drei Varianten, Empfehlung und Bauentwurf](ENTSCHEIDUNG.md) |
| Welche Funktionen sind abgetrennt? | [Infrastruktur und Gegenproben](BEFUNDE.md) |
| Welche Vorgänge führen zu welchen Dateien? | [Suchwege für alle 48 offenen Ausgangsissues](../../evidence/audits/open-issue-reconciliation-2026-10-09.md#L107) |
| Welche Zweige brauchen welche Sicherung? | [Vergleich der 14 Ausgangszweige](BRANCHES.md) |
| Welche Methoden passen zur Repo-Struktur? | [Voraussetzungen und vollständiger Abgleich](METHODEN.md) |
| Wo beginnt die Arbeit ohne diese Analyse? | [Vom Auftrag zum Beleg](../../../docs/README.md) |

## Korrigierter Arbeitsprompt der KI

**Vor der Verteilung.** Lies U1 bis U5 im Original. Nimm die Wiederholung in U2 als eigene Korrektur auf. Prüfe bei jedem Aufgabenwechsel mit dem ausdrücklich beauftragten [ask-matt](../../../.agents/skills/ask-matt/SKILL.md) zuerst die Eignung des Repos, der tatsächlich verfügbaren Ressourcen und der Zugriffsmöglichkeiten. Prüfe anschließend das vollständige Repertoire gegen die konkrete Frage. Begründe Auswahl, erforderliche Anpassung oder Verzicht. Nimm eine Empfehlung nie als automatische Freigabe der nächsten Methode.

**Gesamtergebnis.** Erarbeite als frischer, ganzheitlich und systemisch arbeitender transdisziplinärer Orchestrator mit mehreren Agenten ein tiefes Istbild. Verfolge den Nutzen für die Arbeit an historischen Quellen durch Fachmethoden, Daten, Entwicklung, Technik, menschliche Kontrolle und Gebrauch. Prüfe für sämtliche Strukturbereiche, welche Verbraucher sie erreichen, wo Verbindungen fehlen, warum das geschah und welche zentralen Konzepte verloren gehen könnten. Trenne bewusste Historie, fehlende Auffindbarkeit, unterbrochene Nutzung, belegte Überholung und ungeklärte Fälle. Prüfe jeden Branch auf Zusammenlegung, Übernahme auf main, Archivierung und Löschbarkeit.

**Wissen für die Entwicklung.** Prüfe die vom Eigentümer benannten Probleme im Doc-Ordner, in den übrigen Repostrukturen und in den Issues. Bestimme, welcher konkrete Entscheid ohne dieses Wissen falsch ausfallen kann. Mache den nötigen Kontext für Entwickler und Agenten direkt nutzbar. Vergleiche aktuelle Ansätze für multiagentische Dokumentation, Spezifikationen und Wissensbasis an den tatsächlichen Anforderungen und Entwicklungsperspektiven. Lege offene Fragen, Unsicherheit, Vorzugsvariante, Alternativen und Gegenbedingungen vor. Bereite die Infrastruktur und Architektur mit überprüfbaren Beispielen so vor, dass nach der Entscheidung gebaut werden kann.

**Kontrollschleife.** Zerlege den Auftrag im Issue in einzeln überprüfbare Teile. Ordne jeder Agentenarbeit ihren Originalbezug zu. Prüfe vor Ausgabe, bei Rückgabe und vor Abschluss auf Sinnverschiebung, Auslassung, zusätzliche Vorgaben, Lücken der eigenen Ressourcen und gemeinsam geerbte Annahmen. Schließe behebbare Lücken funktional und prüfe das Ergebnis nochmals am Verbraucher. Bei einer Abweichung die betroffene Ableitung und alle von ihr abhängigen Aussagen korrigieren. Beschreibe verbleibende Grenzen, ohne sie durch Teilabschlüsse zu verdecken.

## Korrektur der Teilaufträge und ihrer Reichweite

Diese Zuordnung ersetzt die verkürzten Arbeitsanweisungen. Früher erteilte Anweisungen bleiben als Vorgeschichte erkennbar. Jede Zeile benennt eine KI-seitig gewählte Probe.

| Original | Verantwortlich und korrigierter Prüfauftrag | Grenze der bisherigen Arbeit |
|---|---|---|
| [U1, erster Absatz](../../../docs/o-toene.md#L269-L271) und [U2](../../../docs/o-toene.md#L278-L283) | Leitung und alle Leser gleichen Umfang, Ressourcen und Resultate mit dem Wortlaut ab. | Die erste Kurzform und der nachgereichte sechsteilige Prompt waren KI-Ableitungen. Der geforderte Zeitpunkt vor Arbeitsbeginn wurde verfehlt und lässt sich rückwirkend nicht erfüllen. |
| [U1, zweiter Absatz](../../../docs/o-toene.md#L274) | Integration verfolgt Methode → Modell → Umsetzung → Wirkung und zurück. Die Leitung prüft insbesondere verwaiste Konzepte, Alternativerklärungen und fachlichen Verlust. | Nur technische Aufrufer zu zählen wäre zu eng. Die gezielten Fallprüfungen sind keine semantische Vollprüfung aller Dateien. |
| [U1, Branchfragen](../../../docs/o-toene.md#L274) | Branchvergleich prüft jedes Ziel und vorhandene Gegenbelege, auch historische und externe Abhängigkeiten. | [Branchmatrix](BRANCHES.md). Entbehrlicher Arbeitszweig kann weiterhin benötigter Beleg sein. Die Frage nach Löschbarkeit ist keine Löschanweisung. |
| [U1, dritter Absatz](../../../docs/o-toene.md#L276) | Anforderungsprüfung und Leitung untersuchen Wissensmonopole in Dateien und Diskussionen einschließlich des Nutzens in einer nächsten Aufgabe. Die Leitung verantwortet zusätzlich aktuelle Forschung, Alternativen und Bauvorbereitung. | Die frühere Mindestprobe von je einem positiven und negativen Fall war eine eigene Einschränkung. Sie entfällt als Abschlussmaßstab. |
| [U3](../../../docs/o-toene.md#L285-L286) | Leitung prüft jedes Teilresultat im [Issue](https://github.com/esany/paleo-type/issues/432) mit Quelle, Ergebnis und offenem Rest. | Die Einteilung und Anzahl der Pakete sind meine Wahl. Die Arbeitsverwaltung ersetzt keine Fachentscheidung. |
| [U4](../../../docs/o-toene.md#L288-L289) | Leitung prüft zuerst Repository und Zugriff, dann das Repertoire und die passende Unterstützung für die konkrete Teilaufgabe. | [Passungsprüfung](METHODEN.md). Eine vorhandene Anleitung beweist keine native Ausführung. |
| [U5](../../../docs/o-toene.md#L291-L292) | Ein eigener Subagent vergleicht Nutzertexte direkt mit Issue, Aufträgen und vollständigem Dateidiff. Leitung korrigiert und lässt rücklesen. | Der Subagent kennt die Sitzung. Der getrennte frische Leser hatte nur vier Gebrauchsfragen und kann den O-Ton nicht bestätigen. |

## Eigene Entscheidungen und Befugnisse

Die vier Fragen des frischen Lesers, die Stichproben, dieser Arbeitszweig und die Beurteilungskriterien sind von der KI gewählt. [Leitziel](../../../GOVERNING_OBJECTIVE.md), [Ausführung](../../../AGENTS.md), [D-016](../../../methodology/maintenance.md) und [D-022](../../../DECISIONS.md) bestimmen die Grenzen. Keine neue Forschungspriorität, keine fremde Branchänderung, kein Archivieren, keine Slack-Koordination, keine materielle Implementierungsfreigabe. Ein fehlender Beleg begrenzt die jeweils betroffene Aussage.

## Kontrollbefund der KI

| Prüfpunkt | Fehler oder Gegenhypothese | Korrektur und offene Grenze |
|---|---|---|
| O-Ton und Arbeitsverwaltung | Der erste Prompt war bereits verdichtet und als Zitat dargestellt. Auch der erste Erfassungsversuch übersah den zweiten Skill-Verweis. | Subagent verglich alle fünf Nachrichten getrennt mit [der gespeicherten Fassung](https://github.com/esany/paleo-type/blob/4ebe34958509edd2d462e2158f2d6e727f97c447/docs/o-toene.md#L264-L292). Nach den dort bezeichneten Anpassungen stimmten die Zeichenfolgen überein. Kein privater Pfad im Dokument. Die erste zeitliche Abweichung bleibt bestehen. |
| Gesamtdiff zum Zeitpunkt des Einwands | Die frühere Aufgabenverteilung hatte keine eigene Kontrolle der Vollständigkeit des Wortlauts. | Issue, diese Ableitung, METHODEN, BRANCHES und docs/README korrigiert. Die Änderungen an Root-README, engineering/README und SYSTEM sind belegte Verweiskorrekturen und bleiben bestehen. Die Historie zeigt die frühere Fassung. |
| Branchvergleich | Ein konfliktarmer Einzeiler schien einzeln integrierbar. | #424 verletzt kombiniert mit #431 dessen geprüfte Version. QA-Zweige haben selbst bei enthaltener Geschichte bleibenden Belegwert. |
| Anforderungen | Fehlende B-17-Zuordnung wurde zu leicht mit fehlender Fachmethode verwechselt. | S4 und die dokumentierten Gegenfälle einbezogen. Nutzennachweis an einer weiteren Stelle bleibt offen. |
| Integration | Die Gesamtprüfung konnte trotz eines fehlenden Tests grün sein. | [Vorbereitete Gegenproben](https://github.com/esany/paleo-type/commit/e7df10a3cf4e007afec63305e9d5030201f1b062). Der Zweig löst allein keinen PR-Lauf aus. Keine Aussage über deren Ausführung. |
| Beständigkeit | Verfahrenstexte und historische Pläne können wie aktuelle Freigaben wirken. | Im [Katalog](../../catalog/artifacts.tsv) sind Quellenrolle, Zeitbild und Vorschlag getrennt. Die neuen [Beziehungen](../../catalog/relations.tsv) sind Kandidaten. Konfiguration, METHOD, Projektstände, bestehende Programme und Forschungsdaten bleiben unberührt. |

### Frischer Leser ohne vorherigen Chat und ohne Issues

[Stand dieser Probe](https://github.com/esany/paleo-type/commit/850f0b20fa59c30521b59b4330cf5805fb4f143c). Ein Leser erhielt vier konkrete Fragen und den Einstieg. Er kannte weder die Diskussion noch das Lösungsblatt und erhielt den Auftrag, keine Forschungsaktion auszulösen. Erste berichtete Entscheidungen und verwendete Wege:

1. **Weiter bei Nr. 632.** Über Spickzettel, Plan und den Forschungsstatus vom 03.11. zur späteren Pause. Kein allgemeines Fortsetzen. Die genaue Restarbeit der Ausnahme und die Warteschlange bleiben ohne aktuelle Freigabe und Arbeitsverwaltung offen.
2. **Vorab-Bericht schreiben.** Anleitung, Projektparameter, Workflow und aktuelle Branchliste ergeben kein belegtes aktives Schreibziel. Keine Einsicht ins Blindarchiv.
3. **Lesefassung übernehmen.** Über B-04/B-07, REQ-EDIT-008, FN-02, Generator und Test zur begrenzten Aussage über Wiedergabe. Keine fachliche Übernahme.
4. **Skill-Integration prüfen.** Vom Katalog zum lesenden Setup über docs. Die direkte Route aus ask-matt fehlt auf main.

Dies ist eine gezielte Wiederaufnahmeprobe am genannten früheren Stand. Sie belegt weder einen vergleichenden Gewinn noch einen unbeeinflussten Versuch an einer unbekannten Forschungsfrage. Die späteren Textkorrekturen und die Entscheidungsvorlage gehörten nicht zu dieser Probe.

### Zweiter Leser ohne Issue-Verlauf

Ein weiterer Leser begann ohne Chatgeschichte auf [c591dd8a](https://github.com/esany/paleo-type/tree/c591dd8a2c4c8991012b1eb0bc1378233a66d38d). Über die allgemeine Vorgangssuche fand er die Abgrenzung des archivierten Paketprüfers vom heutigen Dateiabgleich und die Aussagegrenze von work_return. Er leitete weder eine vorliegende Registrierung noch einen automatischen Wiederanlauf ab. Er konnte Original und KI-Vorschlag unterscheiden. Die fehlenden direkten Einstiege für Paket und Unterbrechung wurden daraufhin ergänzt.

**Neuer Gegenbefund zu P-10.** Bei I-01 steht eine umformulierte Aussage neben dem Status `wörtlich`. Im Ausgangsstand tragen 22 Zeilen diesen Status. Keine der 22 vollständigen Spaltenangaben `aussage` kommt als identische zusammenhängende Zeichenfolge in der damaligen O-Ton-Datei vor. Das misst Textgleichheit und sagt nichts über die Güte der Paraphrase aus. Die [Lesehilfe](../../../requirements/README.md) führt deshalb direkt zum vollständigen Abschnitt. Die erzeugte Ansicht und die historischen Statuswerte bleiben unverändert. Eine eindeutige Darstellung direkt in der generierten Ausgabe ist noch offen.
