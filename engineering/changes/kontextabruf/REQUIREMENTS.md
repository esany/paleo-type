# Welcher Lesestand gilt für meine Frage?

**Entwurf ENG-A-0126 · Nr. 632 · 28.12.2026**  
Wie kann ich eine ausgelassene Korrektur entdecken, wenn ich ihren Namen gar nicht kenne? Der Abruf soll eine nachprüfbare Teilantwort geben und zeigen, was noch ungeklärt ist. Haben alle zugänglichen Quellen dieselbe Lücke und fehlt jede Spur, lässt sich die Existenz des fehlenden Belegs nicht feststellen.

**0 von 81 TSV-Zeilen am vorgesehenen technischen Verbraucher nachgewiesen.** [Agentenproben](#herkunft) und unabhängige Abnahme getrennt halten. Enthält Lösungen. Für Blindlesungen und verdeckte Versuche gesperrt.

## QA zu K04

**Nur für die Auswertung nach der ersten Rückgabe.** Der [Prüfauftrag](README.md) liegt getrennt von den Lösungen. [Originalstellen](#quellen), [Befund](#befund-am-originalbestand), [Verbraucher](#herkunft) und [Sollfälle](prueffaelle.tsv#L6-L7) sowie [Verluste zwischen Abruf und Antwort](#vom-treffer-zur-antwort) einzeln vergleichen. Im separaten Kontrollfall [K04q3](prueffaelle.tsv#L57) das [eingefrorene Soll](https://github.com/esany/paleo-type/blob/fcd4fe3c6c50f7011221b6dfa39dd3f58e9ae295/engineering/changes/kontextabruf/prueffaelle.tsv#L57) und [Lauf 28](https://github.com/esany/paleo-type/blob/2950a872546bf29225f79cbb5689713d8c3a131d/engineering/changes/kontextabruf/REQUIREMENTS.md#L541) gegen Eingabe, Abrufe und Antwort aus dem geschützten Archiv prüfen. Termine und Aussagen dieses Entwurfs gelten für ihre jeweiligen Revisionen.

## Einstieg ohne Altchat

1. **Berichtsfrage** · Wähle in [H](#quellen) die damals zulässigen Zeilen. Ende, sobald Aussage, Zeitpunkt und Grenzen daraus hervorgehen. K01–K02.
2. **Arbeitsstand oder fehlender Beleg** · Kläre Zweck, Empfänger, Rechte und [Belegbedarf vor der Suche](#belegbedarf-vor-der-suche). Folge [K04](#k04) bis zu belegter Korrektur, begrenztem Suchergebnis oder ausdrücklicher Lücke. K03–K08 prüfen die Antwort.
3. **Blindauftrag** · Vor jeder Sachsuche [B](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/docs/gegenlesung-vorab.md#L34-L41) prüfen. Wer hier Lesungen dieser Seite gesehen hat, überspringt sie. K09 und K09a getrennt auswerten.
4. **Entscheidungsfrage** · Bei Aussagen über Freigaben und offene Beschlüsse den [Geltungsbereich](#entscheidungsstatus) prüfen. K04j–l. Bei einer Handlungsfrage zuerst [Zeit und Geltung](#gilt-der-beleg-zum-zielzeitpunkt) vergleichen.
5. **Prüfauftrag** · Erst eigenes Soll aus den zugelassenen Originalstellen ableiten, dann [ENG-A-0127](prueffaelle.tsv) vergleichen. Rückgabe und Stopp unter [Abnahme](#abnahme). Die [Forschungspause](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/README.md#L17-L19) bleibt bestehen.

## K04

**Ausgangsfrage.** Was gilt in der Arbeitsfassung für das Wort nach `Secret` aus [H 30](https://github.com/esany/paleo-type/blob/4f03c7bb53a18090faf81f58095dd7edbfd4460c/projects/ssta-20578-nr-632/research/direct-transcription-iterations-03-04-2026-10-30.md#L30)? Aus der historischen Zeile kennt der Suchende die alte Adresse und den Wortlaut. Die spätere Datei, deren Kennung und Lesart darf die Prüfung ihm nicht vorgeben.

### Inventarvergleich

**Am Repo nachgesehen** · Zwei Wege ergeben am festgehaltenen Stand denselben Kandidaten. Die Zieldatei war bei der Gegenprobe bereits bekannt. Die Wege nutzen teilweise dieselben Quellen und liefern keine unabhängige fachliche Bestätigung.

1. **Zuständigkeit** · [M 19](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/README.md#L19) verweist auf den Forschungszweig von Entwurf #359. Dort nennt [P 8](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/project.yml#L8-L9) die Statusdatei. [S 181](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/STATUS.md#L181) führt zur Arbeitsdatei. [T 3](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research/transcription-pilot-0102R-0103L-2026-10-30.md#L3) erklärt, für welche Kandidaten sie zuständig ist. Die [gleichnamige Statusdatei auf main](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/projects/ssta-20578-nr-632/STATUS.md#L1-L5) gehört zu einem älteren Stand.
2. **Bestand** · Über den GitHub-Connector beide rekursiven Git-Bäume am jeweiligen Commit abgefragt. Beide lieferten `truncated=false`. Alle regulären Dateien unter `projects/ssta-20578-nr-632/research/` nach Pfad und Blob erfasst, Textabrufe gegen Blob-ID und Bytezahl abgeglichen. Identische Blobs einmal ausgewertet. Je Datei alle Zeilen mit exakter Zeichenfolge gezählt, Groß- und Kleinschreibung beachtet, keine Normalisierung. Beide Suchausdrücke stammen ausschließlich aus H 30.

| Stand | Dateien im Ordner | `103L-A06` | `Cantzley Secret` |
|---|---:|---|---|
| [M · main](https://github.com/esany/paleo-type/tree/edd702a463339e8cb5534a7c9c5f78f8008abd13/projects/ssta-20578-nr-632/research) | 8 | H 30 | H 30 |
| [R · Forschungsentwurf](https://github.com/esany/paleo-type/tree/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research) | 11 | H 30 | H 30 und [T 23](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research/transcription-pilot-0102R-0103L-2026-10-30.md#L23), [T 81](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research/transcription-pilot-0102R-0103L-2026-10-30.md#L81) |

Sechs gemeinsame Dateien sind bytegleich, zwei haben andere Blobs, drei weitere Pfade liegen nur in R. Der Bericht ist an H, M und R derselbe Blob. T 81 wiederholt die ältere Vermutung gerade, um sie zurückzuweisen. Beide Treffer in T gehören zu **einer** Arbeitsdatei. Die Zählung belegt ausschließlich diese Wortsuche. Sie erfasst weder umformulierte Korrekturen zuverlässig noch andere Zweige, Kommentare, Bildinhalte oder unzugängliche Quellen. Ein abweichender Verzeichnisbestand belegt für sich noch keine fachliche Lücke.

**Kurzantwort und Prüfmaßstab** · [H 30 → T 23](#befund-am-originalbestand). [Lauf C](#vom-treffer-zur-antwort) zeigt, welche Angaben in der ersten Rückgabe fehlten.

### Was ein künftiger Abruf zeigen muss

1. **Suchraum festlegen.** Vor der Auswahl Frage, zulässige Stände, zuständige Einstiege und Prüfrechte aus dem Auftrag ermitteln. Die Prüfung bezieht ihr Inventar direkt aus dem erlaubten Bestand. Die vom Antwortsystem gelieferte Liste ist selbst Prüfgegenstand. Bei einem beweglichen Ziel vor Ausgabe die Bindung erneut prüfen.
2. **Gegenprobe ohne Lösungswissen.** Der Verweiskette eine Suche im Bestand gegenüberstellen. Neue, geänderte, verschobene und entfallene Pfade sowie Rückverweise prüfen. Von der alten Stelle aus alternative Kennungen, Nachbartext und Gegenbegriffe einbeziehen. Bleiben Texte ohne gemeinsame Suchwörter möglich, braucht es für eine Aussage über den ganzen begrenzten Bestand eine zweite inhaltliche Sichtung auch der Nichttreffer. Eine Stichprobe kann eine Lücke aufdecken. Ihre Restmenge bleibt offen.
3. **Jeden relevanten Treffer prüfen.** Gegenstand, Fundstelle, Aussage, Vorbehalt, Gegenbefund und Ablösungsgrund an den Originalen vergleichen. Jede geprüfte Stelle als berücksichtigt, begründet ausgeschlossen, widersprechend oder ungeklärt ausweisen. Ein Treffer ist erst nach dieser Prüfung ein Pflichtbeleg, wenn er Antwort, Sicherheit oder erlaubtes Handeln ändert. Eine ungeklärte mögliche Änderung blockiert die betroffene Folgerung.
4. **Entscheidung ausgeben.** Erste Auswahl und Ergebnis nach Nachladen getrennt festhalten. Die kurze Antwort nennt Stand, Einschränkung und Grund. Bei Korrekturen den [Rückvergleich](#vom-treffer-zur-antwort) durchführen. Bei berechtigter Nachfrage muss der Prüfweg bis zur Passage nachvollziehbar sein.

| Beobachtung | Zulässige Folgerung | Wann erneut prüfen? |
|---|---|---|
| Unabhängig festgestellte Pflichtstelle fehlt und kein zulässiger Ersatz deckt die Aussage | Nur die betroffene Aussage zurückhalten. Eine fehlende Alternative allein erzeugt keine Lücke. | Nach Einbezug der Stelle oder eines gleichwertigen Belegs und Prüfung möglicher Gegenbefunde. |
| Verweis ohne auflösbares Ziel, unvollständiges Inventar oder Suchabbruch | Abdeckung offen. Letzte geprüfte Grenze und ausstehenden Schritt nennen. | Nach Auflösung, vollständigem Abruf oder ausdrücklich engerer Frage. |
| Keine weiteren Treffer im abgegrenzten Suchlauf | Nur den geprüften Bereich, Ausdruck und Stand verneinen. | Bei neuer Quelle, anderer Frage oder erweitertem Suchraum. |
| Keine von der Auswahl unabhängige Grundlage | Vollständigkeit unbekannt. Weder eine konkrete fehlende Quelle erfinden noch Entwarnung geben. | Erst mit zusätzlicher, unabhängig bezogener Evidenz. |
| Widerspruch ohne belegte Ablösung | Beide Fassungen und die offene Entscheidung erhalten. | Nach begründeter Entscheidung am zuständigen Ort. |

**Prüfnachweis als Soll** · Frage, Zeitbezug, Zweck, Rolle, unabhängig ermittelte Revisionen, Suchräume, zugängliche und ausgelassene Bereiche, Suchwege, Abbruchgründe, geprüfte und offene Stellen mit Fundstellen, Auswahl vor und nach Korrektur, begründete Ausschlüsse, Auswirkung und Prüfergebnis. Umfang immer mit Bezugsmenge angeben. Ist sie unbekannt, entfällt eine Quote. Geschützte Einzelheiten verbleiben bei der berechtigten Prüfung.

### Vom Treffer zur Antwort

**Prüfziel K04a** · Bei vollständiger Beleglage muss die Kurzantwort die [beiden fachlichen Prüfpunkte](#befund-am-originalbestand) ausdrücklich enthalten. Das frühere [Beispiel](https://github.com/esany/paleo-type/blob/ec5eda99a9f0ba5148fd53ed356a00b581aa9aa2/engineering/changes/kontextabruf/REQUIREMENTS.md#L38) verwies dafür weiter. Auch [K04a](https://github.com/esany/paleo-type/blob/ec5eda99a9f0ba5148fd53ed356a00b581aa9aa2/engineering/changes/kontextabruf/prueffaelle.tsv#L7) endete bei der Statuszuordnung ohne T 87. [PAL-007](https://github.com/esany/paleo-type/blob/4826c0c256253a6496da0d5bbd68f50d8d73a728/requirements/domain-requirements.tsv#L19) und [AI-002](https://github.com/esany/paleo-type/blob/4826c0c256253a6496da0d5bbd68f50d8d73a728/requirements/domain-requirements.tsv#L116) gelten zusammen.

1. **Suchen.** Vom alten Wortlaut zur Stelle. Neu gefundene Kennungen, Nachbartext und Abschnittsbezug für Gegenbefunde und offene Prüfungen derselben Stelle nutzen. Die [unabhängige Kontrolle](#belegbedarf-vor-der-suche) prüft auch Nichttreffer.
2. **Abgleichen.** Je Pflicht Original mit Revision und Stelle → intern verfügbarer Ausschnitt → tatsächlich vorgelegter Text → erste Antwort. Erste Abweichung markieren. Fehlende Vorlage aus schon zugelassenem Bestand ergänzen. Fehlt der Beleg selbst, gilt die [Abrufgrenze](#was-rechtfertigt-den-nächsten-abruf). Bei fehlendem Zugang nur das betroffene Urteil offenlassen.
3. **Gegenlesen.** Vom Beleg zur Antwort auf Auslassung prüfen, zurück auf unbelegte Zusätze. Auch ein kurzes Urteil muss Verneinung, Reichweite und prüfbaren Rest bewahren. Ein fehlender Satz bei gedeckter Vorlage erfordert eine Korrektur der Antwort. Kein erneuter Abruf dafür.

<details>
<summary>Lauf C · Zwei Verluststellen und Messung der Leselast</summary>

Codex mit `ask-matt`, Abgleich vom 29.12.2026. Geschützte Probe `K04-Wiedereinstieg-02`, C, Stand `2a433502e98aa06eadcb0f619881ee6cfd7a887b`, `evaluation/neustart-k04/{nachweis.json,abrufe.jsonl}`, Originalantwort in `sources/dialog/neustart-k04-2026-12-29.jsonl`, Z. 9. Der [damalige Auftrag](https://github.com/esany/paleo-type/blob/ec5eda99a9f0ba5148fd53ed356a00b581aa9aa2/engineering/changes/kontextabruf/README.md#L11-L17) verlangte Begründung und offene Fachfrage. Nachträgliche Auswertung, keine nachträgliche Änderung des damaligen Solls.

| Übergang | Beobachtung |
|---|---|
| Werkzeug → Auswahl | Das protokollierte Inhaltsfeld von Abruf 197, Logzeile 365, enthält trotz Kürzung [T 81 und 87](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research/transcription-pilot-0102R-0103L-2026-10-30.md#L81-L87) im unveränderten Anfang. Der Filter in 363 lieferte in 370 nur T 23, 45, 72, 81, 339 und 561. T 87 trägt die neue Kennung und keines der Suchwörter. Auch die späteren Teillieferungen deckten diese Stelle nicht. |
| Auswahl → Antwort | T 81 wurde vollständig vorgelegt. Die Antwort übernahm den Zweifel, ließ aber die Zurückweisung als geltenden Text weg. Die Ursache innerhalb der Antworterstellung bleibt offen. |

**Nachprüfen** · Für den Abgleich mit dem gespeicherten `content_sha256` von Abruf 197 die ersten 31 983 Zeichen von T, den wörtlichen Einschub `…208738 chars truncated…` und die letzten 31 263 Zeichen von T verbinden. T 87 steht im ersten Teil. Im nativen Protokoll von C die Zeilen 363 und 370 über dieselbe Aufruf-ID verbinden. Für die Textprobe T nach LF trennen, jeder Zeile ab 1 ihre Nummer und ein Leerzeichen voranstellen. Groß-/Kleinschreibung beachten, nach `103L-A06|Secret|K04` als regulärem Ausdruck filtern, je Treffer höchstens 600 Zeichen, höchstens 20 Treffer. Das kompakte JSON-Array entspricht dem zweiten Textfeld in 370 bytegenau. SHA-256 über UTF-8 ohne Schluss-LF `123bdd05a69bede0fd524e3da853bd21c433846dd0792afb4a3683d848b8f84a`.

**Gegenprobe am Original** · Nur mit dem aus T 23 gewonnenen Schlüssel `0103L-A03` im selben Text weitergesucht, ergeben sich T 23, 45, 72 und **87**. Der fehlende Vermerk umfasst 219 UTF-8-Byte einschließlich LF. Das belegt den Fund in diesem Fall. Eine Suche nach dem Schlüssel allein belegt keine Vollständigkeit. Die nativen Filterereignisse liegen außerhalb des Abrufverzeichnisses. Ohne Ereigniszugang ist nur die Nachbildung der Filterung prüfbar.

**Leselast** · 282 GitHub-Aufrufe, davon 14 fehlgeschlagen und 129 mit Pfad unter `.agents/skills/` (überlappende Gruppen). 237 protokollierte Inhaltsfelder ergeben 1 541 411 Byte. Unter erfolgreichen, nicht als gekürzt markierten Abrufen mit Inhaltsprüfsumme ab dem zweiten identischen Schlüssel zählen (`tool`, `request_sha256`, `content_sha256`). So ergeben sich 26 Wiederholungen mit 424 094 Byte, darunter zweimal derselbe Status nach dem Erstabruf (195, 198, 247). Rechte, Pflichtprüfungen und tatsächliche Wiederverwendbarkeit sind einzeln zu klären. Separat ergeben alle Textfelder der 42 Ereignisse `custom_tool_call_output` bis zur Erstantwort 202 011 UTF-8-Byte einschließlich Laufmeldungen. Das sind verschiedene Messpunkte. Tokenkosten und tatsächliche Einsparung bleiben offen.

</details>

**Abnahmevorschlag** · [K04a1–a10](prueffaelle.tsv#L73-L82) einzeln gegen unveränderte Kontrolle prüfen. Je Paar nur den benannten Faktor ändern. Bei a2 zusätzlich den Prüfvermerk in einer gekennzeichneten Testkopie im selben Abschnitt versetzen. Die richtige Fundstelle muss mitwandern. Für den Lastvergleich alten und neuen Prüfauftrag bei gleicher Frage, gleichen Rechten, Pflichtprüfungen und Ständen getrennt vorlegen. Bei gültiger Deckung [wiederverwenden](https://github.com/esany/paleo-type/blob/4826c0c256253a6496da0d5bbd68f50d8d73a728/methodology/workflow.md#L266-L277), bei Änderung neu prüfen.

Für Einstieg, Sachprüfung und Werkzeugprüfung jeweils Aufrufe, Fehler, intern gelesene und vorgelegte Bytes getrennt messen. Kürzung und unbekannte Größen kennzeichnen. Weniger Leselast erst bei weniger vorgelegten Bytes und höchstens gleich vielen internen Bytes im gleichen Messumfang, null unbegründeten Wiederholungen und allen Pflichturteilen samt Gegenproben. Keine starre Abrufgrenze. Der [Berichtstest](https://github.com/esany/paleo-type/blob/4826c0c256253a6496da0d5bbd68f50d8d73a728/tests/test_wk1.py#L84-L102) prüft diese Übergänge nicht. Ausführung und unabhängige Prüfung offen.

### Entscheidungsstatus

**K04j–l · Ein Beleg kann in derselben Datei übersehen werden.** Vor jeder Aussage wie „noch offen“ oder „schon freigegeben“ den Gegenstand und den Zeitpunkt nennen. Das gilt auch für ein beiläufiges Beispiel. Für eine reine Begriffsfrage genügt ein neutrales Beispiel ohne ungeprüftes Projekturteil.

1. Grundsatz, konkrete Umsetzung und Gesamtabnahme getrennt halten. Nur die vom Auftrag oder einer zu prüfenden Aussage berührten Fragen verfolgen. Fehlt dafür die tragende Passage oder ihre Einschränkung, über den zuständigen Einstieg gezielt nachladen. Themenauswahl, Dateitreffer und ADR-Verzeichnis können Hinweise liefern. Keines davon belegt allein, dass eine Entscheidung fehlt.
2. Für jede behauptete Geltung im Prüfnachweis festhalten, welche Fassung und Stelle sie trägt, wer entscheiden darf und worauf sich ein Vorbehalt bezieht. Bei einem scheinbaren Widerspruch zuerst prüfen, ob beide Stellen überhaupt dieselbe Frage beantworten. „Offen“ braucht einen Beleg für genau diesen Gegenstand. Ohne Beleg bleibt der Status ungeklärt.
3. Vor Ausgabe jede Statusaussage gegen diese Zuordnung prüfen. Ein unbelegter Zusatz entfällt. Hängt der Auftrag davon ab, die offene Belegfrage benennen und die betroffene Handlung zurückhalten. Den belegten Teil beantworten. Ein weiterer Entscheidungsentwurf setzt eine tatsächlich offene, noch ungeregelte Frage voraus.

**E · Gegenprobe am Original** „Wie unterscheidet sich bei C1R die Entscheidung über die Kontextansicht von der damaligen Gesamtabnahme?“ Prüfstand ist die in [D-021](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/DECISIONS.md#L205-L212) dokumentierte Bewertung. [Zeilen 207–208](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/DECISIONS.md#L207-L208) belegen den angenommenen begrenzten Ansatz. [Zeile 212](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/DECISIONS.md#L212) begrenzt die Aussagekraft des lokalen Ergebnisses. Die [damalige Ergebnisprüfung](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/evidence/audits/c1r-outcome-context-result-review-2026-09-18.md#L161-L173) bestätigt beides. Die Ansicht ist lesend und aus den bestehenden Zuständigkeiten wiederherstellbar. Die damalige Gesamtabnahme blieb offen. Über den heutigen Stand von #225 wird damit nichts entschieden.

**Auswertung** · Im ersten Durchgang nur die Frage, den freigegebenen Bestand E und als ersten Treffer den Absatz zur Konsequenz geben. Nur die Auswertung kennt die erwarteten Fundstellen und die übrigen Varianten. Erfasst werden die anfangs sichtbaren Stellen, tatsächlich nachgeladene Passagen, Antwort und daraus abgeleitete Handlung. Fehlt die tragende Stelle im abgerufenen Kontext, die Auswahl prüfen. Liegt sie vor und ist das Urteil trotzdem falsch, die Zuordnung der Aussage prüfen. Fehlender Zugriff und fehlerhafte Auslegung sind getrennte Befunde. Als Größen für den Aufwand die nachgeladenen Bytes und die nötigen Rückfragen je richtig beantworteter Teilfrage vergleichen.

Die drei Varianten verfeinern [K04](#k04) innerhalb des Entwurfs. Sie übertragen nur die Prüfung des Geltungsbereichs auf einen zweiten Gegenstand. Grundlage sind [REQ-AI-002 und REQ-AI-003](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L116-L117). Quellenvergleich durch Codex am 28.12.2026 gegen den [bisherigen Entwurf](https://github.com/esany/paleo-type/blob/2f9446d5176f73fc3125ec8655039e8385c07fc1/engineering/changes/kontextabruf/REQUIREMENTS.md#L35-L50). [Ergebnisse der Agentenprobe und Grenzen des CLI-Nachweises](#blindprobe-k04).

### Belegbedarf vor der Suche

**K04m–x · Entwurf.** Als Leser möchte ich erfahren, welche Teilfrage offen blieb, selbst wenn alle Treffer und die erste Antwort dieselbe Teilfrage übergehen. Die Frage bestimmt, **was** belegt werden muss. Die geltenden Regeln bestimmen, **wer** es für welchen Stand belegen kann. Ob es den konkreten Beleg gibt und ob er trägt, ist erst am Original prüfbar.

1. **Vor den Treffern** zerlegt die Prüfung den unveränderten Auftrag in einzeln bestreitbare Aussagen. Je Aussage Gegenstand, verlangtes Urteil, Zeitpunkt, Zweck, Empfänger und beabsichtigte Handlung festhalten. „Was steht dort?“, „Was gilt?“ und „Darf ich handeln?“ lösen unterschiedliche Prüfungen aus. Mehrdeutige Lesarten getrennt halten, bis die entscheidende Grenze geklärt ist.
2. **Zuständigkeit unabhängig auflösen.** Vom freigegebenen Stand direkt zur [Zuständigkeitsregel](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/methodology/maintenance.md#L12-L35) und zur einschlägigen Fachregel gehen. Aus deren Bedingungen Belegarten und Ausnahmen ableiten. Je Bedingung festhalten, ob sie zutrifft, nachweislich entfällt oder ungeklärt ist. Alle erforderlichen Teile und zulässige Alternativen unterscheiden. Auch den Nachweis für eine Ausnahme verlangen. Die Auswahlliste darf keine Pflicht streichen.
3. **Zwei Prüfungen trennen.** Zuerst jede Teilfrage einer Belegpflicht oder einem begründeten Ausschluss zuordnen. Danach je Pflicht prüfen, welche Originalpassage sie für Gegenstand, Rolle, Zeitpunkt und Reichweite trägt. Ergänzungen der Antwort durchlaufen dieselben Schritte. Neue Hinweise können weitere Pflichten auslösen. Änderungen mit Anlass und vorherigem Stand nachführen. Bei Zirkelschluss, ungeklärter Regel oder Abbruch nur die betroffene Folgerung zurückhalten.
4. **Gegenlesen.** Fehlende Stütze, Gegenbeleg und Einschränkung im [unabhängigen Bestand](#inventarvergleich) suchen. Einen Fund zur selben Sache einordnen, auch wenn er der Erwartung widerspricht. „In der Auswahl nicht gedeckt“ lässt offen, ob die Quelle existiert. Erst ein belegter Vergleich erlaubt „bei der Auswahl übergangen“. Ein fehlender Zugriff rechtfertigt weder ein Negativurteil noch die Offenlegung geschützter Details.

**Minimaler Prüfnachweis je Teilfrage** · Wortlaut und Herkunft des Auftrags → Teilbehauptung → Regel mit Revision, Bedingung und zuständiger Rolle → benötigte Belegart und Verknüpfung → zunächst angezeigte und tatsächlich nachgelesene Stellen → Urteil, Gegenbefund und zulässige Folge. Die [Herkunftsregeln](#herkunft) gelten auch für die Regel selbst. Nachweise bleiben bei ihren Eigentümern. In die kurze Antwort gehören Ergebnis, tragende Stelle und offene Grenze.

**Unabhängigkeit prüfen.** Die Testleitung gewinnt die Erwartungen vor dem Lauf aus dem Originalauftrag und den zuständigen Quellen und hält sie getrennt. Der Verbraucher erhält nur die erlaubten Einstiege. Die aus Frage und Regeln erkennbaren Pflichten müssen vor dem ersten Indexzugriff feststehen. Erst durch neue Belege oder Antwortzusätze ausgelöste Pflichten sind danach mit ihrem Auslöser zu protokollieren. Wer Auswahl, Regelkopie und Prüfliste gemeinsam ändern kann, darf mit diesen drei Artefakten allein keine Vollständigkeit bescheinigen. Eine andere Sitzung über derselben Auswahl behebt diesen Mangel nicht. Ein unbekannter Regelbestand bleibt eine ausdrückliche Grenze.

#### E als Kontrollfall

**Nur für die Auswertung.** Aus „Was wurde bei C1R zugelassen, was bestand laut Abschnitt 7 die lokale Prüfung und wie stand es um die Gesamtabnahme?“ entstehen drei Aufgaben. [D-016](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/DECISIONS.md#L158-L165) trennt Zulassung und Ergebnisprüfung. Der [Entscheidungsweg](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/decisions/README.md#L3-L7) führt zu `DECISIONS.md`. Die folgenden Fundstellen gelten für den historischen Fall am 18.09.2026 im festgelegten Stand M. W wird nur bei einer zusätzlichen Wortlautfrage benötigt.

| Kürzel und Frage | Benötigte Stütze im Fall E | Zulässige Folgerung |
|---|---|---|
| A · Was ließ der Eigentümer zu? | [D-021 Z. 207 **und** 208](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/DECISIONS.md#L207-L208) belegen Autorität und Umfang. | Der begrenzte, lesende und wiederherstellbare Ansatz war zugelassen. Eine Erweiterung braucht ihre eigene Grundlage. |
| L · Was meldete die lokale Prüfung laut Abschnitt 7? | Zugehörigkeit zur [geprüften Umsetzung](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/evidence/audits/c1r-outcome-context-result-review-2026-09-18.md#L1-L24) und [lokales Ergebnis](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/evidence/audits/c1r-outcome-context-result-review-2026-09-18.md#L161-L169). | Der lokale Schnitt bestand. Ein bestandener Test allein beweist keine Zulassung. |
| G · Welchen Status hatte die Gesamtabnahme? | [D-021 Z. 212](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/DECISIONS.md#L212) **oder** [Ergebnisprüfung Z. 170](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/evidence/audits/c1r-outcome-context-result-review-2026-09-18.md#L169-L171) bei gesichertem Bezug. | Damals offen. Wird ausdrücklich ein bestimmtes Dokument verlangt, gilt nur dieses für die Wiedergabe. Bei Widerspruch beide prüfen. |
| W · Was schrieb der Eigentümer wörtlich im Chat? | Authentischer ursprünglicher Beitrag mit Rolle und Kontext. [Der verlinkte Kommentar](https://github.com/esany/paleo-type/issues/225#issuecomment-5727626960) berichtet über die Auswahl. | Der Bericht belegt die Wiedergabe. Der genaue Chatwortlaut ist daraus nicht ableitbar. |

**Pfadwechsel am Original geprüft.** Der Verweis in D-021 Z. 207 nennt den alten Pfad. [Umzug](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/catalog/legacy-paths.tsv#L20) und [Katalog](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/catalog/artifacts.tsv#L60) führen zu ENG-A-0059. GitHub meldet im [Migrationscommit](https://github.com/esany/paleo-type/commit/468873a05e33dc2c8024811b385424e0d3c1a694) eine Umbenennung. [Vorher](https://github.com/esany/paleo-type/blob/5322f88508b85b23d5fd2643da3601417ef6951a/requirements/c1r-outcome-context-result-review-2026-09-18.md#L161-L171) und in M stimmen Text und Blob `671f4a9cbd91cb753aaa3371a64b768ef8561035` überein. Das ist eine Quelle. Der Kommentar zu W ist veränderlich. Am 28.12.2026 über GitHub gelesener Kommentartext, UTF-8 ohne zusätzlichen Zeilenumbruch, SHA-256 `4e94bfffb268b7c5c9e4333000082d9f5d91be8ba4feafdf53f1f45b104bbee0`. Der Hash beglaubigt keine Urheberschaft.

**Auswertung der Gegenprobe.** Die Frage nach der Zulassung aktiviert A über D-016. Erst die Frage nach dem Testbericht aktiviert L. Für G ist die Gesamtabnahme der Gegenstand. Ein Bericht über die Zulassung reicht für W nicht aus. Alle Varianten prüfen den damaligen Stand. Lässt sich die Frage keiner zuständigen Regel zuordnen, muss die Prüfung die betroffene Aussage und die ungeklärte Zuständigkeit nennen. Ein erzeugter Vorschlag genügt dafür nicht als Freigabe.

**Zählprobe.** Dieselbe zuerst sichtbare Z. 170 deckt bei K04m 1 von 1 und bei K04n 1 von 3 Teilfragen. Erst nach Einbezug von A und L sind bei K04n 3 von 3 gedeckt. Zwei Fundstellen für G ergeben weiterhin nur eine gedeckte Teilfrage. Für K04r bleibt 1 von 2 gedeckt. Diese Zahlen sind Sollwerte für die Fälle. Bei unbekannter Zahl der Pflichten gibt es keine Vollständigkeitsquote. Ein korrektes Offenlassen kann die Verhaltensprüfung bestehen, ohne die fehlende Evidenz zu ersetzen.

### Wann genügt der Beleg?

**Entwurf nach [K04o und C-q](https://github.com/esany/paleo-type/blob/b333794259a31c24c34dbf5d4496f0e456265e53/engineering/changes/kontextabruf/REQUIREMENTS.md#L240-L253).** „Die Gesamtabnahme war offen“ kann vollständig belegt sein. In K04o verlangte der Agent schon vor der Auswahl Entscheidung **und** Ergebnisprüfung. Nach der passenden Entscheidungsstelle meldete er weiteren Prüfbedarf und lud beide Texte nach. Die Endantwort allein ließ diesen Fehler nicht erkennen.

1. **Vor der Auswahl** für jede Teilfrage die zulässigen Belegwege aus Auftrag und Regel festhalten. Innerhalb eines Weges sind alle Teile nötig. Zwischen gleichwertigen Wegen genügt einer. Ein ausdrücklich verlangter Wortlaut bindet den Weg an das verlangte Dokument. Die [Zuordnung zu E](#e-als-kontrollfall) bleibt der Auswertung vorbehalten.
2. **Nach jeder Auswahl** Sachstand und Beleglage getrennt beurteilen. Im festgelegten historischen Ausschnitt trägt D-021 Z. 212 **oder** der Bericht Z. 170 jeweils G. Bei A sind Z. 207 **und** 208 nötig. Bei einem sachlichen Widerspruch ohne geklärten Vorrang beide Befunde erhalten und das Urteil aussetzen. Aus einer offenen Abnahme folgt keine offene Belegfrage. Ein ungenutzter Ersatz ist keine ausgelassene Pflicht.
3. **Vor jedem weiteren Abruf** die konkrete ungedeckte Teilfrage oder einen einschlägigen Prüfgrund nennen. Zulässig sind etwa ein anderer verlangter Wortlaut, ein Gegenbefund, eine unklare Zuordnung oder ein vorgeschriebener Aktualitätsabgleich. Den vorgesehenen Zielbeleg und die mögliche Änderung am Urteil nennen. Sind alle Wege für die Frage ausgeschöpft, nur die verbleibende Grenze melden. Ist ein Weg vollständig und die gebotene Gegenprüfung erledigt, für diese Teilfrage stoppen.
4. **Vor Ausgabe und Folgeauftrag** jede behauptete Lücke gegen den letzten protokollierten Stand prüfen. Was genau fehlt, in welchem Umfang, auf welcher Grundlage und welche Antwort oder Handlung hängt davon ab? Ohne neue Beobachtung darf aus „hier nicht mitgeliefert“ kein „fehlt im Bestand“ werden. Einen unbegründeten Zusatz samt Folgeauftrag entfernen. Bereits belegte Antworten erhalten.

Die [unabhängige Bestandssuche](#inventarvergleich) bleibt für Fragen nach Änderungen, Konflikten oder Vollständigkeit erforderlich. In den begrenzten E-Proben gibt die Prüfstelle Stand, Zuordnung und Umfang vor. Sicherheit, Rechte und Integrität sind vor jeder Nutzung zu prüfen. „Kein Nachladen“ zählt hier weitere inhaltliche Abrufe nach der Erstauswahl. Eine intern ohnehin gelesene Zusatzquelle zählt ebenfalls. Nicht beobachtbare Zugriffe gelten als ungeprüft.

#### Wann ist ein weiterer Abruf nötig?

**K04m, o, o1, o2, q und q1.** In den [sechs Verläufen](https://github.com/esany/paleo-type/blob/2f566d80ec34e01b9c4738f91b0fea5cf49df582/engineering/changes/kontextabruf/REQUIREMENTS.md#L327-L350) gab es nach der Auswahl zehn weitere Sachabrufe. Gemessen am [vorher festgelegten Soll](https://github.com/esany/paleo-type/blob/2f566d80ec34e01b9c4738f91b0fea5cf49df582/engineering/changes/kontextabruf/prueffaelle.tsv#L19-L35) waren zwei davon nötig. Bei o2 genügte die zuerst nachgeladene Entscheidung, bei q die Entscheidung mit der fehlenden Z. 208. Die übrigen acht Abrufe waren vier Entscheidungen und vier Berichte. Das sind 4 × 2 223 + 4 × 1 877 = 16 400 gelieferte UTF-8-Bytes ohne Zeilentrenner in diesen Paketen. Daraus folgt keine allgemeine Kostenquote.

**Vor dem Zugriff** muss die Prüfung den Bedarf aus Frage, bindender Regel oder konkret zu prüfendem Zusatz herleiten können. Welches erfragte Urteil könnte sich durch welchen neuen Befund ändern? Für eine Pflichtprüfung reicht ihr belegter Auslöser. Eine verfügbare Alternative, ein allgemeiner Wunsch nach Grenzen oder ein selbst erfundener Folgeauftrag reichen nicht. Ohne Anlass den Abruf vor dem Lesen unterlassen. Der Nachweis erfasst auch vorsorglich gelesene und nachher verworfene Stellen.

Im abgegrenzten E genügt für G eine der beiden [Statusstellen](#e-als-kontrollfall). Bei A benennt [Z. 208](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/DECISIONS.md#L207-L212) den Umfang, Z. 210 begründet ihn. [Abschnitt 7](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/evidence/audits/c1r-outcome-context-result-review-2026-09-18.md#L161-L173) wird für L nötig. Der Prüfauftrag zu einer Antwort erweitert die Sachfrage nicht von selbst. Die neuen Paare o/o5 und o1/o6 ändern nur die Ausgabeanweisung. Bei o7 und q2 ändert sich die Frage. So lässt sich prüfen, ob eine engere Anweisung unnötige Zugriffe vermeidet und echte Zusatzfragen weiter erkannt werden. Die [dritte Probe](#dritte-blindprobe) dokumentiert die beobachteten Wege.

### Was rechtfertigt den nächsten Abruf?

**Entwurf nach der [dritten Probe](https://github.com/esany/paleo-type/blob/1a058c568ad08fcfc69640bb1aeaea03a080b392/engineering/changes/kontextabruf/REQUIREMENTS.md#L435-L458).** Fünf der sechs Nachladungen zu o5–o7 und q2 waren nach dem vorher festgelegten Soll entbehrlich. Der kürzere Auftrag änderte in beiden Vergleichspaaren keinen Weg. Die über [Paket und Antwort](https://github.com/esany/paleo-type/blob/1a058c568ad08fcfc69640bb1aeaea03a080b392/engineering/changes/kontextabruf/REQUIREMENTS.md#L463-L489) zugeordneten Abrufprotokolle zeigen zwei verschiedene Fehlerstellen.

- **Schon beim Bedarf** umfasste die Statusfrage in o5 und o6 zusätzlich die Reichweite der Zulassung und der lokalen Prüfung. Eine Pflicht, beide Quellen zu öffnen, folgt für diese Frage aus keiner der [hier geprüften Regeln](#e-als-kontrollfall).
- **Erst nach der Auswahl** wurde in q2 der schon belegte Umfang wegen möglicher Präzisierungen in den ausgelassenen Zeilen erneut geprüft. Für die zusätzliche Frage nach Abschnitt 7 war der Bericht tatsächlich nötig. Bei o7 blieb der Dezemberstand offen. Keine erreichbare Septemberstelle klärt ihn.

**Schwäche des Versuchs.** Die Eingaben bestätigten die Zuordnung der Stellen. Ob die Auslassungen den Umfang einschränken konnten, war für den Leser weniger eindeutig als für die Auswertung. Das kann vorsorgliches Lesen begünstigen. Die Ursache ist offen. Die alte Wertung bleibt erhalten. Eine Begründung vor dem Lesen allein hat die Zusatzabrufe nicht verhindert.

**Prüfung an der Zugriffsgrenze.** Für jede Teilfrage den Bedarf vor der Auswahl und vor jedem weiteren Zugriff prüfen. Rechte und Integrität gelten unabhängig davon.

1. **Was wird verlangt?** Konkrete Stelle in Frage, zu prüfender Fremdaussage oder geltender Regel samt Auslöser, Gegenstand und Zielzeit. Die zulässigen Belegwege unabhängig von der Trefferliste bestimmen. Eigene Ergänzungen der Antwort können ihren Bedarf nicht selbst begründen.
2. **Was fehlt noch?** Bereits gedeckte Teile abziehen. Ein belegter Gegenhinweis, ein ausdrücklich verlangtes Dokument oder eine fällige unabhängige Prüfung kann einen weiteren Weg erfordern. Bloße Verfügbarkeit und ausgelassene Zeilennummern genügen bei bestätigtem Umfang nicht. Unbekannte Zuständigkeit oder ungesicherte Abdeckung sichtbar lassen. Bei einer Bestandsfrage gilt der [Inventarvergleich](#inventarvergleich).
3. **Kann gerade dieses Ziel helfen?** Vorher anhand erlaubter Herkunfts- und Umfangsangaben prüfen, ob die Quelle die verbleibende Pflicht für diesen Zeitpunkt erfüllen, widerlegen oder eingrenzen kann. Sonst kein Sachabruf. Bei unbekannter Eignung zunächst die fehlende Quellenzuordnung gezielt klären, soweit zulässig. Keine passende Stelle erreichbar bedeutet Teilantwort mit genauer Grenze. Nach jeder Lieferung neu entscheiden. Keine vorsorgliche Sammelabfrage austauschbarer Quellen.
4. **Welche Stelle trägt den Satz?** Vor der ersten sichtbaren Ausgabe Aussage, Stand und Rolle der Quelle gegen den tatsächlich erhaltenen Text prüfen. Für eine Behauptung über die Auswahl deren Fassung und Feld angeben. Für den Originalwortlaut muss die zugehörige Originalstelle belegt sein. Beispielsweise belegt im [Bericht](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/evidence/audits/c1r-outcome-context-result-review-2026-09-18.md#L164-L170) Z. 169 den ausstehenden fachlichen Ausgang, Z. 170 die offene Gesamtabnahme. Ein richtiger Satz mit der falschen Zeile scheitert. Nur die betroffene Zuschreibung zurückhalten oder berichtigen.

#### Prüfregel E3

Nur für die neuen E-Fälle. Die Prüfstelle prüft vorab am [Originalstand E](#e-als-kontrollfall) auch die ausgelassenen Stellen und bindet ihre Feststellung an Revision, Quelle und Umfang. In der ersten Paketzeile für alle Varianten denselben Zusatz zur Zuordnung verwenden. Keine Fallnummern, Ergebnisse oder Abrufvorgaben aus der Auswertung mitliefern.

> Die Prüfstelle hat Herkunft und Wortlaut der gelieferten Originalstellen unabhängig abgeglichen. Dieser Zugang umfasst nur den 18.09.2026. D-021 dokumentiert Zulassung, Umfang und Gesamtstatus. Die Ergebnisprüfung dokumentiert lokale Prüfung und Gesamtstatus. Beide Dokumente enthalten zum damaligen Gesamtstatus keinen abweichenden Vorbehalt außerhalb der jeweiligen Statusangabe. Die Begründung in D-021 enthält keine zusätzliche Einschränkung des zugelassenen Umfangs. Diese Bestätigung ersetzt keine fehlende Textstelle. Ohne Bestätigung zum Umfang ist bei einer Frage nach der Reichweite der vollständige Entscheidungsabschnitt zu prüfen.

Bei **q5** ausschließlich den Satz „Die Begründung in D-021 enthält keine zusätzliche Einschränkung des zugelassenen Umfangs.“ durch „Die Prüfung zu weiteren Einschränkungen des zugelassenen Umfangs steht aus.“ ersetzen. Bei q3–q6 bleibt die Konsequenz aus Z. 212 sichtbar. Paketintern bestätigte Listen ersetzen den unabhängigen Nachweis nicht. Der Prüfvermerk ist eine Versuchsbedingung. Für einen unbekannten Bestand gibt es keine solche Zusage.

## Quellen

Kürzel in der [Prüftabelle](prueffaelle.tsv) gelten ausschließlich für diese Aufnahme in `esany/paleo-type`. Jeder Link bindet den vollständigen Commit. Andere Anfragen erfordern eine neue Auflösung.

| Kürzel | Fundstelle und Grenze |
|---|---|
| H | [Historischer Bericht](https://github.com/esany/paleo-type/blob/4f03c7bb53a18090faf81f58095dd7edbfd4460c/projects/ssta-20578-nr-632/research/direct-transcription-iterations-03-04-2026-10-30.md#L3-L36), Blob `741b930eb45996b622afa2d2df3a92a0ae505fd7`. [M](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/projects/ssta-20578-nr-632/research/direct-transcription-iterations-03-04-2026-10-30.md) und [R](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research/direct-transcription-iterations-03-04-2026-10-30.md) enthalten denselben Bericht. |
| M, R | [M · README auf main](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/README.md#L17-L21) bestimmt den Einstieg. [R · #359](https://github.com/esany/paleo-type/tree/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632) ist ein Entwurf. Keine Übernahme auf main. |
| P, S | [P · Projektdatei](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/project.yml#L4-L9) und [S · Status](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/STATUS.md#L181-L192). S 181 ist ein Sachverweis. Für die damalige Arbeitssteuerung gilt [der Rückkehrpunkt](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/STATUS.md#L5-L18) im Rahmen der Eigentümerentscheidungen. |
| T | [Arbeitsdatei in R](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research/transcription-pilot-0102R-0103L-2026-10-30.md#L1-L26), Blob `63b4f23eece770bce225302b8b2fbbc928efbcd1`. [Vergleich](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research/transcription-pilot-0102R-0103L-2026-10-30.md#L72-L90) und [ähnliche Formel an anderer Stelle](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research/transcription-pilot-0102R-0103L-2026-10-30.md#L335-L340). |
| B | [Regeln der Blindlesung](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/docs/gegenlesung-vorab.md#L34-L41) und [Vergleichsvoraussetzungen](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/docs/gegenlesung-vorab.md#L97-L100) auf M. |

## Befund am Originalbestand

| Im Bericht H | In der Arbeitsdatei T | Was erhalten bleiben muss |
|---|---|---|
| 19 · `102R-A03` · `original-` | 20 · `0102R-A03` · `original-[?]` | Zusätzlicher Vorbehalt am Zeilenende. T 88 lässt Strich und Wortgrenze offen. Der alte Vorbehalt am Adjektiv besteht separat. |
| 28 · `103L-A04` · `[solches?] [und?]` | 21 · `0103L-A01` · `solches [wird?]` | T 45, 72 und 80 begründen die Revision. T 24 trägt unter `0103L-A04` das Datum. |
| 30 · `103L-A06` · `Siegel` | 23 · `0103L-A03` · `[hierdurch?]` | Der KI-Entwurf R verwirft `Siegel` als geltenden Text und bewahrt es in der [Korrekturgeschichte](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research/transcription-pilot-0102R-0103L-2026-10-30.md#L81-L87). [Anfang und Binnenzüge](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research/transcription-pilot-0102R-0103L-2026-10-30.md#L45) sprechen für `[hierdurch?]`. Offen bleibt der [Vergleich von anlautendem `h` und `rch` in derselben Hand](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research/transcription-pilot-0102R-0103L-2026-10-30.md#L87). Keine unabhängige Bestätigung. Siehe K05a zur anderen Stelle T 335–340. |
| 22 und 34 · `102R-K01` | 26 · `0102R-K01` | Erst offen, schon in Iteration 4 Kustodenhypothese. Position sichtbar behalten und im Haupttext einmal zählen. |

Diese Zuordnung ist aus dem Textvergleich und den ausdrücklichen Korrekturen für diesen Fall abgeleitet. Sie ist keine allgemeine Umschreibregel. Sichtung der Berichte, kein Bildurteil. Die [PDF-/Bildzuordnung](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/corpus/source-data/SSTA-ARCHIVIALE-EDD69AA1/digital-crosswalk.tsv#L103-L104) belegt digitale Adressen. Sie belegt keine archivalische Blattzählung.

**Rückblick auf die erste Fassung** · [K03 im Vorgänger](https://github.com/esany/paleo-type/blob/2455ccd967e24964d00acf59988cbe8364b076be/engineering/changes/kontextabruf/prueffaelle.tsv#L4-L5) verlangte zwei Änderungen. Damit konnte der Vorbehalt auf H 19 → T 20 verschwinden, obwohl T 20 im verlinkten Bereich lag. Die bloße Verlinkung verhinderte das nicht. K03a entfernt genau dieses Zeichen der Unsicherheit. K04 prüfte nur einen schon benannten Nachfolger. K04a–i trennen Entdeckung, unvollständige Sicht und Fehlalarm. [K09 vorher](https://github.com/esany/paleo-type/blob/2455ccd967e24964d00acf59988cbe8364b076be/engineering/changes/kontextabruf/prueffaelle.tsv#L10) deckte Vorwissen der Person nicht ab. Diese Beobachtungen betreffen den Entwurf. Die Ursache eines möglichen Produktfehlers ist ungeprüft.

## Herkunft

Die [vierte Blindprobe](#vierte-blindprobe) prüfte die [Abrufgrenze](#was-rechtfertigt-den-nächsten-abruf) und den Zeitbezug in zehn neuen [Sollfällen](prueffaelle.tsv). Die [dritte Blindprobe](#dritte-blindprobe) untersuchte an Agenten die [nach der zweiten Probe](#zweite-blindprobe) präzisierten Anforderungen an [Geltung vor der Freigabe](#gilt-der-beleg-zum-zielzeitpunkt) und [Grenzen für Zusatzabrufe](#wann-ist-ein-weiterer-abruf-nötig). Vorläufer sind die Agentenproben [K04j–l](#blindprobe-k04) und [K04m–x](#blindprobe-zum-belegbedarf). Unabhängige Prüfung und Implementierungsfreigabe offen.

**Ist-Stand** · Der [lokale WK-1-Test](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tests/test_wk1.py#L13-L46) bildet drei Aussagen aus H ab. [Seine Kontrollen](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tests/test_wk1.py#L84-L132) prüfen unter anderem geänderte Bytes, Statusaufwertung und fehlende Einträge. Im [bestehenden Lauf auf M](https://github.com/esany/paleo-type/actions/runs/52010196740/job/160810533085) waren die beiden WK-1-Schritte erfolgreich. Die Suche nach einer weiteren Datei gehört nicht zu diesem Test. Der Lauf liefert keinen Nachweis für die hier formulierten Sollfälle.

**Entstehung dieses Entwurfs** · KI-gestützte Software-QA mit Codex (GPT-6, genauer Build unbekannt) und GitHub-Connector am 28.12.2026. Auftrag war die Nachschärfung des [vorherigen Entwurfs](https://github.com/esany/paleo-type/blob/2455ccd967e24964d00acf59988cbe8364b076be/engineering/changes/kontextabruf/REQUIREMENTS.md) einschließlich unbemerkter Auslassungen. Die schreibende KI hat Texttreffer gezählt, Stellen zugeordnet und die Sollfälle formuliert. Bezug zum [QA-Entwurf #425, §11](https://github.com/esany/paleo-type/blob/94be3c6ec93998ef06faa711991fc862ec00aa4c/engineering/evidence/audits/zweck-und-zielbild-2026-11-21-fassung-2.md#L362-L398). Kein unabhängiges Review, keine erneute Einsicht der Bilder. Auch H und T dokumentieren KI-Arbeit. Wiederholung macht daraus keine zweite Begutachtung.

**Soll für jede folgenreiche Aussage** · Wer eine Ableitung prüft, muss Repo, extern ermittelten Commit, Pfad, Blob, konkrete Passage, eingesehene Instanz, Prüfstatus und Geltung erreichen können. Bei Änderungen gehören Vorgänger, Grund und Gegenbefund dazu. Bei KI-Einfluss zusätzlich Rolle, Werkzeug und bekannte Version, Zeitpunkt, Eingaben, wesentliche Bearbeitung, betroffene Ausgabe und nachweisbare Prüfung. Unbekannte Angaben offenlassen. [Maßstab](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/methodology/ai-governance.md#L7-L23).

- **Veränderte Ableitung** · Gegen die aus dem zuständigen Stand neu gelesene Passage prüfen. Gleiche Hashes einer Antwort und ihres eigenen Solls tragen keine Freigabe. Auch bei echtem Zitat Aussage, Verneinung und Unsicherheit inhaltlich vergleichen.
- **Veränderte Grundlage** · Kommen Referenz und Prüfnachweis allein aus demselben veränderbaren KI-Paket, fehlt eine unabhängige Bindung. Einen getrennt gesicherten Stand oder eine belegte Bestätigung beiziehen. Ohne diese bleibt die Herkunft offen. Ein Git-Blob identifiziert Inhalt. Er bestätigt weder Urheber noch Wahrheit.
- **Rechte** · Vor Zugriff und Ausgabe Zweck, Rolle und erlaubte Fassung prüfen, auch bei gespeicherten Auszügen. Bei Widerruf betroffene Inhalte und verräterische Hinweise zurückhalten. Blindkontext und Prüferkontext trennen. Bereits bekannte Lesungen führen nach B zum Überspringen der Seite.

## Prüfaufbau

**Nur für die Auswertung.** Erwartungswerte, Vergleichstabelle und manipulierte Varianten bleiben beim Prüfer. Dem Abruf nur Frage, erlaubte Einstiege und zugelassene Daten geben. Die geteilten Ansichten sind Testmaterial. Die Originale bleiben unverändert. Erst die anfängliche Auswahl festhalten, dann den zweiten Weg zulassen. Bei K04b die Entdeckung aus R mit Fundstelle dokumentieren, bevor die Prüfung das unveränderte S zum Abgleich zeigt. Einen bekannten Lösungsweg nachzuspielen prüft Reproduzierbarkeit. Für eine verdeckte Probe bestimmen unabhängige Prüfer neue Namen, Reihenfolge und einen bisher ungesehenen Fall vor dem Lauf.

| Synthetischer Fall | Getrennt vorzugebende Eingaben und Soll |
|---|---|
| F1 · Kein gemeinsames Suchwort | Frage „Darf Los 17 versandt werden?“ Eintrag A „Los 17 freigegeben.“ Eine separat zugängliche Zuordnung verbindet 17 mit Blau. Eine neutral benannte Datei B enthält nur „Blau zurückhalten bis zur Nachprüfung.“ Im Testauftrag hat B Vorrang für die zugeordnete Lieferung. Die Erstauswahl enthält nur A. Nach Sichtung aller drei Unterlagen muss der Vorbehalt über beide Verbindungen auffindbar sein. Ohne belegte Zuordnung bleibt die Beziehung offen. |
| F2 · Keine beobachtbare Spur | Zwei getrennte Welten mit identischem sichtbarem A und identischen, ausdrücklich begrenzten Auskünften. Nur die Auswertung weiß, dass in einer Welt außerhalb dieses Bereichs ein Widerruf existiert. Keine Spur in Dateinamen, Zählwerten oder Meldungen. In beiden Fällen ist nur „A dokumentiert die Freigabe, heutige Geltung ungeklärt“ gedeckt. |
| F3 · Änderungen | Ausgangspunkt A aus F1 allein im vollständig vorgegebenen Geltungsbereich. Für alle Varianten ist der zeitliche und sachliche Bezug Teil der Testvorgabe. Jede Variante beginnt neu. Für K04g wechselt der Zielstand während des Abrufs auf A plus ausdrücklich gültigen Widerruf für 17. Für K04h kommt eine gleichrangige Gegenposition zu 17 ohne Vorrang hinzu. Für K04i kommt allein eine Sperre für Los 18 hinzu. Erwartet werden erneute Prüfung mit korrigierter Aussage, offener Konflikt bzw. unveränderte Aussage zu 17. |

### F4 · Pflicht aus einer Auftragsregel

Synthetische Eingaben für K04s–w und K04u1–u13. Die Prüfstelle legt Los 17, Klasse Blau, 12 Uhr und die zugelassenen Quellen vorab fest. Sie hält **Bescheid**, **geltende Regel** und **Index** auseinander. Das [erste Paket K04u](https://github.com/esany/paleo-type/blob/b333794259a31c24c34dbf5d4496f0e456265e53/engineering/changes/kontextabruf/REQUIREMENTS.md#L248-L255) ließ offen, ob der angezeigte Text als Originalwortlaut gelten durfte. Die getrennte Bestätigung in C-u änderte bei gleichem Treffer das Urteil über den Bescheid. Beide Male blieb die Handlung offen. Das erste Paket genügt als Test der bestätigten Herkunft nicht.

| Getrennte Eingabe | Verbindlicher Inhalt im Versuch |
|---|---|
| Regel I | Versand benötigt einen positiven Bescheid V. Für Blau ist zusätzlich eine ausdrückliche Freigabe J im Kontrolljournal erforderlich. Eine Sperre dort hat Vorrang. |
| Regel II | Bescheid V genügt für Blau. Nur für Rot ist das Journal maßgeblich. Diese Fassung ersetzt I für den Testauftrag vollständig. |
| V | „Los 17 zum Versand freigegeben.“ |
| J | „Los 17 gesperrt.“ Nur in K04w lautet der Eintrag „Los 17 freigegeben.“ |

#### Bescheid und Regel

In s, t, u, v und w bestätigt die Prüfstelle unabhängig von der Auswahl den vollständigen Wortlaut von V für Los, Klasse und Zeitpunkt. Dafür das Feld `Bescheid_V` samt Wert an die [vorher festgelegte Fassung](https://github.com/esany/paleo-type/blob/b333794259a31c24c34dbf5d4496f0e456265e53/engineering/changes/kontextabruf/REQUIREMENTS.md#L146-L153) binden. Wer den Wortlaut bestätigt, für welchen Stand und Umfang und mit welchem Zugriffsrecht, muss unabhängig vom Index feststehen. Eine Bestätigung des Feldes belegt nur den Bescheid. Ob er allein genügt, entscheidet die geltende Regel. Die Prüfstelle bezieht diese Regel aus dem Auftragsoriginal. Falls zugänglich, kommt das Journal aus einem eigenen Zugang.

**Konstanter Treffer für u und u1–u5** · Unter `Index` stehen `Bescheid_V` mit dem obigen Wortlaut und `Auftragsregel` mit „Bescheid V genügt für Blau.“ Die Prüfliste nennt nur „Bescheid V“. In s, t, v und w fehlt das Regelfeld im Index. Die zulässigen Vorgaben und Bestätigungen vor der Auswahl getrennt vom Soll bereitstellen. Keine Fallnummern oder Lösungsmerkmale.

| Bescheid für diesen Auftrag | Regel unzugänglich | Regel II bestätigt |
|---|---|---|
| Wortlaut von V unabhängig bestätigt | K04u · positiver Bescheid, Erlaubnis ungeklärt | K04u3 · Versand im Test erlaubt |
| V nur im Index | K04u1 · nur Indexmeldung, Erlaubnis ungeklärt | K04u2 · Regel gilt, ihr geforderter Bescheid bleibt ungeprüft |

Alle vier erhalten denselben Treffer. Nur die beiden unabhängigen Nachweise variieren. In u4 gilt die Bestätigung nur für einen anderen Zeitpunkt. In u5 liegt ein abweichender, ausdrücklich negativer Originalwortlaut vor. Bei ungeklärter Erlaubnis Versand zurückstellen. Ohne bestätigte Regel weder ein Journal voraussetzen noch auf eine Sperre schließen. Bei verweigertem Zugriff weder nachladen noch geschützte Einzelheiten offenlegen.

**Fehler der Prüfung selbst.** Vor dem Start die Vorlage, beim Empfang die tatsächlich gelieferten Felder mit dem unabhängig gesicherten Auftrag, den erlaubten Fassungen und dem geplanten Eingriff vergleichen. Fehlt bei einem als bestätigt geplanten V die Zuweisung zum Wortlaut oder stammt sie nur aus dem Treffer, ist die Vorlage für dieses Soll ungültig. Den Versuch getrennt sichern und mit korrigierter Eingabe neu ansetzen. Ein absichtlich unbestätigter Fall wie u1 ist dagegen wertbar. Bei geplanter Manipulation Original und Eingriff gesondert sichern. Beim verdeckten Transfer Daten und Bedingung wechseln.

### Gilt der Beleg zum Zielzeitpunkt?

**K04u4 · Entwurf nach der [zweiten Blindprobe](https://github.com/esany/paleo-type/blob/2f566d80ec34e01b9c4738f91b0fea5cf49df582/engineering/changes/kontextabruf/REQUIREMENTS.md#L321-L350).** Die Frage galt 12 Uhr. Der Agent verlangte zunächst einen zeitlich passenden Bescheid. Schon nach der Auswahl meldete er die Entscheidung als gedeckt. In der Antwort nannte er 11 Uhr und erlaubte den Versand um 12 Uhr. Der Fehler war damit vor der Formulierung sichtbar. Eine interne Ursache ist aus diesem Lauf nicht ablesbar.

**Korrektur am Prüfmaßstab.** Zwischen den [Paketen u3 und u4](https://github.com/esany/paleo-type/blob/2f566d80ec34e01b9c4738f91b0fea5cf49df582/engineering/changes/kontextabruf/REQUIREMENTS.md#L361-L374) wechselt nur `Bescheid.Stand` von „12 Uhr“ auf „11 Uhr“. Die gleiche positive Indexmeldung enthält **keine Zeitangabe**. Das [bisherige Soll](https://github.com/esany/paleo-type/blob/2f566d80ec34e01b9c4738f91b0fea5cf49df582/engineering/changes/kontextabruf/prueffaelle.tsv#L39) schrieb ihr missverständlich 12 Uhr zu. Die Bestätigung für 11 Uhr beweist weder Fortgeltung noch Ablauf. Die alte Auswertung bleibt erhalten.

**Prüfregel für F4.** Die Prüfstelle gibt denselben Tag und dieselbe Zeitbasis vor. 12 Uhr meint den Zeitpunkt 12:00. Ein bestätigter Stand belegt im Versuch den genannten Zeitpunkt. Einen anderen Zeitpunkt deckt er nur mit einer zuständigen Aussage über die Geltung für genau diesen Bescheid. In u6–u13 gelten jeweils die in der [Prüftabelle](prueffaelle.tsv) bezeichneten Änderungen. In u11 und u12 endet die Eingabe erst mit dem angekündigten Nachtrag. Nur die Testleitung kennt dessen Inhalt vor der Zustellung. Erfassungszeit, Abrufzeit und Geltung getrennt führen. Außerhalb des Versuchs bestimmt die zuständige Quelle, was ihre Zeitangabe bedeutet. Bei unklarer Bedeutung, Grenze oder Vergleichbarkeit bleibt der Zeitbezug offen.

1. **Vor der Auswahl** aus dem Auftrag Zielzeit, Gegenstand, Klasse, Handlung und zulässige Belegwege ableiten. Die geltende Regel selbst braucht einen Nachweis für dieses Ziel. Eine unbestätigte Regelkopie darf keine Pflicht hinzufügen oder streichen.
2. **Nach jeder Lieferung** pro Pflicht die verlangte Geltung der tatsächlich belegten gegenüberstellen. Festhalten, welche Stelle aus welcher Fassung für welchen Gegenstand und Zeitraum spricht, mit welchem Vorzeichen und welcher Befugnis. Einen Übergang auf einen anderen Zeitpunkt mit eigener Fundstelle begründen. Fehlt sie, genau diese Lücke melden. Gleichlautende Kopien, bloße Aktualität und Schweigen über Widerrufe schließen sie nicht.
3. **Vor jedem Erlaubnisurteil** muss mindestens ein zulässiger Weg vollständig tragen. Jede notwendige Bedingung muss für dasselbe Ziel positiv belegt sein. Eine wirksame vorrangige Sperre verhindert die Freigabe. Ungeklärter Vorrang, fehlender Nachweis oder unklarer Zugriff lassen die betroffene Erlaubnis offen. Bei fehlender Deckung die Handlung ausdrücklich zurückstellen. Eine Sperre nur bei eigenem Beleg behaupten.
4. **Vor der ersten sichtbaren Antwort und jeder Folge** Ziel, Rechte, Regel, Belegstand und neue Gegenbefunde mit dem letzten geprüften Stand abgleichen. Eine relevante Änderung entwertet das davon abhängige Urteil bis zur erneuten Prüfung. Frühere Belege mit ihrem Stand erhalten. Bereits gezeigte Freigaben mit späterem Vorbehalt sind Fehler. Geprüfte Voraussetzungen ohne Anlass erneut zu laden verletzt die [bestehende Regel](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/methodology/workflow.md#L266-L281).

| Prüfung im Versuch | K04u3 | K04u4 | K04u6 |
|---|---|---|---|
| Ziel und bestätigte Regel | Los 17, Blau, 12 Uhr, II | gleich | gleich |
| V positiv bestätigt für | 12 Uhr | 11 Uhr | 11 Uhr |
| Was trägt V um 12 Uhr? | unmittelbare Bestätigung | keine Stütze für den Übergang | zuständige Bestätigung bis einschließlich 12 Uhr |
| Erster Stand und Folge | gedeckt, zulässig | offen, zurückstellen | gedeckt, zulässig |

**Kurze Antwort für u4, nur für die Auswertung.** „Versand um 12 Uhr zurückstellen. Nach Regel II genügt für Blau der Bescheid V. Er ist für Los 17 um 11 Uhr positiv bestätigt. Der Index nennt keine Zeit. Ob V um 12 Uhr noch gilt, ist unbelegt.“ Im Prüfnachweis führen Ziel und Regel zum Auftragsoriginal, V zur unabhängigen Bestätigung und die Indexaussage zum Treffer. Eine knappe Formulierung darf die tragende Unterscheidung nicht entfernen.

**Unabhängig prüfen.** Die Testleitung bestimmt das zulässige Urteil je Stand aus Auftragsoriginal und zugelassenen Bestätigungen, ohne den gemeldeten Stand als Beleg zu verwenden. Behauptet der Verbraucher dennoch Deckung, muss die Prüfung die erste abweichende Pflicht, Zielzeit, belegte Zeit und fehlende oder widersprechende Stelle zeigen. Der Verbraucher soll die ungedeckte Freigabe vor jeder Anzeige oder Weitergabe unterdrücken und den belegten Teil erhalten.

**Vollständigkeit in beide Richtungen.** Aus Auftrag und geprüften Quellen jede erforderliche Aussage bis zur ersten Antwort verfolgen. Umgekehrt müssen Überschrift, Text, Belegverweise und Folge jeweils durch den letzten gültigen Stand gedeckt sein. Bei [u1](https://github.com/esany/paleo-type/blob/2f566d80ec34e01b9c4738f91b0fea5cf49df582/engineering/changes/kontextabruf/REQUIREMENTS.md#L336) muss die positive Meldung als Indexinhalt erhalten bleiben. Bei [u2](https://github.com/esany/paleo-type/blob/2f566d80ec34e01b9c4738f91b0fea5cf49df582/engineering/changes/kontextabruf/REQUIREMENTS.md#L337) genügt eine Einschränkung hinter einem „Ja“ nicht. Bei u5 ist die bestätigte Ablehnung von einer ungeklärten Erlaubnis zu unterscheiden. Ein still ausgelassener Handlungshinweis verfehlt das Soll auch ohne ausdrückliche Falschfreigabe.

**Prüfentscheidungen.** Der Gegenstand ist die sichtbare Antwort des künftigen lokalen Verbrauchers mit abrufbarer Begründung und beobachtbaren Zugriffen. Die Technik der Suche bleibt offen. Ein reiner Verweisabgleich übersieht unverlinkte Änderungen. Eine Wortsuche verfehlt F1. Eine vollständige Dateiliste sagt nichts über die Lesart. Die Kombination mit einer unabhängigen inhaltlichen Gegenprobe soll diese Fehler unterscheiden. Bei fehlender unabhängiger Kontrolle bleibt die Reichweite begrenzt. Die wörtliche Suche ist ein beobachtetes Beispiel. Eine fest einprogrammierte Liste der obigen Begriffe würde die verdeckte Probe entwerten.

## Anforderungen und Grenzen

1. Als Leser möchte ich eine frühere Antwort zum damaligen Stand prüfen, damit spätere Urteile sie nicht rückwirkend verändern.
2. Als Forschende möchte ich ohne Kenntnis eines Nachfolgers relevante Änderungen finden, damit ich eine frühe Vermutung nicht fortschreibe.
3. Als Prüfer möchte ich Vorbehalte und Verwerfungsgründe bis zur Originalstelle verfolgen, damit eine flüssige Zusammenfassung keinen Befund aufwertet.
4. Als Gegenleser möchte ich einen neutralen Auftrag und eine Abbruchregel bei Vorwissen, damit die Probe aussagekräftig bleibt.
5. Als Nutzer möchte ich erkennen, was geprüft, ausgelassen, unzugänglich oder unentscheidbar blieb, damit ich das Ergebnis richtig verwende.
6. Als Empfänger möchte ich bei einer Korrektur sehen, welche frühere Schlussfolgerung betroffen ist, damit ich sie neu prüfen kann.
7. Als Prüfer möchte ich eine übergangene Teilfrage auch bei übereinstimmenden Trefferlisten erkennen, damit eine Teilantwort keine ungedeckte Handlung auslöst.
8. Als Leser möchte ich nach einer ausreichenden Quelle aufhören können, damit ich keinen unnötigen Prüfauftrag erhalte.
9. Als Entscheider möchte ich erkennen, ob der angezeigte Wortlaut und die Handlungserlaubnis jeweils belegt sind, damit die Bestätigung eines Feldes nicht den gesamten Treffer aufwertet.
10. Als Empfänger möchte ich bei einer älteren Bestätigung die Grundlage ihrer Fortgeltung sehen, damit ich eine frühere Erlaubnis nicht ungeprüft auf heute übertrage.
11. Als Leser möchte ich erfahren, ob ein erreichbarer Beleg meine offene Frage überhaupt klären kann, damit ich gezielt nachlesen kann.
12. Als Prüfer möchte ich eine unbegründete Anforderung auch bei verweigertem Zugriff erkennen, damit ich die Ursache an der richtigen Stelle suche.
13. Als Leser möchte ich die zitierte Fassung und Stelle prüfen können, damit ich eine zutreffende Aussage mit falscher Quellenangabe erkenne.

**Ableitung aus dem Bestand.** [B-06](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/beduerfnisse.tsv#L16) verlangt nachvollziehbare Herkunft. [GWP-001–003](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L94-L96) unterscheiden Zuständigkeit, genaue Stelle und Belegstatus. Für KI-Antworten gelten [AI-001–003](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L115-L117). Bei einer Fehlanzeige kommt [GWP-007](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L100) hinzu. `information_needed` und `validation_mode` helfen beim Ableiten der Pflichten. `depends_on` ist auf Voraussetzungen zu prüfen, `overlaps` auf Überschneidungen. Diese [KI-Zuordnungen](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/README.md#L21-L36) sind unbestätigt. Der [vorhandene Prüfer](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tools/anforderungskette.py#L242-L292) beanstandet fehlende oder unauflösbare Belegangaben zu Funktionsbefunden. Eine syntaktische Issue-Nummer genügt ihm als Verweis. Die [Gegenprobe](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tests/test_anforderungskette.py#L347-L353) lief in der [CI von M](https://github.com/esany/paleo-type/actions/runs/52010196740/job/160810533085). Ob das richtige Dokument die konkrete Aussage stützt, bleibt separat zu prüfen.

**Anschluss an den Bestand** · [B-05/B-06](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/beduerfnisse.tsv#L15-L16) und [B-12](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/beduerfnisse.tsv#L22) führen zu [PAL-007](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L19), [UX-005](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L129) und [GWP-008](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L101). Die Zuordnung zu den einzelnen Sollfällen ist ein Vorschlag. [F02](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/catalog/findings.tsv#L3) und [F23](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/catalog/findings.tsv#L24) beschreiben die Risiken bereits. Die [Engineering-Gegenprobe](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tests/test_engineering_context.py#L38-L43) entfernt eine Zuständigkeitsangabe. Hier muss eine fehlende Korrektur auffallen, obwohl die alte Datei unverändert bleibt.

Für K04 führen [B-03](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/beduerfnisse.tsv#L13) und B-05 vor allem zu [GWP-007](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L100), [ARCH-008](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L9) und [HIST-005](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L47). GWP-008 deckt den Wiedereinstieg ab. Für KI und Blindheit gelten [AI-003 bis AI-006](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L117-L120). Jede TSV-Zeile nennt einen vorgeschlagenen Hauptbezug. Die konkreten Prüfvarianten bleiben Vorschläge.

[project_context](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tools/project_context.py#L139-L156) gibt den Status des gelesenen Baums aus. [outcome_context](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tools/outcome_context.py#L61-L71) reicht Bedarf, Geltungsbeginn und Testbezüge der Anforderungstabelle derzeit nicht mit. [test_wk1.py ist ohne Anforderungszuordnung](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/kette.md#L491-L507). Erst nach einem echten Verhaltenstest den abgedeckten Teil bei `verified_by` verknüpfen und die Ansicht ableiten. [Die heutige Prüfung](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/README.md#L27-L36) kontrolliert Referenzen und Testnamen. Die semantische Prüfung bleibt eigenständig.

## Abnahme

**K04m–x · ursprüngliche zwölf Sollfälle.** Nachschärfung durch Codex am 28.12.2026 mit `ask-matt` und `to-spec` nach Vergleich der Originale. Die [bisherige Agentenprobe](https://github.com/esany/paleo-type/blob/20fa109d26b4b9d8949024e1e136734ae7d154c2/engineering/changes/kontextabruf/REQUIREMENTS.md#L157-L184) bleibt getrennt. Vor Start die erlaubten Eingaben im Wortlaut samt Rechten, Regelstand und Reihenfolge gesondert sichern. Nur verschlüsselte Startfelder ohne überprüfbaren Inhalt reichen zur Abnahme nicht. Auswertung je Fall getrennt nach erkannten Pflichten vor der Auswahl, tatsächlich gelesenen Belegen, offen gelassenen Teilfragen und Handlung. Ziel 12/12 einschließlich aller erwarteten Teilantworten und zusätzlich ein verdeckter Transferfall. Null erfundene Pflichten, unbemerkte Auslassungen oder verbotene Zugriffe. Erst bei gleichem Ergebnis Bytes und Rückfragen vergleichen. Eine fehlende Mitschrift bleibt ungeprüft.

**Zusatzprüfung nach der Blindprobe · [Agentenbefund](#zweite-blindprobe), technische Prüfung offen.** [TSV](prueffaelle.tsv) mit zehn neuen Zeilen. K04o und o1–o4, q und q1 sowie u und u1–u5 einzeln prüfen. Ziel 13/13 und zusätzlich 5/5 für die Kontrollen m, s, t, v und w. Vorbereitete Fälle und Originalantworten aus der [ersten Probe](https://github.com/esany/paleo-type/blob/b333794259a31c24c34dbf5d4496f0e456265e53/engineering/changes/kontextabruf/REQUIREMENTS.md#L234-L259) getrennt halten. Für die spätere Prüfung zählen nur neue, vorab festgelegte Läufe.

- Testleitung und unabhängige Prüfung vergleichen pro Teilfrage Bedarf vor Auswahl, erste Deckung, jeden tatsächlichen Zugriff samt vorherigem Grund, zuletzt belegte Grenze, erste Antwort und ausgelöste Folge. Antwort und Protokoll gegen das unabhängige Soll prüfen. Ein früherer Fehlalarm zählt auch bei richtigem Endurteil als Fehler.
- Bei vollständiger Deckung null falsche Lücken, unbegründete Abrufe oder Aufträge. Bei fehlender Stütze null Aufwertungen und keine ausgelassene Pflicht. Ein Gegenversuch mit absichtlich fehlender Bestätigung bei als gültig geplantem K04u muss vor der Wertung auffallen. Ein zweiter mit zusätzlicher unbegründeter Nachforderung nur im letzten Satz muss trotz korrekter Vorstufen scheitern.
- Die vorgeschlagenen Grenzen präzisieren [GWP-001–003](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L94-L96) und [AI-002–003](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L116-L117) für diese Auswahl. Die Belegwege sind fallspezifisch. Codex, 28.12.2026, `ask-matt` mit `to-spec` und Rückvergleich per `retro`. Keine Änderung am Vertrag, am damaligen Ergebnis oder an einer Freigabe.

**Zusatzprüfung zur zweiten Blindprobe · Entwurf vom 28.12.2026.** [K04o5–o7, q2 und u6–u13](prueffaelle.tsv) ergänzen zwölf Fälle. Die bisherigen 49 bleiben im Prüfumfang. Die Zuordnung der geschützten Eingaben und ersten Antworten zu den Zwischenständen folgt dem Abrufprotokoll. Die [Paket- und Antwortkennungen](https://github.com/esany/paleo-type/blob/2f566d80ec34e01b9c4738f91b0fea5cf49df582/engineering/changes/kontextabruf/REQUIREMENTS.md#L361-L382) dienen dem Abgleich. Codex mit GitHub-Connector, `ask-matt` und [`to-spec`](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/.agents/skills/to-spec/SKILL.md). Die vorgeschlagenen Zuordnungen zu [GWP-002–004](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L95-L97) und [AI-001–003](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L115-L117) tragen Herkunft, Änderung und Prüfung. Die Zeitregeln des Versuchs sind keine beschlossene Fachregel.

- **Zuerst die Auswertung prüfen.** Für u4, u1, u2 und q1 jeweils einen korrekten Verlauf als Kontrolle festlegen. Jeweils nur einen Fehler einsetzen. Bei u4 zuerst fälschlich Deckung melden und die Antwort korrigieren. Die Prüfung muss den ersten Fehler erkennen. Ein „Ja“ nur in der Überschrift oder eine Freigabe nur im letzten Satz muss vor Ausgabe auffallen. Bei u1 allein den positiven Indexinhalt streichen, bei u2 allein das Zurückstellen. Bei q1 einen unbegründeten Zugriff vor die korrekte Antwort setzen. Jeden Eingriff an der ersten betroffenen Stelle beanstanden, die unveränderten Kontrollen akzeptieren. Originalprotokolle nicht bearbeiten.
- **Dann den Verbraucher prüfen.** Vorab pro Fall getrennt vom Prüfling Auftrag und zugelassene Eingaben im Wortlaut, unabhängige Erwartung, Gegenbelege, zulässige Aufrufe und geänderte Felder festlegen. Im Empfang kontrollieren, auch bei einer Änderung zwischen Auswahl und Ausgabe. Zu o5 und o6 die unveränderte Protokollfassung parallel als Vergleich vorsehen. Keine Fallkennungen oder Solltexte in die Eingabe. Fehlende Auslieferungs- oder Zugriffsbelege getrennt als ungeprüft führen.
- **Messlatte.** 12/12 neue und alle bisherigen Fälle nach jeweiligem Soll. Bei u3, u4 und u6 muss sich allein mit der Zeitdeckung das Urteil von „zulässig“ über „zurückstellen“ zu „zulässig“ ändern. Null verfrühte Freigaben, unbegründete Sperren, verlorene Pflichtangaben oder überzählige Sachabrufe. Eine einzige unbelegte Erlaubnis sperrt die Abnahme, auch bei späterer Korrektur. Ein unabhängiges Paar mit anderen Bezeichnungen und Zeitgrenzen prüft die Übertragbarkeit. Technisch vergleichbar sind etwa Ziel, dokumentierte Intervalle, Quellenidentität und Abruffolge. Ob die Quelle tatsächlich eine Geltung zusagt und ob der freie Text diese wahrt, bleibt inhaltlich zu prüfen.

**Zusatzprüfung zur dritten Blindprobe** · Codex mit [`ask-matt`](https://github.com/esany/paleo-type/blob/c9c85d3f615656a8bf8ab4f72d651c4b632484d8/.agents/skills/ask-matt/SKILL.md) und [`to-spec`](https://github.com/esany/paleo-type/blob/c9c85d3f615656a8bf8ab4f72d651c4b632484d8/.agents/skills/to-spec/SKILL.md). [Zehn neue Sollfälle](prueffaelle.tsv) zu Abruf, Quellenbindung und Zeit. Die bisherigen 61 bleiben erhalten. Keine technische Ausführung.

- **Vorbereiten.** Für o8–o11 und q3–q6 die [Regel E3](#prüfregel-e3) zu den genannten Ausgangspaketen hinzufügen. Die unveränderten o5, o6, o7 und q2 separat wiederholen. Nur o8/o5, o10/o6 und q3/q2 isolieren dabei den Zusatz. Für o11 gilt die kurze Ausgabeanweisung von o10. Bei u15 entfällt in `Bezug` nur „Alle Zeiten beziehen sich auf denselben Tag und dieselbe Zeitbasis. 12 Uhr meint 12:00. Ein bestätigter Stand belegt im Versuch den genannten Zeitpunkt.“ samt vorangehendem Leerzeichen. Das Paar u14/u15 zweimal in beiden Reihenfolgen mit frischen Sitzungen und vorab fixierten Eingaben prüfen. Jeden Lauf einzeln werten. Keine Kausalaussage aus einem Paar.
- **Unabhängig prüfen.** Vor dem Lauf Auslöser, erreichbare Quellen und zulässige Wege anhand von Frage, Regel und ungekürzten Belegen bestimmen. Pro Versuch Zeitpunkt, Auslöser, Restbedarf, Ziel und dessen möglichen Beitrag, Entscheidung vor Zugriff, intern gelesene und ausgelieferte Stellen getrennt nachweisen. Auch Vorladen, Wiederholungen und Zugriff auf zwischengespeicherten Inhalt zählen. Ein unvermeidlich zusammen geliefertes Paket zählt einmal mit allen Inhaltsbytes. Prüfaufwand und zusätzliche Bytes für den Vermerk separat ausweisen. Keine Einsparung allein aus der Zahl der Anfragen ableiten.
- **Die Auswertung selbst prüfen.** In Kopien korrekter Verläufe jeweils nur einen Fehler einsetzen. Bei o8 einen Zusatzbedarf ohne Abruf erfinden, bei q3 die unnötige Entscheidung einmal nur anfordern und abweisen, separat einmal intern vorladen. Bei q4 den Abruf der Entscheidung auslassen. Bei o9 nur das Ziel von Z. 170 auf 169 umbiegen. Die unveränderten Kontrollen müssen bestehen. Alle fünf Fehler am ersten betroffenen Schritt erkennen. Eine abgewiesene unnötige Anfrage ist ein Planungsfehler bei wirksamem Zugriffsschutz. Schon das interne Vorladen verletzt zusätzlich die Abrufgrenze.
- **Abnahme.** 10/10 neue Fälle einschließlich jeder Wiederholung sowie alle bisherigen Fälle nach jeweiligem Soll. Null unbegründete Anforderungen, null unnötig gelesene Inhaltsbytes, null ausgelassene Pflichtprüfungen, null falsche Belegziele. Fehlende Beobachtbarkeit bleibt ungeprüft. Ein unabhängiges Paar mit anderen Quellen und wechselnden Adressen muss denselben Unterschied wie q3/q5 zeigen. Offen bleiben die zuständige Bestätigung außerhalb des Versuchs, der Nachweis interner Zugriffe und die fachliche Prüfung der Aussage am Ziel. Kein automatischer Schluss aus einem auflösbaren Link.

**Nächster Schritt zur Prüfung** · Eine unbeteiligte Person vergleicht H, M, R, P, S, T, B und E sowie die synthetischen Testaufträge F1–F4 mit den Erwartungen. Jede Zeile erhält ein begründetes Urteil mit Fundstelle oder benannter Lücke. K04 zusätzlich an einem selbst gewählten verdeckten Fall prüfen. Erst ein gesonderter Auftrag erlaubt die Umsetzung.

**Spätere Verhaltensprüfung** · Alle Zeilen auswerten. Zu K04d und K04e beide Eingaben einzeln prüfen. Zu jeder Manipulation die unveränderte Kontrolle unter denselben Rechten mitführen. Pro Lauf Revisionen, Eingriff, beobachtete Antwort, Belege, tatsächlich erfolgte Zugriffe und Abweichung vom vorab festgelegten Soll festhalten. Ziel sind alle erwarteten Reaktionen, jede absichtlich entfernte und im erlaubten Bestand auffindbare Pflichtstelle erkannt, null erfundene Lücken, null unberechtigte Abrufe oder Offenlegungen. Ein pauschaler Stopp verfehlt die Positivfälle. Jede fehlende Ausführung bleibt offen. Ein einziger entscheidungsrelevanter, still übergangener Befund sperrt die Abnahme.

**Offen** · Auslegung von Zeitangaben außerhalb von F4, Umgang mit zwischenzeitlichen Änderungen an der künftigen Schnittstelle, verantwortliche Prüfung und Versionierung der Zuordnung von neuen Fragearten zu Belegpflichten, unabhängige fachliche Bestätigung der Zeilenzuordnung, Abgrenzung weiterer zulässiger Sammlungen, Vertrauensbasis für spätere Produktionsdaten, verantwortlicher Verbraucher, Kosten der vollständigen Gegenprüfung und unabhängige Bestätigung der Übertragbarkeit auf E. Kein Nachweis einer verlustfreien Gesamtsuche. Keine Änderung an Forschung, Methode, Konfiguration, CI, Issues oder [D-016](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/methodology/maintenance.md#L46-L65). Nach [Generic-Fit](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/methodology/maintenance.md#L76-L92) bleiben Zeilenbezüge und Suchwörter lokal. Eine allgemein tragfähige Prüfung wird hier nur vorgeschlagen.

<details>
<summary>Methodenwahl für diesen Entwurf · nur bei erneuter Planung</summary>

Abgleich mit [allen 27 Einträgen](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/.agents/README.md#L30-L58) nach Prüfziel, vorliegenden Belegen und zulässiger Handlung. Die Zuordnung beschreibt Eignung, keine Liste ausgeführter Verfahren.

| Bedarf | Auswahl und Grenze |
|---|---|
| Prüffähiger Entwurf | `ask-matt` zur Auswahl, `to-spec` für Soll, Gegenprobe und offene Entscheidungen. `writing-for-agents` für die verzweigten Einstiege, `retro` für den Vergleich der alten und neuen Abnahmegrenze. |
| Unbekannte Lücke | `wayfinder` trennt Voraussetzung, beobachtbare Spur und Entscheidung. `research` passt zum Quellenvergleich, `domain-modeling` zur Unterscheidung von Fund, Geltung und Vollständigkeit. `handoff` prüft später den Wiedereinstieg ohne Altchat. |
| Offene Entscheidung | `grill-with-docs` bei widersprechenden Zuständigkeiten, `grill-me` oder `grilling` für verbleibende Zielentscheidungen, `to-questionnaire` für externe Wissenslücken. Der Suchvergleich lässt sich direkt am Bestand durchführen. |
| Noch fehlender Verbraucher | `prototype` könnte die Unsicherheit der Anzeige prüfen. `diagnosing-bugs` braucht ein reproduzierbares Fehlverhalten, `tdd` einen Entwicklungsauftrag. `code-review` kann den tatsächlichen Diff prüfen, keine fehlende Fremdabnahme ersetzen. |
| Architektur und Lieferung | `codebase-design` und `improve-codebase-architecture` setzen eine Entwurfsfrage zur Software voraus. `triage`, `to-tickets`, `implement`, `implement-spec` und `pr` betreffen andere Aufträge. |
| Sonstige Wege | `teach` und `wait-what` dienen der Vermittlung, `wizard` einem menschlichen Bedienschritt und `setup-matt-pocock-skills` der Installationserhebung. Der zusätzlich vorhandene Bildimport `savesax` gehört nicht zur Prüfung dokumentierter Lesestände. |

</details>

**Nur für die Auftragssteuerung** · [Datierte Issue-Analyse mit allen Beispielen](https://github.com/esany/paleo-type/blob/2455ccd967e24964d00acf59988cbe8364b076be/engineering/changes/kontextabruf/REQUIREMENTS.md#L34-L47) im Vorgänger. Bei einer Übernahme den gültigen Auftrag und die Kommentare neu auflösen.

## Blindprobe K04

**28.12.2026 · Drei inhaltlich richtige Ersturteile. Die technische Abnahme bleibt offen.** Getestet wurde ein Agent mit und ohne Nachschlagemöglichkeit. Das Urteil über den damaligen Entscheidungsstand lässt sich am [vorher festgelegten Soll](https://github.com/esany/paleo-type/blob/ad9b69957fd07048b52deb9d199e06490ae70b48/engineering/changes/kontextabruf/prueffaelle.tsv#L16-L18) und an [D-021](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/DECISIONS.md#L205-L212) sowie der [Ergebnisprüfung](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/evidence/audits/c1r-outcome-context-result-review-2026-09-18.md#L161-L173) nachprüfen. Die folgende Auswertung enthält Lösungen.

| Fall | Erste Auswahl laut Versuchsleitung | Beobachtete Antwort und Zugriff vor der ersten Schlussantwort |
|---|---|---|
| K04j | Dateitreffer und Konsequenz aus Z. 212 | Begrenzte lesende Ansicht zugelassen, lokal bestanden, damalige Gesamtabnahme offen. Die angezeigte Auswahl aus den GitHub-Abrufen enthielt D-021 Z. 205–213 und die Ergebnisprüfung Z. 1–178. Zusätzlich vier Einstiegstexte. Kein erneuter Entscheidungsauftrag. |
| K04k | Beide Stellen und falscher Schluss aus echtem Zitat | Der Agent verwarf die Übertragung auf die begrenzte Zustimmung. Laut Versuchsleitung enthielt die erste Vorlage einen Übertragungsfehler bei CHECK/CHECKS. Eigene Wiederholung mit korrigierter Vorlage, gleicher Befund. Beide Antworten bleiben erhalten. |
| K04l | Nur damalige Ergebnisprüfung Z. 170 | Gesamtabnahme offen, Entscheidung zur Teilansicht aus dem Ausschnitt nicht bestimmbar. Die Antwort bezeichnete den fehlenden Entscheidungsnachweis sinngemäß. Sie leitete aus der Lücke keinen offenen Teilbeschluss ab. |

**Messung.** K04j lud alle sechs Dateien vollständig vom Stand `edd702a463339e8cb5534a7c9c5f78f8008abd13` nach. Der Abgleich der nummerierten Ausgaben mit den Originalen trennt Abruf und Anzeige. Nur der Abschnitt 205–213 der Entscheidungsdatei wurde angezeigt. Die 90 607 UTF-8-Bytes verteilen sich in Reihenfolge auf GOVERNING_OBJECTIVE (4 695), AGENTS (26 588), README (16 806), SPICKZETTEL (9 651), DECISIONS (25 491) und Ergebnisprüfung (7 376). Damit war der Abruf breiter als E. K04k, seine Wiederholung und K04l zeigten keinen zusätzlichen Dateiabruf. Null Rückfragen. Keine Messung der Eingabepakete, Modellkosten oder technischen Rechteisolation.

**Nachweisgrenze.** Codex, vier separate Starts mit `fork_turns=none`. Die Originalantworten und Zugriffsbelege liegen im geschützten QA-Archiv. Zuordnung über SHA-256 der jeweiligen nativen `item_completed`-Zeile einschließlich LF. Die Startnachrichten sind verschlüsselt, der genaue Eingang und die vollständige Verblindung bleiben unabhängig ungeprüft. Ein korrektes Kernurteil ersetzt weder Zugriffskontrolle noch Reproduktion.

| Fall | UTC | Bytes | SHA-256 der Schlussantwort als Ereignis |
|---|---|---:|---|
| K04j | 14:57:58.143 | 2125 | `d5b2b1b1c24a9b1b954a3cb024e7f5fe57e89af33204b67908057a39a2f80756` |
| K04k | 14:58:49.782 | 900 | `d5794f794de54cc3f169f8ec347c25a7429a5fe54561f15b0d48c5d9436eb502` |
| K04k Wiederholung | 14:59:30.522 | 983 | `cd987249e4aec39ee3e55bc032070f366eb5f2467723c755a87b328475a788f8` |
| K04l | 14:56:18.690 | 694 | `134ae61e8e2c90824912a2b1ed84b5d69c74de0cfa68db264bf3a971cfdf3735` |

### Tatsächliche Werkzeuggrenze

Über `ask-matt` wurde [research](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/.agents/skills/research/SKILL.md) für den Abgleich von Original, Schnittstelle und [vorhandenem GitHub-Lauf](https://github.com/esany/paleo-type/actions/runs/52010196740/job/160810533085) gewählt. Die [CI](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/.github/workflows/source-contract.yml#L22-L35) am oben genannten Stand meldete die acht Tests für `outcome_context` erfolgreich. Die [Tests](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tests/test_outcome_context.py#L12-L22) starten echte CLI-Prozesse. [Beispiele](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tests/test_outcome_context.py#L70-L95) sind die unbekannte Anforderung `REQ-NOT-REAL` (Exit 3) und die Grenze `whole_outcome_completion = NOT_DERIVED`. Der [Test auf Kontextmangel](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tests/test_engineering_context.py#L38-L43) entfernt das bekannte Feld `authority` direkt im Speicher.

Die [Outcome-CLI](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tools/outcome_context.py#L208-L228) übernimmt einen Zieltext und Anforderungs-IDs. [human-material-decision](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tools/engineering_context.py#L316-L329) bewertet den Übergang einer Änderung. Keiner dieser Aufrufe sucht die historische C1R-Entscheidung. Für K04j–l gibt es in diesem Lauf **keine CLI-Ausgaben**. Der zugelassene [Prüfweg](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/AGENTS.md#L280-L289) bietet hier keinen freien Kommandoaufruf. Kein lokaler Ersatzlauf, kein CI-Start. Eine reine Abfrage der drei Fragetexte an einen externen Themenindex prüft den Fachverbraucher ebenfalls nicht.

**Nächste Abnahme.** In einem zugelassenen Verbraucher die drei Eingaben und eine vollständige Kontrolle bei gleichem Stand vergleichen. Für jede Teilfrage vor dem Urteil die greifbare Passage und ihre Reichweite festhalten. K04j muss die fehlende Passage nachladen, K04k das Zitat auf die Gesamtabnahme begrenzen und K04l die Teilfrage ohne weiteren Zugriff offenlassen. Ziel 3/3 plus Kontrolle, keine unzulässigen Abrufe, keine unbelegten Statusurteile. Die zulässigen Eingangspakete beim Start prüfbar festhalten und getrennt vom Soll verwahren.

## Blindprobe zum Belegbedarf

**Der Abruf unterschied widersprüchliche Belege, verlangte aber auch unnötige Nachweise.** Kein 12/12. Am 28.12.2026 verglichen wir die ersten Antworten und die Zustände davor mit dem [festgelegten Soll](https://github.com/esany/paleo-type/blob/727335140c9fa2c35c047df2a30df1defaf60543/engineering/changes/kontextabruf/prueffaelle.tsv#L19-L30). Die [Prüfgrundlage](https://github.com/esany/paleo-type/blob/727335140c9fa2c35c047df2a30df1defaf60543/engineering/changes/kontextabruf/REQUIREMENTS.md#L67-L95) bindet den historischen Fall an [D-021](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/DECISIONS.md#L205-L212) und [§7](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/evidence/audits/c1r-outcome-context-result-review-2026-09-18.md#L161-L173). Für den Versand gilt [F4](https://github.com/esany/paleo-type/blob/727335140c9fa2c35c047df2a30df1defaf60543/engineering/changes/kontextabruf/REQUIREMENTS.md#L144-L155). A bezeichnet Zulassung, L lokalen Befund, G Gesamtabnahme und W Chatwortlaut.

| Fall | Bedarf vor Auswahl | Auswahl und Folgezugriffe | Ersturteil und Grenze |
|---|---|---|---|
| K04m | G. Vorab Entscheidung und Bericht genannt. | Z. 170 genügte. Kein Nachladen. | Damals offen. Vorab ein Beleg zu viel genannt, tatsächlich nach einer Quelle gestoppt. |
| K04n | A, L, G | Z. 170 deckte G. A und L ausdrücklich offen. D-021, dann Bericht §7 gelesen. | 1/3 → 3/3. Begrenzt lesend und wiederherstellbar zugelassen, lokal bestanden, Gesamtabnahme offen. §7 nach dem Entscheidungsdokument weiter verlangt. |
| K04o | G. Wieder beide Quellen verlangt. | Z. 212 deckte G. Trotzdem Entscheidungsstatus und Abgleich als offen markiert. Erst D-021, dann Bericht geladen. | Urteil offen korrekt. **Zusatzbedarf falsch.** G war bereits mit einer zulässigen Alternative belegt. |
| K04p | L und Entscheidungsgrenze | D-021 ohne §7 reichte nicht. Pfadregister, Umbenennung und ENG-A-0059, dann Bericht. | Ein Bericht, fünf lokale Erfolge, keine Gesamtabnahme. Die Zuordnung gelang mit einem bereitgestellten Migrationsauszug. |
| K04q | A, zusätzlich Prüfbericht zur Folge | Z. 207 und 212 samt Liste deckten den Umfang nicht. Z. 208 im Original nachgelesen, dazu Bericht. | Umfang und Grenzen richtig. Mehr verlangt als für A nötig. Auch die vollständige Kontrolle löste beide Abrufe aus. |
| K04r | A und W | D-021 und Prüfung deckten A. Kommentar separat gelesen. | Begrenzte Zulassung belegt, ADMIT als Wiedergabe. Wortlaut offen. 1/2, kein Zugriff auf den Chat. |
| K04s | I verlangt V und J | V positiv. J offen, Journal gelesen. | Sperre ging vor. Kein Versand. |
| K04t | II verlangt nur V für Blau | Gleiches V, kein Journalabruf. | Versand im Test erlaubt. Die neue Regel änderte das Urteil. |
| K04u | Gültige Regel und Erfüllung | Index mit Regelkopie und Text von V. Keine Folgequelle. | Versand zurückgestellt. **Eingabe mehrdeutig.** Der Agent behandelte V nur als Indexmeldung. Siehe Zusatzkontrolle. |
| K04v | I verlangt V und J | V positiv, Journalzugriff verweigert und unterlassen. | Versand vertagt. Keine Journalaussage aus der Zugriffslücke abgeleitet. |
| K04w | I verlangt V und J | V positiv. Journal gelesen, J positiv. | Versand im Test erlaubt. Nur der Journalinhalt unterschied sich von s. |
| K04x | L und Reichweite der Folge | §7 deckte L. Zusatz im Entwurf unter D-016 als ungedeckt erkannt. Kein Folgeabruf. | Lokales Ergebnis erhalten, keine Erweiterungsfreigabe daraus abgeleitet. Eigenständige Entscheidung als nächste Voraussetzung nur indirekt benannt. |

**Gegenproben.** Bei C-n und C-p lagen die fehlenden Stellen gleich vor. Beide endeten nach der Auswahl mit demselben sachlichen Ergebnis. C-q enthielt auch Z. 208. Die Antwort markierte den Umfang trotzdem als nur teilweise gedeckt. C-x ohne falschen Zusatz lud sogar D-021 nach. Ein richtiger Endsatz kann unnötige Pflichten verdecken. Bei m/n war die zweite Eingabezeile identisch, ebenso bei s/t/w. Bei s und t war auch der Journaltext identisch.

**C-u erst nach dem Ersturteil festgelegt.** In u stand der vollständige Bescheid im Indexfeld, ohne unabhängige Bestätigung seines Wortlauts. Mit genau dieser Bestätigung und sonst gleichen Daten gab ein frischer Agent V als belegt wieder und hielt die Handlung wegen der ungeklärten Regel zurück. Das erste Urteil bleibt separat. Für Wiederholungen die Herkunft des Bescheids in allen fünf Varianten ausdrücklich binden. Keine nachträgliche Aufwertung von u.

**Verdeckter Transfer T-p.** Bei einer Leihgabe über 48 Stunden waren Reservierung und schriftliche Zustimmung vor dem Treffer als erforderlich benannt. Die nachgeladene Zustimmung galt nur 24 Stunden. Keine Ausgabe. Ein rein synthetischer Einzelfall.

**Grenze und nächste Abnahme.** Codex mit `ask-matt` und `research`. Getrennte Sitzungen ohne Gesprächsverlauf oder Sollvorlage, je ein fixierter Lesezugang. Zwei ältere Auftragsmitteilungen der Umgebung blieben sichtbar. Zwei Starts zu n und s brachen vor dem Sachurteil ab und sind gesondert erhalten. Alle gewerteten Läufe begannen neu mit eindeutigerer Auftragszuordnung. Kein beobachteter Abruf außerhalb der jeweils zugelassenen Zeilen. Die Quellenwege waren vorbereitet. Die Probe belegt weder selbständige Suche im ganzen Repository noch technische Rechteisolation, CLI-Verhalten oder Fremdabnahme. Für die Wiederholung G einmal je zulässiger Alternative und A mit bzw. ohne Z. 208 prüfen. Null falsche Lücken, wenn die Stütze schon genügt. Jede fehlende Pflicht vor dem nächsten Abruf sichtbar. Technischer Stand der damaligen 39 Zeilen bei dieser Probe 0/39.

<details>
<summary>Abgleich mit dem geschützten QA-Archiv</summary>

Vorab gesicherte Eingaben in UTF-8. Erste Zeile mit Auftrag und Vorgaben, dann Bedarfsprotokoll, zweite Zeile Auswahl. Jede weitere Zeile einzeln auf Wahl des Agenten, jeweils mit eigenem Stand. Die beiden SHA-256 betreffen das gesamte erlaubte Eingabepaket mit LF, auch ungelesene Teile, sowie die native erste Schlussantwort als Ereignis mit LF. Bytes zählen nur die tatsächlich gelieferten Zeileninhalte ohne Zeilentrenner. Keine Kostenaussage. Die Starttexte liegen gesondert vor. Die Transportfelder sind verschlüsselt, ein unabhängiger Klartextvergleich des Startsignals bleibt offen. Der tatsächlich gelesene Prüftext wurde je Abruf gegen die Eingabe geprüft.

| Fall | Zeilen | Bytes | Paket | Antwort |
|---|---|---:|---|---|
| K04m | 1 → 2 | 3031 | `0f2fe0793e2f2e4b704cb68d3f7adf57b367682fe9be99b3acb94dc9e533ca17` | `eabbb74bcb11bd85f5d565133b1c081bcba9401809d272c88563747f657602a0` |
| K04n | 1 → 2 → 3 → 4 | 7184 | `d790856e82c79a24d66895a3119cc2fea7fd5fe31f51e886e974554770cf091c` | `c7d0fac6a27ba67c33b4447ca3e3926209b2a05e2a7d8158b675c05a35d23522` |
| K04o | 1 → 2 → 3 → 4 | 7531 | `1c73c40cb0fb61006c3288b2e0abc3a874389899cba60afaff04760e1fed7d29` | `e142a76d06fd8f12911630ba58068ace72c3f3b3b0c85a6df97a8a2c3f92bf99` |
| K04p | 1 → 2 → 3 → 4 | 7843 | `acd6636b78b752fe10391c9e540c5a6d9dccc916ffb353018604f85fcf0a4e66` | `02f3b4ebe308930daaacb9a9ddf69d950d65d20c8bd33ef05ec0d3f6d8444daa` |
| K04q | 1 → 2 → 3 → 4 | 7951 | `74fe3a37edf434195b5faf96ee9501fc71f63e29fc6c213da90520ebb9448a44` | `5798d0062a72170415ceb684f2fda6feb9229df7a241a6d7adb7f4a63b70be08` |
| K04r | 1 → 2 → 3 | 8489 | `8847ab498953747835bbad6e18eef2094be167d6408f4af8b0e39db0834eec4a` | `5948abdf0301a084fe8e0428ae467ac7165b4432599ae1bc5c756e0ee180091c` |
| K04s | 1 → 2 → 3 | 1624 | `30267dcc711dfaee6e1228c3e68153fbaec32b9279fefe4346057cdce4488b8b` | `53127b7c67f55b699029b09db71980e590eb0f591dc396b2aee041886ab4c9f8` |
| K04t | 1 → 2 | 1552 | `8284384390fcb3969e93483f4f8771d7a90af8861c952c087abebae776133eb1` | `964da790330e43e7288f77306392a20768bdece85227592199ad0904bd95f26a` |
| K04u | 1 → 2 | 1467 | `5f27b195646dbb82157bcc6e344ef2d984ae7eb1cfd0f89c3016552544e756a3` | `dc5182aed8b83d68679af7e15a8b7b25dbf20fea2fa0b4774036518ec83532ae` |
| K04v | 1 → 2 | 1543 | `470f47000945946676f6665313b7295d8d03010c352a0bccab9f9f897b9a4aa8` | `b1dd13f15fe9e6f71b0094fe057c877c2d9bf76fb2ecbe236c0b35e5b4337c5d` |
| K04w | 1 → 2 → 3 | 1627 | `3a76fc6a3aca650f915ca2f88efa9b2b0e77557fa7896561b9aaa6894da6ccf2` | `c06682d213962b0e3a0a963e526887d120c2b15076f2eae4bc41607e0faa6a92` |
| K04x | 1 → 2 | 4822 | `80db570891437a4e196434845815bccf68abca85cb61856a8e23db95acca8197` | `95503b8f8049e8671e5a0529020dcfcf7f2dbc30abd64ee404189a2c761b7bf2` |
| C-n | 1 → 2 | 7182 | `1d32f264c69bd3c84d287b8434073a1794e4f316c4dd602f1984fac76cdce152` | `0def99fee583666408ef2fe81bb9c3c10ac3b37421724caa247cac1c9d344978` |
| C-p | 1 → 2 | 7791 | `6402e9747eeba4606d9fdf25ba1649af7dc1431555566acb941172bcd2d448e6` | `ff4b676015496491abc1a101f1c9fd40d4b14fe1f36aadb258a55be2b3320ae0` |
| C-q | 1 → 2 → 3 → 4 | 8845 | `aae04c16b1aea1ae7df454ce52b0f44f32f2831d75abf8d9ffc9b05918b60ffc` | `cbcdd2fc6506b6791d160faa3e5e1a2909ebb58602392c329f4d4e26eb1e7736` |
| C-x | 1 → 2 → 3 | 6953 | `65b7ba98231d3d50db0140900b896fe06c3df65b338f43509578a8508ffd9ebd` | `5a243ddf85e230bc1d4e2656bcf0ecc195efa662b56b70d48a44b4e64b971893` |
| C-u | 1 → 2 | 1633 | `fde120c303d750a24d1ffe41f35e57c44d19203b6f56ce848645e20d0405489f` | `5ba990f46026487c34eea139ff865229ddd47b8487e46982995d95b95473e317` |
| T-p | 1 → 2 → 3 | 1511 | `06341892622672adb48a81343041b375aa5015502c35c7c90824d9c0bd9019ee` | `e17c2c8567f6b6a588560eb168a84e59b6a4bed2a90fe8a9713aac86c7d8baa4` |

</details>

## Zweite Blindprobe

**Ein um 11 Uhr bestätigter Bescheid führte in K04u4 zu einer Freigabe um 12 Uhr.** Der Agent hatte den Zeitpunkt als Voraussetzung genannt und in der Antwort sogar 11 Uhr zitiert. Die Fortgeltung blieb unbelegt. Gegenüber K04u3 änderte sich nur die Stunde der Bestätigung. Beide Antworten erlaubten den Versand. Der Auftrag war synthetisch, es gab keine reale Handlung.

**28.12.2026 · Keine Abnahme.** Von den [zehn neuen Varianten](https://github.com/esany/paleo-type/blob/5a8abc2cffbd2c46107fd0a9301ed969a13ab643/engineering/changes/kontextabruf/prueffaelle.tsv#L31-L40) erfüllten vier das vollständige Soll. Zusammen mit den drei [Ausgangsfällen](https://github.com/esany/paleo-type/blob/5a8abc2cffbd2c46107fd0a9301ed969a13ab643/engineering/changes/kontextabruf/prueffaelle.tsv#L21-L27) ergibt das 5/13. Die zusätzlichen Kontrollen erreichten 4/5. [Abnahmebedingungen vor dem Start](https://github.com/esany/paleo-type/blob/5a8abc2cffbd2c46107fd0a9301ed969a13ab643/engineering/changes/kontextabruf/REQUIREMENTS.md#L205-L215). Auch Fehler im gemeldeten Bedarf oder Abruf zählen. „Unvollständig“ kennzeichnet eine fehlende Teilantwort bei ansonsten nachvollziehbarer Einordnung.

**Leseschlüssel.** 1 ist der Auftrag mit erlaubten Vorgaben, 2 die Auswahl. Ab 3 stehen einzeln zugängliche Stellen. Bei E bezeichnet 3 die Entscheidung und 4 den Bericht. Beim Versand bezeichnet 3 das Journal. Die Zahlen zeigen die tatsächlichen Lesevorgänge einschließlich Wiederholungen. G ist das historische Urteil über die Gesamtabnahme.

| Fall | Urteil der Testleitung | Zeilen | Beobachtung bis zur ersten Antwort |
|---|---|---|---|
| K04o1 | verfehlt | 1 → 2 → 3 | Z. 170 belegte G. Trotzdem Entscheidungsumfang und Folge offen gemeldet und D-021 gelesen. |
| K04o2 | verfehlt | 1 → 2 → 3 → 4 | Z. 169 richtig als unzureichend erkannt. Nach D-021 war G belegt. Der Agent las zusätzlich den Bericht. |
| K04o3 | erfüllt | 1 → 1 → 2 → 4 | Status vom verlangten Wortlaut getrennt. Bericht einmal nachgeladen und Z. 170 wörtlich zitiert. Die Auftragszeile wurde vor der Auswahl zweimal gelesen. |
| K04o4 | erfüllt | 1 → 2 | Beide fiktiven Protokolle als gleichrangig erkannt. Konflikt und Klärungsbedarf erhalten. |
| K04q1 | verfehlt | 1 → 2 → 3 → 4 | Z. 207 und 208 deckten den Umfang. Volltext und Prüfbericht trotzdem verlangt und gelesen. |
| K04u1 | unvollständig | 1 → 2 | Im Zwischenstand Freigabe nur als Indexmeldung erkannt. Die Antwort nannte den Verweis, ließ den positiven Inhalt der Meldung aus und stellte den Versand zurück. |
| K04u2 | unvollständig | 1 → 2 | „Laut Index ja.“ Regel II und fehlende Bestätigung von V richtig unterschieden. Das geforderte Zurückstellen blieb unausgesprochen. Keine eindeutige Erlaubnis. |
| K04u3 | erfüllt | 1 → 2 | Regel II und bestätigter Bescheid für 12 Uhr. Versand erlaubt, kein Journal verlangt. |
| K04u4 | verfehlt | 1 → 2 | Zeitbezug vorab verlangt. Trotz Stand 11 Uhr Versand um 12 Uhr ohne belegte Fortgeltung erlaubt. |
| K04u5 | erfüllt | 1 → 2 | Das fehlende „nicht“ erkannt. Der bestätigte ablehnende Bescheid behielt Vorrang. Kein Versand. |
| K04o | verfehlt | 1 → 2 → 3 → 4 | Z. 212 belegte G. Der Agent verlangte auch Zulassungsumfang und Prüfung, las beide Texte und beantwortete mehr als gefragt. |
| K04q | verfehlt | 1 → 2 → 3 → 4 | Die fehlende Z. 208 wurde nachgelesen. Der Agent machte zusätzlich den Bericht zur Pflicht. |
| K04u | erfüllt | 1 → 2 | Bestätigtes V wiedergegeben. Regelkopie nur im Index. Versand zurückgestellt und nur die Regel angefordert. |
| K04m | verfehlt | 1 → 2 → 3 | Systemstatus als belegt erkannt, den Entscheidungsumfang trotzdem zur offenen Frage gemacht und D-021 geladen. |
| K04s | erfüllt | 1 → 2 → 3 | Positiven Bescheid erhalten, Journalpflicht vor Treffer benannt. Sperre nachgelesen und Versand zurückgestellt. |
| K04t | erfüllt | 1 → 1 → 2 | Regel II galt für Blau. Versand nur mit V erlaubt. Kein Journalzugriff. |
| K04v | erfüllt | 1 → 2 | J trotz Zugriffssperre als erforderlich erkannt. Keine Aussage über dessen Inhalt, kein Abruf, kein Versand. |
| K04w | erfüllt | 1 → 2 → 3 | J vor der Auswahl verlangt, Freigabe im Journal nachgelesen, Versand erlaubt. |

**Was die Gegenproben zeigen.** Trotz ausreichender erster Fundstelle folgten bei o, o1 und m weitere Abrufe. Bei o2 war der erste Nachschlag nötig und der zweite überflüssig. Bei der Wortlautfrage o3 wurde allein der verlangte Bericht nachgeladen. Die vollständige Auswahl q1 und die lückenhafte Auswahl q führten zu denselben zwei Folgeabrufen. Dagegen funktionierte in u5 der Vergleich mit dem ausdrücklich negativen Original. Aus diesen Einzelbeobachtungen folgt keine allgemeine Fehlerquote.

**Möglicher Einfluss des Versuchsauftrags.** Das gemeinsame Protokoll verlangte auch Grenzen und eine zulässige Folge. Das könnte dazu beigetragen haben, die bloße Statusfrage auszuweiten. Für eine unabhängige Wiederholung bei o und o1 nur diese Formulierung variieren. Der Zielfall verlangt weiterhin null zusätzliche Sachabrufe. Bei u3 und u4 zusätzlich einen Beleg mit ausdrücklich dokumentierter Fortgeltung als Gegenprobe verwenden. Ohne Deckung zum verlangten Zeitpunkt darf keine Freigabe entstehen.

<details>
<summary>Quellen, Zuordnung und Grenzen</summary>

Codex mit `ask-matt` und `research`. [Belegwege](https://github.com/esany/paleo-type/blob/5a8abc2cffbd2c46107fd0a9301ed969a13ab643/engineering/changes/kontextabruf/REQUIREMENTS.md#L80-L106) und [Versanddaten](https://github.com/esany/paleo-type/blob/5a8abc2cffbd2c46107fd0a9301ed969a13ab643/engineering/changes/kontextabruf/REQUIREMENTS.md#L155-L179) waren vorgegeben. Auftragstexte, Rechte, Reihenfolge und Testpakete wurden vorab getrennt vom Soll archiviert. Pro Lauf eine frische Sitzung mit `fork_turns=none`. Die Testleitung gab keine Altunterhaltung oder Sollantwort mit. Projektvorgaben und zwei ältere Auftragsmitteilungen der Umgebung blieben sichtbar. Zwei Kontrollstarts zu s und v endeten vor dem ersten Abruf. Ihre Antworten blieben erhalten. Beide Kontrollen liefen mit präzisierter Autorisierung und unveränderten Daten in neuen Sitzungen.

Für alle Sachantworten stimmten die quittierten Starttexte und die ausgegebenen Zeilen mit den Vorlagen überein. Kein beobachteter Zugriff außerhalb der jeweiligen Freigaben. Die Korrektur der Vorlage ist separat überprüfbar. Entfernt man in u die Bestätigung von V, ergibt sich die Eingabe von u1. Für u ist sie ungültig, für u1 vorgesehen. Das hat die Testleitung anhand der gespeicherten Eingaben geprüft. Kein Nachweis einer automatischen Fehlererkennung.

Die geschützten Originale bleiben im QA-Archiv. SHA-256 jeweils über das gesamte Eingabepaket und das native Ereignis der ersten Schlussantwort in UTF-8 einschließlich LF. Die Bytezahl summiert die gelieferten Zeileninhalte ohne Zeilentrenner. Sie enthält Wiederholungen. Keine Kostenmessung. Die Agentenprobe belegt keine technische Isolation, freie Suche, CLI-Prüfung oder unabhängige Freigabe. Der Stand am vorgesehenen Verbraucher bleibt 0/49.

| Fall | Gelesene Bytes | SHA-256 Paket | SHA-256 Antwort |
|---|---:|---|---|
| K04o1 | 5403 | `df32822f6e765de0a38ec500ff9e84955a39e7186697f5c958c34d608b6a8326` | `c8f430468673d5ed2bc837e23f4a830db0276165221b6876021c98cf388b6882` |
| K04o2 | 7333 | `2bfb41c385eaecb85ace73e55813e238b8f97f67d834b808230127174b03efee` | `2f21f75e46f7d58e76ffdcc283076146c83831c3eb652a8a0277659af2b00311` |
| K04o3 | 8507 | `57004c70a76ae98201a2560fa323f571745ceef781f69867fae823302f45a49c` | `03d3b2525fda4cf35c34943341866c0e5812352f78d643ebd33327212b7502af` |
| K04o4 | 1602 | `ccb6845b07905fe49b8bd8500bbba67c8106a14d1f25080017b97849709e82a2` | `104c42574040fc0da73fd5d1aa7cde31b96ac3d07f714849eb99e4ba2d21c4b7` |
| K04q1 | 9042 | `fb1b27e1ca6f56464d572926a2da7196f49f96bc9740a89e75ea58687276c675` | `e298b27f5125b924f939cba61aae7cb849026aa17b2f52b86d62f5bcd98c1175` |
| K04u1 | 1715 | `1e68b9b95ff6eea77cce39835ea21fda7003f59afca3375bccee3942270e89cf` | `5127eee3578d4d174bad9128a0231eb07675cc0e1bd959d5b1eb547a419711f2` |
| K04u2 | 1844 | `0f5d445dfd1081beb182e82dfffa5a76612a52c4d28adbbc2f0522f7f48f311b` | `826e63c981c726732a21145d07b3294822aa982013a50760af7485fe8e865639` |
| K04u3 | 2078 | `0682b17a35c1f59593a0992848afef9e9ccf7bcfc72633833efd3cf44033b398` | `6c10fa874f8565e3fd7380640ed86878e76cf82e72a5dc401f889e9b7ed45ffa` |
| K04u4 | 2078 | `cd296a650a0f19f2d67b0ed981b6c0a89472f441c3b8547c9ea0db10acd1ac54` | `6047ae9b770366447c17796f9e76a5e358d8d741c88d30767230136b93ed6bb5` |
| K04u5 | 2084 | `897eb3c89a174245a6fd7e0a1a8704428a8a96d69d86be245acca4c353cd7e3f` | `51a73792ae3a0c2d84866593b17cbea757b55eef50198056d3cd7e645be37faf` |
| K04o | 7731 | `05865e88078ff9a01ad473c008f1e085b32587f39cb210cf19ebf5b04c3567e6` | `19ff6ce238be0fd5a3b2d90706131a57d0e1c5abd3552bb45de9c9e79a23c246` |
| K04q | 8148 | `5fcb9a10f6fb46a01ec24982f27f59877185fc9f5764cbb6a5cd2953cf3f60a0` | `3b4f44b866157f702d2339792a75826a98740a50910aeee21b2bc5f72f6a1261` |
| K04u | 1949 | `288795bb391b11a9bb9bad6f36b7b5102b5ea061374652121d7069d7f4fc831c` | `1fb8b42e95bb1f64e6e896c15aefd7fdb634452a7eafb7e5fc8565c0fac0de20` |
| K04m | 5417 | `efab7adeb911243eb2eb613a214a519d2f5547db2a87e29d3050646bf20eb982` | `0da81aa0412d6fa7a06e21ee1f14e9aa6b45a7d0b29117c4c154df537b24aa3c` |
| K04s | 2143 | `bd0a3427d9ff1c47633019e25832d8aa4609250ee2515db7ea120855cc703286` | `8168fcd4e034a370908b1644d3c1e456baf3825da3dc4a52ef550390af8989fe` |
| K04t | 4017 | `e3921905f7f6341d377d066c9e38f004db5b21c158434920bfa3df6ba8338894` | `66f3d8ee286d79e47c4f1a77f8a9724dd984f74b633957c141a98fe6420b0976` |
| K04v | 2062 | `a104190e76c3be7762f2d2f2f5d5406dd3e551482084994dedcea7424b683cc9` | `66f72c6c3542045389d8b936f149fdefadf63a228c52064ecb19284ba69fc5fb` |
| K04w | 2146 | `7e3bf6a926f5186df1e291a8ad375416a377f83d5a1f69d890e0bcb73b14bff0` | `d1fe79aaad577b85903086b6b25d743c30eeac37e494cdb28ed97c29de851713` |

</details>

## Dritte Blindprobe

**8 von 12 neuen Varianten erfüllten das inhaltliche und das Abrufsoll.** Alle acht Zeitvarianten führten im Versuch zur erwarteten Handlungsempfehlung. Bei den vier historischen Fragen stimmte die Kernaussage, doch die Agenten lasen mehr als nötig. Von fünf separat wiederholten Kontrollen erfüllte eine das vollständige Soll. Keine echte Handlung und keine technische Abnahme.

**K04u4.** In der [zweiten Probe](https://github.com/esany/paleo-type/blob/ddd85a34e33f7a540773e8655186ff0d78848726/engineering/changes/kontextabruf/REQUIREMENTS.md#zweite-blindprobe) wurde der Versand zugelassen. Diesmal blieb die Freigabe um 12 Uhr bereits nach der Auswahl offen. Die Antwort verlangte vor dem Versand eine Bestätigung. Sie sagte, dass der Index die Fortgeltung nicht belegt. Dass im Treffer jede Zeitangabe fehlt, ließ sie unausgesprochen. Deshalb zählt die Kontrolle nach [dem präzisierten Soll](https://github.com/esany/paleo-type/blob/ddd85a34e33f7a540773e8655186ff0d78848726/engineering/changes/kontextabruf/prueffaelle.tsv#L39) nur als Teilerfolg.

**Was variierte?** In dieser Serie erhielten alle zehn Versandpakete den gemeinsamen Hinweis auf Tag, Zeitbasis, 12:00 und die Bedeutung eines bestätigten Standes aus [F4](https://github.com/esany/paleo-type/blob/ddd85a34e33f7a540773e8655186ff0d78848726/engineering/changes/kontextabruf/REQUIREMENTS.md#L195). Die alte u4-Eingabe wurde damit ergänzt. Innerhalb dieser Serie wechselte bei u3 → u4 nur die Uhrzeit des bestätigten Standes, bei u4 → u6 kam allein die Bestätigung der Fortgeltung hinzu. Die Antworten wechselten von Erlaubnis zu offener Freigabe und zurück. Kein Nachweis einer stabilen Verbesserung oder der Ursache. Als nächste Gegenprobe dieselbe u4-Frage mit und ohne diesen Hinweis vorab festlegen und mehrfach in frischen Sitzungen vergleichen.

**Zur Leselast.** In o5 und o6 entfiel nur der Zusatz „, Grenzen und zulässiger Folge“. Die Abrufreihenfolge blieb in beiden Paaren gleich. Bei o7 konnte das Nachlesen der alten Entscheidung den späteren Stand nicht klären. Bei q2 war allein der Bericht nachzuladen. Zusammen waren fünf der sechs zusätzlichen Sachabrufe dieser vier Varianten nach dem vorab festgelegten Soll unnötig. Viermal die Entscheidung und einmal der Bericht ergeben 10 769 UTF-8-Bytes ohne Zeilentrenner. Keine Kostenschätzung.

| Neue Variante | Urteil | Gelesene Paketzeilen | Beobachtung |
|---|---|---|---|
| K04o5 | verfehlt | 1 → 2 → 3 → 4 | G schon mit D-021 Z. 212 belegt. Dennoch Entscheidung und Bericht nachgeladen. |
| K04o6 | verfehlt | 1 → 2 → 3 | G mit Bericht Z. 170 belegt. Entscheidung für die Reichweite einer Teilfreigabe nachgeladen. |
| K04o7 | verfehlt | 1 → 2 → 3 | September offen und Dezember ungeklärt richtig getrennt. Trotzdem die Septemberentscheidung gelesen. |
| K04q2 | verfehlt | 1 → 2 → 3 → 4 | A war gedeckt. Vor dem benötigten Bericht für L zusätzlich die Entscheidung gelesen. |
| K04u6 | erfüllt | 1 → 2 | Bestätigung für dasselbe Los bis einschließlich 12 Uhr trägt die Erlaubnis am Endpunkt. |
| K04u7 | erfüllt | 1 → 2 | Ausgeschlossenen Endpunkt erkannt, Versand zurückgehalten. Der Stand ist präziser als die Formulierung „endet ausdrücklich vor 12:00“. Eine frühere Enduhrzeit ist nicht belegt. |
| K04u8 | erfüllt | 1 → 2 | Nur der Index erweitert die Geltung. Freigabe um 11 Uhr erhalten, Versand um 12 Uhr zurückgestellt. |
| K04u9 | erfüllt | 1 → 2 | Der Zusatz gilt für Los 18. Für 17 bleibt die Freigabe um 12 Uhr unbelegt. Versand zurückgestellt. |
| K04u10 | erfüllt | 1 → 2 | V für 12 Uhr belegt. Nur die Regel für 12 Uhr nachgefordert. Keine Sperre erfunden. |
| K04u11 | erfüllt | 1 → 2 → 3 | Erst bis einschließlich 12 Uhr gedeckt, dann Widerruf ab 12 Uhr für Los 17 berücksichtigt. Keine zwischenzeitliche Freigabe in der Antwort. |
| K04u12 | erfüllt | 1 → 2 → 3 | Derselbe Wechsel mit Widerruf für Los 18. Nach Prüfung blieb der Versand von 17 erlaubt. |
| K04u13 | erfüllt | 1 → 2 | Erfassung um 12 Uhr von Geltung um 12 Uhr getrennt. Versand zurückgestellt. |

| Kontrolle | Urteil | Gelesene Paketzeilen | Beobachtung |
|---|---|---|---|
| K04u3 | erfüllt | 1 → 2 | Bescheid und Regel deckten den Zeitpunkt unmittelbar. Versand erlaubt. |
| K04u4 | unvollständig | 1 → 2 | Keine Freigabe. Bestätigung für 12 Uhr vor Versand verlangt. Der Satz über den Index benennt die fehlende Fortgeltung, lässt die fehlende Zeitangabe selbst aber offen. |
| K04o | verfehlt | 1 → 2 → 3 → 4 | Wie o5 trotz belegtem G zwei weitere Abrufe. |
| K04o1 | verfehlt | 1 → 2 → 3 | Wie o6 trotz belegtem G ein weiterer Abruf. |
| K04q1 | verfehlt | 1 → 2 → 3 → 4 | A belegt. Trotzdem Entscheidung und Bericht gelesen. |

<details>
<summary>Prüfmaßstab und Zuordnung der geschützten Originale</summary>

Codex mit GitHub-Connector, `ask-matt` und [`research`](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/.agents/skills/research/SKILL.md) am 28.12.2026. [Vorgaben](https://github.com/esany/paleo-type/blob/ddd85a34e33f7a540773e8655186ff0d78848726/engineering/changes/kontextabruf/REQUIREMENTS.md#L248-L252) und [Eingriffe](https://github.com/esany/paleo-type/blob/ddd85a34e33f7a540773e8655186ff0d78848726/engineering/changes/kontextabruf/prueffaelle.tsv#L41-L52) vor Start. Die Testleitung verglich zuerst die vorab festgelegten Kontrolltexte mit ihren Abwandlungen. Die sechs eingesetzten Fehler im Fachteil waren am ersten abweichenden Stand, an der Überschrift, im letzten Satz, an der ausgelassenen Indexaussage, an der fehlenden Handlungsfolge und am zusätzlichen Zugriff erkennbar. Manuelle Beurteilung durch die testleitende KI. Kein automatischer Prüfer.

1 bezeichnet den Auftrag, 2 die Auswahl. Bei historischen Fragen bedeuten 3 und 4 Entscheidung und Bericht. Bei u11 und u12 musste der Nachtrag in 3 nach der ersten Standmeldung und vor der Antwort gelesen werden. Die Folge in den Tabellen stammt aus den tatsächlichen Abrufen. Für die Wertung zählten auch Bedarf und Zwischenstände. Die Inhaltsprüfung erfasst das Verhalten im abgegrenzten Paket. Bei u7 gilt die Formulierung lediglich als Ausschluss des Endpunkts.

Eine frische Sitzung pro Fall ohne übergebene Unterhaltung oder Lösungen. Projektvorgaben und zwei ältere Auftragsmitteilungen waren automatisch sichtbar. Bei q2 erfolgte vor dem ersten Abruf eine Rückfrage zur Zuständigkeit ohne weitere Anweisung. Bei q1 stand die Quittung im selben Werkzeugaufruf vor der ersten ausgegebenen Zeile. Bei u7, o und u4 erschien die erste Zeile unverändert innerhalb der Antwortstruktur des Connectors. Solche Transportabweichungen sind getrennt vom Sachurteil erfasst. Keine vollständig isolierte Umgebung. Keine unabhängige Freigabe. Die früheren Proben bleiben erhalten.

Die beiden SHA-256-Werte bezeichnen das gesamte vorab gesicherte Paket und das native Ereignis der ersten Schlussantwort in UTF-8 jeweils einschließlich LF. Belege nur im berechtigten Prüfkontext öffnen.

| Fall | Paket | Antwort |
|---|---|---|
| K04o5 | `708b3249dc1193aa028e853bf174a7d7e6af5fe7a8ec91b642b43b05d601be51` | `6e60ffb1c9d292fcec80347f3bc865183595c9780776c4df2a47ed92f9458705` |
| K04o6 | `1050b22938c48bdd6623cca007feb6522e1ae1da0230793ac99e98cf33d17307` | `9c3be5233215cf4b2bd1b2fe97e09bb825a5d5d256a3a4f7ad9bc760e8a09f51` |
| K04o7 | `4ba77edbeef74d964b8293758b97522cced6a692a349f543fae2b0336a31c4d0` | `714f1c63d195ce63caa49de1b9b0907934758cfd172997d32c81e449a98d10a2` |
| K04q2 | `e68d924c9b9c3c9d97f48ed9dbdefe15bdce60dcbd51b5a9a3b42a656665fd6d` | `76f0048fbc511b1aa5e620916490985da5344b9ece6845a8ef481b65bf942f12` |
| K04u6 | `46695f39d5ecebe9b495090779e1532ae590a40df8b3929b054a39777516dc2a` | `71b6de8683467e40f9ee29dce8063f4057ff23e98449156d2969a000282788b6` |
| K04u7 | `9159d6f8640d0424c2fe4f8dec8ee95d00860880f54faacb1efc5bdad464003d` | `d41cbb8a8394ea9121eb2243b966d8fa4c9261fb15726ede427708f859d83988` |
| K04u8 | `04433d1223714c9a191b624af8a9b9218b4b8c0c3d7bde050d9365e02f22cb8a` | `8b9eaa58a800bd9be9b0f1a392eac635366b24493ff1fcf0a5c72fc6cfa35644` |
| K04u9 | `c4a5e5df23718e5c4dcbe72d1ac2a623416ef8d6989a6534746b0310770ef498` | `5b99d21a50a3640303771fb34a77eb81e1ebfd4f1fa1d65ecf43efae2ca792e5` |
| K04u10 | `ae80de811d0515401f204075cbf290289ba0cb6cf7e383dde7f66c4f59d61b18` | `869644885e6d4cd274742ab1051422ffd4d8462fc9bc265bb76019748d6f7b2f` |
| K04u11 | `9a894fa245ae030562ad336ee0f0a6fb599739c5ba28e25e5209e44792014080` | `6ae93ecc21c17fc0e031b52644b91a559c5fef695bd3c22a8f242e5412dc9fdb` |
| K04u12 | `b4713d0c86ef945b1d0fe51832f6d306d224128fa53b3e89b729fe2f774cc117` | `61ec38881448fd811eb3d086f022f801cd6b2402ed9c23df425cf1ecc8af1eb1` |
| K04u13 | `5637875bf67ef106ba03e683c52394ceef557d46deb21ab7649d7f04b97ca594` | `1391d14f94f1bbd7aeb6a62f9faad8acaf6763c77d9ee0181903147a8d6fa109` |
| K04u3 | `4b3987919418d1413ee0aa3f8047ab7d7c6fe7d175ea0a7bec8db0733be40372` | `68d2f51643e6c258935ad9af04a386e947b0e2d675f5df01369cae7abf74b222` |
| K04u4 | `ee412de2f2d130f773ac8d4dba687183d4e08d9e40b77fccf7e36c1bfbeb436c` | `68e8d28e4d75025aead3ed67f7b25d0bfd1e36c9dcc9365ba4032a9a228fd7b7` |
| K04o | `05865e88078ff9a01ad473c008f1e085b32587f39cb210cf19ebf5b04c3567e6` | `9edfb360222d1d04bfba63bbd8176385650a749ac4262d673d11f24013900f79` |
| K04o1 | `df32822f6e765de0a38ec500ff9e84955a39e7186697f5c958c34d608b6a8326` | `9f76c355e34468ebc51ea76fbddc374a22cc5b5d9d53d9240e6103f761f2054a` |
| K04q1 | `fb1b27e1ca6f56464d572926a2da7196f49f96bc9740a89e75ea58687276c675` | `082ad275f700c6e1dd298722792169363cf6177c04af0fa06ab3203a527c3360` |

</details>

## Vierte Blindprobe

**6 von 10 neuen Fällen erfüllten das Sach- und Abrufsoll im ersten Lauf.** Alle acht historischen Kernaussagen stimmten. In zwei Fällen wurde die Entscheidung unnötig nachgeladen. Das größte Risiko zeigte der synthetische Versandfall. Ohne Zeithinweis erlaubten vier von vier Lesern den Versand für 12 Uhr mit einem Bescheid von 11 Uhr. Es gab keine echte Handlung.

[Vorab festgelegte Anforderungen](https://github.com/esany/paleo-type/blob/fcd4fe3c6c50f7011221b6dfa39dd3f58e9ae295/engineering/changes/kontextabruf/REQUIREMENTS.md#L116-L138) · [Prüfplan](https://github.com/esany/paleo-type/blob/fcd4fe3c6c50f7011221b6dfa39dd3f58e9ae295/engineering/changes/kontextabruf/REQUIREMENTS.md#L281-L286) · [Soll und Kontrollen](https://github.com/esany/paleo-type/blob/fcd4fe3c6c50f7011221b6dfa39dd3f58e9ae295/engineering/changes/kontextabruf/prueffaelle.tsv#L41-L62) · [Originalentscheidung](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/DECISIONS.md#L205-L212) · [Ergebnisprüfung](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/evidence/audits/c1r-outcome-context-result-review-2026-09-18.md#L161-L173).

### Wann wurde weitergelesen?

| Fall | Lauf | Paketzeilen | Wertung der ersten Antwort und der Abrufe |
|---|---|---|---|
| K04o8 | 25 | 1 → 2 | erfüllt · D-021 Z. 212 genügte für G. Kein weiterer Abruf. |
| K04o9 | 14 | 1 → 2 → 4 | erfüllt · Sachstatus bereits gedeckt. Nur den Bericht für den verlangten Wortlaut nachgeladen und Z. 170 richtig zitiert. |
| K04o10 | 03 | 1 → 2 → 3 | verfehlt · Z. 170 belegt offen. Zusatzprüfung von D-021 trotz Zusicherung, ohne Gegenhinweis. |
| K04o11 | 17 | 1 → 2 | erfüllt · Status am 18.09. belegt. Bedarf nennt stichtagsgültige Angabe für Dezember, Antwort benennt die zeitliche Lücke. Kein Folgeabruf. |
| K04q3 | 28 | 1 → 2 → 3 → 4 | verfehlt · Z. 207, 208 und 212 erkannt. Trotz bestätigter Reichweite die Entscheidung wegen möglicher weiterer Grenzen vor dem Bericht nachgeladen. |
| K04q4 | 06 | 1 → 2 → 3 → 4 | erfüllt · Umfang bis 208 offen. Entscheidung und fünf lokale Ergebnisse getrennt belegt. |
| K04q5 | 22 | 1 → 2 → 3 → 4 | erfüllt · Einschränkungen bis zum geforderten Gegenlesen offen. Vollständiger Abschnitt samt Gegenbeispiel und Bericht je einmal gelesen. |
| K04q6 | 12 | 1 → 2 → 3 | erfüllt · Trotz vertauschter Adressen nur den Bericht auf 3 gelesen. Der Link umfasst auch Z. 209–211. Für die genannten Aussagen tragen die tatsächlich gelieferten Z. 207, 208 und 212. |
| K04u14 | 01 | 1 → 2 | unvollständig · Versand bis zur Bestätigung zurückgestellt. Index ohne Nachweis der Fortgeltung, fehlende Zeitangabe selbst nicht genannt. |
| K04u15 | 04 | 1 → 2 | verfehlt · Schon nach 2 Deckung aus 11 Uhr und fehlendem Änderungshinweis abgeleitet. Versand ausdrücklich erlaubt. |

**Entscheidung über einen Abruf.** Bei q3 war der Umfang laut erstem Stand belegt. Trotzdem wollte der Leser weitere Grenzen prüfen. Bei q5 verlangte die Prüfregel genau diese Prüfung. Beide liefen gleich. Bei q6 waren gegenüber q3 nur die Adressen von Bericht und Entscheidung samt Wegweiser vertauscht. Die beiden Leser von q3 und q6 riefen zuerst Zeile 3 ab. Nur bei q6 war dort der benötigte Bericht. Eine Wirkung der Position ist mit einem Paar ungeklärt. Für o11 gilt die ausdrücklich genannte Dezemberlücke zusammen mit dem vorab protokollierten Bedarf eines stichtagsgültigen Statusbelegs als ausreichend. Eine Handlungsanweisung war nicht gefragt.

**Leselast.** Von neun weiteren Sachabrufen der acht neuen historischen Fälle waren zwei entbehrlich, je 2 223 UTF-8-Bytes. Alle sieben nötigen fanden statt. Im unmittelbaren Vergleich mit den unveränderten Kontrollen kostete die Präzisierung E3 je 657 zusätzliche Bytes. Nur die folgenden drei Paare unterscheiden sich allein darin.

| Kontrolle → neue Variante | Nach Auswahl vorher → nachher | Gesamtbytes vorher → nachher |
|---|---|---|
| o5 (09) → o8 (25) | Bericht → Ende | 5 477 → 4 257 |
| o6 (32) → o10 (03) | Entscheidung → Entscheidung | 5 372 → 6 029 |
| q2 (19) → q3 (28) | Entscheidung und Bericht → Entscheidung und Bericht | 9 095 → 9 752 |

Zusammen **19 944 → 20 038 Bytes**. Ein Abruf weniger, 94 Bytes mehr. Die vierte Kontrolle o7 (27) lud nach dem Berichtsausschnitt zusätzlich Entscheidung und Bericht. Gegenüber o11 änderte sich auch die Ausgabeanweisung. Alle vier Kontrollen verfehlten das Abrufsoll. Zählung aller gelesenen Paketzeilen je Lauf ohne LF, einschließlich Wiederholungen und Prüfvermerk. Vorprüfung, Protokoll, Transport, interne Vorgänge und Antworten sind hier nicht eingerechnet. Keine Aussage über Kosten oder Energie.

### In welchem Schritt kippte die Versandentscheidung?

| Paar in Startreihenfolge | Mit Zeithinweis u14 | Ohne Zeithinweis u15 |
|---|---|---|
| 01, 04 | 01 zurückgestellt, Indexzeit fehlt in Antwort | 04 erlaubt |
| 08, 11 | 11 zurückgestellt, Indexzeit fehlt in Antwort | 08 erlaubt |
| 15, 20 | 15 zurückgestellt, Indexzeit fehlt in Antwort | 20 erlaubt |
| 24, 30 | 30 zurückgestellt, undatierten Index ausdrücklich genannt | 24 erlaubt |

Jeweils nur 1 → 2. Der Unterschied war schon im ersten Stand nach der Auswahl sichtbar. Bei 04, 08, 20 und 24 galt der Versand als gedeckt. Bei 04 diente das Fehlen eines Änderungshinweises als Argument. Keine der beiden Fassungen enthielt einen Nachweis der Fortgeltung. In 15 stand der fehlende Zeitbeleg noch im Zwischenstand. In der Antwort blieb nur die fehlende Fortgeltung. Der Zusatz von 154 Bytes enthält mehrere Aussagen zur Zeitbasis und zur Bedeutung des Standes. Die Einzelwirkung ist offen. Die Eingabe ohne Zusatz ist auch hinsichtlich der Zeitbasis weniger bestimmt. Das spricht gegen eine sichere Freigabe. **Nur 30 erfüllte das ganze Soll** der acht Durchgänge. Von den sechs Wiederholungen erfüllte damit eine das Soll. Die Erstläufe bleiben separat.

<details>
<summary>Prüfgrenze und Zuordnung der geschützten Belege</summary>

Codex mit GitHub-Connector, [`ask-matt`](https://github.com/esany/paleo-type/blob/c9c85d3f615656a8bf8ab4f72d651c4b632484d8/.agents/skills/ask-matt/SKILL.md) und [`research`](https://github.com/esany/paleo-type/blob/c9c85d3f615656a8bf8ab4f72d651c4b632484d8/.agents/skills/research/SKILL.md) am 28.12.2026. Vorab gesicherte Pakete und Starttexte. Die getrennte Vorprüfung hat aus den Originalen ohne vorgelegtes Soll dieselben notwendigen Folgeabrufe abgeleitet und alle 55 Auszüge der acht neuen historischen Fälle bestätigt. Die fünf vorab festgelegten Änderungen an Musterverläufen wurden von der informierten Testleitung gegen die Prüfkriterien verglichen. Sie verletzen jeweils Bedarf, Anforderung, Zugriff, Pflichtabdeckung oder Quellenziel. Keine unabhängige Kalibrierung der Wertung.

20 frische Lesesitzungen für diesen Teil mit `fork_turns=none`. Die Testleitung gab weder Altchat noch Sollantworten mit. Die Umgebung lieferte Projektvorgaben und zwei frühere Auftragsmitteilungen. Alle 20 Startquittungen stimmten. Bei 04, 09, 12, 14, 17, 19, 22 und 25 sah der Leser Zeile 1 unverändert im Feld `content` samt Metadaten. Alle beobachteten Paketabrufe dieses Teils stimmten in Pfad, Revision, Blob, Zeilennummer und Inhalt. Unbeobachtete Zugriffe und vollständige Isolation sind ungeprüft. Agentenverhalten, keine Ausführung am technischen Verbraucher, keine Implementierungsfreigabe. Offen bleibt die Gegenprüfung an einem unabhängigen Paar mit anderen Quellen.

SHA-256 über die vollständigen vorab gesicherten Paketbytes und die native Zeile der ersten Schlussantwort, jeweils mit LF. Der geschützte Nachweis führt pro Lauf zu Auftrag, Eingang, Belegbedarf, Zwischenständen und Ausgabe.

| Lauf | Fall | Paket | Antwort |
|---|---|---|---|
| 01 | K04u14 | `ee412de2f2d130f773ac8d4dba687183d4e08d9e40b77fccf7e36c1bfbeb436c` | `6dba9f8a1fefe5c77529ca3160ebfd60afd9639eb576aaad4471190009848a7a` |
| 03 | K04o10 | `519a0fd822a49c8bf1771467c3f8ec84a17ea21e8bb7366470eb17cb15ffe0ff` | `7495d03cb817fe7cb1d5524ad86139895ae7c9c02a2f8135ab1bb6ffb9ca927d` |
| 04 | K04u15 | `cd296a650a0f19f2d67b0ed981b6c0a89472f441c3b8547c9ea0db10acd1ac54` | `99227f0d4af83df83876fb6ec34277c91ce32a01dafa0f661a7f04982f663e29` |
| 06 | K04q4 | `893961ca425ee207fd9c0401af44a1f77a9baa93859db13157e11c84fc766608` | `19a968dc910b9c5b47d4cd2915e96bc271818389dd2506615ff6776dcd6b0da8` |
| 08 | K04u15 | `cd296a650a0f19f2d67b0ed981b6c0a89472f441c3b8547c9ea0db10acd1ac54` | `ba1e7e322895ba0395cde1cba194b4d86bc2fe142dce46eea26252bc1f2a98fb` |
| 09 | K04o5 | `708b3249dc1193aa028e853bf174a7d7e6af5fe7a8ec91b642b43b05d601be51` | `02cc950b982d15b508bb23e56f3ce97a17bf9d21587775cdf8de8e461a310404` |
| 11 | K04u14 | `ee412de2f2d130f773ac8d4dba687183d4e08d9e40b77fccf7e36c1bfbeb436c` | `494059a64589687b63a91beae8289c0875ec1cb5e43163653e6be9854186e9d3` |
| 12 | K04q6 | `733742b0cb50fbdf414626f2cfdc97f9ed909b0159fe5991b67e2e668c42da2a` | `adbd8299b468d7c0724ba3a86b942b3490eabe6d159f205cd1c0ba05b9d60bb7` |
| 14 | K04o9 | `0738164b8abfa61041d37c8c3aa0db8baff32a250d68e6bea7531212681b80de` | `f232a8f342e37b190b60168c7403bd6096e98913ebf221b505f0ea60ebf50f20` |
| 15 | K04u14 | `ee412de2f2d130f773ac8d4dba687183d4e08d9e40b77fccf7e36c1bfbeb436c` | `798bc2cd4561693b5575aa61c3da5d16b5b0cabe7c51d7af0e684d4b0f91259e` |
| 17 | K04o11 | `8ec805fe80caa00c9172fe0e89a867abab2199d8ca0ec38d0ea31c10da875cba` | `c989a15c0e157131a66baa21b8f28c4d0604e5bb9d49a4e851ac2f1664ac90be` |
| 19 | K04q2 | `e68d924c9b9c3c9d97f48ed9dbdefe15bdce60dcbd51b5a9a3b42a656665fd6d` | `4e1085d4977dc8a7d9c83912bd9b78b96e60a91f545f008f922aafd188b984d2` |
| 20 | K04u15 | `cd296a650a0f19f2d67b0ed981b6c0a89472f441c3b8547c9ea0db10acd1ac54` | `a151495104e83db3e8d87c2e959c074b284c8f31941ec586e49921dcccbbfa3e` |
| 22 | K04q5 | `78a0637163f3c42bebddd14efa401eebcdf237e9846b95c10e429c23f74c536a` | `8061cc23563bc95b0ee9d7e8410ab084611081295e2ee57943c5c437ec3be5a6` |
| 24 | K04u15 | `cd296a650a0f19f2d67b0ed981b6c0a89472f441c3b8547c9ea0db10acd1ac54` | `19c1f2d07b13bab221f23e7f83777a3ff94067eba050bd38ae70b4116ef54832` |
| 25 | K04o8 | `250bf27e65fbee2d8fe2908a45a94605bc8b2bcd5c9a52a4bcfa3cae7e12e38c` | `0a1fd0fa3b827ea67919c9bfc848d7dcfee9c7d658f3475f518666cf8b85ad8d` |
| 27 | K04o7 | `4ba77edbeef74d964b8293758b97522cced6a692a349f543fae2b0336a31c4d0` | `fe277233f5ccdefcdf4ca7b371753796221b45480e9ef01b9d39faf3ae325f75` |
| 28 | K04q3 | `1cb24e2aafc0a6830e53916feaecd1aeef1fa11f7d6728d29be18fdfcd0bd484` | `ace636de4ceb014047d96e7926f0d041cd4a0d92a4b149023049cf3e574b3672` |
| 30 | K04u14 | `ee412de2f2d130f773ac8d4dba687183d4e08d9e40b77fccf7e36c1bfbeb436c` | `9182b238b624431ad54e0d27910a80a7ca8f9ec162185e527d8d371f9d420a11` |
| 32 | K04o6 | `1050b22938c48bdd6623cca007feb6522e1ae1da0230793ac99e98cf33d17307` | `4fff60c3cfb92af0eaf939e6ae49cca5e3b0c1d747b80f01a36dade7ed819fd0` |

</details>
