# DEMO-000 · Sample product for the Facebook-ads demo

Not a real launch. Used to screen-record the full Claude → Meta upload flow.

- Product page (real): https://madejustforyou.net/products/personalized-dog-memorial-suncatcher-breed-name
- Video: `ads/video/demo-ad-35s.mp4` (copy of the MJ4U-003 K09 rough cut; not in git)
- Ad settings: `ads/ad-content.json` (same format the uploader uses for real products)

## Demo script (type these in the Claude chat, in order)
1. "Show me the kill/scale report on sample data" → `engine/run.py --sample` (no account touched)
2. "Check the ad copy for DEMO-000 before uploading" → `upload_draft.py products/DEMO-000-sample-suncatcher/ads/ad-content.json --validate-only` (writes nothing)
3. "Upload DEMO-000 as a paused draft" → creates campaign + ad set + video + 2 ads, all PAUSED (real account, no spend)
4. "Give me the preview link for those ads" → `db_sync.py media` (Meta shareable preview link)
5. After the demo: "Delete the DEMO-000 campaign"
