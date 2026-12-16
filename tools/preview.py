"""Local website preview with byte-range support for the embedded film."""

from pathlib import Path

from flask import Flask, abort, send_from_directory

ROOT = Path(__file__).resolve().parents[1]
app = Flask(__name__, static_folder=None)


@app.get("/")
@app.get("/<path:filename>")
def preview(filename="index.html"):
    path = Path(filename)
    if not (len(path.parts) == 1 and path.suffix in {".html", ".css", ".js"}
            or path.parts[:1] == ("assets",)):
        abort(404)
    if not (ROOT / path).resolve().is_relative_to(ROOT / path.parts[0]):
        abort(404)
    return send_from_directory(ROOT, filename, conditional=True)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000)
