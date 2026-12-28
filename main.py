import arcade
from constants import *
from player import Paddle
from player import Paddle, Ball

class BreakoutGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(arcade.color.BLACK)

        self.score = 0
        self.lives = START_LIVES
        self.game_state = "START"  # Mögliche Zustände: START, PLAYING, GAME_OVER, WIN

        # --- SCHNITTSTELLE: Platzhalter für Objekte von Person 1 & 2 ---
        self.paddle = None      # Kommt von Person 2
        self.ball = None        # Kommt von Person 1
        self.brick_list = None  # Kommt von Person 2

    def setup(self):

        self.score = 0
        self.lives = START_LIVES
        self.game_state = "START"

        # --- HIER SPÄTER EINFÜGEN (Übergabe von Person 1 & 2): ---
        self.paddle = Paddle()
        self.paddle_list = arcade.SpriteList()
        self.paddle_list.append(self.paddle)

        self.ball = Ball()
        self.ball_list = arcade.SpriteList()
        self.ball_list.append(self.ball)

        # self.brick_list = create_bricks()  # Person 2

    def on_draw(self):
        self.clear()

        if self.game_state == "START":
            arcade.draw_text("BREAKOUT", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 40,
                             arcade.color.WHITE, 40, anchor_x="center")
            arcade.draw_text("Drücke LEERTASTE zum Starten", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 20,
                             arcade.color.LIGHT_GRAY, 20, anchor_x="center")

        elif self.game_state == "PLAYING":
            # HIER SPÄTER EINFÜGEN (Zeichnen der Objekte von Person 1 & 2):
            self.paddle_list.draw()
            self.ball_list.draw()
            # self.brick_list.draw()   # Person 2

            # draw_hud(self.score, self.lives)
            arcade.draw_text("Spiel läuft! (Warte auf Ball, Schläger & Steine)",
                             SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2,
                             arcade.color.CYAN, 18, anchor_x="center")

        elif self.game_state == "GAME_OVER":
            arcade.draw_text("GAME OVER", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 40,
                             arcade.color.RED, 40, anchor_x="center")
            arcade.draw_text(f"Punkte: {self.score} | Drücke R für Neustart",
                             SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 20,
                             arcade.color.WHITE, 20, anchor_x="center")

        elif self.game_state == "WIN":
            arcade.draw_text("GEWONNEN!", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 40,
                             arcade.color.GREEN, 40, anchor_x="center")
            arcade.draw_text(f"Punkte: {self.score} | Drücke R für Neustart",
                             SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 20,
                             arcade.color.WHITE, 20, anchor_x="center")


    def on_update(self, delta_time):
        if self.game_state != "PLAYING":
            return

        # --- HIER SPÄTER EINFÜGEN (Logik von Person 1 & 2): ---
        self.ball.update(delta_time)
        self.ball.check_paddle_collision(self.paddle)

        if self.ball.is_out_of_bottom():
            self.ball = Ball()
            self.ball_list.clear()
            self.ball_list.append(self.ball)

        self.paddle.update(delta_time)

        if self.lives <= 0:
            self.game_state = "GAME_OVER"

        # if self.brick_list is not None and len(self.brick_list) == 0:
        #     self.game_state = "WIN"

    def on_key_press(self, key, modifiers):

        if key == arcade.key.SPACE and self.game_state == "START":
            self.game_state = "PLAYING"

        elif key == arcade.key.R and self.game_state in ["GAME_OVER", "WIN"]:
            self.setup()
            self.game_state = "PLAYING"

        elif self.game_state == "PLAYING":
            if key in [arcade.key.LEFT, arcade.key.A]:
                pass  # Später (Person 2): self.paddle.move_left()
            elif key in [arcade.key.RIGHT, arcade.key.D]:
                pass  # Später (Person 2): self.paddle.move_right()

    def on_key_release(self, key, modifiers):
        if key in [arcade.key.LEFT, arcade.key.RIGHT, arcade.key.A, arcade.key.D]:
            pass  # Später (Person 2): self.paddle.stop()



if __name__ == "__main__":
    game = BreakoutGame()
    game.setup()
    arcade.run()