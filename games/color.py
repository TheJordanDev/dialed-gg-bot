import random
from games.base import Game
from constants import COLOR_HEADERS, COLOR_CHALLENGES_URL, COLOR_SCORES_URL


class ColorGame(Game):
    @property
    def challenges_url(self): return COLOR_CHALLENGES_URL

    @property
    def scores_url(self): return COLOR_SCORES_URL

    @property
    def headers(self): return COLOR_HEADERS

    @property
    def data_column(self): return "colors"

    @property
    def url_slug(self): return "color"

    @property
    def label(self): return "Color"

    @property
    def color(self): return 0xF4A261  # orange

    @property
    def max_score(self): return 50

    @property
    def query_params(self):
        return {"columns": f'"code","{self.data_column}","mode","creator_name"', "select": "*"}

    def make_data(self, amount, mode="easy"):  # noqa: ARG002
        return [[random.randint(0, 360), random.randint(50, 100), random.randint(40, 80)]
                for _ in range(amount)]
