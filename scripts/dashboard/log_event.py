#!/usr/bin/env python3
"""Claude Code hook (PostToolUse + SubagentStop): append one JSON line per event to events.jsonl.

Reads the hook input from stdin. Never blocks or fails the tool: every error is swallowed, exit 0.
Skips noise (Read, Grep, Glob, ToolSearch, TodoWrite). Read by scripts/dashboard/server.py.
"""
import json, os, re, shlex, sys, time

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "events.jsonl")
SKIP = {"Read", "Grep", "Glob", "ToolSearch", "TodoWrite", "LS", "NotebookRead"}
GEN = re.compile(r"(plenx_run\.py|botsd\.py\s+run)")


def summary(tool, ti):
    if tool == "Bash":
        return ti.get("description") or (ti.get("command") or "")[:80]
    if tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
        return ti.get("file_path") or ti.get("notebook_path") or ""
    if tool in ("Agent", "Task"):
        return ti.get("description") or ""
    for k in ("description", "prompt", "query", "file_path", "url"):
        if isinstance(ti.get(k), str):
            return ti[k][:80]
    return ""


def gen_info(cmd):
    """For a generation command, return {provider, job, out}; else None."""
    m = GEN.search(cmd or "")
    if not m:
        return None
    rest = re.split(r"&&|\|\||[|;\n]", cmd[m.start():])[0]
    try:
        parts = shlex.split(rest)
    except ValueError:
        parts = rest.split()
    pos, skip = [], False
    for p in parts[1:]:
        if skip:
            skip = False
        elif p.startswith("--"):
            skip = p in ("--label", "--notes", "--resume", "--purpose", "--cwd", "--max-wait")
        elif p != "run" and not p.startswith(">"):
            pos.append(p)
    return {"provider": "botsd" if "botsd" in parts[0] else "plenxai",
            "job": pos[0] if pos else "", "out": pos[1] if len(pos) > 1 else ""}


def main():
    d = json.loads(sys.stdin.read() or "{}")
    ev = d.get("hook_event_name", "")
    tool = "SubagentStop" if ev == "SubagentStop" else d.get("tool_name", "")
    if tool in SKIP:
        return
    ti = d.get("tool_input") or {}
    rec = {"t": time.strftime("%Y-%m-%dT%H:%M:%S"), "ts": time.time(), "event": ev,
           "session": d.get("session_id", ""), "agent": d.get("agent_id") or d.get("agent_type") or "",
           "tool": tool, "summary": "subagent finished" if ev == "SubagentStop" else summary(tool, ti),
           "cwd": d.get("cwd", ""), "agent_type": d.get("agent_type") or ""}
    if tool in ("Agent", "Task"):
        # link the parent's Agent call to the child agent id when the response carries it
        tr = d.get("tool_response")
        tr = tr if isinstance(tr, dict) else {}
        child = tr.get("agentId") or tr.get("agent_id") or ""
        if not child:
            m = re.search(r"agent[_ ]?[iI]d\W+([0-9a-f]{12,})", json.dumps(d.get("tool_response"))[:4000])
            child = m.group(1) if m else ""
        rec["child"] = child
        rec["subagent_type"] = ti.get("subagent_type") or ""
    if tool == "Bash":
        g = gen_info(ti.get("command", ""))
        if g:
            rec["gen"] = g
            rec["background"] = bool(ti.get("run_in_background"))
    with open(OUT, "a") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
