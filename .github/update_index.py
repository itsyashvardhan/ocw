import re, pathlib
from urllib.parse import quote

ROOT = pathlib.Path('.')
START = '<!-- LECTURES:START -->'
END = '<!-- LECTURES:END -->'

def field(text, name):
    m = re.search(rf'^{name}:\s*"?(.*?)"?\s*$', text, re.MULTILINE)
    return m.group(1).strip() if m else ''

def human(date):
    m = re.match(r'(\d{4})-(\d{2})-(\d{2})', date)
    if not m:
        return date
    y, mo, d = m.groups()
    months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
    return f"{int(d)} {months[int(mo)-1]} {y}"

rows = []
for path in sorted(ROOT.rglob('*.md')):
    rel_parts = path.relative_to(ROOT).parts
    if path.name.lower() == 'readme.md' or any(part.startswith('.') for part in rel_parts):
        continue
    rel = path.relative_to(ROOT).as_posix()
    text = path.read_text(encoding='utf-8')
    title = field(text, 'title') or path.stem
    number = field(text, 'lecture_number')
    date = human(field(text, 'date'))
    if not number:
        m = re.match(r'(\d+)', path.stem)
        number = m.group(1).lstrip('0') if m else ''
    rows.append(f"| {number} | {title} | {date} | [notes.md]({quote(rel, safe='/')}) |")

table = ['| # | Lecture | Date | Notes |', '| --- | --- | --- | --- |'] + rows if rows else ['No lectures yet.']
readme = (ROOT / 'README.md').read_text(encoding='utf-8')
new = re.sub(re.escape(START) + r'.*?' + re.escape(END), START + '\n' + '\n'.join(table) + '\n' + END, readme, flags=re.DOTALL)
if new != readme:
    (ROOT / 'README.md').write_text(new, encoding='utf-8')
