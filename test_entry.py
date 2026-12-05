import importlib.util
import os

os.environ["MAKEFUN_OUTPUT_DIR"] = "/tmp/mf-out-test"
spec = importlib.util.spec_from_file_location(
    "main", os.path.join(os.path.dirname(os.path.abspath(__file__)), "main.py")
)
main = importlib.util.module_from_spec(spec)
spec.loader.exec_module(main)

main.main()
text = open("/tmp/mf-out-test/entry.txt", encoding="utf-8").read()
assert text.strip(), "entry is empty"
assert len(text) <= 200, f"{len(text)} chars over the gate"
assert len(text.split()) <= 30, f"{len(text.split())} words over the brief"
assert "\n" not in text, "one sentence, one line"
print("ok", len(text), "chars,", len(text.split()), "words")
