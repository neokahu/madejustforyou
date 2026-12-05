#!/usr/bin/env python3
"""Build public/index.html from source/deck.json (order + slides_dir) and the shell (source/shell-head.html, shell-tail.html).
Deploy: npx wrangler@4 deploy (Cloudflare only; never a claude.ai copy)."""
import json
from pathlib import Path
S = Path(__file__).resolve().parent / "source"
d = json.loads((S / "deck.json").read_text())
slides = [(S / d.get("slides_dir", "slides") / f"{n}.html").read_text().strip() for n in d["order"]]
out = (S / "shell-head.html").read_text() + "\n\n".join(slides) + "\n" + (S / "shell-tail.html").read_text()
(S.parent / "public/index.html").write_text(out)
print(f"public/index.html: {len(slides)} slides ({', '.join(d['order'])})")
