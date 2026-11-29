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

    def test_body_states_the_numbers_with_a_date(self):
        # GEO reviewer: AI answers quote visible text, not the meta. Say it in the body, dated.
        it = next(i for i in DATA['items'] if i['slug'] == 'langchain-ai-langchain')
        html = gd.page(it, [], as_of='2026-11-29T18:44:43+00:00')
        body = gd.html.unescape(html.split('<main', 1)[1])
        self.assertIn(f"As of November 29, 2026, langchain-ai/langchain has {it['stars']:,} GitHub stars "
                      f"and ranks #{it['rank']} by momentum in {it['category']}", body)
        self.assertIn('"dateModified": "2026-11-29"', html)

    def test_no_date_means_no_dated_claim(self):
        it = DATA['items'][0]
        html = gd.page(it, [])
        self.assertNotIn('As of ', html)
        self.assertNotIn('dateModified', html)


if __name__ == '__main__':
    unittest.main()
