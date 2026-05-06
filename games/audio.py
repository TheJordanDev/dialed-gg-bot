import random
from games.base import Game
from constants import AUDIO_HEADERS, AUDIO_CHALLENGES_URL, AUDIO_SCORES_URL

class AudioGame(Game):
    @property
    def challenges_url(self): return AUDIO_CHALLENGES_URL

    @property
    def scores_url(self): return AUDIO_SCORES_URL

    @property
    def headers(self): return AUDIO_HEADERS

    @property
    def data_column(self): return "tones"

    @property
    def url_slug(self): return "sound"

    @property
    def label(self): return "Sound"

    @property
    def color(self): return 0x1DB954  # green

    @property
    def max_score(self): return 50

    @property
    def query_params(self):
        return {"columns": f'"code","{self.data_column}","mode","creator_name"', "select": "*"}

    def make_data(self, amount, mode="easy"):  # noqa: ARG002
        return [round(0.1 + random.random() * 0.8, 4) for _ in range(amount)]
