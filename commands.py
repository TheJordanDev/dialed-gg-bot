from game_manager import GameManager, GAMES
from games.base import Game

DIALED_URL = "https://dialed.gg"


def _room_link(game, code):
    return f"{DIALED_URL}/{game.url_slug}?c={code}"


def _buttons(game, code, game_type):
    return [{
        "type": 1,
        "components": [
            {
                "type": 2,
                "label": "Play",
                "style": 5,
                "url": _room_link(game, code)
            },
            {
                "type": 2,
                "label": "Refresh Scores",
                "style": 2,
                "custom_id": f"dialed-gg-refresh:{game_type}:{code}"
            }
        ]
    }]


def _new_game_embed(game, code, mode):
    return {
        "title": "New Game",
        "url": _room_link(game, code),
        "color": game.color,
        "fields": [
            {"name": "Code",       "value": f"`{code}`",       "inline": True},
            {"name": "Type",       "value": game.label,        "inline": True},
            {"name": "Difficulty", "value": mode.capitalize(), "inline": True},
        ],
        "footer": {"text": _room_link(game, code)}
    }


def _scores_embed(game: Game, code: str, scores: list):
    if scores:
        lines = [
            f"`{i + 1}.` **{s['name']}** — {s['score']}*/{game.max_score}*" for i, s in enumerate(scores[:10])
        ]
        description = "\n".join(lines)
    else:
        description = "No scores yet"

    return {
        "title": f"Leaderboard — `{code}`",
        "color": game.color,
        "description": description,
        "footer": {"text": _room_link(game, code)}
    }


class Commands:
    async def dispatch(self, session, interaction, headers):
        if interaction["type"] == 2:  # Slash command
            name = interaction["data"]["name"]
            if name == "dialed-gg":
                await self.new_game(session, interaction, headers)

        elif interaction["type"] == 3:  # Button
            cid = interaction["data"]["custom_id"]
            if cid.startswith("dialed-gg-refresh:"):
                await self.refresh_score(session, interaction, headers)

    async def new_game(self, session, interaction, headers):
        opts = {o["name"]: o["value"] for o in interaction["data"].get("options", [])}
        game_type = opts.get("type", "audio")
        mode = opts.get("difficulty", "easy")
        code = await GameManager.create_session(session, game_type, mode)
        game = GAMES[game_type]

        await session.post(
            f"https://discord.com/api/v10/interactions/{interaction['id']}/{interaction['token']}/callback",
            json={
                "type": 4,
                "data": {
                    "embeds": [_new_game_embed(game, code, mode)],
                    "components": _buttons(game, code, game_type)
                }
            }, headers=headers)

    async def refresh_score(self, session, interaction, headers):
        _, game_type, code = interaction["data"]["custom_id"].split(":", 2)
        scores = await GameManager.get_scores(session, code, game_type)

        # Sort the scores by score descending, then by creation time ascending
        scores.sort(key=lambda s: (-s["score"], s["created_at"]))

        game = GAMES[game_type]

        await session.post(
            f"https://discord.com/api/v10/interactions/{interaction['id']}/{interaction['token']}/callback",
            json={
                "type": 7,
                "data": {
                    "embeds": [_scores_embed(game, code, scores)],
                    "components": _buttons(game, code, game_type)
                }
            }, headers=headers)
