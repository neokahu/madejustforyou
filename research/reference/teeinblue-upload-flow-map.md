# Teeinblue upload/build flow: map of the teammate's plugin

Source: teammate's plugin repo `~/Desktop/projects/mj4u-product` (Vietnamese), read 2026-11-29. Read-only map, nothing was run.
Scope: building a personalized product on Teeinblue and launching it to madejustforyou.net. Research (RS1) and order fulfillment (F1) are out of scope.

Key files (all under `plugins/`):
- Shared rules: `mj4u-setup/shared/luat-chung-mj4u.md` plus 4 siblings (`--form-teeinblue`, `--phoi-va-mockup`, `--firetasks`, `--nhat-ky`). These rules win over any single skill.
- Orchestrator: `mj4u-setup/skills/mj4u-teeinblue-recreate/SKILL.md` (R0, v0.36.0) and its `references/`.
- Helper skills: namer (S2), visual (S3), variants (S4), mockup-printarea-check (S5), design-brief (D1) in `mj4u-setup`; listing (P1), publish (P2), upload-drive (P3) in `mj4u-launch`.

Vocabulary: "người duyệt" = the owner/approver (Hải Trung). "phôi" = blank / Product Base from a print provider. "mẫu" = the reference product being rebuilt. "Cổng" = gate.

---

## 1. End-to-end steps and gates

The core idea: evidence lives in files, a script (`cong_chan.py`) checks the files, and missing evidence blocks the next step. There are three machine gates (Gate 0, Gate A, before Launch) and two owner gates (A and B).

Before anything: one up-front permission from the owner covers: sync with all 10 flags off, replacing Shopify images via `fileUpdate`, filling listing while DRAFT, creating categories/mockups/artwork copies, pushing the Drive folder. Always asked separately: price, deletes, money (test print orders), customer email, editing live artwork without a copy, setting ACTIVE.

### Gate 0 + Gate 1: read the blank, read the reference (R0, main session only)
- What: create `products/_clone-test/<working-name>/` with one numbered file per gate. Open the print provider's print template and mockup PSD/TIF from the blank library `products/_phoi/` (download there if missing). Run `doc_template_psd.py` on every size. Copy the full logged-in blank page text (price, ship, print notes, Mockup & Template tab). Find the provider's own mockup tool and lock one "measuring stick" image. Open the provider's "correct sample" print file and measure hem, cuff, neck bands and safe area.
- Identify the reference's personalization app (BuildYou, Customily, Teeinblue, Customall), pull its public config JSON, save it and all its clipart to `clipart-goc/` at once (Teeinblue cannot give the masters back later).
- Fingerprint the blank: compare the reference's size chart numbers and description word for word against candidate blanks at every connected print provider (`list-fulfillments-tool`). Pass = at least 80% of measurements within 0.3 in. Otherwise list the gaps and ask the owner.
- List every item in the reference config in a comparison table (layers, preview-only layers, text color rules, fonts, char limits, categories and counts, defaults, bundles, variant prices, listing image count). No row may stay "not yet".
- Check every font with `kiem_font.py` (Vietnamese and accented glyphs).
- Price = competitor price rounded to .95. Flag sizes the reference has and the blank lacks as a separate question for Gate A.
- Evidence files in `00_cong0/`: `template/lop.txt` + images, `mockup/lop.txt`, `product_base.md`, `ghi_chu_in.md`, `cau_hinh_mau.json`, `font.md`, `bang_cho_phoi.md` (with "Phôi chốt:" line), `mockup_nha_in.md` (with "Thuoc do chot:" line), `doc_xong.md` (7 answers). Plus the 7-line "Gate 0 ticket" in `00_phan-tich-mau.md`.
- Pass: `python3 cong_chan.py <product dir> 0` passes BEFORE the first write to Teeinblue, Shopify, clipart or mockups. Applies to refines too.
- Owner: told at once if any source is locked or unreachable. Owner logs in; the AI never types passwords.

### Gate 2: blank and Product Base (R0)
- What: import the blank into a Teeinblue Product Base, clear internal name, sizes small to large (Product Base > Variants > Display settings), prices from Gate 1. Variant label must not clash with another option name (use "Product").
- Pass: no launch error about option values; single-value variant rows left alone (store setting).

### Gate 3: print file, artwork, form (R0 + S2 namer + S3 visual + optional S4/D1)
- What: build the print-file layout per the provider spec (cut layer with hanging hole, safe zone by color lines, hidden parts excluded). Reuse coordinates from a live product on the same blank. Build the artwork on a duplicate (`duplicate-artwork-tool`), place layers by measured reference positions (`sovitri/`), curved names, two-step options, character limits in `font_character_config`.
- Upload clipart (`create-clipart-upload-tool` + `confirm-clipart-upload-tool`) into the fixed category tree, set image size standards (bg 1200, parts 800, thumbs 300).
- Thumbs: set them only after the server finishes processing uploads, in the MJ4U style (solid color swatches, Clay crossed-circle for "none", tight-cropped real items).
- Form: nothing preselected, but the empty preview must still show a sample layer. Dropdown vs image tiles to match the reference.
- Multi-template artwork (3+ templates): reduce layers, then split into separate templates (not Global Template) unless the campaign JSON would pass 20 MB.
- Namer (S2) produces `bang_ten.md` (names for every option the customer reads, colors from the MJ4U color vocabulary, enable "show name on hover"). The owner signs it off BEFORE any image that shows option names is built.
- D1 design-brief is only used when artwork is outsourced to a designer (6 "atoms" model). S4 variants adds apparel styles/colors. S5 printarea-check compares every mockup's print box against the flat-lay.
- Pass: safe-zone script 0 errors at the tallest/widest option of every category; `validate-artwork-tool` 0 errors and 0 duplicate layer ids; test print (Teeinblue "Generate test design", not a real order) passes `kiem-file-in.py`.

### Gate 4: product images (R0 + S3 visual)
- What: fill the "image set ticket" first: one row per reference image. Static image count = reference count, each a different scene, product at 70 to 90% of frame. Scene sources in order: provider PSD/TIF, then real photos from the same competitor group, then ask the owner.
- Live preview frames, borders, chains and strings come from the provider PSD via Photoshop scripts (`ps_vien_psd.jsx`), never hand drawn. Grid image: 1000x1000 PNG on white, set as campaign featured image AND Shopify image 1. White-background shots never go in the gallery.
- Product Details image in MJ4U style (Cream, Playfair Display 700 + Hanken Grotesk, real finished size). Photo-upload products get the shared "Do & Don't" photo guide image.
- Pass: every row of the ticket "pass", side-by-side composite with the reference.

### Before Gate A: machine checks + independent review (R0 main session)
- `so_mau.py` (positions, size, curvature vs reference, every template, 3 text sets incl. accents), `so_form.py` (form field by field vs reference), `soat_thumb.py` and `so_thumb_mau.py` (thumbs, open the image sheets), then `cong_chan.py <dir> A`.
- An independent sub-agent with fresh context runs `review-doc-lap.md` (re-runs the gate, checks print notes, PSD layers, comparison table, image count).
- Also: campaign JSON code 200 and under 20 MB, longest freeze under 1.5 s on emulated phone, gallery images non-zero width.
- Pass: `cong_chan.py A` passes. "Do it all in one go" from the owner never skips this.

### Gate A: owner approves the test build (OWNER)
- Sent once, batched: side-by-side comparison page (reference left, ours right), the 5 machine results, open questions. Owner sends all comments in one round; fixes are made in one round.

### Gate 5: listing (P1 mj4u-listing, can run as Sonnet sub-agent)
- What: US English title, HTML description, SEO, handle, tags from the tag convention, Product Type from the fixed vocabulary (never "Customizer"), Vendor "Made Just For You", alt text, sourcing metafields. Specs come from the live blank page only; unknown facts marked `[UNVERIFIED]`.
- Output: `Content-listing_<name>.md` + `.docx` in a fixed layout.

### Gate 6 = Gate B: launch (OWNER says "ok launch", then P2 mj4u-publish)
- Send: approved comparison page, grid image, price table, listing, `cong_chan A` result.
- Launch in Teeinblue (it goes ACTIVE on Shopify instantly, no confirm dialog). Immediately set Shopify to DRAFT, fill listing, check, then ACTIVE.

### Gate 7: after launch (P2 mj4u-publish)
- Paste description, SEO, metafields, alt text on Shopify. Shorten the handle on BOTH Shopify and Teeinblue (`update-campaign-handle-tool`) before any further sync.
- Replace Launch-generated media with images built from the real print file (`fileUpdate` keeps ids). Image 1 grid, image 2 a static scene.
- Every later sync: `sync-campaign-tool` with all 10 flags false; snapshot listing before, compare after.
- Reviews only if the owner approves source and count in that session (copy real reviews verbatim, never write new ones).
- Log in `product-registry.csv`, master Google Sheet, `publish-automation-gaps.md`.

### Gate 8: Drive archive (P3 mj4u-upload-drive, Sonnet sub-agent)
- Push the product folder to Drive "Hồ sơ sản phẩm" (README at 3 levels, listing as Google Doc, working images, Shopify images numbered, `Artwork-ban-dang-ban/` exported from the live artwork with `thong-so.md`). Move the competitor ads folder in. Then clean the local disk.

### Final acceptance (`references/nghiem-thu.md`)
- ~50 checkbox items. Report "done" only with the 5-machine table attached. Fill FireTasks Output with links only.

---

## 2. Hard rules (red-flag items) and their incidents

- Sync Teeinblue to Shopify with all 10 content flags false (tool default is true). SP10, 2026-10-04: title, description and alt text wiped.
- Even a 10-flags-off sync pushes the campaign handle. XM26-01, 2026-11-11: live URL 404 for about 2 minutes. Set the same handle in Teeinblue before the first sync.
- The Teeinblue editor "Launch" button publishes ACTIVE with no confirm. XM01, 2026-10-20: live 2 minutes with the supplier's "Made in Vietnam" text.
- Never edit live artwork directly: duplicate, test, approve, swap. HW02 and SP23 fixes after launch.
- Open the provider template and mockup before the first write, measure safe zone by line color. SP23: Santa hat crossed the cut line by 47 px, dashed "don't cross" line misread as safe edge.
- Read the template's smart-object designs, not just its text layers; check real customer photos before judging how the product looks. SP15, 2026-10-30: false alarm about colors not lighting up.
- Fingerprint the blank by size chart at every provider. XM26-08, 2026-11-19: wrong blank chosen 3 times, print sheet redone 3 times.
- Open the provider's correct-sample print file. XM26-08: hem band off 120 px, cuff off 136 px.
- Use the right provider's own mockup tool as one fixed measuring stick. XM26-08: 7 wrong background patches in a row.
- Name text layout follows an arc with `curve_enabled: true`, first name biggest, others equal. HW01.
- Thumb rules: solid swatches for skin/hair/eye, Clay crossed-circle for "none", tight-cropped items, never auto-generated whole-sheet thumbs. Repeated owner corrections 2026-10-18 and XM26-08 (5,153 pet thumbs missed).
- Set thumbs only after the server finishes processing. SP01: 11 of 12 thumbs overwritten.
- Nothing preselected on the form, but the empty preview must show a sample layer. ALN 2026-10-27: ad traffic saw a blank shirt.
- A layer conditioned on two fields needs a default on one of them. PPW and SP03, 2026-10-28.
- Two-step option conditions use the child category id, not clipart URL or id. HW02.
- Never pass `layers` to `update-campaign-mockup-tool`; use `update-mockup-layer-tool`. SP14, XM26-02: blank white gallery tiles (third repeat).
- Static images and Product Details assigned to every variant; live image per variant comes first. SP23.
- Global Template makes the page freeze; use separate templates under 20 MB. SP23: 8.0 s vs 0.97 s; 40 MB campaign JSON gave HTTP 500.
- Duplicating artwork creates duplicate layer ids within and across copies. XM01: 1 inside, 9 across 10 artworks.
- Option names signed off (`bang_ten.md`) before building images that show names. XM26-07.
- Renaming options can break name-matched layers; re-test print through the real order path. XM26-08.
- Never skip Gate A machines, even when told "do it in one go". XM26-08, 2026-11-20.
- Changing font means redoing every image with customer text. XM26-07.
- Strings and chains thread through the hole in two layers. XM26-03.
- White-background product shots only as grid image, never in gallery. Snowman, Candle Warmer, 2026-11-16.
- Photo-upload layers with face cutout or background removal need the Do & Don't image. XM26-01.
- Single-value variant rows are a store setting; never edit or report them. XM26-02/03 (AI misread `sr-only` text).
- FireTasks Output holds only links in a fixed format. XM26-01.
- Never write "clone" or "copy" in saved text; no em dashes.
- Do not make your own `.Trashes` on the external SSD. 2026-11-04: 637 MB stuck.

---

## 3. What it needs to run

Tools and services:
- **Teeinblue MCP server** (the bulk of the work): ~50 tools named `*-tool`, e.g. `get-layer-schema-tool`, `duplicate-artwork-tool`, `update-artwork-layer-tool`, `render-design-preview-tool`, `get-form-preview-tool`, `validate-artwork-tool`, `generate-test-design-tool`, `create/confirm-clipart-upload-tool`, `update-clipart-category-tool`, `bulk-upload-asset-thumbnails-tool`, `update-mockup-layer-tool`, `bulk-assign-campaign-mockup-variants-tool`, `sync-campaign-tool`, `update-campaign-handle-tool`, `list-fulfillments-tool`, `bulk-update-product-variants-tool`.
- **Teeinblue portal in a logged-in browser**: many steps call `portal-api.teeinblue.com/api` and its GraphQL from inside the portal tab (cookie + `X-XSRF-TOKEN`, header `x-acting-user-id: 47729`): artwork PUT, mockup generate, featured image, file uploads (only the portal tab can PUT to the storage host).
- **Browser setup**: `chrome-devtools-mcp` driving chrome-agent-1..4 (ports 9222 to 9225), pre-logged-in profiles on `/Volumes/KioxiaSSD-1TB/agents/mj4u-agent-N`, opened by `_shared/scripts/mo-chrome-agent-ssd.command`.
- **Shopify MCP/connector** (GraphQL: `productUpdate`, `fileUpdate`, `productCreateMedia`, `stagedUploadsCreate`). Shopify login is not done through the agent browser (Cloudflare loop).
- **Photoshop** (Adobe Photoshop 2026) driven by `osascript ... do javascript` with `.jsx` files.
- **Google Drive**: Drive connector (search, create folder/doc, move) plus Google Drive for desktop mounted on the teammate's Mac at `~/Library/CloudStorage/GoogleDrive-trung.nguyen@firebits.com/...`.
- **FireTasks** web app (task Output field, manual edit).
- **Claude Cowork "device" tools** (`device_bash`, `device_request_folder_access`, `device_request_delete_permission`, `device_list_dir`), osascript on the real Mac.
- **Coordination artifact** "Bàn điều phối" (claude.ai artifact, `ArtifactData`) and the `hub-bao-cao` plugin's `bao_cong` tool (optional, skipped if missing).
- Public endpoints: `api.teeinblue.com/api/merchant/campaigns/<shopify_id>.json?shop=fqc1kr-zd.myshopify.com`, BuildYou/Customily config APIs, Merchize/Printway/Printbelle seller portals (logged in), Cutout.pro key in Teeinblue.
- Local CLI: python3 with psd-tools, numpy, OpenCV (SIFT, inpaint), PIL, fontTools; ImageMagick; `sips`; `qlmanage`; `pandoc`; rembg and Real-ESRGAN for edge cases.

Local paths assumed (teammate's workspace root `~/Documents/Claude-workspace/07-justmade4u/`):
- `products/_phoi/<Provider>/<SKU name>/` blank library (symlink to `/Volumes/KioxiaSSD-1TB/mj4u/_phoi/`), with `_phoi/README.md`.
- `products/_clone-test/<working-name>/` per-product work folder, with `00_cong0/`, `clipart-goc/`.
- `products/_drive-push/`, `_tmp_print/`, `_don-o/README.md`, `/Volumes/KioxiaSSD-1TB/mj4u/_assets/`.
- `sop/pod-tools/`: `product-registry.csv`, `khung-phoi/<SPU>.md`, `chon-phoi.md`, `publish-automation-gaps.md`, `chuan-file-in-nha-in.md`; `sop/infra/bai-hoc-da-verify.md`; `context/bang-tu-vung-mau-mj4u.md`; `_memory/`.
- Drive root "Hồ sơ sản phẩm" id `1ihVV5nneSI3jTVvY--4Xw8ZgNN3cysY7`; master sheet `1gQomjzrVZMB8NfcDX2QdDA9Nt9mw1M44qSJWC51sdx8`.

Scripts (in `mj4u-teeinblue-recreate/references/` unless noted):
- `cong_chan.py <dir> 0|A`: the gate. Checks evidence files exist and are filled; blocks the step if not.
- `doc_template_psd.py`: reads every layer of a provider PSD/TIF (text and smart-object designs), exports composite images.
- `kiem_font.py`: checks a font has the glyphs customer names need.
- `so_mau.py`: overlays our render on the reference image (SIFT), measures position, size, angle, curvature per element.
- `so_form.py`: diffs our campaign JSON form against the reference config, field by field.
- `soat_thumb.py`: checks every option thumb against the thumb rules, outputs image sheets.
- `so_thumb_mau.py`: puts reference thumbs above ours per field for visual compare.
- `soat_vung_an_toan.js`: renders every option of every layer in every template against cut line and safe zone (runs in portal tab).
- `khuon_chung.js`, `toc_do_trang.js`: build Global Template, then split into separate templates, trim unused rows.
- `sovitri/*.py`: solve and remap layer positions from the reference's templates.
- `ban_do_mockup/*.py`: calibration print files and decoding of a provider's mockup tool into a pixel map; render mockups locally; measure seams and panel scale.
- `o_design_here.py`, `doi_font_anh_tinh.py`, `ghep_tinh.py`, `ghep_sp20.py`, `mockup9.py`, `live_luoi_sp20.py`, `pd_mj4u_sp20.py`, `khoen_mau.py`, `khung_chuan.py`, `tinh_xich.py`, `ps_tinh_xich.py`: one-off compositors for past products (draw "design here" box, rewrite names in a new font, static/live/grid images, Product Details, hanging ring, frame, chain offsets).
- `ps_vien_psd.jsx`: places our print file into the PSD mockup smart objects and exports live-preview frame, border, string. `ps_live4/6`, `ps_nen*`, `ps_dung_sp15`, `ps_tinh_sp20.jsx`: product-specific Photoshop builds.
- Visual skill references: `psd_homography.py`, `psd_composite*.py`, `acrylic.py`, `hang2.py`, `grid_acr.py`, `worn_mockup_comp.py`, `pajama_map.py`, `vien_theo_nen.py`, `net_bong.py`, `ps_lop_raster.py`, `ps_dung_bo_anh.jsx`, `ps_list_layers.jsx` (compositing without Photoshop, acrylic edges, chains, worn mockups, PSD layer listing).
- Ops skill: `kiem-file-in.py` (print file check, used at Gate 3).
- Upload-drive: `doi_chieu.py` (compare local files vs Drive, read-only), `chuyen_drive.sh` (move missing files to Drive archive).

---

## 4. Portability: what breaks in our repo, what carries over

Tied to the teammate's machine (would break as-is):
- Hardcoded absolute paths: `/Users/haitrung/Documents/Claude-workspace/07-justmade4u/...` in `ps_*.jsx`; `/Volumes/KioxiaSSD-1TB/mj4u/...` in `ps_vien_psd.jsx` and `ban_do_mockup/`; a stale scratchpad font path in `doi_font_anh_tinh.py`. Most product-specific scripts are tied to one past SKU.
- The `07-justmade4u/` workspace tree (`_phoi`, `_clone-test`, `sop/pod-tools/*`, `context/`, registry CSV) does not exist in our repo. Our equivalents are `products/MJ4U-NNN/` and `products/_registry/product-tracker.csv`.
- External SSD and pre-logged-in chrome-agent profiles plus the `.command` launcher.
- Cowork-only device tools (`device_bash` etc.) and the coordinator artifact; Claude Code has plain Bash instead.
- Drive for desktop mount under the teammate's email; FireTasks task layout and Output conventions.
- Teeinblue MCP and Shopify MCP: neither is in our local `~/.claude.json` server list (might exist as claude.ai connectors; not verified).
- Photoshop via osascript: our Photoshop MCPs (`adobe-photoshop`) failed to connect this session; `photoshop` MCP exists.

Portable as-is or with a path swap:
- The gate design and rules (shared rules, gate order, owner stops, 10-flag sync, thumb rules, layer rules, image ticket, acceptance checklist).
- `cong_chan.py`, `so_form.py`, `soat_thumb.py`, `so_thumb_mau.py`, `so_mau.py`, `kiem_font.py`, `doc_template_psd.py`: take paths as arguments, only need python libs. The shop domain `fqc1kr-zd.myshopify.com` and user id `47729` are store-level, so they are correct for us too (same store).
- `soat_vung_an_toan.js`, `khuon_chung.js`, `toc_do_trang.js`: run in any logged-in portal tab.
- `ban_do_mockup/` method (swap the two hardcoded paths).
- Teeinblue IDs (clipart category tree roots, shared photo-guide mockup 1420165) are account-level and still valid.

---

## 5. Handoff points

Input at the start:
- Minimum: a link to the reference product to rebuild (Wander Prints, Macorner, etc.), plus a working name / product code. Usually it comes from the research brief (RS1) or a FireTasks batch row (blank, provider, price).
- For a refine: the existing Drive product folder.
- Owner availability for logins (Teeinblue portal, provider portals) and the one-time permission set.
- Optional: a design brief (D1) when artwork is outsourced; then publish starts from a freelancer-built campaign link instead.

Output at the end:
- Shopify product ACTIVE on madejustforyou.net with short handle matching Teeinblue, listing, alt text, sourcing metafields, cost per item, grid image first.
- Teeinblue campaign (Product Base, artwork, clipart categories, mockups) in sync with 10 flags off.
- Local product folder with `00_cong0/` evidence, `00_phan-tich-mau.md`, listing md/docx, 5-machine result table.
- Drive folder `Hồ sơ sản phẩm/<STT>. <working name>/` with README, listing doc, images, `Artwork-ban-dang-ban/`, competitor ads.
- Registry CSV row and master Google Sheet updated.
- FireTasks Output filled with links only: reference link, store page, competitor ads (parent task); Teeinblue campaign edit link (Setup campaign); Drive folder link (Publish task).

## Installed here (2026-11-30)

- Teeinblue MCP: `claude mcp add -s user --transport http teeinblue https://mcp.teeinblue.com/mcp --header "Authorization: Bearer <token>"`, token = `TEEINBLUE_API_KEY` in `~/.global-keys.env`. Tools load in sessions started after the add.
- Plugins `mj4u-setup` and `mj4u-launch` (user scope) from a local marketplace `mj4u` at `~/.claude/local-marketplaces/mj4u`, whose `plugins/` are symlinks into the clone `~/Desktop/projects/mj4u-product/plugins/`. The plugin.json version in `plugins/` lags (says 1.6.0); content matches `dist/` 1.8.0 / 1.3.19.
- Update after the teammate ships: `git -C ~/Desktop/projects/mj4u-product pull && claude plugin marketplace update mj4u && claude plugin update mj4u-setup@mj4u && claude plugin update mj4u-launch@mj4u`.
- Still not set up: logged-in Teeinblue portal browser, Shopify connection for the launch steps, local paths that point to the teammate's machine.
