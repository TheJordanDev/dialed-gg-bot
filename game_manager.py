import random
from games.audio import AudioGame
from games.color import ColorGame
from games.time import TimeGame
from games.shape import ShapeGame

_CHARS = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"

GAMES = {
    "audio": AudioGame(),
    "color": ColorGame(),
    "time":  TimeGame(),
    "shape": ShapeGame()
}


class GameManager:
    @staticmethod
    def gen_code():
        return "".join(random.choice(_CHARS) for _ in range(6))

    @staticmethod
    async def create_session(session, game_type, mode, creator_name="Bot"):
        game = GAMES[game_type]

        for _ in range(5):
            code = GameManager.gen_code()
            data = game.serialize_data(game.make_data(5, mode))
            body = game.build_body({"code": code, game.data_column: data, "mode": mode, "creator_name": creator_name})
            r = await session.post(
                game.challenges_url,
                params=game.query_params,
                json=body,
                headers={**game.headers, "Prefer": "return=representation"}
            )
            if r.status == 201:
                return code
            print(f"[create_session] status={r.status} body={await r.json()}")

        raise RuntimeError("Failed to generate a unique game code")

    @staticmethod
    async def get_scores(session, code, game_type):
        game = GAMES[game_type]
        r = await session.get(
            game.scores_url,
            params={"select": "name,score,round_scores,created_at",
                    "challenge_code": f"eq.{code}",
                    "order": "created_at.asc",
                    "limit": 200},
            headers=game.headers
        )
        return await r.json()
