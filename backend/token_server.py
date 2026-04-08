"""
Token Server - generates LiveKit access tokens for the frontend
Run this alongside your agent to serve tokens to the browser client.
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
from livekit.api import AccessToken, VideoGrants
import datetime
import json
import os
import urllib.parse
from dotenv import load_dotenv

load_dotenv()

LIVEKIT_API_KEY    = os.getenv("LIVEKIT_API_KEY", "devkey")
LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET", "secret")
LIVEKIT_URL        = os.getenv("LIVEKIT_URL", "ws://localhost:7880")


def generate_token(room_name: str, participant_name: str) -> str:
    token = (
        AccessToken(LIVEKIT_API_KEY, LIVEKIT_API_SECRET)
        .with_identity(participant_name)
        .with_name(participant_name)
        .with_grants(
            VideoGrants(
                room_join=True,
                room=room_name,
                can_publish=True,
                can_subscribe=True,
            )
        )
        .with_ttl(datetime.timedelta(hours=1))
        .to_jwt()
    )
    return token


class TokenHandler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self._set_cors()
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path != "/token":
            self.send_response(404)
            self.end_headers()
            return

        params = urllib.parse.parse_qs(parsed.query)
        room  = params.get("room",  ["sap-help-room"])[0]
        name  = params.get("name",  ["User"])[0]

        token = generate_token(room, name)

        self.send_response(200)
        self._set_cors()
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps({
            "token": token,
            "url":   LIVEKIT_URL,
        }).encode())

    def _set_cors(self):
        self.send_header("Access-Control-Allow-Origin",  "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def log_message(self, format, *args):
        print(f"[Token Server] {format % args}")


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 8880), TokenHandler)
    print("=" * 50)
    print("  Token Server running on http://localhost:8880")
    print("  Test: http://localhost:8880/token?room=sap-help-room&name=User")
    print("=" * 50)
    server.serve_forever()
