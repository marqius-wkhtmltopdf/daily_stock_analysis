import sys, logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
sys.path.insert(0, __import__("os").environ.get("REPO", "/repo"))
from src.md2img import _markdown_to_image_wkhtml
md = open(__import__("os").environ.get("WORK", "/work") + "/report.md", encoding="utf-8").read()
out = _markdown_to_image_wkhtml(md)
name = sys.argv[1]
if out is None:
    print("RESULT", name, "NONE (conversion failed)"); sys.exit(1)
open(__import__("os").environ.get("WORK", "/work") + "/%s.png" % name, "wb").write(out); print("RESULT", name, len(out), "bytes")
