import json
import os
import random
import sys

import pygame

pygame.init()

WIDTH, HEIGHT = 900, 640
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Math Blitz")
clock = pygame.time.Clock()

FONT_HUGE = pygame.font.SysFont("arial", 72, bold=True)
FONT_BIG = pygame.font.SysFont("arial", 48, bold=True)
FONT_MED = pygame.font.SysFont("arial", 30, bold=True)
FONT_SMALL = pygame.font.SysFont("arial", 22)

BG = (18, 20, 38)
PANEL = (34, 38, 66)
PANEL_HOVER = (50, 56, 92)
WHITE = (240, 240, 245)
MUTED = (150, 155, 185)
ACCENT = (0, 190, 255)
GOLD = (255, 200, 60)
GREEN = (60, 200, 110)
RED = (240, 85, 85)

TOTAL_ROUNDS = 3
QUESTIONS_PER_ROUND = 2
START_LIVES = 3
DIFFICULTIES = [("Easy", 20), ("Normal", 12), ("Hard", 7)]  # seconds per question
ROUND_NAMES = {
    1: "Round 1 - Warm Up",
    2: "Round 2 - Sharpen Up",
    3: "Round 3 - Brain Buster",
}
KEY_MAP = {
    pygame.K_1: 0, pygame.K_2: 1, pygame.K_3: 2, pygame.K_4: 3,
    pygame.K_KP1: 0, pygame.K_KP2: 1, pygame.K_KP3: 2, pygame.K_KP4: 3,
}
SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "math_blitz_best.json")


def load_best():
    try:
        with open(SAVE_FILE, "r") as f:
            return int(json.load(f).get("best", 0))
    except (OSError, ValueError, json.JSONDecodeError):
        return 0


def save_best(value):
    try:
        with open(SAVE_FILE, "w") as f:
            json.dump({"best": value}, f)
    except OSError:
        pass  # saving is optional; the game still works


def blit_text(surf, text, font, color, pos, anchor="center"):
    img = font.render(text, True, color)
    rect = img.get_rect()
    setattr(rect, anchor, pos)
    surf.blit(img, rect)


def make_question(round_no):
    """Return (question_text, answer). Answers are always whole, non-negative numbers."""
    if round_no == 1:
        a, b = random.randint(2, 20), random.randint(2, 20)
        if random.random() < 0.5:
            return f"{a} + {b}", a + b
        a, b = max(a, b), min(a, b)
        return f"{a} - {b}", a - b

    if round_no == 2:
        kind = random.choice(["mul", "add", "sub"])
        if kind == "mul":
            a, b = random.randint(3, 12), random.randint(3, 12)
            return f"{a} x {b}", a * b
        a, b = random.randint(20, 99), random.randint(20, 99)
        if kind == "add":
            return f"{a} + {b}", a + b
        a, b = max(a, b), min(a, b)
        return f"{a} - {b}", a - b

    kind = random.choice(["mul", "square", "div"])
    if kind == "mul":
        a, b = random.randint(11, 30), random.randint(3, 12)
        return f"{a} x {b}", a * b
    if kind == "square":
        n = random.randint(11, 25)
        return f"{n} x {n}", n * n
    q, b = random.randint(2, 15), random.randint(3, 12)
    return f"{q * b} / {b}", q


def make_options(answer):
    """Return 4 shuffled choices and the index of the correct one."""
    options = {answer}
    while len(options) < 4:
        cand = answer + random.choice([-1, 1]) * random.randint(1, 12)
        if cand >= 0:
            options.add(cand)
    options = list(options)
    random.shuffle(options)
    return options, options.index(answer)


class Button:
    def __init__(self, x, y, w, h, label, font=FONT_MED):
        self.rect = pygame.Rect(x, y, w, h)
        self.label = label
        self.font = font

    def hit(self, pos):
        return self.rect.collidepoint(pos)

    def draw(self, surf, fill=None, enabled=True):
        hovered = enabled and self.rect.collidepoint(pygame.mouse.get_pos())
        if fill is None:
            fill = PANEL_HOVER if hovered else PANEL
        pygame.draw.rect(surf, fill, self.rect, border_radius=14)
        pygame.draw.rect(surf, ACCENT if hovered else MUTED, self.rect, width=2, border_radius=14)
        blit_text(surf, self.label, self.font, WHITE, self.rect.center)


class Game:
    def __init__(self):
        self.best = load_best()
        self.diff_index = 1
        self.state = "menu"  # menu, playing, feedback, round_end, over
        self.score = 0
        self.correct = 0
        self.lives = START_LIVES
        self.round_no = 1
        self.q_index = 0
        self.new_best = False
        self.stars = 0
        self.question = ""
        self.answer = 0
        self.options = []
        self.correct_idx = 0
        self.selected = None
        self.time_limit_ms = 1000
        self.q_start = 0
        self.feedback = ""
        self.feedback_color = WHITE

        self.menu_start = Button(WIDTH // 2 - 150, 300, 300, 60, "Start Game")
        self.menu_diff = Button(WIDTH // 2 - 150, 380, 300, 60, "")
        self.menu_quit = Button(WIDTH // 2 - 150, 460, 300, 60, "Quit")
        self.answer_buttons = [
            Button(WIDTH // 2 - 230, 320, 200, 80, ""),
            Button(WIDTH // 2 + 30, 320, 200, 80, ""),
            Button(WIDTH // 2 - 230, 420, 200, 80, ""),
            Button(WIDTH // 2 + 30, 420, 200, 80, ""),
        ]
        self.continue_btn = Button(WIDTH // 2 - 130, 560, 260, 55, "Continue")
        self.result_again = Button(WIDTH // 2 - 240, 480, 220, 60, "Play Again")
        self.result_menu = Button(WIDTH // 2 + 20, 480, 220, 60, "Main Menu")

    # ----- game flow -----
    def start_game(self):
        self.score = 0
        self.correct = 0
        self.lives = START_LIVES
        self.round_no = 1
        self.q_index = 0
        self.new_best = False
        self.new_question()

    def new_question(self):
        self.question, self.answer = make_question(self.round_no)
        self.options, self.correct_idx = make_options(self.answer)
        for i, btn in enumerate(self.answer_buttons):
            btn.label = f"{i + 1}    {self.options[i]}"
        base = DIFFICULTIES[self.diff_index][1]
        # Later rounds give slightly less time
        self.time_limit_ms = int((base - (self.round_no - 1) * 1.5) * 1000)
        self.q_start = pygame.time.get_ticks()
        self.selected = None
        self.state = "playing"

    def time_remaining(self):
        elapsed = pygame.time.get_ticks() - self.q_start
        return max(0.0, (self.time_limit_ms - elapsed) / 1000)

    def submit(self, choice):
        """choice is an option index, or None when time runs out."""
        if self.state != "playing":
            return
        self.selected = choice
        if choice is not None and choice == self.correct_idx:
            points = 100 + int(self.time_remaining() * 10)
            self.score += points
            self.correct += 1
            self.feedback = f"Correct!  +{points} points"
            self.feedback_color = GREEN
        else:
            self.lives -= 1
            reason = "Time's up!" if choice is None else "Not quite."
            self.feedback = f"{reason}  The answer was {self.answer}"
            self.feedback_color = RED
        self.state = "feedback"

    def continue_game(self):
        if self.state == "round_end":
            self.new_question()
            return
        if self.state != "feedback":
            return
        if self.lives <= 0:
            self.finish()
            return
        self.q_index += 1
        if self.q_index >= QUESTIONS_PER_ROUND:
            self.q_index = 0
            self.round_no += 1
            if self.round_no > TOTAL_ROUNDS:
                self.finish()
            else:
                self.state = "round_end"
        else:
            self.new_question()

    def finish(self):
        total = TOTAL_ROUNDS * QUESTIONS_PER_ROUND
        ratio = self.correct / total
        self.stars = 3 if ratio >= 0.9 else 2 if ratio >= 0.6 else 1 if ratio >= 0.3 else 0
        self.new_best = self.score > self.best
        if self.new_best:
            self.best = self.score
            save_best(self.best)
        self.state = "over"

    # ----- input -----
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if self.state == "menu":
                    pygame.quit()
                    sys.exit()
                self.state = "menu"
                return
            if self.state == "playing" and event.key in KEY_MAP:
                self.submit(KEY_MAP[event.key])
            elif self.state in ("feedback", "round_end") and event.key in (
                pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE
            ):
                self.continue_game()
            elif self.state == "menu" and event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.start_game()

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = event.pos
            if self.state == "menu":
                if self.menu_start.hit(pos):
                    self.start_game()
                elif self.menu_diff.hit(pos):
                    self.diff_index = (self.diff_index + 1) % len(DIFFICULTIES)
                elif self.menu_quit.hit(pos):
                    pygame.quit()
                    sys.exit()
            elif self.state == "playing":
                for i, btn in enumerate(self.answer_buttons):
                    if btn.hit(pos):
                        self.submit(i)
                        break
            elif self.state in ("feedback", "round_end"):
                if self.continue_btn.hit(pos):
                    self.continue_game()
            elif self.state == "over":
                if self.result_again.hit(pos):
                    self.start_game()
                elif self.result_menu.hit(pos):
                    self.state = "menu"

    def update(self):
        if self.state == "playing" and self.time_remaining() <= 0:
            self.submit(None)

    # ----- drawing -----
    def draw(self):
        screen.fill(BG)
        if self.state == "menu":
            self.draw_menu()
        elif self.state in ("playing", "feedback"):
            self.draw_play()
        elif self.state == "round_end":
            self.draw_round_end()
        elif self.state == "over":
            self.draw_over()

    def draw_menu(self):
        blit_text(screen, "MATH BLITZ", FONT_HUGE, ACCENT, (WIDTH // 2, 150))
        blit_text(screen, "Solve fast. Stay alive. Beat your best.", FONT_SMALL, MUTED, (WIDTH // 2, 215))
        blit_text(screen, f"Best score: {self.best}", FONT_MED, GOLD, (WIDTH // 2, 255))
        self.menu_diff.label = f"Difficulty: {DIFFICULTIES[self.diff_index][0]}"
        for btn in (self.menu_start, self.menu_diff, self.menu_quit):
            btn.draw(screen)
        blit_text(screen, "Click an answer or press 1-4.  Esc returns to the menu.",
                  FONT_SMALL, MUTED, (WIDTH // 2, 580))

    def draw_play(self):
        # HUD
        blit_text(screen, ROUND_NAMES[self.round_no], FONT_MED, ACCENT, (30, 30), "topleft")
        blit_text(screen, f"Question {self.q_index + 1} of {QUESTIONS_PER_ROUND}",
                  FONT_SMALL, MUTED, (30, 70), "topleft")
        blit_text(screen, f"Score: {self.score}", FONT_MED, GOLD, (WIDTH - 30, 30), "topright")
        for i in range(START_LIVES):
            color = RED if i < self.lives else PANEL
            pygame.draw.circle(screen, color, (WIDTH - 40 - i * 34, 80), 12)

        # Timer bar
        if self.state == "playing":
            remaining = self.time_remaining()
            ratio = remaining / (self.time_limit_ms / 1000)
            bar = pygame.Rect(WIDTH // 2 - 300, 120, 600, 14)
            pygame.draw.rect(screen, PANEL, bar, border_radius=7)
            fill = pygame.Rect(bar.x, bar.y, int(bar.width * ratio), bar.height)
            if fill.width > 0:
                pygame.draw.rect(screen, RED if ratio < 0.3 else GREEN, fill, border_radius=7)
            secs = int(remaining) + 1 if remaining > 0 else 0
            blit_text(screen, f"{secs}s", FONT_SMALL, WHITE, (WIDTH // 2, 155))

        # Question
        pygame.draw.rect(screen, PANEL, (WIDTH // 2 - 260, 175, 520, 110), border_radius=20)
        blit_text(screen, f"{self.question} = ?", FONT_HUGE, WHITE, (WIDTH // 2, 232))

        # Answer buttons
        for i, btn in enumerate(self.answer_buttons):
            if self.state == "feedback":
                if i == self.correct_idx:
                    fill = GREEN
                elif i == self.selected:
                    fill = RED
                else:
                    fill = PANEL
                btn.draw(screen, fill=fill, enabled=False)
            else:
                btn.draw(screen)

        if self.state == "feedback":
            blit_text(screen, self.feedback, FONT_MED, self.feedback_color, (WIDTH // 2, 528))
            self.continue_btn.label = "See Results" if self.lives <= 0 else "Continue"
            self.continue_btn.draw(screen)

    def draw_round_end(self):
        blit_text(screen, "Round complete!", FONT_BIG, GREEN, (WIDTH // 2, 200))
        blit_text(screen, f"Next up: {ROUND_NAMES[self.round_no]}", FONT_MED, ACCENT, (WIDTH // 2, 280))
        blit_text(screen, f"Score: {self.score}     Lives left: {self.lives}", FONT_MED, WHITE, (WIDTH // 2, 340))
        self.continue_btn.label = "Start Round"
        self.continue_btn.draw(screen)

    def draw_over(self):
        if self.lives <= 0:
            heading, color = "Game Over", RED
        else:
            heading, color = "All Rounds Complete!", GREEN
        blit_text(screen, heading, FONT_BIG, color, (WIDTH // 2, 140))
        blit_text(screen, f"Final score: {self.score}", FONT_BIG, GOLD, (WIDTH // 2, 230))

        for i in range(3):
            c = GOLD if i < self.stars else PANEL
            pygame.draw.circle(screen, c, (WIDTH // 2 - 60 + i * 60, 310), 20)

        total = TOTAL_ROUNDS * QUESTIONS_PER_ROUND
        blit_text(screen, f"Correct answers: {self.correct} / {total}", FONT_SMALL, WHITE, (WIDTH // 2, 370))
        if self.new_best:
            blit_text(screen, "New best score!", FONT_MED, GOLD, (WIDTH // 2, 420))
        else:
            blit_text(screen, f"Best score: {self.best}", FONT_MED, MUTED, (WIDTH // 2, 420))

        self.result_again.draw(screen)
        self.result_menu.draw(screen)


game = Game()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        game.handle_event(event)

    game.update()
    game.draw()
    pygame.display.flip()
    clock.tick(60)