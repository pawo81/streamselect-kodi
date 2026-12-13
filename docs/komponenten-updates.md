# StreamSelect: Komponenten einzeln aktualisieren

## Ziel

StreamSelect wird schrittweise in unabhängig aktualisierbare Kodi-Komponenten aufgeteilt. Ein normales Update soll nur die betroffene Komponente ersetzen. Nutzer sollen dafür weder das gesamte Paket neu installieren noch den Installer erneut ausführen müssen.

## Rollen

- **Installer:** Erstinstallation, notwendige Migrationen und bewusste Reparatur. Kein Pflichtschritt für Routine-Updates.
- **Skin und Home Launcher:** Oberfläche und Navigation getrennt versionieren. Eine reine Designkorrektur darf weder den Player noch seine Einstellungen anfassen.
- **Video-Add-on:** Wiedergabe, Suche und Serienlogik unabhängig vom Skin und Installer veröffentlichen können. Weitere Teile erst dann auslagern, wenn ihre Schnittstellen stabil sind und die Trennung Updates spürbar vereinfacht.
- **Drittanbieter-Abhängigkeiten:** Wenn möglich aus dem Repository des jeweiligen Entwicklers beziehen. Nur notwendige Mindestversionen festlegen und neuere installierte Versionen nicht herabstufen.

## Umsetzung in Etappen

1. Bestehende Komponenten zuerst nutzen. Jede einzeln aktualisierbare Komponente hat eine stabile Add-on-ID, eine eigene Version und einen Eintrag im zuständigen Kodi-Repository.
2. Bei neuen Änderungen zuerst prüfen, ob sie als Update einer einzelnen Komponente ausgeliefert werden können. Wo das heute nicht geht, die konkrete Kopplung beseitigen, statt einen größeren Umbau auf einmal zu starten.
3. Vor der Freigabe mit einer bestehenden Installation prüfen: Nur die betroffene Komponente wird aktualisiert; Einstellungen und Nutzerdaten bleiben erhalten; die unterstützten Nachbarkomponenten funktionieren weiter. Abhängigkeiten und nötige Mindestversionen dokumentieren, alte Pakete für eine mögliche Rückkehr behalten.

**Abnahmekriterium:** Ein Nutzer kann eine einzelne Korrektur über Kodis Add-on-Updates installieren, ohne den StreamSelect-Installer erneut zu starten. Das ist das Ziel für den Umbau, keine Aussage darüber, dass alle Komponenten heute schon so ausgeliefert werden.
