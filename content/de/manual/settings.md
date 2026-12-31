---
title: Sprachen, Updates und Dateien
weight: 110
description: Die allgemeinen Einstellungen, und wo alles gespeichert ist.
---
`Ctrl+P` öffnet die Einstellungen. Links steht ein Baum mit Seiten, durch den Sie mit den Pfeiltasten gehen.

![Die Einstellungen](preferences)

## Sprachen {#languages}

Power Llama spricht Englisch, Französisch, Deutsch, Spanisch, Japanisch und vereinfachtes Chinesisch. Es nimmt die Sprache Ihres Systems. Das Programm lädt sie beim ersten Mal herunter und wenn Sie eine andere wählen. Danach aktualisiert es sie beim Start.

Um es in Ihre Sprache zu übersetzen, klicken Sie auf **Sprache hinzufügen...**. Das öffnet einen Ordner mit allen Texten, in `en.ftl`. Kopieren Sie diese Datei als `it.ftl` oder mit dem Code Ihrer Sprache, übersetzen Sie sie, und wählen Sie die Sprache in der Liste. Fehlende Texte bleiben auf Englisch.

Bitte teilen Sie Ihre Arbeit in [power-llama/i18n](https://github.com/power-llama/i18n), damit alle etwas davon haben.

## Updates {#updates}

Beim Start sucht der Begrüßungsbildschirm nach einer neuen Version, prüft sie, installiert sie und startet sie. **Programm automatisch aktualisieren** schaltet das aus, und **Nach Updates suchen...** sucht sofort.

Ab Version 1.0.0-beta1 installiert **Auch Testversionen erhalten (Betas und Release Candidates)** die nächste Version früher, zum Ausprobieren. Das ist standardmäßig ausgeschaltet. Ein Player, der schon eine Testversion ist, erhält immer die nächsten, bis zur endgültigen Version. Wenn es eine gibt, finden Sie sie auf der [Download-Seite](/download).

Unter macOS aktualisiert sich der Player erst, wenn er im Ordner „Programme“ liegt. Unter Windows muss er in einem Ordner liegen, in den Sie schreiben dürfen.

## Was er im Internet abfragt {#internet}

| Was | Woher |
| --- | --- |
| Updates, Sprachen und Plugins | GitHub. Die Anfragen sagen nichts über Sie |
| Radiosender, die Sie suchen | Radio Browser, nur mit dem Plugin und solange sein Fenster offen ist |
| Radiosender und Dateien, die Sie abspielen | ihr eigener Server |

Es gibt kein Konto, keine Werbung und keine Statistiken.

## Wo Ihre Dateien liegen {#files}

| System | Ordner |
| --- | --- |
| Linux | `~/.config/power-llama` für die Einstellungen, `~/.local/share/power-llama` für den Rest |
| Windows | `%APPDATA%\power-llama` |
| macOS | `~/Library/Application Support/power-llama` |

Darin liegen die Einstellungen, die Wiedergabeliste, die Lesezeichen (`bookmarks.m3u8`, das auch andere Player lesen können), die Skins, die Plugins und die Sprachen.

Unter Linux schreibt das AppImage außerdem drei Dateien in `~/.local/share`, um im Anwendungsmenü zu erscheinen:

- `applications/power-llama.desktop`
- `icons/hicolor/scalable/apps/power-llama.svg`
- `mime/packages/power-llama.xml`

Um Power Llama zu deinstallieren, löschen Sie das Programm sowie diese Dateien und Ordner.
