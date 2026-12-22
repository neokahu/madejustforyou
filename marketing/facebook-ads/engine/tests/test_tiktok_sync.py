"""Tests for tiktok_sync.py: the raw-row transform, the invalid-metric retry and ad_key matching. No network.

Run: python3 -m unittest discover -s marketing/facebook-ads/engine/tests   (or: bash scripts/verify.sh)
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import db_sync  # noqa: E402
import tiktok_sync as tt  # noqa: E402

# One /report/integrated/get/ row (AUCTION_AD, dimensions ad_id + stat_time_day): every metric arrives as a string.
ROW = {"dimensions": {"ad_id": "1800000000000001", "stat_time_day": "2026-12-20 00:00:00"},
       "metrics": {"ad_name": "PFN-001_C0_K01X1-H07_E0_v01 tiktok", "campaign_id": "1700", "adgroup_id": "1710",
                   "currency": "USD", "spend": "12.34", "impressions": "2000", "reach": "1800", "clicks": "30",
                   "video_play_actions": "1500", "video_watched_2s": "600", "video_watched_6s": "240",
                   "video_views_p25": "300", "video_views_p50": "150", "video_views_p75": "80", "video_views_p100": "40",
                   "average_video_play": "3.2", "web_event_add_to_cart": "4", "initiate_checkout": "2",
                   "complete_payment": "1", "total_complete_payment_rate": "34.99", "engaged_view": "-"}}


class TestTransform(unittest.TestCase):
    def test_row_maps_to_generic_columns(self):
        t = tt.typed_from_raw(ROW)
        self.assertEqual((t["platform"], t["platform_ad_id"], t["date"]), ("tiktok", "1800000000000001", "2026-12-20"))
        self.assertEqual((t["impressions"], t["spend"], t["link_clicks"]), (2000, 12.34, 30))
        self.assertEqual((t["hook_views"], t["hold_views"]), (600, 240))       # 2 s and 6 s, not Meta's 3 s / ThruPlay
        self.assertIsNone(t["video_3s"]); self.assertIsNone(t["thruplays"])
        self.assertEqual((t["add_to_cart"], t["checkouts"], t["purchases"], t["purchase_value"]), (4, 2, 1, 34.99))

    def test_not_applicable_and_missing_metrics(self):
        t = tt.typed_from_raw({"dimensions": ROW["dimensions"], "metrics": {"impressions": "-", "spend": ""}})
        self.assertEqual((t["impressions"], t["spend"], t["purchases"]), (0, 0.0, 0))
        self.assertIsNone(t["hook_views"]); self.assertIsNone(t["avg_watch_s"])

    def test_same_columns_as_meta(self):
        meta = {"ad_id": "9", "date_start": "2026-12-20", "impressions": "10", "actions": [{"action_type": "video_view", "value": "3"}],
                "video_thruplay_watched_actions": [{"action_type": "video_view", "value": "1"}]}
        m = db_sync.typed_from_raw(meta)
        self.assertEqual((m["platform"], m["hook_views"], m["hold_views"]), ("meta", 3, 1))
        missing = set(tt.typed_from_raw(ROW)) - set(m) - {"video_2s", "video_6s", "video_p95"}
        self.assertEqual(missing, set(), "TikTok rows carry a column Meta rows don't")


class TestInvalidMetrics(unittest.TestCase):
    def test_parse_message(self):
        msg = "Please correct the information in invalid metric fields and try again. Invalid metric fields: ['bogus_metric_xyz', 'b']. "
        self.assertEqual(tt.invalid_metrics(msg), ["bogus_metric_xyz", "b"])
        self.assertEqual(tt.invalid_metrics("Access token is incorrect"), [])

    def test_report_drops_rejected_metric_and_retries(self):
        calls = []

        def fake(token, path, params, size):
            calls.append(params["metrics"])
            if "spend" in params["metrics"]:
                raise tt.TikTokError(40002, "Invalid metric fields: ['spend']. ")
            return iter([ROW])
        with mock.patch.object(tt, "pages", side_effect=fake):
            rows, dropped, used = tt.report("tok", "1", "2026-12-15", "2026-12-22")
        self.assertEqual((rows, dropped, len(calls)), ([ROW], ["spend"], 2))
        self.assertNotIn("spend", used.split(","))

    def test_other_errors_are_raised(self):
        with mock.patch.object(tt, "pages", side_effect=tt.TikTokError(40105, "Access token is incorrect")):
            with self.assertRaises(tt.TikTokError):
                tt.report("tok", "1", "2026-12-15", "2026-12-22")


class TestMatching(unittest.TestCase):
    def test_key_from_name_or_known_id(self):
        keys = {"PFN-001_C0_K01X1-H07_E0_v01"}
        self.assertEqual(tt.key_for("1", ROW["metrics"]["ad_name"], keys, {}), "PFN-001_C0_K01X1-H07_E0_v01")
        self.assertEqual(tt.key_for("1", "renamed in Ads Manager", keys, {"1": "PFN-001_C0_K01X1-H07_E0_v01"}), "PFN-001_C0_K01X1-H07_E0_v01")
        self.assertIsNone(tt.key_for("2", "PFN-002_C0_K01X1-H07_E0_v01", keys, {}))   # valid key, not registered


if __name__ == "__main__":
    unittest.main()
