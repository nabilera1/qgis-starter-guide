"""위키독스와 함께 쓰는 원고(pages/, assets/)를 MkDocs용 폴더(.site-src/)로 모읍니다.

원고는 pages/ 한 곳에만 두고, 이 스크립트가 웹사이트용 사본을 만듭니다.
.site-src/는 자동 생성되는 폴더이므로 직접 고치지 않습니다.
"""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / ".site-src"

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir()
for name in ("pages", "assets"):
    shutil.copytree(ROOT / name, OUT / name)
for name in ("css", "js", "img"):
    shutil.copytree(ROOT / "theme" / name, OUT / name)
(OUT / "data").mkdir()
shutil.copy2(ROOT / "data" / "geolab-data.zip", OUT / "data")
shutil.copy2(ROOT / "theme" / "home.md", OUT / "index.md")
print("준비 완료:", OUT)
