# Pipeline lessons

One dated line per thing that went wrong in a video build, with the rule that prevents it.
Written by `python3 scripts/pipeline/pipeline.py issue <build> "<what>" --rule "<rule>"`; the session card shows
the latest 10. When a rule can be checked by a script, the check goes into `scripts/pipeline/pipeline.py` in the
same change.

- 2026-12-22 PFN-FS-C0: built on the wrong reference and invented shots | Rule: replicate = the reference's shot list 1:1; brief check counts shots
- 2026-12-22 PFN-FS-C0: captions unreadable (too many words, too fast) | Rule: video-team README §2a, checked per card at plan
- 2026-12-22 PFN-FS-C0: dead-still end card and an abrupt hard cut into the last scene | Rule: last shot is a clip with a #NNN move; join into it is a dissolve or cut-on-action
- 2026-12-22 PFN-COUPLE-C0: a box reference still held the old man + dog figure and put it in the couple's box | Rule: every reference listed in shotlist.json refs with what it shows; guard refuses others
- 2026-12-22 PFN-COUPLE-C0: Seedream changed her hair and clothes in every frame | Rule: Seedream with references refused; use gpt-image-2.5-flare or nano-banana-pro
- 2026-12-22 all builds: steps skipped and rules made up while building | Rule: scripts/pipeline/pipeline.py stages; generation only at frames/clips through job files
