# Topic — Teeinblue personalizer + NV984 pajama build

**Status:** pajama base PSD built at real size; Teeinblue campaign not built; character anchors unresolved.

## Team build flow (2026-11-30)
- Building/uploading products uses the team's plugins `mj4u-setup` + `mj4u-launch` (Hai Trung, repo `HaiTrung-Workspace/mj4u-product`, clone `~/Desktop/projects/mj4u-product`), installed via local marketplace `mj4u`. Teeinblue MCP `teeinblue` added (user scope). English map + update command: `research/reference/teeinblue-upload-flow-map.md`.
- Before a dry run: new session, owner logs in to the Teeinblue portal, Shopify adapter for launch steps (our app creds, not a Shopify MCP), repoint the team's local paths.
- Session: [2026-11-29](../../sessions/2026-11-29-research-flow-first-batch-teeinblue.md)

## Decisions / facts
- Teeinblue = personalizer; Conditional Logic + Clipart handles variable counts. Verified mechanics in `research/reference/teeinblue-assets-guide.md`.
- Text layer cannot populate from an Additional Option → Route A (conditional text layers) vs Route B (clipart word-images) — **open**.
- Pajama print master = **6335×7057 @300 DPI**, cut-and-sew leg panels.
- Photoshop MCP `execute_script`: no `#target`, explicit `return`.
- Binaries/PSDs live on firebits Drive `gdrive:madejustforyou` (rclone), not git.

## Open items
- Character-body anchors (regenerate from one template recommended); Tile B (11–15); background hex values; build the Teeinblue campaign.

## Detail
- `products/NV984-pajama/build/` · `library/personalizer/ASSET-SYSTEM.md` · SOPs in `sop-docs` (TASK-MKT-007…013, WF-MKT-005)
- Sessions: [2026-07-20](../../sessions/2026-07-20-pajama-clone-handoff.md) · [2026-07-26](../../sessions/2026-07-26-teeinblue-asset-system-handoff.md) · [2026-07-28](../../sessions/2026-07-28-winninghunter-ad-scoring-handoff.md)
