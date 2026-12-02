# Supplier mockup tools, MJ4U-014 (2026-12-03)

Each hole size prints at a different supplier, so each print file is checked against its own supplier's mockup.

| Blank | Tool looked for | Result |
|---|---|---|
| Merchize MPCSVN (1.3 in) | Seller page Mockup & Template tab; Drive folder Mockup/Size 9x9 | Found: "Mockup Memorial Pet Collar Sign Size 9x9.psd" (427 MB, 4 scenes, Design smart object + Collar + Pet name tag). Read with doc_template_psd.py, mockup/lop.txt. Merchize also lists a "Mockup Generator" feature (helpdesk article), not tried yet. |
| Printbelle UBPMS-Dark Gray Frame (2 in) | File Guidelines Drive folder; product page "Start designing" | No PSD. Folder has 2=Preview.png (design on the sign) and 1=Correct sample.png. Printbelle's "Start designing" designer needs a printbelle.com login, not tried yet. |
| Printbelle UPMSV2-Dark Gray Frame (3 in) | Same as above | Waiting on support (cau_hoi_printbelle.md). |

Thuoc do chot:
- 1.3 in (Merchize): the Merchize mockup PSD, scene 3 (`phoi/merchize_MPCSVN/MPCS_9x9_mockup.psd`), with the print file placed in its Design smart object.
- 2 in and 3 in (Printbelle): Printbelle's own 2=Preview.png overlay for the matching SKU (`phoi/printbelle_UBPMS/`), and the Printbelle designer once logged in. Never check a Printbelle print file on the Merchize PSD.
