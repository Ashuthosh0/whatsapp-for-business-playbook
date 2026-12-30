"""A small receiver for WhatsApp Cloud API webhooks.

It checks who sent the request, unpacks it, keeps one copy of each update,
decides which queue the update belongs in, and answers without delay.

    python inbound_messages.py                                       self-test
    APP_SECRET=... VERIFY_TOKEN=... python inbound_messages.py serve port 8080

No packages to install. Meta will only call a public HTTPS address, so for real
traffic you need a tunnel or a TLS proxy ahead of this.
"""
import hashlib
import hmac
import json
import os
import sqlite3
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

LARGEST_BODY = 3 * 1024 * 1024  # 3 MB is the biggest payload in Meta's documents
STOP_WORDS = {"stop", "unsubscribe", "opt out"}  # extend with your customers' languages


def signature_for(app_secret: str, raw: bytes) -> str:
    return "sha256=" + hmac.new(app_secret.encode(), raw, hashlib.sha256).hexdigest()


def from_meta(app_secret: str, raw: bytes, header: str) -> bool:
    """Compare X-Hub-Signature-256 with our own. Call this before decoding the JSON."""
    return hmac.compare_digest(signature_for(app_secret, raw).encode(), header.encode())


def answer_handshake(query: str, our_token: str) -> tuple[int, str]:
    """Respond to the one-off GET that follows saving a callback address."""
    given = {name: values[0] for name, values in parse_qs(query).items()}
    same_token = hmac.compare_digest(given.get("hub.verify_token", "").encode(), our_token.encode())
    if not (same_token and given.get("hub.mode") == "subscribe"):
        return 403, "refused"
    return 200, given.get("hub.challenge", "")


def unpack(payload: dict):
    """Give back (key, kind, update) for everything inside one request."""
    changes = (c for entry in payload.get("entry", []) for c in entry.get("changes", []))
    for change in changes:
        value = change.get("value", {})
        for message in value.get("messages", []):
            yield f"msg:{message['id']}", "message", message
        for update in value.get("statuses", []):
            # Sent, delivered and read all share an id. Without the status in
            # the key, only the first of them would be kept.
            yield f"status:{update['id']}:{update['status']}", "status", update


def customer_words(message: dict) -> str:
    """What was typed, or the label that was tapped. Blank for media and other types."""
    kind = message.get("type")
    if kind == "text":
        return message["text"]["body"]
    if kind == "button":  # tapped on a template
        return message["button"]["text"]
    if kind == "interactive":
        reply = message["interactive"]
        return reply.get(reply.get("type", ""), {}).get("title", "")
    return ""


def choose_queue(kind: str, update: dict) -> str:
    if kind == "status":
        return "receipts"
    words = customer_words(update).strip().lower().rstrip(".!")
    if not words:
        return "staff"  # pictures and voice notes need human eyes or ears
    return "stop_requests" if words in STOP_WORDS else "agent"


def connect(path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE IF NOT EXISTS inbox (dedupe_key TEXT PRIMARY KEY,"
                 " queue TEXT NOT NULL, payload TEXT NOT NULL, handled INTEGER NOT NULL DEFAULT 0)")
    return conn


def take_in(conn, app_secret: str, raw: bytes, header: str) -> tuple[int, str]:
    if not from_meta(app_secret, raw, header):
        return 401, "signature rejected"
    try:
        found = [(key, choose_queue(kind, update), json.dumps(update))
                 for key, kind, update in unpack(json.loads(raw))]
    except (ValueError, KeyError, TypeError, AttributeError):
        # The signature is good but the layout is new to us. An error code would
        # bring days of retries. Say yes, save the body, and warn a developer.
        fingerprint = hashlib.sha256(raw).hexdigest()
        found = [(f"unknown:{fingerprint}", "developer", raw.decode("utf-8", "replace"))]
    with conn:  # one transaction, and the primary key skips anything we have
        already = conn.total_changes
        conn.executemany(
            "INSERT OR IGNORE INTO inbox (dedupe_key, queue, payload) VALUES (?, ?, ?)", found)
        added = conn.total_changes - already
    return 200, f"added {added}"


def listen() -> None:
    app_secret, our_token = os.environ["APP_SECRET"], os.environ["VERIFY_TOKEN"]
    conn = connect("inbound.db")

    class Receiver(BaseHTTPRequestHandler):
        def answer(self, status: int, message: str) -> None:
            self.send_response(status)
            self.end_headers()
            self.wfile.write(message.encode())

        def do_GET(self):
            self.answer(*answer_handshake(urlparse(self.path).query, our_token))

        def do_POST(self):
            length = int(self.headers.get("Content-Length", 0))
            if length > LARGEST_BODY:
                return self.answer(413, "body too big")
            signature = self.headers.get("X-Hub-Signature-256", "")
            self.answer(*take_in(conn, app_secret, self.rfile.read(length), signature))

    HTTPServer(("127.0.0.1", 8080), Receiver).serve_forever()


def self_test() -> None:
    app_secret, conn = "only-for-testing", connect()

    def deliver(extra=b"", **value):
        payload = {"object": "whatsapp_business_account", "entry": [{"id": "1", "changes": [
            {"field": "messages", "value": value}]}]}
        raw = json.dumps(payload).encode()
        return take_in(conn, app_secret, raw + extra, signature_for(app_secret, raw))

    def message(letter, kind, content):
        return {"id": f"wamid.{letter}", "from": "15550001111", "type": kind, kind: content}

    question = message("A", "text", {"body": "Do you have this in blue?"})
    refusal = message("B", "text", {"body": "STOP."})
    picture = message("C", "image", {"id": "9"})
    tapped = message("D", "interactive", {
        "type": "button_reply", "button_reply": {"id": "p", "title": "Speak to staff"}})

    assert deliver(messages=[question, refusal, picture, tapped]) == (200, "added 4")
    assert deliver(messages=[question]) == (200, "added 0"), "a repeat should change nothing"
    assert deliver(messages=[question], extra=b" ")[0] == 401, "body was altered"

    sent, read = {"id": "wamid.X", "status": "sent"}, {"id": "wamid.X", "status": "read"}
    assert deliver(statuses=[sent]) == (200, "added 1")
    assert deliver(statuses=[sent, read]) == (200, "added 1"), "only 'read' is new here"
    assert deliver(messages=[{"no": "id"}])[0] == 200, "strange layouts are saved, not refused"

    rows = conn.execute("SELECT dedupe_key, queue FROM inbox WHERE dedupe_key LIKE 'msg:%'")
    assert dict(rows) == {"msg:wamid.A": "agent", "msg:wamid.B": "stop_requests",
                          "msg:wamid.C": "staff", "msg:wamid.D": "agent"}

    handshake = "hub.mode=subscribe&hub.verify_token=abc&hub.challenge=42"
    assert answer_handshake(handshake, "abc") == (200, "42")
    assert answer_handshake(handshake, "different")[0] == 403
    print("Self-test finished: every check passed.")


if __name__ == "__main__":
    if sys.argv[1:] == ["serve"]:
        listen()
    else:
        self_test()
