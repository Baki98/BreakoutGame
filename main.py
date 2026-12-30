import arcade
from constants import *
from player import Paddle, Ball


class BreakoutGame(arcade.Window):
    def __init__(self):
        super().__init__(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
        arcade.set_background_color(arcade.color.BLACK)

        self.score = 0
        self.lives = START_LIVES
        self.game_state = "START"  # Mögliche Zustände: START, PLAYING, GAME_OVER, WIN

        # --- SCHNITTSTELLE: Platzhalter für Objekte von Eric & Lelas ---
        self.paddle = None  # Kommt von Eric
        self.ball = None  # Kommt von Eric
        self.brick_list = None  # Kommt von Lelas

        # Arcade zeichnet Figuren nur über Listen (SpriteList)
        self.paddle_list = None
        self.ball_list = None

    def setup(self):
        """Setzt das Spiel komplett auf Anfang zurück."""
        self.score = 0
        self.lives = START_LIVES
        self.game_state = "START"

        # Neuer Schläger
        self.paddle = Paddle()
        self.paddle_list = arcade.SpriteList()
        self.paddle_list.append(self.paddle)

        # Neuer Ball
        self.new_ball()

        # --- HIER SPÄTER EINFÜGEN (Baki): alle Steine ---

    def new_ball(self):
        """Erzeugt einen neuen Ball an der Startposition."""
        self.ball = Ball()
        self.ball_list = arcade.SpriteList()
        self.ball_list.append(self.ball)

    def on_draw(self):
        self.clear()

        if self.game_state == "START":
            arcade.draw_text("BREAKOUT", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 40,
                             arcade.color.WHITE, 40, anchor_x="center")
            arcade.draw_text("Drücke LEERTASTE zum Starten", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 20,
                             arcade.color.LIGHT_GRAY, 20, anchor_x="center")

        elif self.game_state == "PLAYING":
            self.paddle_list.draw()
            self.ball_list.draw()
            # --- HIER SPÄTER EINFÜGEN (Baki): Steine und Anzeige zeichnen ---
            arcade.draw_text("Spiel läuft! (Warte auf Steine)",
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

        # Schläger und Ball bewegen, Ball prallt am Schläger ab
        self.paddle.update(delta_time)
        self.ball.update(delta_time)
        self.ball.check_paddle_collision(self.paddle)

        # Ball unten verloren -> ein Leben weniger, neuer Ball
        if self.ball.is_out_of_bottom():
            self.lives -= 1
            self.new_ball()

        # --- HIER SPÄTER EINFÜGEN: ---
        # Lelas: Steintreffer, Punkte, Ball abprallen lassen (bounce() kommt von Eric)

        # --- NIEDERLAGE: keine Leben mehr ---
        if self.lives <= 0:
            self.game_state = "GAME_OVER"

        # --- HIER SPÄTER EINFÜGEN (Baki): Sieg, wenn alle Steine weg sind ---

    def on_key_press(self, key, modifiers):
        if key == arcade.key.SPACE and self.game_state == "START":
            self.game_state = "PLAYING"

        elif key == arcade.key.R and self.game_state in ["GAME_OVER", "WIN"]:
            self.setup()
            self.game_state = "PLAYING"

        elif self.game_state == "PLAYING":
            if key in [arcade.key.LEFT, arcade.key.A]:
                self.paddle.move_left()
            elif key in [arcade.key.RIGHT, arcade.key.D]:
                self.paddle.move_right()

    def on_key_release(self, key, modifiers):
        if key in [arcade.key.LEFT, arcade.key.RIGHT, arcade.key.A, arcade.key.D]:
            self.paddle.stop()


if __name__ == "__main__":
    game = BreakoutGame()
    game.setup()
    arcade.run()
