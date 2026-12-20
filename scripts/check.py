"""내부 링크와 HTML 기본 형식을 검사한다.

사용법: 저장소 루트에서 `python3 scripts/check.py`
GitHub Actions(.github/workflows/check.yml)에서도 같은 검사를 실행한다.
"""

import os
import re
import sys
from urllib.parse import unquote, urlparse

LINK_RE = re.compile(r"""(?:href|src)=["']([^"']+)["']|\]\(([^)]+)\)""")
SKIP_PREFIXES = ("#", "mailto:", "tel:", "data:", "javascript:")


def main() -> int:
    errors = []
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in (".git", ".github")]
        for name in files:
            if not name.endswith((".html", ".md")):
                continue
            path = os.path.join(root, name)
            with open(path, encoding="utf-8") as f:
                text = f.read()
            if name.endswith(".html"):
                if "<!DOCTYPE html>" not in text:
                    errors.append(f"{path}: DOCTYPE이 없습니다")
                if "<title>" not in text:
                    errors.append(f"{path}: title이 없습니다")
            for match in LINK_RE.finditer(text):
                url = match.group(1) or match.group(2)
                if not url or url.startswith(SKIP_PREFIXES):
                    continue
                parsed = urlparse(url)
                if parsed.scheme or parsed.netloc:
                    continue
                target = unquote(parsed.path)
                if not target or target.startswith("/"):
                    continue
                resolved = os.path.normpath(os.path.join(root, target))
                if os.path.isdir(resolved):
                    resolved = os.path.join(resolved, "index.html")
                if not os.path.exists(resolved):
                    errors.append(f"{path}: 깨진 링크 {url}")
    if errors:
        print("\n".join(errors))
        return 1
    print("검사 통과: 내부 링크와 HTML 형식이 정상입니다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
