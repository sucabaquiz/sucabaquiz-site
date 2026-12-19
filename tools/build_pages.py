# Makes <key>/index.html for every quiz in quizzes.js from card.html.
# Run from the repo root: python3 tools/build_pages.py
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
card = (root / "card.html").read_text(encoding="utf-8")
page = card.replace('src="quizzes.js"', 'src="../quizzes.js"').replace('src="assets/', 'src="../assets/')
keys = re.findall(r'^\s*([a-z0-9]+)\s*:\s*\{', (root / "quizzes.js").read_text(encoding="utf-8"), re.M)
for k in keys:
    d = root / k; d.mkdir(exist_ok=True); (d / "index.html").write_text(page, encoding="utf-8"); print("built", k)
