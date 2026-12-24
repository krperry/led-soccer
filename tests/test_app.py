"""Keys, sounds and words of LED Soccer."""
import random

import numpy as np
import pygame
import pytest
from helpers import heard, make_app, run_for

import main
import sounds
from game import (AHEAD, BACK, BEST, FLIGHT, GOAL, LIVE, LOOSE, METER, OVER,
                  READY, SHOW, SPOTS, UP, Defender, Rules)
from waves import zone


@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start(Rules(), seed=1)
    return app


def press(app, *keys):
    for key in keys:
        app.key(key)
        app.key_up(key)


def go(app, *defenders, place=(5, 3), keeper=3):
    """Start, with everyone standing still."""
    press(app, pygame.K_SPACE)
    g = app.game
    g.place, g.keeper, g.keeper_wait = place, keeper, 1e9
    g.defenders = [Defender(spot, 1e9) for spot in defenders]
    app.played.clear()


def test_an_attack_by_keyboard(app):
    assert "Your" not in app.spoken[-1]
    assert "Home's ball. You attack to the right. Press Space" in \
        app.spoken[-1]
    press(app, pygame.K_RIGHT)
    assert app.game.state == READY and heard(app, "not_now")
    go(app)
    app.key(pygame.K_RIGHT)
    run_for(app, 0.6)
    app.key_up(pygame.K_RIGHT)
    assert app.game.place == (8, 3) and len(heard(app, "step")) == 3
    app.key(pygame.K_SPACE)
    press(app, pygame.K_UP)              # aims while the foot is back
    assert heard(app, "aim") == [("ball", "aim", 4)]
    run_for(app, 0.67)
    assert app.game.state == METER and heard(app, "meter")[-1][2:] == (
        BEST, True)
    app.key_up(pygame.K_SPACE)
    assert app.game.state == FLIGHT and heard(app, "kick")[0][2] == 4
    run_for(app, 1.2)
    assert app.game.scores == [1, 0] and heard(app, "goal")


def test_a_tap_pushes_and_p_takes(app):
    go(app)
    press(app, pygame.K_SPACE)
    assert app.game.state == LOOSE and heard(app, "push")
    run_for(app, 1)
    assert [r[2] for r in heard(app, "roll")] == [3, 3, 3]
    assert heard(app, "loose") and app.game.ball == (8, 3)
    app.key(pygame.K_RIGHT)
    run_for(app, 0.2)
    app.key_up(pygame.K_RIGHT)
    assert app.game.place == (7, 3) and heard(app, "run")
    run_for(app, 0.1)
    press(app, pygame.K_p)
    assert app.game.state == LIVE and heard(app, "recover")


def test_left_and_right_are_the_same_as_in_the_picture(app):
    from picture import spot
    for team in (0, 1):
        app.start(Rules(), seed=1)
        app.game.team = team
        go(app)
        x = spot(app.game, app.game.place)[0]
        press(app, pygame.K_RIGHT)
        assert spot(app.game, app.game.place)[0] > x
        assert app.game.place == ((6, 3) if team == 0 else (4, 3))
        assert app.game.facing == (AHEAD if team == 0 else BACK)
        assert app.side(GOAL) > 0 if team == 0 else app.side(GOAL) < 0


def test_stopping_lets_go_of_the_keys_and_the_kick(app):
    go(app)
    app.key(pygame.K_UP)
    app.key(pygame.K_SPACE)
    assert app.game.state == METER
    app.handle(pygame.event.Event(pygame.WINDOWFOCUSLOST))
    assert app.game.held is None and app.game.state == LIVE
    app.key(pygame.K_ESCAPE)
    before = app.game.place
    run_for(app, 1.6)
    assert app.game.place == before


def test_asking_never_changes_the_game(app):
    go(app, (7, 4), (5, 1), place=(4, 2), keeper=4)
    g = app.game
    g.scores, g.clock, g.attack_clock = [2, 1], 61, 9.5
    for key, words in (
            (pygame.K_s, "Home 2, Visitor 1."),
            (pygame.K_t, "Half 1, 1 minute 1 second left. 10 seconds for "
                         "this attack."),
            (pygame.K_d, "Defender 1: 3 right, 2 up. Defender 2: 1 right, "
                         "1 down."),
            (pygame.K_g, "The goal is to the right, 7 away. The goalkeeper "
                         "is in the high part. You aim at the middle part."),
            (pygame.K_l, "Column 5 of 11, row 3 of 7."),
            (pygame.K_k, "Home: 0 goals from 0 shots")):
        before = app.board_view(), g.ticks
        app.key(key)
        assert app.spoken[-1].startswith(words)
        assert (app.board_view(), g.ticks) == before
    assert heard(app, "posts")
    g.team = 1                           # now the pitch is turned round
    app.key(pygame.K_d)
    assert app.spoken[-1].startswith("Defender 1: 3 left, 2 up.")
    app.key(pygame.K_l)
    assert app.spoken[-1].startswith("Column 7 of 11")


# ---- sound tells what the picture tells ----------------------------------
def test_the_bell_is_on_the_hardest_safe_shot(app):
    go(app)
    app.key(pygame.K_SPACE)
    run_for(app, 1.0)
    assert [m[2] for m in heard(app, "meter") if m[3]] == [BEST]


def test_every_defender_and_the_keeper_are_heard_where_they_are(app):
    press(app, pygame.K_SPACE)
    seen = set()
    for _ in range(300):
        app.played.clear()
        app.update(0.01)
        for _, _, number, above in heard(app, "defender"):
            place = app.game.defenders[number].place
            assert above == place[1] - app.game.place[1]
            seen.add(number)
        for _, _, row in heard(app, "keeper"):
            assert row == app.game.keeper
            seen.add("keeper")
        assert len(heard(app, "defender")) <= 1
    assert seen == {0, 1, "keeper"}


def test_a_closer_defender_is_heard_more_often(app):
    counts = []
    for spot in ((10, 6), (7, 3)):
        app.start(Rules(), seed=1)
        go(app, spot)
        run_for(app, 3)
        counts.append(len(heard(app, "defender")))
    assert counts[1] > counts[0] * 1.5


def test_a_keeper_that_moves_is_heard_at_once(app):
    go(app)
    app.keeper_wait = 9.0
    app.game.shift_keeper(1)
    app.update(0.01)
    assert heard(app, "keeper") == [("keeper", "keeper", 4)]


def test_warnings_have_their_own_channel(app):
    go(app, (6, 3))
    app.game.defenders[0].wait = 0.0
    app.update(0.01)
    assert heard(app, "reach") == [("warning", "reach")]
    assert app.channels["warning"].get_busy()
    app.start(Rules(), seed=1)
    go(app, place=(10, 3))
    app.update(0.01)
    assert heard(app, "claims") == [("warning", "claims")]


def test_every_place_is_different_in_mono(app):
    app.chosen["Speakers"] = "mono"
    for number in range(3):
        made = {pygame.sndarray.array(app.sound(
            "defender", number, above, side=side, reach=10)).tobytes()
            for above in range(-6, 7) for side in (-9, -5, -2, 0, 2, 5, 9)}
        assert len(made) == 13 * 7
    for name in ("step", "loose", "keeper", "aim", "kick"):
        made = {pygame.sndarray.array(app.sound(name, row)).tobytes()
                for row in range(7)}
        assert len(made) == 7


def test_the_computers_aim_stays_hidden_until_it_shoots(app):
    app.start(Rules(drill="keeper"), seed=2)
    views, shown = set(), 0
    for _ in range(600):
        app.update(0.01)
        g = app.game
        if g.state == METER:
            assert not heard(app, "aim") and not heard(app, "meter")
            views.add(app.board_view()[10])
            g.aim, aim = 2, g.aim
            app.panel.case(app.screen)
            app.panel.draw(app.screen, g)
            first = pygame.image.tobytes(app.screen, "RGB")
            g.aim = 4
            app.panel.case(app.screen)
            app.panel.draw(app.screen, g)
            assert pygame.image.tobytes(app.screen, "RGB") == first
            g.aim = aim
            shown += 1
            if shown > 3:
                break
    assert views == {None} and heard(app, "draws_back")
    while app.game.state == METER:
        app.update(0.01)
    assert heard(app, "kick")[-1][2] == app.game.aim


# ---- playing by ear ------------------------------------------------------
def attack_by_ear(app, near):
    """Run at the goal, around the buzzes, and aim away from the wobble.

    It knows only what it hears: names, notes, and in which third of the way
    to one side a sound is. It acts at most every quarter of a second.
    """
    heard_now = []
    really = app.play

    def listen(group, name, *details, side=0, reach=3, **how):
        heard_now.append((name, details, zone(side, reach)))
        really(group, name, *details, side=side, reach=reach, **how)
    app.play = listen
    column = 5                               # it was told: a kickoff
    row, keeper, wait, going, kick = 3, 3, 0.0, 0, None
    buzz: dict[int, tuple] = {}              # above, zone
    press(app, pygame.K_SPACE)
    try:
        for _ in range(4000):
            app.update(0.01)
            wait -= 0.01
            alarm = loose = False
            for name, details, where in heard_now:
                if name == "step":
                    row = details[0]
                    column += going
                    going = 0
                elif name == "keeper":
                    keeper = details[0]
                elif name == "defender":
                    buzz[details[0]] = details[1], where
                elif name == "reach":
                    alarm = True
                elif name == "loose":
                    loose = True
                elif name == "meter" and details[1] and kick:
                    app.key_up(pygame.K_SPACE)
                elif name in ("goal", "save", "over", "lost", "out"):
                    return name
            heard_now.clear()
            if app.game.state == READY:      # a kick-in: it was told where
                press(app, pygame.K_SPACE)
                row, column = app.game.place[1], app.game.place[0]
            if wait > 0 and not alarm:
                continue
            wait = 0.25
            shut = {above for above, where in buzz.values() if where == 1}
            if kick:                         # the foot is back: aim
                aim = 2 if keeper >= 3 else 4
                if kick != aim:
                    press(app, pygame.K_UP if aim > kick else pygame.K_DOWN)
                    kick += 1 if aim > kick else -1
                if loose or alarm:
                    app.key_up(pygame.K_SPACE)
                    kick = None
            elif loose:
                press(app, pygame.K_p)
            elif alarm or 0 in shut:         # around it, where there is room
                up = (1 not in shut, row < 3)
                down = (-1 not in shut, row > 3)
                press(app, pygame.K_UP if up >= down else pygame.K_DOWN)
            elif column >= GOAL - near:
                app.key(pygame.K_SPACE)
                kick = 3
            else:
                going = 1
                press(app, pygame.K_RIGHT)
        raise AssertionError("the attack never ended")
    finally:
        app.key_up(pygame.K_SPACE)
        app.play = really


@pytest.mark.parametrize("level, least", [("easy", 16), ("standard", 10)])
def test_goals_can_be_scored_by_ear_alone(tmp_path, level, least):
    app = make_app(tmp_path)
    app.welcoming = False
    app.draw = lambda: pytest.fail("no looking")
    ends = []
    for seed in range(40):
        app.start(Rules(level), seed=seed)
        ends.append(attack_by_ear(app, 3))
    assert ends.count("goal") >= least, ends


def test_goal_can_be_kept_by_ear_alone(tmp_path):
    """Move to the note of the kick, a third of a second after it."""
    saves = {}
    for listens in (True, False):
        app = make_app(tmp_path)
        app.welcoming = False
        app.start(Rules("easy", drill="keeper"), seed=5)
        while sum(t.shots for t in app.game.tally) < 40:
            app.played.clear()
            while app.game.state != FLIGHT:
                app.update(0.01)
            row = heard(app, "kick")[-1][2]
            run_for(app, 0.3)
            if listens and row != 3:
                app.key(pygame.K_UP if row > 3 else pygame.K_DOWN)
            while app.game.state == FLIGHT:
                app.update(0.01)
            app.key_up(pygame.K_UP)
            app.key_up(pygame.K_DOWN)
            while app.game.state == SHOW:
                app.update(0.01)
        saves[listens] = app.game.tally[1].saved
    assert saves[True] >= 35 and saves[False] < 25


def test_sounds_and_speech_never_change_the_game(tmp_path):
    logs = []
    for choices in ({}, {"Speakers": "mono", "Announcements": "short"},
                    {"Sounds for blind players": "off"}):
        app = make_app(tmp_path)
        app.chosen.update(choices)
        app.welcoming, log, dice = False, [], random.Random(5)
        app.start(Rules(solo=True, half_seconds=60), seed=9)
        for _ in range(1500):
            key = dice.choice((pygame.K_UP, pygame.K_RIGHT, pygame.K_DOWN,
                               pygame.K_SPACE, pygame.K_p, pygame.K_d))
            app.key(key)
            run_for(app, 0.05)
            app.key_up(key)
            if app.game is None:
                break
            log.append(app.board_view())
        logs.append(log)
    assert logs[0] == logs[1] == logs[2] and len(logs[0]) > 500


# ---- speech --------------------------------------------------------------
def test_results_are_told_with_the_next_attack(app):
    go(app, (6, 3))
    app.game.lose("tackle", 0)
    count = len(app.spoken)
    run_for(app, 0.5)
    assert len(app.spoken) == count
    run_for(app, 1.5)
    assert app.spoken[-1] == (
        "Defender 1 took the ball. Visitor's ball. You attack to the left. "
        "Press Space to start.")


def test_nothing_is_said_by_itself_during_an_attack(app):
    press(app, pygame.K_SPACE)
    count = len(app.spoken)
    while app.game.state != SHOW:
        app.update(0.01)
        assert len(app.spoken) == count


def test_half_time_and_the_score_are_told(app):
    app.start(Rules(solo=True), "", "", seed=1)
    go(app, keeper=2, place=(8, 3))
    app.game.aim, app.game.clock = 4, 0.75
    app.key(pygame.K_SPACE)
    run_for(app, 0.66)
    app.key_up(pygame.K_SPACE)
    run_for(app, 2)
    assert app.spoken[-1] == (
        "Goal for you! Half time. The sides change ends. Home 1, Visitor 0. "
        "The computer attacks, from your left. You are the goalkeeper. Up "
        "and Down Arrow move you.")


@pytest.mark.parametrize("keep", [True, False])
def test_the_computers_attack(app, keep):
    app.start(Rules(solo=True, keep=keep), "You are Home. ", seed=4)
    assert "You are Home. Your ball." in app.spoken[-1]
    press(app, pygame.K_SPACE)
    app.game.lose("tackle", 0)
    count = len(app.spoken)
    run_for(app, 1.4)
    assert app.game.computer_has_ball
    assert (len(app.spoken) > count) == keep
    if keep:
        while app.game.state != LIVE:
            app.update(0.01)
        app.game.keeper = 3
        press(app, pygame.K_UP)
        assert app.game.keeper == 4 and heard(app, "keeper")
        press(app, pygame.K_LEFT)
        assert heard(app, "not_now") and not heard(app, "defender")[9:]
    for _ in range(9000):
        app.update(0.01)
        if app.game.team == 0:
            break
    run_for(app, 0.2)
    assert app.game.team == 0 and app.game.clock < 180
    assert "Your ball. You attack to the right." in app.spoken[-1]


def test_the_end_of_a_game_and_the_high_score(app):
    app.start(Rules(solo=True), "", "standard", seed=4)
    press(app, pygame.K_SPACE)
    app.game.scores, app.game.clock, app.game.half = [3, 1], 0.02, 2
    run_for(app, 4)
    assert app.game.state == OVER
    assert "You win! Home 3, Visitor 1. A new high score!" in app.spoken[-1]
    assert app.records == {"standard": 3}
    app.draw()
    press(app, pygame.K_RETURN)
    assert app.page == "Main menu"


def test_a_shootout_is_told_and_drawn(app):
    app.start(Rules(half_seconds=0), "", "", seed=4)
    assert "Home's penalty, to the right." in app.spoken[-1]
    app.draw()
    press(app, pygame.K_UP)              # may aim before the start
    assert app.game.aim == 4
    app.key(pygame.K_s)
    assert app.spoken[-1] == ("Penalties: Home 0 of 0, Visitor 0 of 0.")
    press(app, pygame.K_SPACE)
    app.key(pygame.K_t)
    assert "seconds to shoot" in app.spoken[-1]


def test_a_kick_in_is_told(app):
    go(app, (7, 4), place=(5, 4))
    app.game.aim = 4
    app.key(pygame.K_SPACE)
    run_for(app, 0.6)
    app.key_up(pygame.K_SPACE)
    run_for(app, 2)
    assert heard(app, "block")
    assert app.spoken[-1] == (
        "Off a defender, and out. Kick-in. Column 8 of 11, row 7 of 7. "
        "Press Space to start.")


def test_every_kind_of_game_starts_and_draws(app):
    for page in ("Main menu", "Custom game", "Practice"):
        for line in main.App.PAGES[page]:
            if line in app.actions():
                app.leave_game()
                app.page, app.choice = page, main.App.PAGES[page].index(line)
                app.key(pygame.K_RETURN)
                assert app.page == "game", line
                press(app, pygame.K_SPACE)
                for _ in range(8):
                    run_for(app, 0.4)
                    app.draw()


def test_higher_notes_are_higher_in_the_picture():
    assert list(sounds.ROW_NOTES) == sorted(sounds.ROW_NOTES)
    assert np.diff(np.log2(sounds.ROW_NOTES)).min() > 0.2
    assert UP == (0, 1) and SPOTS == (2, 3, 4)
