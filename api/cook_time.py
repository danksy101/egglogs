"""EggLog cook-time API (Vercel Python serverless function).

GET /api/cook_time?weight_g=58&start_temp=fridge&doneness=jammy
returns JSON like {"seconds": 420, "mmss": "07:00", ...}

PLACEHOLDER formula, copied from the Lovable prototype's eggTiming.ts.
Replace get_cook_time() with the real model calibrated on the egg data.
"""
import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

BASE_SECONDS = {
    "runny": 4 * 60,
    "soft": 5 * 60 + 30,
    "jammy": 6 * 60 + 30,
    "hard": 9 * 60 + 30,
}


def get_cook_time(weight_g, start_temp, doneness):
    """Return total boil time in seconds. TODO: replace with the real formula."""
    base = BASE_SECONDS[doneness]
    weight_delta = (weight_g - 58) * 4
    temp_delta = 30 if start_temp == "fridge" else 0
    return max(60, round(base + weight_delta + temp_delta))


class handler(BaseHTTPRequestHandler):
    def _send(self, status, body):
        data = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.end_headers()
        self.wfile.write(data)

    def do_OPTIONS(self):
        self._send(204, {})

    def do_GET(self):
        q = parse_qs(urlparse(self.path).query)
        try:
            weight_g = float(q.get("weight_g", ["58"])[0])
            start_temp = q.get("start_temp", ["room"])[0]
            doneness = q.get("doneness", ["jammy"])[0]
            if start_temp not in ("fridge", "room"):
                raise ValueError("start_temp must be 'fridge' or 'room'")
            if doneness not in BASE_SECONDS:
                raise ValueError("doneness must be one of " + ", ".join(BASE_SECONDS))
            if not 20 <= weight_g <= 120:
                raise ValueError("weight_g must be between 20 and 120")
        except ValueError as e:
            self._send(400, {"error": str(e)})
            return

        seconds = get_cook_time(weight_g, start_temp, doneness)
        self._send(200, {
            "seconds": seconds,
            "mmss": f"{seconds // 60:02d}:{seconds % 60:02d}",
            "weight_g": weight_g,
            "start_temp": start_temp,
            "doneness": doneness,
            "model": "placeholder-v0",
        })
