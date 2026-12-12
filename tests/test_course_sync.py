"""Regression checks for the actual lesson/notebook mismatch (stdlib only)."""

import json
from pathlib import Path
import re
import contextlib
import io
import shutil
from tempfile import TemporaryDirectory
import unittest

from scripts.sync_lessons import synchronize

ROOT = Path(__file__).resolve().parents[1]
HEADING = re.compile(r"^##\s+(?:جلسه[ٔ]?\s+)?([0-9۰-۹]+)\s*[.·—–-]\s*(.+)")


class CourseContentTests(unittest.TestCase):
    def test_every_lesson_contains_its_notebook_explanation_code_and_exercise(self):
        failures = []
        count = 0
        for chapter in sorted(ROOT.glob('[0-9][0-9]_*')):
            notebook = json.loads((chapter / 'examples.ipynb').read_text(encoding='utf-8'))
            starts = []
            for index, cell in enumerate(notebook['cells']):
                match = HEADING.match(''.join(cell['source'])) if cell['cell_type'] == 'markdown' else None
                if match:
                    starts.append((index, int(match[1]), match[2].strip()))
            lessons = sorted((chapter / 'lessons').glob('*/README.md'))
            self.assertEqual(len(starts), len(lessons), chapter.name)
            for position, (start, number, title) in enumerate(starts):
                count += 1
                end = starts[position + 1][0] if position + 1 < len(starts) else len(notebook['cells'])
                content = lessons[position].read_text(encoding='utf-8')
                problems = []
                if not content.startswith(f'# جلسهٔ {number} — {title}\n'):
                    problems.append('title differs')
                for cell in notebook['cells'][start:end]:
                    source = ''.join(cell['source']).strip()
                    if cell is notebook['cells'][start]:
                        source = source.split('\n', 1)[1].strip() if '\n' in source else ''
                    if cell['cell_type'] == 'markdown':
                        source = re.sub(r'\]\(lessons/', '](../', source)
                    if source and source not in content:
                        problems.append(f"missing {cell['cell_type']} cell {cell.get('id', '?')}")
                exercises = [c for c in notebook['cells'][start:end]
                             if c.get('metadata', {}).get('fastshop', {}).get('role') == 'exercise']
                if len(exercises) != 1:
                    problems.append('expected one shared exercise with acceptance criteria')
                elif exercises[0]['metadata']['fastshop'].get('lesson') != lessons[position].parent.name:
                    problems.append('exercise belongs to another lesson')
                if problems:
                    failures.append(f'{chapter.name}/{lessons[position].parent.name}: {", ".join(problems)}')
        self.assertEqual(count, 86)
        self.assertFalse(failures, '\n' + '\n'.join(failures))

    def test_check_detects_drift_without_writing_and_sync_repairs_it(self):
        source = ROOT / '01_web_foundations'
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            chapter = root / source.name
            chapter.mkdir()
            for path in [source / 'README.md', source / 'examples.ipynb',
                         *sorted((source / 'lessons').glob('*/README.md'))]:
                target = chapter / path.relative_to(source)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(path, target)
            notebook_path = chapter / 'examples.ipynb'
            notebook = json.loads(notebook_path.read_text(encoding='utf-8'))
            next(c for c in notebook['cells'] if c['cell_type'] == 'code')['source'].append('\nassert 2 + 2 == 4  # changed demo\n')
            next(c for c in notebook['cells'] if c.get('metadata', {}).get('fastshop', {}).get('role') == 'exercise')['source'].append('\nShared updated exercise.\n')
            notebook_path.write_text(json.dumps(notebook, ensure_ascii=False), encoding='utf-8')
            lesson = chapter / 'lessons/01_http-request/README.md'
            original = lesson.read_bytes()
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(synchronize(root, check=True), 1)
                self.assertEqual(lesson.read_bytes(), original)
                self.assertEqual(synchronize(root), 0)
                self.assertEqual(synchronize(root, check=True), 0)
            repaired = lesson.read_text(encoding='utf-8')
            self.assertIn('assert 2 + 2 == 4  # changed demo', repaired)
            self.assertIn('Shared updated exercise.', repaired)


if __name__ == '__main__':
    unittest.main()
