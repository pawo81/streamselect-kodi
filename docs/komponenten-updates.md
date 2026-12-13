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

## Geplant: Watched & Resume (Gesehen und Weiterschauen)

**Entscheidung:** Wir erweitern die eingebaute StreamSelect-Funktion. „Watched, Resume & Next“ wird weder eingebunden noch als Abhängigkeit installiert.

**Vorhandene Basis:** Das Video-Add-on speichert lokale Wiedergabepositionen bereits nach TMDb-/IMDb-ID sowie Staffel und Folge, nicht nach der Stream-Adresse. Diese Zuordnung und vorhandene Positionen bleiben erhalten. Als erster Schritt kommt ein eigener **Gesehen-Status** hinzu, getrennt von der gespeicherten Position. Danach prüfen wir, dass abgeschlossene Folgen zuverlässig aus „Weiterschauen“ verschwinden und benachbarte Folgen nicht verändert werden.

- Den vorhandenen Bereich **Weiterschauen** weiterentwickeln: Bei Abbruch oder Pause die letzte Position speichern und beim erneuten Öffnen **Fortsetzen** oder **Von vorn starten** anbieten.
- Abgeschlossene Filme und Folgen als **Gesehen** anzeigen. Den Status auch manuell setzen und zurücknehmen können. Abgeschlossene Titel gehören nicht mehr in „Weiterschauen“.
- Fortschritt an den Inhalt binden, nicht an den Anbieterlink: bei Filmen an die stabile Medien-ID, bei Serien zusätzlich an Staffel und Folge. Gleiche Titel, andere Sprachen oder ein Quellenwechsel dürfen nicht dazu führen, dass die falsche Folge fortgesetzt wird.
- Zuerst lokal je Kodi-Profil umsetzen und vorhandene Positionen erhalten. Geräteübergreifende Synchronisierung ist ein separater Schritt. Merkliste und Trakt-Anbindung bleiben unverändert.
- Abnahmetest: Eine Folge stoppen, Kodi neu starten, an derselben Stelle fortsetzen, zu Ende schauen und prüfen, dass sie als gesehen markiert ist. Die Nachbarfolge darf dabei unverändert bleiben. Die Änderung soll als Update der betroffenen Komponente ohne erneuten Installer-Lauf ankommen.
