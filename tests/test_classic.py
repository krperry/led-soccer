"""The original Soccer, checked against its manual and videos."""
import random

import pygame
import pytest
from helpers import heard, make_app, run_for

import handheld
import main
import shell
from classic import (BEATS, CORNERS, DOWN, FREE, HOME, LEFT, LIVE, OVER,
                     PAUSE, READY, RIGHT, SHOT, SPOTS, UP, VISITOR, ZONES,
                     KEEPER, Original, Rules, inside)

FIELD = [(x, y) for x in range(5) for y in range(4)]


def alone(place=(2, 0), keeper=None, *men):
    """A game in play, with defenders that stay where they are."""
    game = Original()
    game.state, game.place, game.keeper = LIVE, place, keeper
    game.men = dict(zip(ZONES, men))
    game.defend = game.guard_goal = lambda: None
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.take_events()]


def test_the_start():
    game = Original()
    assert game.team == VISITOR and game.place == (4, 0)
    assert len(game.men) == 5 and game.keeper == (2, 3)
    assert game.minutes == 45 and len(SPOTS) == 12
    game.update(5)                       # nothing runs before an arrow
    assert game.state == READY and game.clock == 240
    game.move(UP)
    game.update(1)
    assert game.state == LIVE and game.clock == pytest.approx(239)


@pytest.mark.parametrize("place", FIELD)
def test_a_free_kick_goes_in_from_twelve_places_only(place):
    game = alone(place)
    game.shoot()
    while game.state == SHOT:
        game.update(0.01)
    assert (game.scores[VISITOR] == 1) == (place in SPOTS)
    if place in SPOTS:                   # the same team goes on
        assert game.state == PAUSE
        game.update(2)
        assert game.team == VISITOR and game.place == CORNERS[VISITOR]


def test_the_goalkeeper_ends_the_attack():
    game = alone((2, 1), (2, 3))
    game.shoot()
    game.update(0.7)
    assert ("whistle", "caught") in game.events
    game.update(1.3)
    assert game.team == HOME and game.place == CORNERS[HOME]
    game = alone((2, 2), (2, 3))
    game.move(UP)
    assert ("whistle", "keeper") in game.events


def test_the_goalkeeper_comes_out_for_a_man_who_waits_beside_him():
    lost = 0
    for seed in range(20):
        game = Original(seed=seed)
        game.move(UP)
        game.place, game.keeper = (2, 2), (2, 3)
        game.update(3)
        lost += ("whistle", "keeper") in game.events
    assert lost >= 18


def test_blockers_never_take_the_ball_but_stop_kicks():
    game = alone((2, 0), None, (2, 1))
    game.move(UP)
    assert kinds(game) == ["bump"] and game.state == LIVE
    game.shoot()
    game.update(0.4)
    assert game.state == FREE and "blocked" in kinds(game)
    game.dice.choice = lambda ways: 0
    game.update(0.4)                     # it falls back to the player
    assert game.state == LIVE and game.ball is None


def test_an_attack_lasts_ten_minutes_of_the_clock():
    game = alone((0, 0))
    game.attack_clock = 0.02
    game.update(0.1)
    assert ("whistle", "time") in game.events
    assert Original().attack_clock == pytest.approx(53.3, abs=0.1)


def test_the_halves():
    game = Original()
    game.move(UP)
    game.clock = 0.02
    game.update(3)
    assert game.half == 2 and game.team == HOME and game.minutes == 45
    game.move(UP)
    game.clock = 0.02
    game.update(1)
    assert game.state == OVER


def test_everyone_keeps_to_his_part_of_the_field():
    game = Original(seed=1)
    for turn in range(3000):
        game.move((UP, LEFT, DOWN, RIGHT)[turn // 3 % 4])
        game.clock = game.attack_clock = 100
        game.update(0.1)
        assert all(spot in ZONES[name] for name, spot in game.men.items())
        assert game.keeper in KEEPER or game.state == PAUSE


def test_three_blockers_stand_between_the_man_and_the_goal():
    game = Original(seed=3)
    game.move(UP)
    game.place = (0, 0)                  # midway to the goal is (1, 2)
    game.update(8)
    assert (1, 2) in [game.men[name] for name in "CDE"]


@pytest.mark.parametrize("speed", BEATS)
def test_whole_games_stay_sound(speed):
    for seed in range(3):
        game, dice = Original(Rules(speed), seed), random.Random(seed)
        while game.state != OVER:
            if dice.random() < 0.2:
                game.shoot()
            else:
                game.move(dice.choice((UP, UP, LEFT, RIGHT, DOWN)))
            game.update(0.25)
            if game.state in (READY, LIVE):
                everyone = [game.place, *game.everyone]
                assert len(set(everyone)) == len(everyone)
            assert all(map(inside, [game.place, *game.everyone]))


def test_the_same_presses_give_the_same_game():
    ends = []
    for step in (0.01, 0.05, 0.1):
        game = Original(seed=4)
        for turn in range(300):
            game.move((UP, LEFT, UP, RIGHT, DOWN)[turn % 5])
            if game.is_open():
                game.shoot()
            for _ in range(round(0.3 / step)):
                game.update(step)
        ends.append((game.scores, game.place, game.men, game.keeper))
    assert ends[0] == ends[1] == ends[2]


# ---- the app ---------------------------------------------------------------
@pytest.fixture
def app(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    app.start_original(seed=2)
    return app


def test_play_starts_the_original_unless_another_kind_is_chosen(tmp_path):
    app = make_app(tmp_path)
    app.welcoming = False
    assert app.pages["Main menu"][0] == "Play"
    app.key(pygame.K_RETURN)
    assert app.original and app.game.rules == Rules()
    app.leave_game()
    app.chosen[main.KIND] = "new, against the computer"
    app.actions()["Play"]()
    assert app.original is None and app.HINT == app.NEW_HINT


def test_the_options_change_the_original(app):
    app.chosen.update({handheld.SPEED: "2, fast", handheld.MEN: "3",
                       handheld.GUARD: "off",
                       handheld.LENGTH: "2 minutes"})
    app.start_original()
    assert app.game.rules == Rules("2, fast", 3, False, 120.0)
    assert len(app.game.everyone) == 3 and app.original.record == ""
    app.key(pygame.K_UP)
    for key in "dbglstc":
        app.key(ord(key))
    run_for(app, 1)
    app.draw()


def test_the_start_is_told(app):
    assert app.spoken[-1] == ("Half 1. Visitor's ball. You are in the right "
                              "corner. Press an arrow to start.")
    app.key(pygame.K_DOWN)
    assert app.spoken[-1] == "Visitor 0, Home 0. Half 1, 45 on the clock."
    assert app.game.state == READY


def test_asking_changes_nothing(app):
    app.key(pygame.K_UP)
    for place in ((4, 1), (0, 0), (2, 0)):
        app.game.place = place
        before = app.board_view()
        for key in "sctdlbg":
            app.key(ord(key))
            assert app.spoken[-1].endswith(".")
        assert app.board_view() == before


def test_without_the_added_sounds_only_those_of_1978_are_left(app):
    app.chosen[shell.INDICATORS] = "off"
    made, really = set(), app.sound
    app.sound = lambda name, *a, **k: made.add(name) or really(name, *a, **k)
    said, dice = len(app.spoken), random.Random(1)
    keys = [*handheld.ARROWS, pygame.K_SPACE]
    for _ in range(1500):
        app.key(pygame.K_SPACE if app.game.is_open() else dice.choice(keys))
        run_for(app, 0.2, 0.05)
        if app.game.state == OVER:
            break
    assert {"clock_tick", "referee", "victory"} <= made
    assert made <= {"clock_tick", "referee", "victory", "short_beep"}
    assert len(app.spoken) == said


def test_a_blind_player_can_score(tmp_path):
    """Wander about, and kick only when the two bells are heard."""
    app, goals = make_app(tmp_path), 0
    app.welcoming = False
    app.draw = lambda: pytest.fail("no looking")
    dice = random.Random(1)
    app.start_original(seed=3)
    for _ in range(500):
        app.key(dice.choice((pygame.K_UP, pygame.K_UP, pygame.K_LEFT,
                             pygame.K_RIGHT, pygame.K_DOWN)))
        for _ in range(30):
            app.played.clear()
            app.update(0.01)
            if heard(app, "open_way"):
                app.key(pygame.K_SPACE)
            goals += len(heard(app, "victory"))
    assert goals >= 3


def test_everyone_is_heard_and_the_goalkeeper_differs(app):
    app.key(pygame.K_UP)
    app.game.defend = app.game.guard_goal = lambda: None
    app.played.clear()
    run_for(app, 1.2)
    made = [sound[2] for sound in heard(app, "defender")]
    assert made.count(1) >= 1 and made.count(0) >= 4


def test_the_end_and_the_high_score(app):
    app.key(pygame.K_UP)
    app.game.half, app.game.clock, app.game.scores = 2, 0.02, [6, 8]
    run_for(app, 4)
    assert ("Home wins! Visitor 6, Home 8. A new high score!"
            in app.spoken[-1])
    app.draw()
    app.key(pygame.K_RETURN)
    assert app.page == "Main menu" and app.records == {"original 1": 8}


def test_the_menu_stops_the_original(app):
    app.key(pygame.K_UP)
    app.key(pygame.K_ESCAPE)
    clock = app.game.clock
    run_for(app, 2)
    assert app.page == "Game menu" and app.game.clock == clock
    app.actions()["Start this game again"]()
    assert app.original and app.game.clock == 240


def test_every_lesson_plays(app):
    app.leave_game()
    app.open_page(shell.LEARN)
    for item in app.learn_items():
        app.play_item(item)
