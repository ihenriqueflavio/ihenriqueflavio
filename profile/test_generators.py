"""Testes dos geradores: rodar com `python -m unittest` dentro de profile/."""
import unittest
import xml.etree.ElementTree as ET

import gen_assets
import gen_stats
from theme import wrap

CALENDAR = [[("2026-01-04", 0), ("2026-01-05", 3)], [("2026-01-11", 12), ("2026-01-12", 1)]]


def sample(**overrides):
    data = {"total": 0, "since": 2016, "years": 10, "projects": 0, "last_year": 0,
            "langs": [], "calendar": CALENDAR}
    data.update(overrides)
    return data


class WrapTest(unittest.TestCase):
    def test_respects_limit_without_cutting_words(self):
        lines = wrap("um dois três quatro cinco seis", 10)
        self.assertTrue(all(len(line) <= 10 for line in lines))
        self.assertEqual(" ".join(lines), "um dois três quatro cinco seis")

    def test_empty_and_oversized_word(self):
        self.assertEqual(wrap("", 10), [])
        self.assertEqual(wrap("palavraenormesemespaço", 5), ["palavraenormesemespaço"])


class StatsTest(unittest.TestCase):
    def test_quartiles_ignore_zero_days_and_handle_empty(self):
        self.assertEqual(gen_stats.quartiles([]), [0, 0, 0])
        self.assertEqual(gen_stats.quartiles([0, 0]), [0, 0, 0])
        self.assertEqual(gen_stats.quartiles([0, 1, 2, 3, 4]), [2, 3, 4])

    def test_heat_level_bounds(self):
        thresholds = [1, 2, 3]
        self.assertEqual(gen_stats.heat_level(0, thresholds), gen_stats.HEAT_LEVELS[0])
        self.assertEqual(gen_stats.heat_level(-5, thresholds), gen_stats.HEAT_LEVELS[0])
        self.assertEqual(gen_stats.heat_level(10**9, thresholds), gen_stats.HEAT_LEVELS[-1])

    def test_cards_are_valid_svg_with_empty_and_huge_data(self):
        for data in (sample(), sample(total=10**12, last_year=10**9, projects=10**6,
                                      langs=[("C<&>", "#fff", 99.5), ("Go", "#000", 0.5)])):
            for card in (gen_stats.stats_card(data), gen_stats.langs_card(data), gen_stats.heatmap_card(data)):
                ET.fromstring(card)

    def test_languages_below_one_percent_are_hidden(self):
        card = gen_stats.langs_card(sample(langs=[("Python", "#3572A5", 99.5), ("Go", "#00ADD8", 0.5)]))
        self.assertIn("Python", card)
        self.assertNotIn(">Go<", card)

    def test_missing_token_fails_without_calling_api(self):
        import os
        previous = os.environ.pop("GH_TOKEN", None)
        try:
            self.assertEqual(gen_stats.main(), 1)
        finally:
            if previous is not None:
                os.environ["GH_TOKEN"] = previous


class AssetsTest(unittest.TestCase):
    def test_every_asset_is_valid_svg_with_title(self):
        for name, svg in gen_assets.build().items():
            with self.subTest(name=name):
                root = ET.fromstring(svg)
                self.assertTrue(root.find("{http://www.w3.org/2000/svg}title").text.strip())

    def test_achievements_grid_grows_with_odd_number_of_items(self):
        import content
        original = content.ACHIEVEMENTS
        try:
            content.ACHIEVEMENTS = original[:1]
            one_row = ET.fromstring(gen_assets.achievements()).get("height")
            content.ACHIEVEMENTS = original[:1] * 5
            three_rows = ET.fromstring(gen_assets.achievements()).get("height")
        finally:
            content.ACHIEVEMENTS = original
        self.assertEqual(int(one_row), 136)
        self.assertEqual(int(three_rows), 3 * 112 + 2 * 18 + 24)

    def test_video_cards_embed_thumbnail_and_close_the_project_grid(self):
        for video in gen_assets.c.VIDEOS:
            svg = gen_assets.video_card(video)
            ET.fromstring(svg)
            self.assertIn("data:image/jpeg;base64,", svg)
            self.assertNotIn('href="http', svg)
            self.assertTrue(0 <= video["shade"] < 1)
        cards = len(gen_assets.c.PROJECTS) + len(gen_assets.c.VIDEOS)
        self.assertEqual(cards % 2, 0, "a grade de dois em dois não pode ficar com card sozinho")

    def test_typing_clip_key_times_are_monotonic_from_zero_to_one(self):
        for index in range(4):
            clip = gen_assets.typing_clip(index, 4, 300, 14)
            key_times = [float(k) for k in clip.split('keyTimes="')[1].split('"')[0].split(";")]
            self.assertEqual(key_times[0], 0.0)
            self.assertEqual(key_times[-1], 1.0)
            self.assertEqual(key_times, sorted(set(key_times)))


if __name__ == "__main__":
    unittest.main()
