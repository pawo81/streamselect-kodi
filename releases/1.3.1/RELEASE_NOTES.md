# StreamSelect 1.3.1 – Sicherer Serienmodus

**Stand:** 23. November 2026  
**Basis:** StreamSelect Installer 1.3.0  
**Status:** Lokaler Testbuild; noch nicht auf Kodi/Shield/LibreELEC live getestet.

## Problem

Beim Öffnen von NCIS S20E01 und S20E02 aus TMDB Helper startete StreamSelect fremde Filme (bei Folge 2: „Iron Man“). Die bisherigen neuen Anbieteradapter liefern Stream-/Hoster-URLs ohne einen unabhängig überprüfbaren Serien-/Staffel-/Folgen-Nachweis. Die technische Video-Probe prüft lediglich, ob ein Video ausgeliefert wird.

## Änderungen

1. **Episoden:** Standardmäßig wird die ältere hierarchische Suche genutzt. Vor dem Auflösen einer Videoquelle prüft sie exakten Serientitel und durchläuft explizit Staffel und Episodennummer. Neue Adapter bleiben vorläufig auf Film-Suche beschränkt. Es werden keine vermeintlich passenden Episoden nur anhand erreichbarer URLs akzeptiert.
2. **Strengere Serienidentität:** Die bloße Übereinstimmung einer externen TMDB-/IMDb-ID ersetzt bei Serien nicht den Titelvergleich. `NCIS` ist nicht `NCIS: Los Angeles`, `NCIS: Hawai‘i` oder ein Film.
3. **Film-Suche unverändert:** Passende externe IDs bleiben für Filme autoritativ; neue Anbieteradapter sind weiterhin aktiv.

**Einschränkung:** Die strengere Suche kann weniger Serienquellen finden, wenn Anbieter die Episodenstruktur nicht eindeutig liefern. Auch ein zu einer Episode gelisteter Hoster kann ein falsches Video bereitstellen; die tatsächlichen Bildinhalte werden nicht erkannt oder geprüft.

## Lokale Prüfungen

- ZIP-/SHA-256-Verifikation; Manifest geprüft.
- Sicheres Entpacken; Installationsplan mit 16 Basispaketen geprüft.
- NCIS / Fremdtitel / Spin-offs / abweichendes Jahr / abweichende TMDB-ID: Prüfungen bestanden.
- Suche nach Episoden nutzt den strengen Suchpfad; Film-Suche weiterhin neue Adapter: Prüfung bestanden.
- **Nicht geprüft:** Echte Anbieterantworten, episodischer Playback auf Hardware, tatsächliche Wiedergabe von NCIS S20E01 / S20E02.

## Installation

In Kodi: **Add-ons → Aus ZIP-Datei installieren**, dann unter **Programm-Add-ons → StreamSelect Installer → StreamSelect installieren / aktualisieren**. Kodi vollständig neu starten. Danach NCIS Staffel 20 Folge 1 und 2 testen. Unter **StreamSelect → Letzte Suche · Anbieterstatus** stehen angeforderte Episode und ausgewählter Anbieter.

## Rückfall

Falls zu wenige Episoden gefunden werden, kann der alte Installer 1.3.0 nicht einfach als Downgrade über den Installer verwendet werden. Stattdessen zuerst die Ursache anhand des Anbieterberichts prüfen und gezielt den betreffenden Adapter mit verlässlichen Episodenmetadaten verbessern.
