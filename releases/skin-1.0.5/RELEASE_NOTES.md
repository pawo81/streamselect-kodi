# Skin 1.0.5 – Seriennavigation
## Änderung
Nur in beiden Home.xml-Layouts (16:9 / 21:9): Klick auf einen TMDb-Serieneintrag öffnet den aktuell vom Helfer gelieferten Pfad explizit ohne das optionale return-Argument. Andere Listen und lokale Bibliothek verwenden weiterhin ihren nativen Klickpfad. Kein TMDb-Downgrade, keine Änderung an TMDb Helper oder am Installer.
## Test auf Windows
Kodi 21.3 in isoliertem Portable-Profil; TMDb Helper 6.22.9. Sämtliche Dateien des Helper-Pakets stimmen nach dem Test bytegenau mit dem Ausgangspaket überein.
- Vor der Änderung reproduziert: nach Besuch eines anderen Videoordners und Rückkehr zur Startseite öffnete ein Serienklick erneut den bisherigen Ordner statt des ausgewählten Links.
- Nach Änderung: Film-Verzeichnis zuvor geöffnet (27 Einträge), Startseite -> Tulsa King -> fünf Einträge (vier Staffeln und Extras) -> Staffel 1 -> neun Folgen.
- Aus der Folgenliste zurück zur Startseite, andere Serie ("Nocturne") gewählt -> exakt der ausgewählte Serienpfad, zwei Staffeleinträge.
- Beide Layout-XMLs geparst, Paketvergleich bestätigt ausschließlich Änderungen der beiden Home.xml-Dateien und der Versionsangabe.
- Wiedergabe, 21:9-Livetest und erneuter Test auf Shield/LibreELEC stehen aus. Das auf der Shield beobachtete Problem mit dem TMDb-Detaildienst kann weiterhin unabhängig bestehen.
