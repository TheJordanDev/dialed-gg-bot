import random
from games.base import Game
from constants import TIME_HEADERS, TIME_CHALLENGES_URL, TIME_SCORES_URL

_RANGES = {
    "easy": (1000, 3500),
    "hard": (500,  6000),
}

class TimeGame(Game):
    @property
    def challenges_url(self): return TIME_CHALLENGES_URL

    @property
    def scores_url(self): return TIME_SCORES_URL

    @property
    def headers(self): return TIME_HEADERS

    @property
    def data_column(self): return "stimulus_data"

    @property
    def url_slug(self): return "time"

    @property
    def label(self): return "Time"

    @property
    def color(self): return 0x9B59B6  # purple

    @property
    def max_score(self): return 50

    def make_data(self, amount, mode="easy"):
        lo, hi = _RANGES.get(mode, _RANGES["easy"])
        return [random.randint(lo, hi) for _ in range(amount)]

    def serialize_data(self, data):
        return data  # sent as a native array, not a JSON string

    def build_body(self, record):
        return record  # plain object, no array wrapper
