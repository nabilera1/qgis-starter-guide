"""MkDocs 훅: 위키독스와 공용인 마크다운을 웹사이트용으로 바꿉니다.

1. "> **팁** 내용" 같은 인용문을 색이 있는 안내 상자로 바꿉니다.
2. "## 핵심 퀴즈"와 "## 정답과 해설"을 합쳐 바로 채점되는 퀴즈로 바꿉니다.
"""
import html
import re

import markdown

BOXES = {
    "연구 질문": "question", "확인": "success", "팁": "tip",
    "주의": "warning", "알아두기": "info",
}
MARKS = "①②③④⑤"
QUESTION = re.compile(r"^### Q(\d+)\. (.+)$", re.M)
ANSWER = re.compile(r"^### Q(\d+) 정답: ([①②③④⑤])\s*$", re.M)
CHOICE = re.compile(r"^- ([①②③④⑤]) (.+)$", re.M)


def _inline(text):
    result = markdown.markdown(text.strip())
    return re.sub(r"^<p>(.*)</p>$", r"\1", result, flags=re.S)


def _sections(pattern, text):
    found = list(pattern.finditer(text))
    for i, match in enumerate(found):
        end = found[i + 1].start() if i + 1 < len(found) else len(text)
        yield match, text[match.end():end]


def _boxes(text):
    def replace(match):
        label, body = match.group(1), match.group(2).strip()
        return f'!!! {BOXES[label]} "{label}"\n    {body}\n'
    return re.sub(rf"^> \*\*({'|'.join(BOXES)})\*\* (.+)$", replace, text, flags=re.M)


def _quiz(quiz, answers, page):
    solved = {m.group(1): (m.group(2), body) for m, body in _sections(ANSWER, answers)}
    parts, total = [], 0
    for match, body in _sections(QUESTION, quiz):
        number, title = match.groups()
        choices = CHOICE.findall(body)
        if number not in solved:
            raise ValueError(f"{page}: Q{number}의 정답이 없습니다.")
        mark, why = solved[number]
        if mark not in [m for m, _ in choices]:
            raise ValueError(f"{page}: Q{number}의 정답 {mark}이 보기에 없습니다.")
        total += 1
        buttons = "".join(
            f'<button type="button" class="gq-choice" data-ok="{int(m == mark)}">'
            f'<span class="gq-mark" aria-hidden="true">{MARKS.index(m) + 1}</span><span>{_inline(t)}</span></button>'
            for m, t in choices)
        parts.append(
            f'<section class="gq-item" aria-labelledby="gq-{number}">'
            f'<h3 class="gq-title" id="gq-{number}"><span class="gq-no">Q{number}</span><span>{_inline(title)}</span></h3>'
            f'<div class="gq-choices">{buttons}</div>'
            f'<div class="gq-why" hidden><p class="gq-result" role="status"></p>'
            f'<p class="gq-answer">정답 {MARKS.index(mark) + 1}번</p>{markdown.markdown(why.strip())}</div></section>')
    return (
        '## 핵심 퀴즈\n\n'
        f'<div class="gq" data-total="{total}">'
        f'<p class="gq-intro">답을 고르면 바로 채점되고 해설이 열립니다. 틀려도 괜찮습니다. 해설을 읽는 것이 진짜 공부입니다.</p>'
        + "".join(parts) +
        f'<div class="gq-score" role="status"><strong><span class="gq-now">0</span> / {total} 풀었음</strong>'
        '<span class="gq-msg"></span><button type="button" class="gq-reset">다시 풀기</button></div></div>\n\n')


def on_page_markdown(text, page, config, files):
    name = page.file.src_path
    if not name.startswith("pages/"):
        return text
    if "\n## 핵심 퀴즈\n" in text:
        before, rest = text.split("\n## 핵심 퀴즈\n", 1)
        quiz, rest = rest.split("\n## 정답과 해설\n", 1)
        answers, *after = re.split(r"^(?=## )", rest, maxsplit=1, flags=re.M)
        text = before + "\n" + _quiz(quiz, answers, name) + "".join(after)
    text = re.sub(r"^# \d+(?:-\d+)?\. ", "# ", text, count=1, flags=re.M)
    return _boxes(text)
