"""upload_round: per-ad Advantage+ overrides stay backward compatible (C0/T1 files behave as before)."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

ENGINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ENGINE))
import upload_round as R  # noqa: E402

PM = {"916": {"facebook_positions": ["story"], "instagram_positions": ["reels"]},
      "45": {"facebook_positions": ["feed"], "instagram_positions": ["stream"]}}
ASET = {"countries": ["US"], "age_min": 25, "age_max": 65}


def enrolls(content, ad):
    ad = {"label": "X", "message": "m", "headline": "h", **ad}
    spec = R.creative_spec(content, ad, {"916": "v1", "45": "v2"}, {"916": "t1", "45": "t2"})
    return {v["enroll_status"] for v in json.loads(spec["degrees_of_freedom_spec"])["creative_features_spec"].values()}


class TestAutoEnhancements(unittest.TestCase):
    base = {"placement_map": PM, "description": "d", "product_url": "u", "cta": "SHOP_NOW", "page_id": "p", "instagram_user_id": "i"}

    def test_default_off(self):
        self.assertEqual(enrolls(self.base, {}), {"OPT_OUT"})

    def test_campaign_wide_on(self):
        self.assertEqual(enrolls({**self.base, "auto_enhancements": True}, {}), {"OPT_IN"})

    def test_per_ad_override(self):
        c = {**self.base, "auto_enhancements": True}
        self.assertEqual(enrolls(c, {"auto_enhancements": False}), {"OPT_OUT"})
        self.assertEqual(enrolls(self.base, {"auto_enhancements": True}), {"OPT_IN"})


class TestTargeting(unittest.TestCase):
    def test_no_placements_is_advantage(self):
        t = R.targeting_for(ASET, {})
        self.assertNotIn("publisher_platforms", t)
        self.assertEqual(t["targeting_automation"]["advantage_audience"], 0)

    def test_manual_placements_kept(self):
        t = R.targeting_for({**ASET, "placements": {"facebook_positions": ["feed"], "instagram_positions": []}}, {})
        self.assertEqual(t["publisher_platforms"], ["facebook"])

    def test_audience_override(self):
        a = {**ASET, "advantage_audience": True}
        self.assertEqual(R.targeting_for(a, {})["targeting_automation"]["advantage_audience"], 1)
        self.assertEqual(R.targeting_for(a, {"advantage_audience": False})["targeting_automation"]["advantage_audience"], 0)


if __name__ == "__main__":
    unittest.main()


class TestPrimaryTexts(unittest.TestCase):
    base = {"placement_map": PM, "description": "d", "product_url": "u", "cta": "SHOP_NOW", "page_id": "p", "instagram_user_id": "i"}
    T1, T2 = ["Line one here.", "", "Line two here."], ["Another first line.", "", "Another second line."]

    def spec_bodies(self, ad, content=None):
        spec = R.creative_spec(content or self.base, {"label": "X", "headline": "h", **ad}, {"916": "v1", "45": "v2"},
                               {"916": "t1", "45": "t2"})
        return [b["text"] for b in json.loads(spec["asset_feed_spec"])["bodies"]]

    def test_single_text_unchanged(self):
        ads, _ = R.render({**self.base, "ads": [{"label": "A", "headline": "h", "primary_text": self.T1}]})
        self.assertNotIn("messages", ads[0])
        self.assertEqual(self.spec_bodies(ads[0]), ["\n".join(self.T1)])
        spec = R.creative_spec(self.base, {"label": "X", "headline": "h", **ads[0]}, {"916": "v1", "45": "v2"}, {"916": "t1", "45": "t2"})
        self.assertEqual(len(json.loads(spec["asset_feed_spec"])["asset_customization_rules"]), 2)

    def test_texts_become_bodies_with_enhancements_off(self):
        ads, _ = R.render({**self.base, "ads": [{"label": "A", "headline": "h", "primary_texts": [self.T1, self.T2]}]})
        self.assertEqual(ads[0]["message"], "\n".join(self.T1))
        self.assertEqual(self.spec_bodies(ads[0]), ["\n".join(self.T1), "\n".join(self.T2)])
        spec = R.creative_spec(self.base, {"label": "X", "headline": "h", **ads[0]}, {"916": "v1", "45": "v2"}, {"916": "t1", "45": "t2"})
        afs = json.loads(spec["asset_feed_spec"])   # Meta: one body per placement rule, so several texts = one video, no rules
        self.assertNotIn("asset_customization_rules", afs)
        self.assertEqual(json.loads(spec["object_story_spec"])["video_data"]["video_id"], "v1")
        self.assertEqual(afs["optimization_type"], "DEGREES_OF_FREEDOM")
        self.assertEqual(enrolls(self.base, {"messages": ads[0]["messages"]}), {"OPT_OUT"})

    def test_each_text_is_checked(self):
        bad = ["x" * 41, "", "second line"]   # line 1 over 40 characters
        with self.assertRaises(SystemExit):
            R.render({**self.base, "ads": [{"label": "A", "headline": "h", "primary_texts": [self.T1, bad]}]})
        with self.assertRaises(SystemExit):
            R.render({**self.base, "ads": [{"label": "A", "headline": "h", "primary_texts": [self.T1] * 6}]})
