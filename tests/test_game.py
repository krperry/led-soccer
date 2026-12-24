"""The rules of LED Soccer, with no window, sound or real clock."""
import random

import pytest
from helpers import ROOT                                       # noqa: F401

from engine import TICK
from game import (AHEAD, ATTACK, BACK, BEST, CENTER, COLUMNS, DOWN, FLIGHT,
                  GOAL, KEEPER_CLAIMS, LEVELS, LEVELS_OF_PLAY, LIVE, LOOSE,
                  METER_STEP, MOVING, OVER, OWN_HALF, PENALTY, PUSH,
                  READY, ROLL, ROWS, SHOW, SPOTS, STEP, UP, Defender, Game,
                  Rules, ball_range, ball_speed, distance, on_pitch)


def attack(*defenders, place=(5, 3), keeper=3, seed=7, **rules):
    """An attack that is on. Defenders and goalkeeper stand still."""
    game = Game(Rules(**rules), seed)
    game.begin()
    game.place, game.keeper = place, keeper
    game.defenders = [Defender(spot, 1e9) for spot in defenders]
    game.keeper_wait = 1e9
    game.take_events()
    return game


def kinds(game):
    return [event[0] for event in game.events]


def shoot(game, power, aim=3, frozen=True):
    """Kick. A frozen goalkeeper stays where it is."""
    game.aim = aim
    game.press_kick()
    game.meter = (power + 0.5) * METER_STEP
    game.release()
    if frozen:
        game.keeper_wait = 1e9


def run_to_ball(game):
    game.hold(AHEAD)
    for _ in range(200):
        if game.state != LOOSE:
            break
        game.update(TICK)
    game.hold(None)


# ---- moving --------------------------------------------------------------
def test_moving_and_the_edges():
    game = attack()
    for way, end in ((AHEAD, (10, 3)), (UP, (10, 6)), (BACK, (0, 6)),
                     (DOWN, (0, 0))):
        game.keeper_claim = 0.0
        for _ in range(12):
            game.hold(way)
            game.hold(None)
            game.update(STEP)
            assert on_pitch(game.place)
            if game.state == SHOW:           # the goalkeeper took it
                break
        assert game.place == end or game.state == SHOW
        if game.state == SHOW:
            game = attack(place=(10, 6))
    assert ("edge",) in game.events


def test_a_held_arrow_goes_on_and_a_quick_tap_waits():
    game = attack()
    game.hold(UP)
    game.update(STEP * 2.5)
    assert game.place == (5, 6)
    game = attack()
    for _ in range(2):
        game.hold(AHEAD)
        game.hold(None)
    assert game.place == (6, 3)
    game.update(1)
    assert game.place == (7, 3)


def test_nobody_walks_through_a_defender():
    game = attack((6, 3))
    game.hold(AHEAD)
    assert game.place == (5, 3) and kinds(game) == ["bump"]


def test_nothing_happens_before_the_start():
    game = Game(Rules(), 1)
    game.hold(AHEAD)
    game.press_kick()
    game.update(3)
    assert game.state == READY and game.place == CENTER
    assert game.clock == 180 and not game.events


# ---- shooting ------------------------------------------------------------
def test_the_meter_climbs_and_goes_off_by_itself():
    game = attack()
    game.press_kick()
    game.update(METER_STEP * (LEVELS + 1.5))
    assert [e[1] for e in game.events if e[0] == "meter"] == list(
        range(1, LEVELS + 1))
    assert game.state == FLIGHT and game.shot.power == LEVELS


def test_harder_shots_are_faster_and_go_farther():
    speeds = [ball_speed(p) for p in range(1, 11)]
    ranges = [ball_range(p) for p in range(1, 11)]
    assert speeds == sorted(speeds) and ranges == sorted(ranges)
    assert ball_range(BEST) >= GOAL          # from anywhere on the pitch
    for power in (3, BEST):
        game = attack(place=(8, 3), keeper=2)
        shoot(game, power, 4)
        seconds = 0.0
        while game.state == FLIGHT:
            game.update(TICK)
            seconds += TICK
        assert seconds == pytest.approx(3 / ball_speed(power), abs=0.02)
        assert kinds(game)[-1] == "goal"


@pytest.mark.parametrize("power, aim, end", [
    (6, 4, "goal"), (6, 3, "save"), (9, 4, "over"), (9, 3, "over")])
def test_how_a_shot_ends_follows_from_power_aim_and_keeper(power, aim, end):
    for seed in range(5):                    # no luck in it
        game = attack(place=(8, 2), seed=seed)
        shoot(game, power, aim)
        game.update(1)
        assert end in kinds(game)
        assert game.scores[0] == (end == "goal")


def test_a_weak_shot_stops_and_can_be_followed():
    game = attack(place=(3, 3))
    shoot(game, 3)
    game.update(2)
    assert game.state == LOOSE and game.ball == (3 + ball_range(3), 3)
    assert "weak" in kinds(game)
    run_to_ball(game)
    assert game.state == LIVE and game.place == (7, 3)


def test_the_ball_flies_in_a_straight_line_to_the_aim():
    game = attack(place=(5, 0), keeper=2)
    shoot(game, 7, 4)
    game.update(2)
    path = [e[1] for e in game.events if e[0] == "ball"]
    assert [p[0] for p in path] == [6, 7, 8, 9, 10]
    rows = [p[1] for p in path]
    assert rows == sorted(rows) and rows[0] == 1 and rows[-1] == 3


def test_a_defender_blocks_a_shot_and_out_is_a_kick_in():
    game = attack((7, 4), place=(5, 4))
    shoot(game, 7, 4)
    game.update(ROLL * (PUSH + 3))
    assert "block" in kinds(game) and "kick in" in kinds(game)
    assert game.state == READY and game.place == (7, ROWS - 1)
    assert all(distance(d.place, game.place) > 1 for d in game.defenders)
    game.begin()
    assert game.state == LIVE


# ---- pushing the ball ----------------------------------------------------
def test_a_tap_pushes_the_ball_past_a_defender():
    game = attack((6, 3), place=(5, 4))
    game.press_kick()
    game.update(METER_STEP)
    game.release()
    assert game.state == LOOSE and kinds(game)[-1] == "push"
    game.update(ROLL * (PUSH + 1))
    assert game.ball == (5 + PUSH, 4) and game.state == LOOSE
    run_to_ball(game)
    assert game.state == LIVE and game.place == (8, 4)
    assert ("recover", (8, 4)) in game.events


def test_a_push_goes_the_way_you_face_and_can_go_out():
    game = attack(place=(5, 4))
    game.hold(UP)
    game.hold(None)
    game.update(0.3)
    game.press_kick()
    game.release()
    game.update(1)
    assert "out" in kinds(game) and game.tally[0].lost == 1
    game.update(1.5)
    assert game.team == 1 and game.place == (OWN_HALF, 3)


def test_a_defender_takes_a_ball_pushed_into_him_or_left_lying():
    game = attack((7, 3))
    game.press_kick()
    game.release()
    game.update(1)
    assert "cut off" in kinds(game)
    game = attack((9, 3), place=(2, 3))
    game.press_kick()
    game.release()
    game.defenders[0].wait = 0.0
    game.update(6)
    assert "cut off" in kinds(game)


def test_taking_the_ball_from_beside_it():
    game = attack(place=(2, 3))
    game.state, game.ball = LOOSE, (4, 3)
    game.reach_ball()
    assert kinds(game) == ["stretch"] and game.state == LOOSE
    game.hold(AHEAD)                         # you need a moment first
    game.hold(None)
    assert game.place == (2, 3)
    game.update(0.5)
    assert game.place == (3, 3)
    game.reach_ball()
    assert game.state == LIVE and game.place == (4, 3)


# ---- defenders and the goalkeeper ----------------------------------------
@pytest.mark.parametrize("name", LEVELS_OF_PLAY)
def test_a_tackle_comes_after_a_warning_and_can_be_avoided(name):
    level = LEVELS_OF_PLAY[name]
    for leave in (False, True):
        game = attack((6, 3), level=name)
        game.defenders[0].wait = 0.0
        game.update(TICK)
        assert kinds(game) == ["reach"]
        game.update(level.tackle - 0.05)
        assert game.state == LIVE
        if leave:
            game.hold(BACK)
        game.update(0.1)
        assert ("slip" if leave else "tackle") in kinds(game)
        assert (game.state == LIVE) == leave


def test_defenders_never_share_a_square_and_stay_on_the_pitch():
    for seed in range(12):
        game = Game(Rules("challenging", 3), seed)
        dice = random.Random(seed)
        while game.ticks < 6000 and game.state != OVER:
            game.begin()
            if game.ticks % 25 == 0:
                game.hold(dice.choice((AHEAD, BACK, UP, DOWN)))
                if dice.random() < 0.1:
                    game.press_kick()
                    game.release()
            game.update(TICK)
            places = [d.place for d in game.defenders] + [game.place]
            assert len(set(places)) == len(places)
            assert all(on_pitch(place) for place in places)
            assert game.keeper in SPOTS


def test_the_goalkeeper_reacts_then_goes_to_the_aim():
    for name, level in LEVELS_OF_PLAY.items():
        game = attack(place=(1, 3), keeper=2, level=name)
        shoot(game, 8, 4, frozen=False)
        times = []
        while game.state == FLIGHT:
            before = game.keeper
            game.update(TICK)
            if game.keeper != before:
                times.append(game.ticks * TICK)
        start = game.ticks * TICK - 10 / ball_speed(8)
        assert times[0] - start == pytest.approx(level.react, abs=0.03)
        assert times[1] - times[0] == pytest.approx(level.dive, abs=0.02)
        assert kinds(game)[-1] == "save"


def test_from_near_the_goalkeeper_is_too_late():
    for name in LEVELS_OF_PLAY:
        game = attack(place=(9, 3), keeper=2, level=name)
        shoot(game, BEST, 4, frozen=False)
        game.update(1)
        assert "goal" in kinds(game), name


def test_the_goalkeeper_claims_a_ball_right_in_front():
    game = attack(place=(10, 3))
    game.update(KEEPER_CLAIMS - 0.05)
    assert kinds(game) == ["claims"]
    game.update(0.1)
    assert "claimed" in kinds(game)
    for place in ((10, 5), (8, 3)):          # too far to the side, or away
        game = attack(place=place, keeper=2)
        game.update(1)
        assert game.state == LIVE


# ---- clocks and turns ----------------------------------------------------
def test_an_attack_takes_at_most_so_long():
    game = attack()
    game.update(ATTACK + 0.05)
    assert [e[1] for e in game.events if e[0] == "hurry"] == [5, 4, 3, 2, 1]
    assert "too slow" in kinds(game)


def test_sides_take_turns_and_change_ends():
    game = attack(half_seconds=60)
    assert game.way == 1
    game.finish("save")
    game.update(1.3)
    assert game.team == 1 and game.way == -1 and game.place[0] == OWN_HALF
    game.finish("goal")
    game.update(1.3)
    assert game.team == 0 and game.place == CENTER
    game.begin()
    game.clock = 0.05
    game.update(1.5)
    assert game.half == 2 and game.team == 1 and game.way == 1
    assert game.place == CENTER and game.clock == 60
    assert game.state == READY


def test_a_shot_on_its_way_still_counts_after_time():
    game = attack(place=(8, 3), keeper=2)
    shoot(game, 7, 4)
    game.clock = 0.05
    game.update(1)
    assert game.scores == [1, 0]
    game.update(1)
    assert game.half == 2


@pytest.mark.parametrize("shootout", [True, False])
def test_ties(shootout):
    game = attack(shootout=shootout)
    game.half, game.clock = 2, 0.01
    game.update(2)
    assert game.shootout == shootout
    assert game.state == (READY if shootout else OVER)
    if shootout:
        assert game.team == 0 and game.place == PENALTY
        assert not game.defenders
    else:
        assert game.winner is None


def penalties(results):
    """Play a shootout with these results. Returns the kicks it took."""
    game = Game(Rules(half_seconds=0), 1)
    for number, good in enumerate(results):
        assert game.state != OVER, number
        game.begin()
        assert game.team == number % 2
        game.keeper, game.keeper_wait = 2, 1e9
        shoot(game, 7 if good else 10, 4)
        game.update(3)
    return game


def test_a_shootout_ends_when_it_is_settled():
    game = penalties([1, 0, 1, 0, 1, 0])
    assert game.state == OVER and game.winner == 0 and game.kicks == [3, 3]
    game = penalties([0, 1] * 3)
    assert game.state == OVER and game.winner == 1
    game = penalties([1, 1] * 5)
    assert game.state != OVER
    game = penalties([1, 1] * 5 + [1])
    assert game.state != OVER                # Visitor may still answer
    game = penalties([1, 1] * 5 + [1, 0])
    assert game.state == OVER and game.winner == 0
    game = penalties([1, 1] * 5 + [0, 1])
    assert game.state == OVER and game.winner == 1
    assert game.scores == [0, 0]


def test_in_a_penalty_the_arrows_only_aim():
    game = Game(Rules(drill="penalties"), 1)
    game.begin()
    game.hold(AHEAD)
    game.update(0.5)
    assert game.place == PENALTY
    game.hold(None)
    game.update(STEP)
    game.hold(UP)
    game.hold(None)
    assert game.aim == 4 and game.place == PENALTY
    game.next_aim()
    assert game.aim == 2


# ---- the computer --------------------------------------------------------
def test_the_computer_plays_by_the_same_rules():
    ends = set()
    for seed in range(40):
        game = Game(Rules(solo=True), seed)
        game.team = 1
        game.set_up(CENTER)
        while game.state != SHOW:
            before = game.place
            game.update(TICK)
            assert distance(before, game.place) <= 1
            assert game.ticks < 4000
        ends.add(game.ended)
    assert {"goal", "tackle"} <= ends


def test_you_can_keep_goal():
    game = Game(Rules("easy", drill="keeper"), 3)
    assert game.you_keep and game.team == 1
    game.pilot = None                        # nobody shoots now
    game.dive(1)
    assert game.keeper == 3                  # not before the start
    game.dive(0)
    game.begin()
    game.keeper_wait = 0.0
    game.dive(1)
    game.dive(0)
    game.update(1)
    assert game.keeper == 4
    game.dive(-1)
    game.update(1)
    assert game.keeper == 2


def test_your_goalkeeper_can_move_right_after_the_kick():
    game = Game(Rules("challenging", drill="keeper"), 3)
    while game.state != FLIGHT:
        game.update(TICK)
    game.keeper = 3
    game.dive(1)
    assert game.keeper == 4


def test_a_goalkeeper_who_moves_to_the_note_saves_more():
    saved = {}
    for reaction in (None, 0.3):
        saved[reaction] = 0
        for seed in range(80):
            game = Game(Rules("easy", drill="keeper"), seed)
            since = 0.0
            while game.state != SHOW:
                game.update(TICK)
                if game.state == FLIGHT and reaction:
                    since += TICK
                    if since > reaction:
                        game.dive((game.shot.aim > game.keeper)
                                  - (game.shot.aim < game.keeper))
            saved[reaction] += game.ended == "save"
    assert saved[None] < 45 and saved[0.3] > 70


def test_whole_games_end():
    for seed in range(6):
        game = Game(Rules(solo=True, keep=False, half_seconds=60), seed)
        dice = random.Random(seed)
        while game.state != OVER:
            if game.team == 0 and game.ticks % 20 == 0:
                game.begin()
                game.hold(dice.choice((AHEAD, AHEAD, UP, DOWN)))
                if dice.random() < 0.2:
                    game.press_kick()
            game.update(TICK)
            assert game.ticks < 90000
        assert game.winner is not None


def test_the_same_seed_and_presses_give_the_same_game():
    def play(seed, step):
        game = Game(Rules("challenging", 3, 60, solo=True), seed)
        log, dice = [], random.Random(1)
        for _ in range(500):
            if game.team == 0:
                game.begin()
                game.hold(dice.choice((AHEAD, UP, DOWN, None)))
                if dice.random() < 0.2:
                    game.press_kick()
                if dice.random() < 0.3:
                    game.release()
            else:
                game.dive(dice.choice((-1, 0, 1)))
            for _ in range(round(0.2 / step)):
                game.update(step)
            log += game.take_events()
        return log, game.scores, game.clock, game.place
    assert play(4, 0.01) == play(4, 0.05) == play(4, 0.002)
    assert play(4, 0.01) != play(5, 0.01)


def test_nobody_moves_in_a_pause():
    game = attack((6, 3))
    game.finish("save")
    assert game.state not in MOVING
    before = game.clock, game.place
    game.hold(UP)
    game.update(0.5)
    assert (game.clock, game.place) == before and COLUMNS == 11
