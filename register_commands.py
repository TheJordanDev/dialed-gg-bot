import httpx
from constants import DISCORD_TOKEN, APP_ID

httpx.post(
    f"https://discord.com/api/v10/applications/{APP_ID}/commands",
    json={
        "name": "dialed-gg",
        "description": "Start a new game",
        "type": 1,
        "options": [
            {
                "name": "type",
                "description": "Game type",
                "type": 3,
                "required": True,
                "choices": [
                    {"name": "Audio", "value": "audio"},
                    {"name": "Color", "value": "color"},
                    {"name": "Time",  "value": "time"},
                    {"name": "Shape", "value": "shape"}
                ]
            },
            {
                "name": "difficulty",
                "description": "Difficulty",
                "type": 3,
                "required": True,
                "choices": [
                    {"name": "Easy", "value": "easy"},
                    {"name": "Hard", "value": "hard"},
                    {"name": "Brutal", "value": "brutal"}
                ]
            }
        ]
    },
    headers={"Authorization": f"Bot {DISCORD_TOKEN}"}
)
