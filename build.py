"""content-board-pages/index.html 빌드 스크립트.

studio-orr-pages/index.html 의 디자인 CSS(5겹 라디얼 배경, 유리 카드, 벤토 요약,
그라데이션 버튼, 달력 등)를 그대로 가져오되, `prefers-color-scheme` 미디어쿼리를
`html[data-theme="dark"]` 속성 선택자로 바꿔 수동 다크 모드 토글이 OS 설정과
무관하게 동작하도록 한다.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REF = ROOT.parent / "studio-orr-pages" / "index.html"
TEMPLATE = ROOT / "template.html"
OUT = ROOT / "index.html"

MARKER = "/*__BASE_CSS__*/"


def extract_css(html: str) -> str:
    m = re.search(r"<style>(.*?)</style>", html, re.S)
    if not m:
        raise SystemExit("reference <style> not found")
    return m.group(1)


def take_block(text: str, start: int) -> int:
    """start 는 '{' 위치. 짝이 맞는 '}' 다음 인덱스를 돌려준다."""
    depth = 0
    for i in range(start, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return i + 1
    raise SystemExit("unbalanced braces")


def split_rules(body: str):
    """@media 본문을 (selector, decl-block) 목록으로 나눈다."""
    rules = []
    i = 0
    while i < len(body):
        while i < len(body) and body[i] in " \n\t\r":
            i += 1
        if i >= len(body):
            break
        brace = body.find("{", i)
        if brace == -1:
            break
        selector = body[i:brace].strip()
        end = take_block(body, brace)
        rules.append((selector, body[brace:end]))
        i = end
    return rules


def prefix_selector(selector: str) -> str:
    parts = [p.strip() for p in selector.split(",") if p.strip()]
    out = []
    for p in parts:
        if p == ":root":
            out.append('html[data-theme="dark"]')
        elif p.startswith("html"):
            out.append(p.replace("html", 'html[data-theme="dark"]', 1))
        else:
            out.append('html[data-theme="dark"] ' + p)
    return ", ".join(out)


def convert_dark_media(css: str) -> str:
    pattern = re.compile(r"@media\s*\(prefers-color-scheme:\s*dark\)\s*\{")
    pieces = []
    pos = 0
    while True:
        m = pattern.search(css, pos)
        if not m:
            pieces.append(css[pos:])
            break
        pieces.append(css[pos:m.start()])
        end = take_block(css, m.end() - 1)
        body = css[m.end():end - 1]
        rules = split_rules(body)
        rebuilt = []
        for selector, decl in rules:
            rebuilt.append(prefix_selector(selector) + " " + decl)
        pieces.append("\n".join(rebuilt) + "\n")
        pos = end
    return "".join(pieces)


def main():
    ref = REF.read_text(encoding="utf-8")
    css = extract_css(ref)
    css = convert_dark_media(css)

    if "\x00" in css:
        raise SystemExit("unexpected null in css")

    template = TEMPLATE.read_text(encoding="utf-8")
    if MARKER not in template:
        raise SystemExit("marker missing from template")

    out = template.replace(MARKER, css)
    OUT.write_text(out, encoding="utf-8")
    print(f"wrote {OUT} ({len(out):,} bytes, css {len(css):,} chars)")


if __name__ == "__main__":
    main()
