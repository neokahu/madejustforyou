# so_form: accepted differences (MJ4U-050, 2026-12-01)

Run on a PRE-LAUNCH stand-in (`minh.json` built by `build/so_form_inputs.py` from artwork 1487523 v3533011; the storefront JSON is 404 until publish). Re-run on the real storefront JSON right after the draft launch and sync.

| Row | Reason |
|---|---|
| 1. Choose The Quote / lua chon + thu tu | Only the 5th option differs. The reference's blank option has no buyer-facing name in its config (file `00-trong.png`); ours is named "Your Custom Quote" so the buyer knows it opens the text box. Name approved by the owner in `bang_ten.md` (2026-12-01). The 4 preset quotes match in text and order. |
| 3. date field / nhan | "Choose Your Special Date (Year > Month > Day)" instead of "Choose Anniversary Date ( Start with Year > Month > Day )": the gift also covers "The Night You Became My Mom" and other non-anniversary dates. Approved in `bang_ten.md`. |
| 3. date field / loai o | Same buyer UI, different app: reference is a Customall MoonPhase date picker, ours the native Teeinblue Moon Phases layer (date picker, location change off). Not a real difference. |
| 6. Add a Family Line (optional) | Our planned edge over the reference (config table row "Children's names (our edge)"): optional, empty by default, does not change the default look. |

## Re-run 2026-12-02 (after the form fixes, artwork version 3543267)

`minh.json` is now built from a snapshot of the live artwork (`build/artwork_live_3543267.json`), not hand-typed layers. Same 4 differences as above, nothing new.

| Row | Reason |
|---|---|
| 2. Enter Your Custom Quote / chu goi y | Text differs from the reference on purpose: "Up to 35 characters on 2 lines. Put spaces between words so your quote fits nicely." The owner asked for the 35-character limit to be shown (2026-12-02). The machine marks it as a match. |
| Field order | The quote and custom quote now sit before the date format picker (`template-layer`), so the custom quote box opens right away. Field order the buyer sees still matches the reference. |
