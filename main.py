import arcade
from constants import *


class BreakoutGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(arcade.color.BLACK)

        self.score = 0
        self.lives = START_LIVES
        self.game_state = "START"  # START, PLAYING, GAME_OVER, WIN

        # Platzhalter für Person 1 & Person 2
        self.paddle = None
        self.ball = None
        self.brick_list = None

    def setup(self):
        """Setzt das Spiel komplett auf Anfang zurück."""
        self.score = 0
        self.lives = START_LIVES
        self.game_state = "START"

        # Später einfügen:
        # self.paddle = Paddle()
        # self.ball = Ball()
        # self.brick_list = create_bricks()

    def on_draw(self):
        self.clear()

        if self.game_state == "START":
            arcade.draw_text("BREAKOUT", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 40,
                             arcade.color.WHITE, 40, anchor_x="center")
            arcade.draw_text("Drücke LEERTASTE zum Starten", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 20,
                             arcade.color.LIGHT_GRAY, 20, anchor_x="center")

        elif self.game_state == "PLAYING":
            # Später einfügen (Person 1 & 2):
            # self.paddle.draw()
            # self.ball.draw()
            # self.brick_list.draw()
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

        # Später: Bewegung & Kollisionen (Person 1 & 2)

        # Niederlage prüfen
        if self.lives <= 0:
            self.game_state = "GAME_OVER"

        # Sieg prüfen (aktivieren, sobald brick_list eingebaut ist):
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
                pass  # Später: self.paddle.move_left()
            elif key in [arcade.key.RIGHT, arcade.key.D]:
                pass  # Später: self.paddle.move_right()

    def on_key_release(self, key, modifiers):
        if key in [arcade.key.LEFT, arcade.key.RIGHT, arcade.key.A, arcade.key.D]:
            pass  # Später: self.paddle.stop()


if __name__ == "__main__":
    game = BreakoutGame()
    game.setup()
    arcade.run()