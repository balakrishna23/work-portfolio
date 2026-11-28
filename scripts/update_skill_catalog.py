"""Refresh the README catalog from tracked and unignored SKILL.md files."""

from pathlib import Path
import re
import subprocess
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
START = '<!-- BEGIN GENERATED SKILL CATALOG -->'
END = '<!-- END GENERATED SKILL CATALOG -->'


def metadata(text, key):
    """Read a scalar frontmatter field, including folded/quoted multiline text."""
    frontmatter = text.split('---', 2)
    if len(frontmatter) < 3:
        return ''
    lines = frontmatter[1].splitlines()
    for i, line in enumerate(lines):
        if line.startswith(key + ':'):
            value = line.split(':', 1)[1].strip()
            rest = []
            for following in lines[i + 1:]:
                if following and not following[0].isspace():
                    break
                rest.append(following.strip())
            if value in ('>', '|', '>-', '|-'):
                value = ' '.join(rest)
            elif value.startswith(('"', "'")) and not value.endswith(value[0]):
                value += ' ' + ' '.join(rest)
            return re.sub(r'\s+', ' ', value.strip('"\'')).replace('|', '&#124;')
    return ''


def main():
    output = subprocess.check_output(
        ['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'], cwd=ROOT
    ).decode('utf-8')
    paths = {p for p in output.split('\0') if p.endswith('/SKILL.md')}
    # The Remotion collection is stored as a Git submodule.
    paths.update(p.relative_to(ROOT).as_posix() for p in (ROOT / 'skills/remotion/skills').glob('*/SKILL.md'))
    rows = []
    for relative in sorted(paths, key=str.casefold):
        path = ROOT / relative
        content = path.read_text(encoding='utf-8-sig')
        name = metadata(content, 'name') or path.parent.name
        description = metadata(content, 'description') or 'See the skill instructions for usage.'
        rows.append(f'| [`{name}`]({quote(relative, safe="/")}) | {description} |')
    block = '\n'.join([
        START,
        f'This catalog lists all **{len(rows)} published skills**, including nested skill packs. '
        'Each link opens the full instructions. Descriptions come from each skill\'s own metadata.',
        '', '| Skill | What it is for |', '|---|---|', *rows, END,
    ])
    readme = ROOT / 'README.md'
    text = readme.read_text(encoding='utf-8')
    if START in text:
        text = text[:text.index(START)] + block + text[text.index(END) + len(END):]
    else:
        text += '\n\n## Complete skill catalog\n\n' + block + '\n'
    text = re.sub(r'Includes 4 projects, 1 video starter template, and \d+ skills',
                  f'Includes 4 projects, 1 video starter template, and {len(rows)} skills', text)
    readme.write_text(text, encoding='utf-8')
    print(f'Updated README with {len(rows)} skills.')


if __name__ == '__main__':
    main()
