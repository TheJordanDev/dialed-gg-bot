import random
from games.base import Game
from constants import SHAPE_HEADERS, SHAPE_CHALLENGES_URL, SHAPE_SCORES_URL

_SIDES = [0, 3, 4, 5, 6, -3, -4, -5, -6]

_MEMORIZE_MS = {"easy": 4000, "hard": 2000, "brutal": 1500}


class ShapeGame(Game):
    @property
    def challenges_url(self): return SHAPE_CHALLENGES_URL

    @property
    def scores_url(self): return SHAPE_SCORES_URL

    @property
    def headers(self): return SHAPE_HEADERS

    @property
    def data_column(self): return "stimulus_data"

    @property
    def url_slug(self): return "shape"

    @property
    def label(self): return "Shape"

    @property
    def color(self): return 0xE74C3C  # red

    @property
    def max_score(self): return 50

    def make_data(self, amount, mode="easy"):
        return [
            {
                "sides":    random.choice(_SIDES),
                "scale":    round(0.8 + random.random() * 0.35, 3),
                "rotation": 0,
                "x":        round(0.3 + random.random() * 0.5, 3),
                "y":        round(0.3 + random.random() * 0.5, 3),
            }
            for _ in range(amount)
        ]

    def serialize_data(self, data):
        return data  # native JSON array of objects

    def build_body(self, record):
        return record  # plain object, no array wrapper
