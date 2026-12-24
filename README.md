# Breakout

Ein Breakout-Spiel in Python mit der Bibliothek [Arcade](https://api.arcade.academy/). Teamprojekt zu dritt für das Modul AP1.

**Ziel des Spiels:** Mit dem Schläger den Ball im Spiel halten und alle Steine zerstören. Fällt der Ball unten heraus, kostet das ein Leben. Ihr startet mit 3 Leben.

## Installation

Voraussetzung ist Python 3.10 oder neuer.

```bash
git clone https://github.com/Baki98/BreakoutGame.git
cd BreakoutGame
```

Virtuelle Umgebung anlegen und aktivieren:

```bash
# Windows
py -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

Arcade installieren:

```bash
python -m pip install arcade
```

## Spiel starten

```bash
python main.py
```

## Steuerung

| Taste | Wirkung | Stand |
|---|---|---|
| Leertaste | Spiel starten | vorhanden |
| R | Neustart nach Game Over oder Sieg | vorhanden, aber erst nutzbar, wenn das Spiel enden kann |
| Pfeil links / A | Schläger nach links | Taste ist vorbereitet, Schläger fehlt |
| Pfeil rechts / D | Schläger nach rechts | Taste ist vorbereitet, Schläger fehlt |

## Dateien

| Datei | Inhalt | Stand |
|---|---|---|
| `main.py` | Fenster, Spielzustände, Tasten, Zusammenbau | Grundgerüst |
| `constants.py` | Fenstergröße, Titel, Anzahl der Leben | vorhanden |
| `player.py` | Schläger und Ball (Vorschlag) | leer |
| `level.py` | Steine und Punkteanzeige (Vorschlag) | leer |

## Spielzustände

`game_state` in `main.py` bestimmt, was gezeichnet und berechnet wird:

```text
START --Leertaste--> PLAYING --keine Leben mehr--> GAME_OVER --R--> PLAYING
                     PLAYING --alle Steine weg---> WIN -------R--> PLAYING
```

## Aufgaben

### Person 1 (Eric): Schläger und Ball

- [ ] Schläger bewegen und am Fensterrand stoppen
- [ ] Ball mit x- und y-Geschwindigkeit bewegen
- [ ] Ball links, rechts, oben und am Schläger abprallen lassen
- [ ] Ball unten verloren: ein Leben abziehen und Ball zurücksetzen

**Fertig, wenn** der Ball ohne Steine dauerhaft spielbar ist und jeder verlorene Ball genau ein Leben kostet.

### Person 2 (Lelas): Steine, Punkte und Anzeige

- [ ] Steine in Reihen und Spalten mit einer Schleife erzeugen und in einer `SpriteList` speichern
- [ ] Treffer erkennen, Stein entfernen und Punkte erhöhen
- [ ] Punkte und Leben oben im Fenster anzeigen

**Fertig, wenn** getroffene Steine verschwinden und die Anzeige immer stimmt.

### Person 3 (Baki): Spielstatus, Steuerung und Menüs

- [x] Texte für Start, Game Over und Sieg
- [x] Start mit Leertaste
- [x] Prüfung auf Niederlage (`lives <= 0`)
- [ ] Prüfung auf Sieg aktivieren, sobald es Steine gibt
- [ ] Neustart vervollständigen: auch Schläger, Ball und Steine neu aufbauen
- [ ] Teile von Person 1 und 2 in `main.py` einbauen
- [ ] Optional: Sounds, Steintypen, weitere Extras

**Fertig, wenn** man nach Niederlage und Sieg beliebig oft neu starten kann und jedes Mal mit 0 Punkten, 3 Leben und allen Steinen beginnt.

## Gemeinsame Namen

Diese Namen kommen in `main.py` schon vor, teils in Kommentaren. Bitte genau so verwenden oder Änderungen vorher absprechen.

| Name | Bedeutung | Zuständig |
|---|---|---|
| `self.paddle`, `Paddle()` | Schläger | Person 1 |
| `move_left()`, `move_right()`, `stop()` | Methoden des Schlägers | Person 1 |
| `self.ball`, `Ball()` | Ball | Person 1 |
| `self.lives` | verbleibende Leben | Person 1 zieht ab, Person 3 prüft |
| `self.brick_list`, `create_bricks()` | alle Steine | Person 2 |
| `self.score` | Punktestand | Person 2 erhöht, Person 3 setzt zurück |
| `draw_hud(score, lives)` | Anzeige oben | Person 2 |
| `self.game_state` | aktueller Spielzustand | Person 3 |

**Achtung beim Zeichnen:** In Arcade 3 haben einzelne Sprites kein eigenes `draw()`. Wenn Schläger und Ball Sprites sind, gehören sie zum Zeichnen in eine `SpriteList`. Die auskommentierten Zeilen `self.paddle.draw()` und `self.ball.draw()` in `main.py` müssen dann angepasst werden.

## Zusammenarbeit mit Git

**Einmalig:** Repository mit der URL klonen und in den Ordner wechseln.

```bash
git clone https://github.com/Baki98/BreakoutGame.git
cd BreakoutGame
```

**Danach jedes Mal, wenn ihr arbeitet:**

1. Im Ordner `BreakoutGame` den neuesten Stand holen: `git switch master`, dann `git pull`. Die URL braucht ihr dafür nicht mehr, Git hat sie sich beim Klonen gemerkt.
2. Eigenen Branch anlegen, zum Beispiel `git switch -c schlaeger-ball`.
3. Kleine Schritte committen und den Branch pushen.
4. Auf GitHub einen Pull Request öffnen. Eine andere Person startet das Spiel und prüft kurz.
5. Änderungen an `main.py` vorher mit Person 3 absprechen, weil dort alles zusammenläuft.

Der Ordner `.venv` gehört nicht ins Repository. Legt dafür eine Datei `.gitignore` mit der Zeile `.venv/` an.

## Gemeinsam testen

- [ ] Der Schläger bleibt an beiden Rändern im Fenster.
- [ ] Der Ball bleibt nirgends hängen.
- [ ] Nach drei verlorenen Bällen erscheint „GAME OVER“.
- [ ] Nach dem letzten Stein erscheint „GEWONNEN!“.
- [ ] R startet nach Niederlage und Sieg ein vollständig neues Spiel.
