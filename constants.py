import os
from dotenv import load_dotenv

load_dotenv()

DISCORD_TOKEN = os.environ["DISCORD_TOKEN"]
APP_ID = os.environ["APP_ID"]

AUDIO_SUPABASE_URL = os.environ["AUDIO_SUPABASE_URL"]
AUDIO_SUPABASE_KEY = os.environ["AUDIO_SUPABASE_KEY"]

COLOR_SUPABASE_URL = os.environ["COLOR_SUPABASE_URL"]
COLOR_SUPABASE_KEY = os.environ["COLOR_SUPABASE_KEY"]

TIME_SUPABASE_URL = os.environ["TIME_SUPABASE_URL"]
TIME_SUPABASE_KEY = os.environ["TIME_SUPABASE_KEY"]

def _headers(key):
    return {
        "ApiKey": key,
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json",
        "Origin": "https://dialed.gg"
    }

AUDIO_HEADERS = _headers(AUDIO_SUPABASE_KEY)
COLOR_HEADERS = _headers(COLOR_SUPABASE_KEY)
TIME_HEADERS  = _headers(TIME_SUPABASE_KEY)

AUDIO_CHALLENGES_URL = f"{AUDIO_SUPABASE_URL}/rest/v1/challenges"
AUDIO_SCORES_URL     = f"{AUDIO_SUPABASE_URL}/rest/v1/challenge_scores"

COLOR_CHALLENGES_URL = f"{COLOR_SUPABASE_URL}/rest/v1/challenges"
COLOR_SCORES_URL     = f"{COLOR_SUPABASE_URL}/rest/v1/challenge_scores"

TIME_CHALLENGES_URL = f"{TIME_SUPABASE_URL}/rest/v1/time_challenges"
TIME_SCORES_URL     = f"{TIME_SUPABASE_URL}/rest/v1/time_challenge_scores"
