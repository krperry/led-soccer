# LED Soccer

Mattel's little Soccer handheld of 1978, made again for blind and sighted
players. You can play it entirely by ear. Sighted players get a field made of
lights. Both play the same game by the same rules.

Five blockers and a goalkeeper guard the goal. Keep moving, wait for an
opening, and kick before it closes.

Play starts the original. To play the newer games, set Game type in the main
menu to extended.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-soccer/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it.

To run from the source code instead, install [uv](https://docs.astral.sh/uv/)
and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Help, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

1. Choose Play. Visitor starts in the right corner of row 1, and Home in the
   left one. One person can play for both teams, or two people take turns.
2. Press an arrow to start. Each press is one step.
3. When you hear two quick bells, nobody is in the way. Press the Space bar to
   kick.
4. After a short beep the ball comes back to you, a row at a time. Get in its
   way to win it back.

The rules:

- The field has 5 columns and 4 rows. The goal is behind the middle of row 4.
- A kick flies straight or diagonally. It goes in from the 12 places below, if
  nobody is in its way. From another place it goes wide.
- The blockers never take the ball. Two of them wander at the sides. The other
  three try to stand midway between you and the goal.
- The goalkeeper moves twice as fast. If he touches you or the ball, the other
  team gets it.
- An attack may last 10 minutes of the clock, which is about 53 seconds. After
  a goal the same team goes on from its corner.
- There are two halves. The clock counts 45 minutes in 4 real ones. Visitor
  opens the first half, and Home the second.

The places to kick from are marked X. Your step has a second, higher note
there.

    row 4   . X X X .
    row 3   X X X X X
    row 2   X . X . X
    row 1   . . X . .

| Key | What it does |
|---|---|
| Arrows | One step for each press |
| Space bar | Kick |
| S | Score. Down Arrow also tells it before you start, as on the original. |
| T | Minutes left for this attack |
| C | Half and game clock |
| D | Where the goalkeeper and the blockers are |
| W | Where you are, and whether the way is clear |
| B | Where the loose ball or the goal is |
| G | Everything about the game |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

## Choose a game

The main menu has these lines, in this order:

1. **Play** starts the chosen game at once.
2. **Game type** is original or extended. Original is the game of the
   handheld. Extended has the newer games.
3. **Extended game** chooses one of the newer games. This line is there only
   when Game type is extended.
4. **Options** has the options of that type.
5. **High scores**, **Settings** and **Help** come last.

The game remembers what you chose, also the next time you start it.

## Options of the original

- **Speed:** half speed, 1, 2 or super fast. Speeds 1 and 2 are those of the
  original.
- **Blockers:** 5, or fewer
- **Goalkeeper:** on or off
- **Length of a half:** 2, 4 or 8 real minutes

Only games with the original's rules at speed 1 or 2 count for its high
scores.

To hear only the sounds of 1978, turn off Sounds for blind players in
Settings.

[RESEARCH.md](RESEARCH.md) says how the original was studied and what is not
known.

## How to play the extended games

1. Press the Space bar to start your attack. The game says whether you attack
   to the right or to the left.
2. Move with the arrow keys, around the defenders.
3. Hold the Space bar to shoot. Choose a part of the goal with Up or Down
   Arrow, and let go on the note with a bell in it, or on the marked light.
4. When the computer attacks, you are the goalkeeper. Move with Up and Down
   Arrow to where the ball will go.

## Keys of the extended games

| Key | What it does |
|---|---|
| Arrows | Move. Hold one to keep moving. |
| Space bar | Start. Hold it to shoot, and let go to kick. Tap it to push the ball ahead. |
| Up and Down Arrow, while you hold Space | Aim higher or lower |
| X | Aim at the next part of the goal |
| F | Take a loose ball beside you |
| S | Score |
| T | Half, time left, and seconds left for this attack |
| G | The goal, the goalkeeper and your aim, with the sound of the goal |
| D | Where the defenders are |
| W | Where you and the ball are |
| K | Numbers of this game |
| Backspace, or Grave (`) | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game.

## Rules of the extended games

- The pitch has 11 columns and 7 rows. Row 1 is at the bottom. The goals are
  past the ends, in rows 3, 4 and 5: the low, middle and high part.
- Two halves of 3 minutes. The clock runs only during attacks. The sides
  change ends at half time.
- The sides attack in turn, for at most 30 seconds. The last 5 tick. You start
  in the center circle after a goal and at the start of a half, and else in
  your own half.
- A goal is worth 1. A shot that is on its way when the time ends still
  counts.

### Shooting

- The meter has 10 lights. Harder shots are faster. Light 8 is the hardest
  that stays under the bar. With 9 or 10 the ball goes over the goal.
- A weak shot goes only so far: about one and a half squares for each light.
  Then the ball lies free.
- The ball flies in a straight line to the part you aim at. If a defender
  stands on the line, the shot is blocked.
- The goalkeeper follows you, but sometimes wanders. After the kick it needs a
  moment to react, then moves one part at a time. If it gets to the right part
  first, it saves.
- There is no luck in any kick. The same kick with everyone in the same place
  always ends the same way.

### Defenders

- A defender beside you warns, then takes the ball. Step away in time and it
  stumbles for a moment.
- Tap the Space bar to push the ball 3 squares, the way you last moved.
  Without the ball you run faster. Run onto the ball to have it again, or
  press F beside it.
- A defender who gets to a loose ball takes it.
- A ball that you push over a line is lost. A blocked shot that goes over a
  line is your kick-in from there.
- Within 2 squares of the goal line, the goalkeeper comes out: four chirps,
  and half a second later it takes the ball, unless you shoot or get away.
  From 3 squares away you have time.

| Difficulty | A defender steps every | Warning before a tackle | The goalkeeper reacts in |
|---|---|---|---|
| Easy | 0.8 seconds | 0.65 seconds | 0.45 seconds |
| Standard | 0.6 seconds | 0.5 seconds | 0.36 seconds |
| Challenging | 0.45 seconds | 0.38 seconds | 0.26 seconds |

### Keeping goal

You hear when the computer is about to shoot, but not where. The kick tells
the part of the goal. Then you have about half a second. Start in the middle:
from there, each part is one step away.

### Penalties

A tied game goes to penalties, unless you choose otherwise. Each side has five
kicks from 3 squares away, and then one more each until one side is ahead. In
a penalty the arrows only aim.

## The extended games

Set Game type to extended, and choose one under Extended game.

- **Play the computer:** you are Home, against two defenders. When the
  computer attacks, you keep goal. Settings can have its attacks played in a
  moment instead.
- **Easy game:** the same, easy.
- **Challenge the computer:** three quick defenders and a quick goalkeeper.
- **Two players:** two people take turns to attack at the keyboard. The
  computer's defenders and goalkeeper play for the other side. Both sides'
  first attacks meet the same defense, and so on, so it is fair.
- **Penalty shootout:** only penalties, against the computer.
- **Custom game:** choose the difficulty, players, defenders, length, and what
  happens in a tie.
- **Practice:** penalties, an empty pitch, one defender standing still, moving
  defenders, and keeping goal. There are no clocks. Moving defenders use the
  difficulty in Options.

## Options of the extended games

The Custom game uses these. Moving defenders, in Practice, uses the Difficulty
too. The other games have settings of their own.

- **Difficulty:** easy; standard; challenging. At first standard.
- **Players:** you and the computer; two players. At first you and the
  computer.
- **Defenders:** 1, 2 or 3. At first 2.
- **Minutes in a half:** 1; 2; 3; 5; penalties only. At first 3.
- **Tied games:** penalties; end in a tie. At first penalties.
- **The computer's attacks:** you keep goal; quick. At first you keep goal.
- **Practice:** Penalties; Empty pitch; One defender standing still; Moving
  defenders; Keep goal; Practice guide.

## Game controller

You can play with a game controller, but you never need one. Turn on Game
controllers in Settings, and it works as soon as you connect it. The names are
those of an Xbox controller. On a PlayStation controller, A is Cross, B is
Circle, X is Square and Y is Triangle.

### The original game

| Control | What it does |
| --- | --- |
| Directional pad or left stick | One step for each press. |
| A | Kick. |
| B | Where the loose ball or the goal is. |
| X | Where you are, and whether the way is clear. |
| Y | Where the goalkeeper and the blockers are. |
| Left bumper | Minutes left for this attack. |
| Right bumper | Score. Down also tells it before you start, as on the original. |
| Left trigger | Half and game clock. |
| Right trigger | Everything about the game. |

### The extended games

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Move. Hold one to keep moving. |
| Directional pad or left stick, up and down, while you hold A | Aim higher or lower. |
| A | Start. Hold it to shoot, and let go to kick. Tap it to push the ball ahead. |
| B | Take a loose ball beside you. |
| X | Aim at the next part of the goal. |
| Y | The goal, the goalkeeper and your aim, with the sound of the goal. |
| Left bumper | Where the defenders are. |
| Right bumper | Where you and the ball are. |
| Left trigger | Half, time left, and seconds left for this attack. |
| Right trigger | Score. |
| Right stick, up and down | Choose one of these, and press the stick to do it: Numbers of this game. |

### In every game

| Control | What it does |
| --- | --- |
| Start | Stop the game and open the game menu, or go on. |
| Back | What to do now. Press it again for the full help page. |
| Press the left stick | The last message again. |

### In the menus

| Control | What it does |
| --- | --- |
| Directional pad or left stick | Up and down choose a line. Hold it to go on. Left goes back. |
| A | Choose the line. |
| B | Go back. |
| X | The last message again. |
| Left and right bumper | The first and the last line. |
| Back | Help. |

The controller vibrates with what happens in the game, if it can. Controller
vibration, in Settings, turns that on or off.

## Updates and problem reports

If you installed this game by itself, it can look for a new version. Choose
Check for updates in the main menu. If there is one, you hear its number, and
you decide whether to install it. Your scores and settings stay. The game
looks by itself only if you turn on Look for updates at the start, in
Settings. Then it asks GitHub, where the game is published, and tells it
nothing about you.

If the game stops with an error or does not answer any more, it writes a
report. The next time you open the game, it asks what to do with it. You can
also choose Send a problem report in the Help menu. You can read the report,
save a copy, write an email with it, or delete it. Nothing is ever sent until
you send the email yourself.

The report tells what went wrong in the game, and the versions of the game, of
Windows and of your screen reader. Your name, your files and other personal
information are not in it. Open the log folder shows where the reports are.
Only the last five are kept.

If you play this game in LED Games, the lines for updates and reports are in
the Settings of LED Games instead. Game controllers, Controller vibration,
Sounds for blind players and the Opening announcement follow the Settings of
LED Games there, until you change one of them in this game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Soccer`.

- Sounds for blind players: on or off. When off, a game has only the game
  sounds and no speech.
- Game sounds: on or off. These are all the other sounds in a game. When off,
  the sounds for blind players and the opening announcement do not change.
- Announcements: full, short or off
- Speakers: stereo or mono. Mono replaces left and right with ticks that you
  can count.
- The computer's attacks: you keep goal, or quick, where you only hear how it
  ended
- Sound delay: makes up for wireless headphones when you shoot
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works, but is never needed. Leaving the window stops
the game. When you go on, three ticks count you in.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them:

    uv run make_announcement.py

That uses Windows speech. To use a better voice, record the words and the last
line as two 16-bit WAV files:

    uv run make_announcement.py --voice words.wav --call shout.wav

The other sounds in it are made by `sounds.py`. There is no music. If the file
is missing, the game's own speech welcomes you.

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDSoccerSetup-<version>.exe` with Inno Setup 6. The installer
needs no administrator password, and players do not need Python. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

This runs the tests, builds the installer, and publishes it on GitHub with the
changelog's part as the notes. You need the [GitHub command
line](https://cli.github.com/).

## Files

- `classic.py`: the rules of the original, with no sound, picture or keys
- `handheld.py`: the keys, words and sounds of the original
- `game.py`: the rules of the extended games

- `engine.py`: the steady clock under the rules
- `gamemenu.py`: the main menu, with the games and their options
- `gamepad.py` and `gamepad_keys.py`: game controllers, the same in all LED
  games
- `main.py`: this game's keys, words and use of sounds
- `shell.py`: menus, speech, settings and the window
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `picture.py` and `panel.py`: the drawing
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Soccer is open source under the [MIT License](LICENSE). It is by Ken Perry
and builds on [LED Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a fan-made game. It is not connected with Mattel, and contains no part
of its programs, manuals, recordings or artwork.
