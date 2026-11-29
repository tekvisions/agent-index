import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('gen_details', ROOT / 'gen_details.py')
gd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gd)
DATA = json.load(open(ROOT / 'data.json', encoding='utf-8'))


def head(it):
    html = gd.page(it, [])
    title = html.split('<title>', 1)[1].split('</title>', 1)[0]
    desc = html.split('<meta name="description" content="', 1)[1].split('"', 1)[0]
    return gd.html.unescape(title), gd.html.unescape(desc)


class DetailMetas(unittest.TestCase):
    def test_langchain_meta_is_data_led(self):
        it = next(i for i in DATA['items'] if i['slug'] == 'langchain-ai-langchain')
        title, desc = head(it)
        self.assertIn('stars', desc)
        self.assertIn('langchain-ai/langchain', desc)

    def test_every_detail_meta_fits(self):
        for it in DATA['items']:
            title, desc = head(it)
            self.assertLessEqual(len(desc), 160, desc)
            self.assertGreaterEqual(len(desc), 70, desc)
            self.assertIn('GitHub stars', desc)


if __name__ == '__main__':
    unittest.main()
