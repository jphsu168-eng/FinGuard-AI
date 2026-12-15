"""Build a small public evaluation site from newly generated synthetic data."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from finguard.__main__ import build
from finguard.data import canonical, require

# A stable selection of development cases. Never read an existing analyst run.
SELECTED = ("ALT-00398", "ALT-00572", "ALT-00995", "ALT-00171",
            "ALT-00042", "ALT-00955", "ALT-00416", "ALT-00006")


def publish(destination: Path) -> None:
    require(not destination.exists(), "Choose a new output directory.")
    with TemporaryDirectory() as tmp:
        run = Path(tmp) / "synthetic"
        build(run, n=1000, seed=73)
        page = (run / "FinGuard-AI.html").read_text(encoding="utf-8")
    start = page.index('id="data">') + len('id="data">')
    end = page.index("</script>", start)
    payload = json.loads(page[start:end])
    cases = {json.loads(p["raw"])["id"]: p for p in payload["cases"]}
    payload["cases"] = [cases[key] for key in SELECTED]
    for packet in payload["cases"]:
        require(hashlib.sha256(packet["raw"].encode()).hexdigest() == packet["sha"])
    payload["demo"] = True
    payload["meta"]["alerts"] = len(SELECTED)
    page = page[:start] + canonical(payload).replace("<", "\\u003c") + page[end:]
    require("connect-src 'none'" in page and "evaluation_labels" not in page)
    require("demoReason" in page and "sessionStorage" in page)
    destination.mkdir(parents=True)
    (destination / "index.html").write_text(page, encoding="utf-8")
    (destination / ".nojekyll").touch()
    (destination / "LICENSE.txt").write_bytes((Path(__file__).resolve().parents[1] / "LICENSE").read_bytes())
    print(f"Built {len(SELECTED)} synthetic cases in {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    publish(parser.parse_args().destination)
