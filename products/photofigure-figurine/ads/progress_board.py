#!/usr/bin/env python3
"""Owner progress board for the photofigure builds (owner 2026-12-22: "show me steps, where you are, start and stop").

  python3 progress_board.py                         # render PROGRESS.html from PROGRESS.json
  python3 progress_board.py set <build> <step#> <status> [note]   # status: todo|running|done|blocked; stamps times

PROGRESS.html refreshes itself every 15 s, so keep it open in the browser.
"""
import json, os, sys, time, html

HERE = os.path.dirname(os.path.abspath(__file__))
DATA, OUT = os.path.join(HERE, "PROGRESS.json"), os.path.join(HERE, "PROGRESS.html")
COL = {"done": "#2e7d32", "running": "#e08a00", "todo": "#9e9e9e", "blocked": "#c62828"}


def now():
    return time.strftime("%H:%M")


def render(d):
    rows = []
    for b in d["builds"]:
        steps = b["steps"]
        pct = round(100 * sum(s["status"] == "done" for s in steps) / len(steps))
        rows.append(f"<h2>{html.escape(b['name'])} <span class=pct>{pct}% done</span></h2>"
                    f"<div class=bar><div style='width:{pct}%'></div></div><table>"
                    "<tr><th>#</th><th>Step</th><th>Status</th><th>Start</th><th>End</th><th>Note</th></tr>")
        for i, s in enumerate(steps, 1):
            rows.append(f"<tr><td>{i}</td><td>{html.escape(s['step'])}</td>"
                        f"<td><b style='color:{COL[s['status']]}'>{s['status'].upper()}</b></td>"
                        f"<td>{s.get('start', '')}</td><td>{s.get('end', '')}</td><td>{html.escape(s.get('note', ''))}</td></tr>")
        rows.append("</table>")
    page = ("<!doctype html><meta charset=utf-8><meta http-equiv=refresh content=15><title>Build progress</title>"
            "<style>body{font:15px -apple-system,Helvetica,sans-serif;margin:24px;max-width:1100px}"
            "table{border-collapse:collapse;width:100%;margin-bottom:28px}td,th{border-bottom:1px solid #ddd;padding:6px 8px;text-align:left;vertical-align:top}"
            ".bar{height:10px;background:#eee;border-radius:5px;margin:4px 0 10px}.bar div{height:10px;background:#2e7d32;border-radius:5px}"
            ".pct{font-size:15px;color:#555;font-weight:normal;margin-left:10px}</style>"
            f"<h1>Build progress</h1><p>Updated {time.strftime('%Y-%m-%d %H:%M:%S')} (local). Refreshes every 15 s.</p>" + "".join(rows))
    open(OUT, "w").write(page)


if __name__ == "__main__":
    d = json.load(open(DATA))
    a = sys.argv[1:]
    if a and a[0] == "set":
        b = next(x for x in d["builds"] if x["id"] == a[1])
        s = b["steps"][int(a[2]) - 1]
        s["status"] = a[3]
        if a[3] == "running":
            s["start"] = now(); s.pop("end", None)
        if a[3] == "done":
            s.setdefault("start", now()); s["end"] = now()
        if len(a) > 4:
            s["note"] = a[4]
        json.dump(d, open(DATA, "w"), indent=1, ensure_ascii=False)
    render(d)
