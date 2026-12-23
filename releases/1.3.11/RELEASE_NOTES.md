# StreamSelect Installer 1.3.11 – TMDb-Kompatibilität

## Fehler und Prüfung
Auf einer NVIDIA Shield (Kodi 21) lieferte TMDb Helper 6.22.9 bei der Seriennavigation wiederholt die Meldung "Item detail service did not become ready". Neustart und Neuaufbau des Metadaten-Caches lösten das Problem nicht. Nach einem Rückwechsel auf 6.17.9 wurden die vier Staffeln und die deutschsprachigen Folgen von Tulsa King angezeigt. Eine Wiedergabe einzelner Folgen wurde nicht durchgeführt.

## Änderung
- Neuinstallationen verwenden die bekannte kompatible TMDb-Basis 6.17.9; vollständige neuere Versionen werden unverändert gelassen.
- Eine bereits reparierte vollständige 6.17.9 wird nicht durch den Installer wieder überschrieben.
- Die explizite Wiederherstellungsfunktion im Installer bereitet das unveränderte Upstream-ZIP vor. Die Installation geschieht über Kodi selbst und erst nach Auswahl des Anwenders. Bei laufender Wiedergabe wird die Reparatur nicht angeboten.
- Nur bei tatsächlich betroffenem TMDb Helper dessen automatische Aktualisierung vorübergehend abschalten; keine globalen Update-Einstellungen ändern.
- Kein Löschen der Merkliste, der Benutzerdaten oder der Wiedergabepositionen; keine Änderungen an Skin, Video-Add-on oder Launcher.

## Herkunft und Tests
Originalquelle: https://github.com/jurialmunkey/repository.jurialmunkey/tree/20f13a1fee706091ddb1c64400b78aeab1731265/omega/zips/plugin.video.themoviedb.helper
SHA256 des unveränderten ZIP: b1023f7fc82b2d3c037758384fcd32ea6b906f2551be674859c0e1deb37f7989
Die Kopie aus dem Shield-Paketcache und der Originaldownload aus diesem GitHub-Commit stimmen bytegenau überein. GPL-3.0-or-later; die enthaltenen Lizenz- und Urheberangaben bleiben erhalten.
Acht automatisierte Tests der Installationsplanung, Sprachkonfiguration und ZIP-Prüfung bestanden. Die neue Menüfunktion und die native Installation wurden nicht vollständig auf der Shield getestet. Der Fehler im Upstream-Hintergrunddienst selbst wurde nicht behoben.
