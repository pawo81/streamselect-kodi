# StreamSelect 1.3.14 – Diagnose-Testversion (nicht für automatische Updates)

Diese separate Testversion basiert auf dem Video-Add-on 1.3.9 aus Installer 1.3.13 (main b0444e7). Sie dient der Diagnose wiederkehrender Aufruffehler. Der genaue Auslöser des ursprünglichen Fehlers ist noch nicht nachgewiesen.

- Fehlgeschlagene Aufrufe werden vor optionaler Diagnose/Dialog beendet.
- Fehlerklasse, HTTP-Status und Stackposition getrennt protokolliert.
- Nullzeichen in Logmeldungen werden sichtbar maskiert.
- Keine Änderung an Quellen, Suche, Resolver, Sicherheitsprüfung, Skin, Home Launcher oder Benutzerprofil.

Vier isolierte synthetische Regressionstests: alte Version 4/4 fehlgeschlagen, Kandidat 4/4 bestanden. ZIP-Prüfung: 182 Dateien, exakt drei geänderte Dateien (addon.xml, default.py und resources/lib/logger.py). SHA256: 7E86855D9EFC6B2687435579CB6E462F157F6ADA4B5925C7662501090ABF6200.

Keine echte Wiedergabe, kein vollständiger Kodi-Livetest, keine automatische Auslieferung. Vor stabiler Freigabe mit einem getrennten Kodi-Testprofil und autorisierten lokalen Medien prüfen. Die bestehende Installation sowie Repository-Index bleiben unverändert.
