"""Draws the pitch, its lights and its numbers."""
import pygame

import classic
from game import (BEST, COLUMNS, FLIGHT, GOAL, LEVELS, LOOSE, METER, MIDDLE,
                  ROWS, SPOTS, Game)
from panel import BLACK, BOARD, RED, WHITE, YELLOW, Panel

BLUE, PALE, PURPLE = (90, 170, 255), (240, 240, 250), (230, 130, 255)
ORANGE, LINE = (255, 160, 60), (70, 130, 80)
WIDE, HIGH = 84, 66                          # between two lights
MIDDLE_X, BOTTOM = 600, 650
# Each defender has its own shape as well as its own colour.
SHAPES = (("frame", BLUE), ("ring", PALE), ("open diamond", PURPLE))


def spot(game: Game, place: tuple) -> tuple[int, int]:
    """Where a square is in the picture. Sides change ends at half time."""
    return (round(MIDDLE_X + game.way * (place[0] - COLUMNS // 2) * WIDE),
            round(BOTTOM - place[1] * HIGH))


class Pitch(Panel):
    CASE = (24, 86, 52)
    TRIM = (190, 235, 180)

    def draw(self, surface, game: Game) -> None:
        self.scoreboard(surface, game)
        self.lines(surface)
        for column in range(COLUMNS):
            for row in range(ROWS):
                self.light(surface, spot(game, (column, row)), "off")
        self.goal(surface, game)
        for number, defender in enumerate(game.defenders):
            shape, color = SHAPES[number]
            place = spot(game, defender.place)
            self.light(surface, place, shape, color, 20)
            if defender.reach > 0:
                self.text(surface, "!", place, 36, YELLOW)
        self.light(surface, spot(game, game.place), "dot", RED, 19)
        self.ball(surface, game)
        self.meter(surface, game)

    def scoreboard(self, surface, game) -> None:
        if game.practice:
            self.text(surface, "PRACTICE", (600, 72), 46)
            return
        self.window(surface, (250, 24), "HOME", f"{game.scores[0]:2d}", 28)
        self.window(surface, (950, 24), "VISITOR", f"{game.scores[1]:2d}",
                    28)
        if game.shootout:
            a, b = game.kick_goals
            self.text(surface, "PENALTIES", (600, 44), 26)
            self.text(surface, f"{a} to {b}", (600, 84), 36)
        else:
            left = int(game.clock + 0.99)
            self.window(surface, (520, 24), "TIME",
                        f"{left // 60}:{left % 60:02d}", 28)
            self.window(surface, (700, 24), "HALF", str(game.half), 28)
        x = 130 if game.team == 0 else 1070      # who has the ball
        self.light(surface, (x, 72), "right" if game.way > 0 else "left",
                   YELLOW, 16)

    def lines(self, surface) -> None:
        color = WHITE if self.contrast else LINE
        left = MIDDLE_X - COLUMNS * WIDE // 2
        top = BOTTOM - ROWS * HIGH + HIGH // 2
        pygame.draw.rect(surface, color, (left, top, COLUMNS * WIDE,
                                          ROWS * HIGH), 3)
        pygame.draw.line(surface, color, (MIDDLE_X, top),
                         (MIDDLE_X, top + ROWS * HIGH), 2)
        pygame.draw.circle(surface, color,
                           (MIDDLE_X, BOTTOM - MIDDLE * HIGH), 90, 2)
        for x in (left, left + (COLUMNS - 3) * WIDE):
            pygame.draw.rect(surface, color, (
                x, BOTTOM - 5 * HIGH + HIGH // 2, 3 * WIDE, 5 * HIGH), 2)

    def goal(self, surface, game) -> None:
        """Both goals, the aim, and the goalkeeper of the one attacked."""
        for column in (-1, GOAL):
            x, high = spot(game, (column, SPOTS[-1]))
            low = spot(game, (column, SPOTS[0]))[1]
            pygame.draw.rect(surface, WHITE, (
                x - 28, high - HIGH // 2, 56, low - high + HIGH), 3)
        # Nobody can see where the computer aims until it shoots.
        if game.state == FLIGHT or not game.computer_has_ball:
            x, y = spot(game, (GOAL, game.aim))
            pygame.draw.rect(surface, YELLOW, (x - 24, y - 29, 48, 58), 4)
        self.light(surface, spot(game, (GOAL, game.keeper)), "bars", ORANGE,
                   18)
        if game.keeper_claim > 0:
            self.text(surface, "!", spot(game, (GOAL, game.keeper)), 36,
                      YELLOW)

    def ball(self, surface, game) -> None:
        if game.state in (FLIGHT, LOOSE) and game.ball:
            self.light(surface, spot(game, game.ball), "cross"
                       if game.state == LOOSE else "dot", YELLOW, 13)
        elif game.ball is None:
            x, y = spot(game, game.place)
            self.light(surface, (x + 20 * game.way, y + 18), "dot", YELLOW,
                       7)

    def meter(self, surface, game) -> None:
        """Ten lights above the pitch. The best one is marked."""
        hidden = game.computer_has_ball
        level = game.power if game.state == METER and not hidden else 0
        left = 420
        self.text(surface, "SHOOTS!" if hidden and game.state == METER
                  else "POWER", (left - 60, 160), 18)
        for n in range(LEVELS):
            cell = pygame.Rect(left + n * 40, 146, 34, 28)
            color = (90, 60, 60) if n >= BEST else (46, 22, 26)
            if n < level:
                color = self.lit(YELLOW if self.contrast or n == BEST - 1
                                 else RED)
            pygame.draw.rect(surface, color, cell)
            if n == BEST - 1:
                pygame.draw.rect(surface, WHITE, cell.inflate(6, 8), 3)

    # ---- the original game -----------------------------------------------
    def original(self, surface, game) -> None:
        """Twenty lights, the goal and the digits."""
        def place(where):
            return 600 + (where[0] - 2) * 150, 600 - where[1] * 110

        color = WHITE if self.contrast else LINE
        pygame.draw.rect(surface, color, (215, 212, 770, 452), 3)
        pygame.draw.rect(surface, color, (375, 212, 450, 165), 2)
        pygame.draw.arc(surface, color, (510, 590, 180, 150), 0, 3.15, 2)
        scored = game.state == classic.PAUSE and game.ball == classic.GOAL
        net = pygame.Rect(520, 160, 160, 52)
        pygame.draw.rect(surface, YELLOW if scored else color, net,
                         0 if scored else 3)
        for x in range(545, 680, 25):
            pygame.draw.line(surface, color, (x, 160), (x, 211), 1)
        for column in range(classic.COLUMNS):
            for row in range(classic.ROWS):
                x, y = place((column, row))
                self.light(surface, (x, y), "off")
                if (column, row) in classic.SPOTS:   # a kick can go in
                    pygame.draw.line(surface, color, (x - 20, y + 34),
                                     (x + 20, y + 34), 3)
        for man in game.men.values():
            self.light(surface, place(man), "frame", BLUE, 20)
        if game.keeper:
            self.light(surface, place(game.keeper), "ring", ORANGE, 20)
        self.light(surface, place(game.place),
                   "dot" if game.ball is None else "open diamond", RED, 22)
        if game.ball and not scored:
            self.light(surface, place(game.ball), "dot", YELLOW, 12)
        for x, words, number in ((300, "VISITOR", game.scores[0]),
                                 (480, "HALF", game.half),
                                 (690, "MINUTES", game.minutes),
                                 (900, "HOME", game.scores[1])):
            self.window(surface, (x, 24), words, f"{number:2d}", 28)
        x = 180 if game.team == classic.VISITOR else 1020
        self.light(surface, (x, 72), "right" if x < 600 else "left", YELLOW,
                   16)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (24, 86, 52), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (100, 100, 824, 824), border_radius=80)
    pygame.draw.rect(big, WHITE, (200, 220, 624, 330), 36)
    for x in range(290, 800, 90):
        pygame.draw.line(big, (120, 120, 120), (x, 256), (x, 548), 8)
    for y in (340, 430):
        pygame.draw.line(big, (120, 120, 120), (236, y), (788, y), 8)
    pygame.draw.circle(big, YELLOW, (512, 710), 130)
    pygame.draw.circle(big, RED, (512, 710), 48)


assert BOARD.right > MIDDLE_X + 6 * WIDE + 28
