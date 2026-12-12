import json
import threading
import time
import urllib.request

from notes.http import make_server


def test_create_and_search(tmp_path):
    server = make_server(tmp_path / "notes.db", port=8765)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    time.sleep(0.2)
    req = urllib.request.Request(
        "http://127.0.0.1:8765/notes",
        data=json.dumps({"title": "Hello", "body": "world", "tags": ["a"]}).encode(),
        headers={"Content-Type": "application/json"},
    )
    urllib.request.urlopen(req)
    found = json.loads(urllib.request.urlopen("http://127.0.0.1:8765/search?q=hello").read())
    assert found[0]["title"] == "Hello"
    server.shutdown()
