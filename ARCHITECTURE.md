# Architecture

The design follows LED Baseball: a few flat files, with the rules apart from
everything else.

| File | Job | Knows about |
|---|---|---|
| `engine.py` | equal steps of time, and the list of events | nothing else |
| `classic.py` | rules of the original | `engine.py` |
| `handheld.py` | keys, words and sounds of the original | `classic.py`, `shell.py` |
| `game.py` | rules of the extended games | `engine.py` |
| `waves.py` | tools for making sounds | nothing else |
| `sounds.py` | this game's sounds | `waves.py` |
| `panel.py` | lights, digits, menus and captions | nothing else |
| `picture.py` | the fields | `game.py`, `classic.py`, `panel.py` |
| `gamemenu.py` | the main menu: games and options by type | nothing else |
| `shell.py` | menus, speech, settings, sound channels, main loop | `sounds.py`, `panel.py` |
| `together.py` | what the game shares with the pack: settings, reports, updates |
| `crashlog.py`, `speech.py`, `dialog.py`, `updates.py` | the log, safe speech, questions with buttons, new versions |
| `main.py` | this game's keys, words, menus and use of sounds | all of them |

`engine.py`, `waves.py`, `panel.py` and `shell.py` are the same, apart from
small fixes, in LED Basketball, LED Sub Chase, LED Tank Battle, LED Bowling,
LED Auto Race, LED Golf, LED Word Arcade, LED Codebreaker, LED Gravity, LED
Space Defense, LED Ski Slalom, LED Soccer and LED Hockey. Each game has its
own copy, so each stands alone.

## The original and the extended games

Play starts the game chosen in the main menu, which is the original at first.
`gamemenu.py` makes that menu, and it is the same in all games that have it.
While the original is played, `App.original` is a `Handheld`. Methods of `App`
marked `or_original` pass their work to it. Menus, settings, speech and sound
are shared.

The channels in `App.ALWAYS` are the sounds of 1978. The
option Game sounds turns them off. All other channels are for blind players
and have their own option.

In a step of the original's time, the blockers move first, then the
goalkeeper, the ball and the clocks. The rest of this page is about the
extended games.

## The state of the extended games

    ready -> live <-> meter -> flight -> show -> ready
              ^ |                |
              | v                v
             loose <-------------+            over

- `ready` waits for the player who attacks.
- `meter` is the foot drawn back. Letting go early is a push.
- `loose` is a ball that rolls or lies free.
- `show` is a short pause after a result.

`Rules` holds everything a kind of game may change, and `Level` holds a
difficulty. All other numbers are at the top of `game.py`.

## Which way is ahead

The rules know only one direction. Columns are counted from the attacker's own
goal, so ahead is always +1. `way` says whether that is to the right or to the
left in the picture. The picture, the arrow keys, the sides of sounds and the
words all use it. So nothing in the rules can differ between the two halves.

## One step of time

The order settles anything that happens at once:

1. The attacker moves, or the meter climbs, or the ball moves one square.
2. The ball is blocked, taken, saved or in the goal.
3. The defenders move, and a tackle is settled.
4. The goalkeeper moves, or claims the ball.
5. The clocks. A shot on its way is not stopped by the whistle.

So a player who steps away in the same step as a tackle gets away, and a
goalkeeper who arrives in the same step as the ball is too late.

## Kicks

A kick is settled by movement alone. `Shot.at()` gives the square of the ball
after each step on a straight line. `at_the_goal()` compares the row it was
aimed at with the row of the goalkeeper. Chance is used only for the
goalkeeper's wandering before the kick, and for which way a defender walks
around a corner. Both can be seen and heard as they happen.

## One key instead of a shot mode

The design asked for a key to change between dribbling and shooting. Here a
short press is a push and a long one is a shot, so there is no mode to
remember. The aim changes with X, and with Up and Down Arrow while the Space
bar is held.

## Defenders and goalkeeper

The nearest defender goes to the player if it is close enough to see them. The
others go to `guard_spot()`, between the player and the goal. After a push,
all go to the ball.

Before a kick the goalkeeper takes a step every so often. Two times out of
three it is toward the attacker's row, and else toward any part. After a kick
it waits for its reaction time, then goes straight to the right part. In a
penalty it wanders at random and reacts a little later.

## The computer's attacks

`ComputerPlayer` uses only what a player can use: hold a direction, press and
release. When you keep goal, the same rules move you instead of the computer's
goalkeeper, one part every 0.2 seconds. The computer's aim is not told, drawn
or played until it kicks. A test compares pictures with different aims.

## Same dice for both

Each side's n-th attack starts from the same seed. In a game for two players,
both meet the same defense.

## Time

`update(seconds)` cuts time into steps of a hundredth of a second and calls
`tick()` for each. The rules never look at a clock, a key or a sound device.
So the same presses at the same steps with the same seed always give the same
game. A test plays one game at several frame rates and compares them.

The main loop uses `time.perf_counter`, runs several hundred times a second,
and never catches up by more than a tenth of a second. The picture is drawn at
most 60 times a second, and only when something has changed.

## Events

The rules add to `events` when something happens. `main.py` reads them after
each step. Events make sounds and words, and never change the rules. A test
plays the same game with sounds on, in mono and off, and checks that nothing
differs.

## Sound

Each kind of sound has its own channel. A new sound takes the place of the old
one in its channel, and nothing is ever queued, so no sound comes late. The
mixer's buffer is 256 samples, about 6 thousandths of a second. The delay of a
real sound card has not been measured.

`play(..., side=)` places a sound. In stereo that is a place between the ears.
In mono, `with_ticks()` adds ticks that can be counted.

If the sound device does not open, the game says so, goes on in silence and
offers to try again.

## Speech

`make_speaker()` is LED Football's, using accessible_output2. `announce()`
waits until a result's sounds are over. Questions are answered at once, and
`duck` makes the game softer while they are.

## Stopping

Losing the window, Escape and F1 open the game menu. No time passes there, and
held keys are let go. Going on counts in for just over a second.

## Settings and high scores

`PAGES` lists the menu pages and `OPTIONS` lists every choice with its values
and default. Settings and high scores are two JSON files. They are written to
a new file which then replaces the old one. Values that make no sense are
ignored when they are read.

## The picture and the help page

The picture is made of lights, seven-segment digits and simple shapes. Each
kind of thing has its own shape as well as its own colour. `assets/help.html`
is made from README.md and ACCESSIBILITY.md by `make_help.py`.
