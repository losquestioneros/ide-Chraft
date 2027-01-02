# Seiten bauen

`angebote.py` enthält alle Angebote mit Anlass, Zielgruppe, Ablauf, Status und Kontakt, dazu die Texte auf der hängenden Tafel der Startseite.
`moebel.py` enthält Wegweiser, Faltblätter, Karteikasten, Kommode und Plattenständer, `ichkontakt.py` die Seiten «Über mich» und «Kontakt», `regal.py` das Atelier für Coaches: Kassetten, Hefte, Karteikasten, Nachklang und das leere Regalbrett.
`python3 bau.py` erzeugt daraus die aktuelle Fassung (Versionsnummer steht im Skript):

- `badi-v50.html`: Vorschau in einer Datei, Seiten hinter dem # (zum Beispiel `#workshops`)
- `badi-v50/`: die echten Seiten als Ordner, bereit für Adressen wie `/workshops`

Ältere Fassungen des Skripts stehen in der Versionsgeschichte.

Vor dem Aufschalten: `noindex` entfernen, offene Platzhalter füllen, Sitemap ergänzen.

Regale für Coaches: Nur was in `regal.py` `frei=True` trägt, ist offen. Im Entwurf öffnet die Anmeldung alles zum Ausprobieren. Vor dem Aufschalten müssen die geschützten Inhalte aus den Seiten heraus und vom Server kommen, sonst stehen sie im Quelltext.

Vorschau und echte Seiten immer beide prüfen: Was mit `nur("start", …)` markiert ist, darf auf keiner Detailseite der Vorschau sichtbar sein.
