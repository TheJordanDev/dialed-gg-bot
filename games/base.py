import json
from abc import ABC, abstractmethod


class Game(ABC):
    @property
    @abstractmethod
    def challenges_url(self) -> str: ...

    @property
    @abstractmethod
    def scores_url(self) -> str: ...

    @property
    @abstractmethod
    def headers(self) -> dict: ...

    @property
    @abstractmethod
    def data_column(self) -> str: ...

    @property
    @abstractmethod
    def url_slug(self) -> str: ...

    @property
    @abstractmethod
    def label(self) -> str: ...

    @property
    @abstractmethod
    def color(self) -> int: ...

    @property
    @abstractmethod
    def max_score(self) -> int: ...

    @abstractmethod
    def make_data(self, amount: int, mode: str = "easy") -> list: ...

    # --- overridable behaviour ---

    @property
    def query_params(self) -> dict:
        return {"select": "*"}

    def serialize_data(self, data: list):
        return json.dumps(data)

    def build_body(self, record: dict):
        return [record]
