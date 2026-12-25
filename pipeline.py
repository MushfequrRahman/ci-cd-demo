from pathlib import Path
from shutil import copyfile

root = Path(__file__).parent
html = (root / "index.html").read_text(encoding="utf-8")
assert "<title>CI/CD Demo</title>" in html, "Title is missing"
assert "<h1>Hello, CI/CD!</h1>" in html, "Heading is missing"
print("Tests passed")
(root / "dist").mkdir(exist_ok=True)
copyfile(root / "index.html", root / "dist" / "index.html")
print("Built dist/index.html")