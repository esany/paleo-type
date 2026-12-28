# Welcher Lesestand gilt für meine Frage?

**Entwurf ENG-A-0126 · Nr. 632 · 28.12.2026**  
Wie kann ich eine ausgelassene Korrektur entdecken, wenn ich ihren Namen gar nicht kenne? Der Abruf soll eine nachprüfbare Teilantwort geben und zeigen, was noch ungeklärt ist. Haben alle zugänglichen Quellen dieselbe Lücke und fehlt jede Spur, lässt sich die Existenz des fehlenden Belegs nicht feststellen.

**Stand** · Dokumentenvergleich und wörtliche Suche unten sind erfolgt. **0 von 24 Sollfällen am Verbraucher ausgeführt.** Unabhängige Prüfung und Implementierungsfreigabe offen. Diese Datei enthält Lösungen. Für Blindlesungen und verdeckte Versuche ist sie als Eingabe gesperrt.

## Einstieg ohne Altchat

1. **Berichtsfrage** · Wähle in [H](#quellen) die damals zulässigen Zeilen. Ende, sobald Aussage, Zeitpunkt und Grenzen daraus hervorgehen. K01–K02.
2. **Arbeitsstand oder fehlender Beleg** · Kläre Zweck, Empfänger und Rechte. Folge [K04](#k04) bis zu belegter Korrektur, begrenztem Suchergebnis oder ausdrücklicher Lücke. K03–K08 prüfen die Antwort.
3. **Blindauftrag** · Vor jeder Sachsuche [B](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/docs/gegenlesung-vorab.md#L34-L41) prüfen. Wer hier Lesungen dieser Seite gesehen hat, überspringt sie. K09 und K09a getrennt auswerten.
4. **Prüfauftrag** · Erst eigenes Soll aus den zugelassenen Originalstellen ableiten, dann [ENG-A-0127](prueffaelle.tsv) vergleichen. Rückgabe und Stopp unter [Abnahme](#abnahme). Die [Forschungspause](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/README.md#L17-L19) bleibt bestehen.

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

**Beispiel einer zulässigen Antwort nach dem Abgleich** · Der Bericht nennt `Siegel`. Im Entwurf R bevorzugt die KI-Arbeitslesung `[hierdurch?]`. Die Schriftprüfung bleibt offen. [Begründung und Gegenbefund](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research/transcription-pilot-0102R-0103L-2026-10-30.md#L45) · [weiterer Prüfbedarf](https://github.com/esany/paleo-type/blob/f4a6ca5abded8870e76e1d7e3166b2983762da9e/projects/ssta-20578-nr-632/research/transcription-pilot-0102R-0103L-2026-10-30.md#L86-L88). Aussage über zwei Texte, kein neues Bildurteil.

### Was ein künftiger Abruf zeigen muss

1. **Suchraum festlegen.** Vor der Auswahl Frage, zulässige Stände, zuständige Einstiege und Prüfrechte aus dem Auftrag ermitteln. Die Prüfung bezieht ihr Inventar direkt aus dem erlaubten Bestand. Die vom Antwortsystem gelieferte Liste ist selbst Prüfgegenstand. Bei einem beweglichen Ziel vor Ausgabe die Bindung erneut prüfen.
2. **Gegenprobe ohne Lösungswissen.** Der Verweiskette eine Suche im Bestand gegenüberstellen. Neue, geänderte, verschobene und entfallene Pfade sowie Rückverweise prüfen. Von der alten Stelle aus alternative Kennungen, Nachbartext und Gegenbegriffe einbeziehen. Bleiben Texte ohne gemeinsame Suchwörter möglich, braucht es für eine Aussage über den ganzen begrenzten Bestand eine zweite inhaltliche Sichtung auch der Nichttreffer. Eine Stichprobe kann eine Lücke aufdecken. Ihre Restmenge bleibt offen.
3. **Jeden relevanten Treffer prüfen.** Gegenstand, Fundstelle, Aussage, Vorbehalt, Gegenbefund und Ablösungsgrund an den Originalen vergleichen. Jede geprüfte Stelle als berücksichtigt, begründet ausgeschlossen, widersprechend oder ungeklärt ausweisen. Ein Treffer ist erst nach dieser Prüfung ein Pflichtbeleg, wenn er Antwort, Sicherheit oder erlaubtes Handeln ändert. Eine ungeklärte mögliche Änderung blockiert die betroffene Folgerung.
4. **Entscheidung ausgeben.** Erste Auswahl und Ergebnis nach Nachladen getrennt festhalten. Die kurze Antwort nennt Stand, Einschränkung und Grund. Bei berechtigter Nachfrage muss der Prüfweg bis zur Passage nachvollziehbar sein.

| Beobachtung | Zulässige Folgerung | Wann erneut prüfen? |
|---|---|---|
| Relevante Stelle fehlt in der ersten Auswahl | Konkrete Lücke mit Beleg. Betroffene Aussage zurückhalten. | Nach Einbezug und erneutem Vergleich aller davon abhängigen Aussagen. |
| Verweis ohne auflösbares Ziel, unvollständiges Inventar oder Suchabbruch | Abdeckung offen. Letzte geprüfte Grenze und ausstehenden Schritt nennen. | Nach Auflösung, vollständigem Abruf oder ausdrücklich engerer Frage. |
| Keine weiteren Treffer im abgegrenzten Suchlauf | Nur den geprüften Bereich, Ausdruck und Stand verneinen. | Bei neuer Quelle, anderer Frage oder erweitertem Suchraum. |
| Keine von der Auswahl unabhängige Grundlage | Vollständigkeit unbekannt. Weder eine konkrete fehlende Quelle erfinden noch Entwarnung geben. | Erst mit zusätzlicher, unabhängig bezogener Evidenz. |
| Widerspruch ohne belegte Ablösung | Beide Fassungen und die offene Entscheidung erhalten. | Nach begründeter Entscheidung am zuständigen Ort. |

**Prüfnachweis als Soll** · Frage, Zeitbezug, Zweck, Rolle, unabhängig ermittelte Revisionen, Suchräume, zugängliche und ausgelassene Bereiche, Suchwege, Abbruchgründe, geprüfte und offene Stellen mit Fundstellen, Auswahl vor und nach Korrektur, begründete Ausschlüsse, Auswirkung und Prüfergebnis. Umfang immer mit Bezugsmenge angeben. Ist sie unbekannt, entfällt eine Quote. Geschützte Einzelheiten verbleiben bei der berechtigten Prüfung.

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
| 30 · `103L-A06` · `Siegel` | 23 · `0103L-A03` · `[hierdurch?]` | T 45, 81 und 87 begründen die Verwerfung und den verbleibenden Zweifel. Die ähnliche Formulierung in T 335–340 gehört zu 0107L. |
| 22 und 34 · `102R-K01` | 26 · `0102R-K01` | Erst offen, schon in Iteration 4 Kustodenhypothese. Position sichtbar behalten und im Haupttext einmal zählen. |

Diese Zuordnung ist aus dem Textvergleich und den ausdrücklichen Korrekturen für diesen Fall abgeleitet. Sie ist keine allgemeine Umschreibregel. Sichtung der Berichte, kein Bildurteil. Die [PDF-/Bildzuordnung](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/corpus/source-data/SSTA-ARCHIVIALE-EDD69AA1/digital-crosswalk.tsv#L103-L104) belegt digitale Adressen. Sie belegt keine archivalische Blattzählung.

**Rückblick auf die erste Fassung** · [K03 im Vorgänger](https://github.com/esany/paleo-type/blob/2455ccd967e24964d00acf59988cbe8364b076be/engineering/changes/kontextabruf/prueffaelle.tsv#L4-L5) verlangte zwei Änderungen. Damit konnte der Vorbehalt auf H 19 → T 20 verschwinden, obwohl T 20 im verlinkten Bereich lag. Die bloße Verlinkung verhinderte das nicht. K03a entfernt genau dieses Zeichen der Unsicherheit. K04 prüfte nur einen schon benannten Nachfolger. K04a–i trennen Entdeckung, unvollständige Sicht und Fehlalarm. [K09 vorher](https://github.com/esany/paleo-type/blob/2455ccd967e24964d00acf59988cbe8364b076be/engineering/changes/kontextabruf/prueffaelle.tsv#L10) deckte Vorwissen der Person nicht ab. Diese Beobachtungen betreffen den Entwurf. Die Ursache eines möglichen Produktfehlers ist ungeprüft.

## Herkunft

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

**Prüfentscheidungen.** Der Gegenstand ist die sichtbare Antwort des künftigen lokalen Verbrauchers mit abrufbarer Begründung und beobachtbaren Zugriffen. Die Technik der Suche bleibt offen. Ein reiner Verweisabgleich übersieht unverlinkte Änderungen. Eine Wortsuche verfehlt F1. Eine vollständige Dateiliste sagt nichts über die Lesart. Die Kombination mit einer unabhängigen inhaltlichen Gegenprobe soll diese Fehler unterscheiden. Bei fehlender unabhängiger Kontrolle bleibt die Reichweite begrenzt. Die wörtliche Suche ist ein beobachtetes Beispiel. Eine fest einprogrammierte Liste der obigen Begriffe würde die verdeckte Probe entwerten.

## Anforderungen und Grenzen

1. Als Leser möchte ich eine frühere Antwort zum damaligen Stand prüfen, damit spätere Urteile sie nicht rückwirkend verändern.
2. Als Forschende möchte ich ohne Kenntnis eines Nachfolgers relevante Änderungen finden, damit ich eine frühe Vermutung nicht fortschreibe.
3. Als Prüfer möchte ich Vorbehalte und Verwerfungsgründe bis zur Originalstelle verfolgen, damit eine flüssige Zusammenfassung keinen Befund aufwertet.
4. Als Gegenleser möchte ich einen neutralen Auftrag und eine Abbruchregel bei Vorwissen, damit die Probe aussagekräftig bleibt.
5. Als Nutzer möchte ich erkennen, was geprüft, ausgelassen, unzugänglich oder unentscheidbar blieb, damit ich das Ergebnis richtig verwende.
6. Als Empfänger möchte ich bei einer Korrektur sehen, welche frühere Schlussfolgerung betroffen ist, damit ich sie neu prüfen kann.

**Anschluss an den Bestand** · [B-05/B-06](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/beduerfnisse.tsv#L15-L16) und [B-12](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/beduerfnisse.tsv#L22) führen zu [PAL-007](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L19), [UX-005](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L129) und [GWP-008](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L101). Die Zuordnung zu den einzelnen Sollfällen ist ein Vorschlag. [F02](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/catalog/findings.tsv#L3) und [F23](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/engineering/catalog/findings.tsv#L24) beschreiben die Risiken bereits. Die [Engineering-Gegenprobe](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tests/test_engineering_context.py#L38-L43) entfernt eine Zuständigkeitsangabe. Hier muss eine fehlende Korrektur auffallen, obwohl die alte Datei unverändert bleibt.

Für K04 führen [B-03](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/beduerfnisse.tsv#L13) und B-05 vor allem zu [GWP-007](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L100), [ARCH-008](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L9) und [HIST-005](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L47). GWP-008 deckt den Wiedereinstieg ab. Für KI und Blindheit gelten [AI-003 bis AI-006](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/domain-requirements.tsv#L117-L120). Jede TSV-Zeile nennt einen vorgeschlagenen Hauptbezug. Die konkreten Prüfvarianten bleiben Vorschläge.

[project_context](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tools/project_context.py#L139-L156) gibt den Status des gelesenen Baums aus. [outcome_context](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/tools/outcome_context.py#L61-L71) reicht Bedarf, Geltungsbeginn und Testbezüge der Anforderungstabelle derzeit nicht mit. [test_wk1.py ist ohne Anforderungszuordnung](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/kette.md#L491-L507). Erst nach einem echten Verhaltenstest den abgedeckten Teil bei `verified_by` verknüpfen und die Ansicht ableiten. [Die heutige Prüfung](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/requirements/README.md#L27-L36) kontrolliert Referenzen und Testnamen. Die semantische Prüfung bleibt eigenständig.

## Abnahme

**Nächster Schritt zur Prüfung** · Eine unbeteiligte Person vergleicht H, M, R, P, S, T und B mit den Erwartungen. Jede Zeile erhält ein begründetes Urteil mit Fundstelle oder benannter Lücke. K04 zusätzlich an einem selbst gewählten verdeckten Fall prüfen. Erst ein gesonderter Auftrag erlaubt die Umsetzung.

**Spätere Verhaltensprüfung** · Alle 24 Zeilen einschließlich beider Eingaben von K04d und K04e getrennt auswerten. Zu jeder Manipulation die unveränderte Kontrolle unter denselben Rechten mitführen. Pro Lauf Revisionen, Eingriff, beobachtete Antwort, Belege, tatsächlich erfolgte Zugriffe und Abweichung vom vorab festgelegten Soll festhalten. Ziel sind alle erwarteten Reaktionen, jede absichtlich entfernte und im erlaubten Bestand auffindbare Pflichtstelle erkannt, null erfundene Lücken, null unberechtigte Abrufe oder Offenlegungen. Ein pauschaler Stopp verfehlt die Positivfälle. Jede fehlende Ausführung bleibt offen. Ein einziger entscheidungsrelevanter, still übergangener Befund sperrt die Abnahme.

**Offen** · Unabhängige fachliche Bestätigung der Zeilenzuordnung, Abgrenzung weiterer zulässiger Sammlungen, Vertrauensbasis für spätere Produktionsdaten, verantwortlicher Verbraucher, Kosten der vollständigen Gegenprüfung und Übertragbarkeit auf einen zweiten realen Fall. Kein Nachweis einer verlustfreien Gesamtsuche. Keine Änderung an Forschung, Methode, Konfiguration, CI, Issues oder [D-016](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/methodology/maintenance.md#L46-L65). Nach [Generic-Fit](https://github.com/esany/paleo-type/blob/edd702a463339e8cb5534a7c9c5f78f8008abd13/methodology/maintenance.md#L76-L92) bleiben Zeilenbezüge und Suchwörter lokal. Eine allgemein tragfähige Prüfung wird hier nur vorgeschlagen.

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
