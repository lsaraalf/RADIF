
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "consultations_received.json"


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(BASE_DIR), **kwargs)

    def do_POST(self):
        if self.path != "/api/consultations":
            self.send_error(404)
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))

            if length <= 0 or length > 100000:
                self.send_error(400)
                return

            item = json.loads(
                self.rfile.read(length).decode("utf-8")
            )

            if not isinstance(item, dict):
                self.send_error(400)
                return

            if not all(
                isinstance(item.get(key), str) and item[key]
                for key in ("id", "caseId", "message")
            ):
                self.send_error(400)
                return

            if DATA_FILE.exists():
                records = json.loads(
                    DATA_FILE.read_text(encoding="utf-8")
                )
            else:
                records = []

            if not any(r["id"] == item["id"] for r in records):
                records.append({
                    "id": item["id"],
                    "caseId": item["caseId"],
                    "message": item["message"],
                    "createdAt": item.get("createdAt")
                })

                DATA_FILE.write_text(
                    json.dumps(records, ensure_ascii=False, indent=2),
                    encoding="utf-8"
                )

            response = json.dumps({
                "id": item["id"],
                "received": True
            }).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response)))
            self.end_headers()
            self.wfile.write(response)

        except (ValueError, UnicodeDecodeError, KeyError):
            self.send_error(400)


if __name__ == "__main__":
    print("RADIF demo server: http://127.0.0.1:8765")
    ThreadingHTTPServer(("127.0.0.1", 8765), Handler).serve_forever()
