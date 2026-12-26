# StreamSelect für Kodi

**Eine zentrale Oberfläche für Filme, Serien und die eigene Kodi-Mediathek.**

![StreamSelect – Startseite des Skins 1.0.2](assets/streamselect-preview.svg)

*Layoutvorschau auf Basis der originalen Skin-Dateien (Version 1.0.2), mit Original-Logo, Menü, Farben und Abmessungen. Die dynamischen Film- und Seriencover sind Platzhalter; kein Live-Screenshot aus Kodi.*

[Repository herunterladen](https://raw.githubusercontent.com/pawo81/streamselect-kodi/main/repository.streamselect-1.0.2.zip) · [Installation](#installation) · [Versionsübersicht](#aktuelle-versionen) · [Probleme melden](https://github.com/pawo81/streamselect-kodi/issues)

## Was ist StreamSelect?

StreamSelect verbindet einen eigenen Kodi-Skin mit einem Installer und einem Home Launcher. Die Oberfläche bündelt Filme, Serien, Suche und weitere Video-Add-ons. TMDb Helper unterstützt die Navigation und die Übergabe an den eingerichteten Player.

- Eigenständige Startseite mit Film- und Serienübersichten, Suche und Video-Add-ons.
- Zentraler Installer für Skin, Launcher, Player-Konfiguration und erforderliche Abhängigkeiten.
- PIN-Bereich der Oberfläche.
- Automatische Aktualisierungen über das StreamSelect Repository, wenn in Kodi aktiviert.
- Unterstützung für 16:9 und 21:9 laut Skin-Metadaten.

StreamSelect enthält keine Filme oder Serien. Verwende ausschließlich Inhalte und Quellen, für deren Nutzung du berechtigt bist.

## Aktuelle Versionen

Stand vom 26. Dezember 2026. Versionen laut [Repository-Index](addons.xml).

| Komponente | Version |
| --- | --- |
| StreamSelect Installer | **1.3.13** |
| StreamSelect Skin | **1.0.4** |
| Home Launcher | **0.2.12** |
| StreamSelect Repository | **1.0.2** |
| Kodi | **21 Omega oder neuer** (laut Add-on-Metadaten) |

### Änderungen im aktuellen Stand

- Home Launcher 0.2.12 öffnet die Kodi-Favoriten direkt über die Merkliste (keine Auswahl von TMDb- oder Trakt-Listen). Installer 1.3.13 enthält diese Launcher-Version auch für Neuinstallationen und fügt keine zusätzlichen Werkzeug-Verknüpfungen mehr zu den persönlichen Favoriten hinzu. Bestehende Favoriten bleiben erhalten.

- Installer 1.3.12 installiert und aktiviert das originale jurialmunkey-Repository (3.8) für TMDb Helper. Die bisherige Offline-Basis 6.20.7 bleibt erhalten. Bei einem bestehenden TMDb Helper unter **Add-ons → TMDb Helper → Versionen** die Version aus dem **jurialmunkey Alpha Repository** auswählen, um den Entwickler-Updatekanal zu verwenden. Kodis globale Update-Einstellungen bleiben unverändert.

- Installer 1.3.10 richtet das ResolveURL-Repository des Entwicklers beim Installieren oder Aktualisieren ein und bringt ResolveURL mindestens auf 5.1.215. Neuere installierte Versionen bleiben erhalten. Kodis Update-Einstellungen bleiben unverändert.

- Skin 1.0.4 ergänzt Dienste, TV und Radio, Profile, Dateimanager, Systeminformationen und Ereignisprotokoll. Die Menüs und der Diagnosebericht wurden mit Kodi 21.3 unter Windows geprüft.
- Skin 1.0.4 wird separat über das StreamSelect Repository angeboten. Der Installer enthält weiterhin Skin 1.0.3 und überschreibt einen vollständigen neueren Skin nicht.

- Das Hauptmenü enthält sieben Einträge. Einrichtung, Diagnose und Wartung stehen unter **Werkzeuge und Hilfe**.
- Der Skin zeigt Anleitung und Suchberichte wieder an. Die Windows-Browserfunktion erscheint nur unter Windows.
- Die Hostersuche protokolliert einzelne Verbindungsfehler wie Errno 23 ohne störende Dialoge.
- Der Installer enthält Skin und Home-Launcher und passt die Sprache von TMDb Helper an Kodi an.

Der Installer prüft im Kodi-Hauptmenü ohne laufende Wiedergabe stündlich, ob neuere mitgelieferte Versionen bereits installierter StreamSelect-Komponenten vorliegen. Diese Funktion lässt sich im Installer abschalten. Für den aktiven Skin den Installer öffnen, **StreamSelect installieren / aktualisieren** wählen und Kodi vollständig neu starten.

Die Menünavigation wurde mit Kodi 21.3 unter Windows geprüft. Tests auf Fire TV und Android stehen aus.

## Installation

1. [StreamSelect Repository 1.0.2 als ZIP herunterladen](https://raw.githubusercontent.com/pawo81/streamselect-kodi/main/repository.streamselect-1.0.2.zip).
2. In Kodi unter **Einstellungen → System → Add-ons** bei Bedarf die Installation aus unbekannten Quellen erlauben. Installiere nur vertrauenswürdige Pakete.
3. **Add-ons → Aus ZIP-Datei installieren** öffnen und das heruntergeladene Repository auswählen.
4. Über **Aus Repository installieren → StreamSelect Repository → Programm-Add-ons** den **StreamSelect Installer** installieren.
5. Den Installer öffnen und **StreamSelect installieren / aktualisieren** ausführen. Beim erforderlichen Skin-Wechsel kann Kodi eine Bestätigung verlangen. Falls ein Update nicht funktioniert, vorübergehend zu **Estuary** wechseln und den Vorgang wiederholen.
6. Kodi bei Bedarf neu starten und unter **Einstellungen → Benutzeroberfläche → Skin** den eigenständigen Skin **StreamSelect** auswählen.

### Sprache und Serienzuordnung

Für eine deutschsprachige Oberfläche sollte sowohl Kodi als auch TMDb Helper passend auf Deutsch eingestellt sein. Wenn Serien- oder Folgentitel unerwartet auf Englisch erscheinen, prüfe insbesondere die Spracheinstellungen von TMDb Helper. Bei falscher Wiedergabe einer Folge bitte die Wiedergabe abbrechen und das Problem mit Serienname, Staffel, Folge, Gerät und Add-on-Version melden.

### Optionale Video-Add-ons

Weitere Video-Add-ons können über das entsprechende Installationsmenü verwaltet werden. Verfügbarkeit und Kompatibilität hängen von den jeweiligen Drittanbietern ab. Diese Erweiterungen sind nicht Bestandteil des StreamSelect-Kerns.

## Aktualisierungen

Das langfristige Ziel sind [einzeln aktualisierbare Komponenten](docs/komponenten-updates.md), damit für normale Updates kein erneuter Installer-Lauf nötig ist.

Wenn automatische Aktualisierungen in Kodi aktiviert sind, werden aus dem Repository installierte Add-ons beim nächsten Update-Check aktualisiert. Alternativ lässt sich **Nach Aktualisierungen suchen** manuell ausführen.

Nach einer früheren manuellen ZIP-Installation bei Bedarf in den Add-on-Informationen unter **Versionen** die Version aus dem **StreamSelect Repository** auswählen.

Der bisherige Nimbus-basierte Skin **StreamSelect Home 0.2.6** bleibt als ältere Variante im Repository verfügbar. Für die aktuelle Oberfläche wird der eigenständige Skin **StreamSelect** verwendet.

## Hilfe und Feedback

Bei Problemen bitte über [GitHub Issues](https://github.com/pawo81/streamselect-kodi/issues) melden:

- Gerät und Betriebssystem, Kodi-Version
- Installer-, Skin- und Launcher-Version
- Schritte zum Reproduzieren und gegebenenfalls Fehlermeldung
- Bei Serienproblemen: Serienname, Staffel und Folge

Bitte keine Zugangsdaten, privaten URLs oder Tokens in Protokollen veröffentlichen.

## Hinweise

Dieses unabhängige Projekt ist kein offizielles Kodi- oder TMDb-Produkt. Die Lizenzangaben der einzelnen Komponenten und ihrer Abhängigkeiten sind in den jeweiligen Add-on-Metadaten zu finden.
