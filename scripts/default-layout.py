#!/usr/bin/env python3
"""Set the vault's default Obsidian layout: graph view open, sidebars visible,
colored node groups per folder. Quit Obsidian first (it rewrites the layout on quit).

Usage: python3 scripts/default-layout.py [vault_path]
"""
import json, sys
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
cfg = root / ".obsidian"
cfg.mkdir(exist_ok=True)

def rgb(hex_):
    return {"a": 1, "rgb": int(hex_.lstrip("#"), 16)}

GROUPS = [  # folder → node color
    ("00 Inbox", "#9e9e9e"),
    ("10 Sessions", "#4a90d9"),
    ("20 Ideas", "#f2b630"),
    ("30 Projects", "#43a047"),
    ("40 Topics", "#8e5cc4"),
    ("50 Recaps", "#e8743b"),
    ("60 Personal", "#d9578a"),
]
HIDDEN = "-path:_System -path:scripts -path:docs -path:\"99 Archive\" " \
         "-file:README -file:AGENTS -file:CLAUDE -file:GEMINI -file:LICENSE -file:CONTRIBUTING -file:CHANGELOG -file:HOW-TO-USE -file:CARA-PAKAI -file:\"Vault Map\""

graph = {
    "collapse-filter": True,
    "search": HIDDEN,
    "showTags": False,
    "showAttachments": False,
    "hideUnresolved": True,
    "showOrphans": True,
    "collapse-color-groups": False,
    "colorGroups": [{"query": f'path:"{p}"', "color": rgb(c)} for p, c in GROUPS],
    "collapse-display": True,
    "showArrow": False,
    "textFadeMultiplier": 0,
    "nodeSizeMultiplier": 1.2,
    "lineSizeMultiplier": 1,
    "collapse-forces": True,
    "centerStrength": 0.5,
    "repelStrength": 10,
    "linkStrength": 1,
    "linkDistance": 250,
    "scale": 1,
    "close": True,
}

def leaf(id_, type_, title, state=None):
    return {"id": id_, "type": "leaf",
            "state": {"type": type_, "state": state or {}, "title": title}}

workspace = {
    "main": {"id": "main", "type": "split", "direction": "vertical", "children": [
        {"id": "main-tabs", "type": "tabs", "children": [leaf("graph-leaf", "graph", "Graph view")]}]},
    "left": {"id": "left", "type": "split", "direction": "horizontal", "width": 300,
             "collapsed": False, "children": [
        {"id": "left-tabs", "type": "tabs", "children": [
            leaf("files", "file-explorer", "Files", {"sortOrder": "alphabetical"}),
            leaf("search", "search", "Search")]}]},
    "right": {"id": "right", "type": "split", "direction": "horizontal", "width": 300,
              "collapsed": False, "children": [
        {"id": "right-tabs", "type": "tabs", "children": [
            leaf("backlinks", "backlink", "Backlinks"),
            leaf("outline", "outline", "Outline")]}]},
    "active": "graph-leaf",
    "lastOpenFiles": [],
}

(cfg / "graph.json").write_text(json.dumps(graph, indent=2))
(cfg / "workspace.json").write_text(json.dumps(workspace, indent=2))
app = cfg / "appearance.json"
a = json.loads(app.read_text()) if app.exists() else {}
a["showRibbon"] = True
app.write_text(json.dumps(a, indent=2))
print(f"Default layout written to {cfg}")
