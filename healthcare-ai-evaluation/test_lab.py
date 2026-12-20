"""Verify the public lab HTML, the answer key and the offline ZIP as a reader would."""
from html import unescape
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile

PUBLIC = Path(__file__).resolve().parent
SAMPLES = PUBLIC
LAB = PUBLIC / "index.html"
VERDICTS = {"Supported", "Contradicted", "Unverified"}
# Test the underlying evidence, independent of the order of both files.
POSITIVE = {"Approved", "Two", "Booked", "Active", "1 missed", "9 of 10"}
NEGATIVE = {"Denied", "One", "Never booked", "Inactive", "3 missed", "6 of 10"}
UNKNOWN = {"Missing", "Unknown", "No data", "No results", "Not graded"}
source = LAB.read_text(encoding="utf8")
rows = dict(re.findall(r'<section class="lab-example" data-id="([^"]+)">([\s\S]*?)</section>', source))
assert len(rows) == 18
with tempfile.TemporaryDirectory() as folder:
    directory = Path(folder)
    with ZipFile(SAMPLES / "healthcare-ai-lab.zip") as z:
        names = ["healthcare-lab-inputs.json", "healthcare-lab-key.json", "score-healthcare.py"]
        assert sorted(z.namelist()) == sorted(names + ["README.txt", "demo-predictions.json"])
        assert z.testzip() is None
        for name in names:
            assert z.read(name) == (SAMPLES / name).read_bytes(), name
        z.extractall(directory)

    def read(name):
        return json.loads((directory / name).read_text(encoding="utf8"))

    questions = read(names[0])
    key = read(names[1])
    for doc in (questions, key):
        assert doc["synthetic"] is True
        assert doc["creator"] == "Ravin Elango"
        assert len(doc["cases"]) == 18
        assert {c["id"] for c in doc["cases"]} == rows.keys()
    labels = {c["id"]: c for c in key["cases"]}
    topics = {}
    for case in questions["cases"]:
        case_id = case["id"]
        row, label = unescape(rows[case_id]), labels[case_id]
        assert set(case) == {"id", "claim", "topic", "record"}
        assert f"<h3>{case['topic']} · {case_id}</h3>" in row
        assert f"<blockquote>{case['claim']}</blockquote>" in row
        assert re.findall(r"<dt>(.*?)</dt><dd>(.*?)</dd>", row) == list(case["record"].items())
        assert f"<strong>{label['label']}</strong> <span>{label['reason']}</span>" in row
        fixed, changing = case["record"].items()
        field, value = changing
        assert field == label["field"] and value in POSITIVE | NEGATIVE | UNKNOWN
        expected = "Supported" if value in POSITIVE else "Contradicted" if value in NEGATIVE else "Unverified"
        assert label["label"] == expected, case_id
        topic = topics.setdefault(case["topic"], {"fixed": fixed, "claim": case["claim"], "field": field, "seen": []})
        assert (topic["fixed"], topic["claim"], topic["field"]) == (fixed, case["claim"], field)
        topic["seen"].append(expected)
    assert len(topics) == 6
    for item in topics.values():
        assert len(item["seen"]) == 3 and set(item["seen"]) == VERDICTS

    def run(predictions=None, error=None):
        path = directory / "demo-predictions.json"
        if predictions is not None:
            path = directory / "predictions.json"
            path.write_text(json.dumps(predictions), encoding="utf8")
        result = subprocess.run([sys.executable, str(directory / names[2]), str(path)], text=True,
                                encoding="utf8", capture_output=True, timeout=10)
        if error:
            assert result.returncode == 2 and error in result.stderr, result
        else:
            assert result.returncode == 0, result
        return result.stdout

    demo = run()
    assert "Correct verdicts   6 / 18" in demo and "Unsupported claims accepted   12 / 12" in demo
    assert "Missing evidence recognized   0 / 6" in demo
    perfect = [{"id": x["id"], "label": x["label"]} for x in reversed(key["cases"])]
    full = run(perfect)
    assert "Correct verdicts   18 / 18" in full and "Unsupported claims accepted   0 / 12" in full
    assert "Missing evidence recognized   6 / 6" in full and "Review these cases" not in full
    assert full.count("3 / 3") == 6
    run(perfect[:-1], "Missing predictions")
    run(perfect + perfect[:1], "Duplicate ID")
    run([dict(perfect[0], label="Wrong")] + perfect[1:], "must use one of")
    run([dict(perfect[0], id="unknown")] + perfect[1:], "Unknown or missing test ID")
    run({}, "Expected a JSON array")
print("18 lab records match the HTML and evidence. ZIP, demo, perfect score and invalid submissions verified.")
