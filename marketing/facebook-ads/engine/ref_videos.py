#!/usr/bin/env python3
"""Reference videos and remake codes: the one place codes are made.

  python3 ref_videos.py code <url | file name>      # ref code of a video, e.g. TT87998990
  python3 ref_videos.py next <ref_code> [--store PF] # next free remake code for that source, e.g. PF-RM-TT87998990-2
  python3 ref_videos.py build                       # rebuild _ledgers/ref_videos.csv from the Apify pulls + downloads
  python3 ref_videos.py load                        # upsert both CSVs into Supabase mj4u-ads (SUPABASE_ACCESS_TOKEN)

Owner 2026-12-28: "we should have a way to code these video remakes", "source video should be unique", "all pass1 and
pass2 video should be save to database and matching with what videos based on it".
  ref_code    = platform (TT, IG, YT, FB) + the last 8 characters of the platform's own video id. 8, not 6: two different
                videos in the 568 pulled by 2026-12-28 share a 6-digit tail. Same video = same code on every machine, so
                two people working on different batches never need to agree on a number.
  remake_code = <STORE>-RM-<ref_code>-<n>, n = the nth remake of that source (another figure or story); a rebuild of the
                same remake adds v<k>: PF-RM-TT71509035-1v2. Ad names start with the remake code.
Canonical data: _ledgers/ref_videos.csv (built here, hand columns kept) and _ledgers/remakes.csv (by hand); db_sync.py
seed loads both into Supabase (tables from migration 016). Stdlib only.
"""
from __future__ import annotations
import csv, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LED = HERE.parent / "_ledgers"
HUB = Path.home() / "Desktop/projects-restored/photofigure"   # PhotoFigure hub: research pulls and downloads
RESEARCH = HUB / "ads/research"
PULLS = [("pass1", "apify-gift-videos-2026-12-26.json"), ("pass2", "apify-gift-videos-2026-12-26-pass2.json"),
         ("energetic-2026-12-28", "apify-energetic-reveal-2026-12-28.json")]
COLS = ["ref_code", "platform", "platform_video_id", "url", "author", "caption", "what", "views", "likes", "shares",
        "comments", "length_s", "posted_on", "batch", "batch_no", "status", "local_file", "notes"]
HAND = ("what", "notes", "status")          # kept from the existing CSV on rebuild (status only when set to remade)
PREFIX = {"tiktok": "TT", "instagram": "IG", "youtube": "YT", "facebook": "FB"}
ID_RES = [("tiktok", re.compile(r"tiktok\.com/@[^/]+/(?:video|photo)/(\d+)")),
          ("instagram", re.compile(r"instagram\.com/(?:[^/]+/)?(?:p|reel|reels|tv)/([A-Za-z0-9_-]+)")),
          ("youtube", re.compile(r"(?:youtu\.be/|[?&]v=|/shorts/)([A-Za-z0-9_-]{11})")),
          ("facebook", re.compile(r"facebook\.com/.*?(?:videos/|v=|reel/)(\d+)"))]
# Download file names: TikTok_<author>_<id>.mp4, NN_TikTok_<author>_<id>.mp4, Instagram_<author>_<code>.mp4,
# youtube_<channel>_<id>.mp4, C01-tiktok-<id>.mp4
FILE_RE = re.compile(r"(?:^|[_-])(tiktok|instagram|youtube|facebook)[_-](?:(?P<author>.*)_)?(?P<id>[A-Za-z0-9_-]+?)\.mp4$", re.I)


def video_id(s: str):
    """(platform, platform_video_id) from a URL or a download file name, or None."""
    for plat, rx in ID_RES:
        m = rx.search(s)
        if m:
            return plat, m.group(1)
    m = FILE_RE.search(Path(s).name)
    if m:
        return m.group(1).lower(), m.group("id")
    return None


def ref_code(platform: str, vid: str) -> str:
    return PREFIX[platform] + vid[-8:]


def read(path: Path) -> list[dict]:
    return list(csv.DictReader(open(path, newline=""))) if path.exists() else []


def next_remake(code: str, store: str = "PF") -> str:
    used = [r["remake_code"] for r in read(LED / "remakes.csv") if r["ref_code"] == code and r["store"] == store]
    n = max([int(re.search(r"-(\d+)(?:v\d+)?$", c).group(1)) for c in used] or [0]) + 1
    return f"{store}-RM-{code}-{n}"


def build():
    rows: dict[str, dict] = {}
    for batch, fname in PULLS:
        data = json.load(open(RESEARCH / fname))
        for r in (data["rows"] if isinstance(data, dict) else data):
            vi = video_id(r.get("url") or "")
            if not vi:
                continue
            code = ref_code(*vi)
            if code in rows:                      # pulled again by a later query: keep the first batch
                continue
            rows[code] = {"ref_code": code, "platform": vi[0], "platform_video_id": vi[1], "url": r["url"],
                          "author": r.get("author") or "", "caption": (r.get("text") or "").replace("\n", " ")[:500],
                          "views": r.get("views") or "", "likes": r.get("likes") or "", "shares": r.get("shares") or "",
                          "comments": r.get("comments") or "", "length_s": r.get("secs") or "",
                          "posted_on": (r.get("date") or "")[:10], "batch": batch, "status": "pulled"}
    for f in sorted((RESEARCH / "downloads").rglob("*.mp4")) + sorted(RESEARCH.glob("*/downloads/*.mp4")):
        vi = video_id(f.name)
        if not vi:
            print(f"  no video id in {f.name}: add it by hand", file=sys.stderr)
            continue
        code = ref_code(*vi)
        rel = str(f.relative_to(HUB))
        parts = f.relative_to(RESEARCH).parts
        batch = parts[1] if parts[0] == "downloads" and len(parts) > 2 else ("shortlist" if parts[0] == "downloads" else parts[0])
        r = rows.setdefault(code, {"ref_code": code, "platform": vi[0], "platform_video_id": vi[1], "batch": batch,
                                   "url": canonical_url(vi[0], vi[1], FILE_RE.search(f.name)["author"] or "")})
        r["status"] = "skipped" if "skipped" in parts else "downloaded"
        r["local_file"] = rel
        if batch in ("pass1", "pass2") and r.get("batch") not in ("pass1", "pass2"):
            r["batch"] = batch
        m = re.match(r"(\d{2})_", f.name)
        if m and batch == "pass2":
            r["batch_no"] = int(m.group(1))
    for readme in list((RESEARCH / "downloads").rglob("README.md")) + list(RESEARCH.glob("*/downloads/README.md")):
        for line in open(readme):                 # README tables: | [#] | File | Views | Len | What |
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            f = next((c for c in cells if c.endswith(".mp4")), None)
            vi = video_id(f) if f else None
            if vi and ref_code(*vi) in rows and not rows[ref_code(*vi)].get("what"):
                rows[ref_code(*vi)]["what"] = cells[-1]
    old = {r["ref_code"]: r for r in read(LED / "ref_videos.csv")}
    for code, r in rows.items():
        o = old.get(code, {})
        for k in HAND:
            if o.get(k) and (k != "status" or o[k] == "remade"):
                r[k] = o[k]
    for r in read(LED / "remakes.csv"):           # a source with a remake is "remade"
        if r["ref_code"] in rows:
            rows[r["ref_code"]]["status"] = "remade"
    for code, o in old.items():                  # rows added by hand stay
        rows.setdefault(code, o)
    out = LED / "ref_videos.csv"
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, COLS, extrasaction="ignore")
        w.writeheader()
        for code in sorted(rows, key=lambda c: (rows[c].get("batch", ""), str(rows[c].get("batch_no", "")).zfill(3), c)):
            w.writerow(rows[code])
    n = {s: sum(r.get("status") == s for r in rows.values()) for s in ("pulled", "downloaded", "skipped", "remade")}
    print(f"wrote {out} ({len(rows)} videos: {n})")


def load():
    """Upsert ref_videos.csv and remakes.csv through the Supabase Management API (the access token in
    ~/.global-keys.env; the engine's service key was lost with .env on 2026-12-24), then mark remade sources."""
    import ssl, urllib.error, urllib.request
    tok = next(l.split("=", 1)[1].strip().strip('"') for l in open(Path.home() / ".global-keys.env")
               if l.startswith("SUPABASE_ACCESS_TOKEN="))
    ctx = ssl.create_default_context(cafile="/etc/ssl/cert.pem")

    def run(sql):
        req = urllib.request.Request("https://api.supabase.com/v1/projects/bjplojqovxetmbchzzms/database/query",
                                     method="POST", data=json.dumps({"query": sql}).encode(),
                                     headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json",
                                              "User-Agent": "mj4u-ref-videos"})
        try:
            return json.loads(urllib.request.urlopen(req, context=ctx).read() or b"[]")
        except urllib.error.HTTPError as e:      # the database's own reason (e.g. a status outside the check list)
            sys.exit(f"Supabase refused: {e.read().decode()[:400]}")

    def lit(v, kind=None):
        v = "" if v is None else str(v).strip()
        if not v:
            return "null"
        if kind:
            try:
                return str(kind(float(v)))
            except ValueError:
                return "null"
        return "'" + v.replace("'", "''") + "'"

    nums = {"views": int, "likes": int, "shares": int, "comments": int, "batch_no": int, "length_s": float}
    for table, key, cols in (("ref_videos", "ref_code", COLS), ("remakes", "remake_code", None)):
        data = read(LED / f"{table}.csv")
        cols = cols or list(data[0])
        vals = ["(" + ",".join(lit(r.get(c), nums.get(c)) for c in cols) + ")" for r in data]
        upd = ",".join(f"{c}=excluded.{c}" for c in cols if c != key)
        for i in range(0, len(vals), 200):
            run(f"insert into {table} ({','.join(cols)}) values {','.join(vals[i:i + 200])} "
                f"on conflict ({key}) do update set {upd};")
        print(f"  {table}: {len(vals)} upserted")
    run("update ref_videos set status='remade' where ref_code in (select ref_code from remakes) and status<>'remade';")


def canonical_url(platform: str, vid: str, author: str) -> str:
    return {"tiktok": f"https://www.tiktok.com/@{author}/video/{vid}" if author else f"https://m.tiktok.com/v/{vid}.html", "instagram": f"https://www.instagram.com/p/{vid}/",
            "youtube": f"https://www.youtube.com/watch?v={vid}", "facebook": f"https://www.facebook.com/watch/?v={vid}"}[platform]


def main():
    a = sys.argv[1:]
    if a[:1] == ["code"] and len(a) == 2:
        vi = video_id(a[1])
        sys.exit(f"no video id in {a[1]!r}") if not vi else print(ref_code(*vi))
    elif a[:1] == ["next"] and len(a) >= 2:
        print(next_remake(a[1], a[a.index("--store") + 1] if "--store" in a else "PF"))
    elif a[:1] == ["build"]:
        build()
    elif a[:1] == ["load"]:
        load()
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
