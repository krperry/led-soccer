# Research

The game that Play starts is Mattel Electronics Soccer of 1978. This says what
is known about it, how it was found, and what is a guess.

## Sources

Read on 24 and 25 December 2026:

- **Manual:** [Internet
  Archive](https://archive.org/details/manuals-handheld-games-Mattel-Soccer)
- **Video A:** [Z4RT4N](https://www.youtube.com/watch?v=k_i1Y3wNbiM), used for
  the line-up and how often a player scores
- **Video B:** [RetroMaquinitas](https://www.youtube.com/watch?v=_t8_TdSMjBo),
  used for the whistle and the victory tune
- **MAME:** the light layout of its driver for this game. The game's program
  was not read or run.
- [Retro Tech Wiki on Mattel Soccer](https://retrotechwiki.com/Mattel_Soccer)

## How it plays

| Fact | Finding | Source |
|---|---|---|
| Lights | 5 columns by 4 rows, one in the goal, 2 digits | MAME, videos |
| Start of the defense | four blockers across row 3, one in row 2 on the side away from the ball, the goalkeeper in row 4 | video A |
| Start of the player | right rear corner for Visitor, left for Home | manual, videos |
| Places to kick from | 12, in a picture | manual |
| Blockers A and B | move at random, each in a zone at one side | manual |
| Blockers C, D and E | move to a point midway between the ball and the goal, each in a zone | manual |
| Goalkeeper | twice as fast; attacks a man or a ball within his reach | manual |
| Speed 2 | everyone twice as fast | manual |
| A half | 45 minutes on the clock, 4 real ones | manual |
| An attack | 10 minutes, or 54 seconds; new after the ball is won back | manual |

The sounds:

| Sound | Measured |
|---|---|
| Whistle | about 2993 and 4005 Hz in quick turns, for about 0.87 s |
| Goal | about 2648 and 1990 Hz in turns, for about 1.7 s |

## Guesses

- The exact edges of the zones. The picture in the manual is small.
- How often each one moves, and how quickly the goalkeeper attacks. Ours was
  set so that goals come about as often as in video A.
- The zone of the goalkeeper. Here it is the six lights before the goal.
- The way of a blocked ball. The manual says that the blockers pass it on.
  Here it falls back a row at a time, as in Mattel's Basketball.
- The ball takes 0.33 seconds for each light, also as in Basketball.
- The notes of the short beep and of the ticking

## Not in the original

- Half speed, super fast, fewer blockers, no goalkeeper and other lengths
- The sounds of steps, defenders and the loose ball, the bells when the way is
  clear, and all speech. One setting turns them off.

## The new kinds of game

The new kinds of game are not from any handheld. These are their own ideas:

- A pitch of 11 by 7, with two defenders, or up to three
- A goal with three parts, an aim, a power meter and a ball that flies square
  by square
- A goalkeeper who has to move to the ball, and a player who keeps goal
- Pushing the ball ahead, blocked shots, kick-ins and tackles with a warning
- A short time for each attack, and penalties after a tie
- Notes for the rows and sides for the ends of the pitch
- The colours, shapes, layout and every sound

## Where everything here comes from

- **Rules, drawing and words:** written for this game.
- **Sounds:** made from arithmetic by `sounds.py` and `waves.py`. There are no
  recordings of any device, and no music.
- **Voice in the opening announcement:** the speech that comes with Windows.
- **Code for menus, speech and sound:** adapted from LED Baseball and LED
  Football, by the same author, under the MIT License.
- **Icon:** drawn by `picture.py`.

No program, picture or recording of the handheld is in this game. Its sounds
are made again from measured notes. The videos were only used to measure.
