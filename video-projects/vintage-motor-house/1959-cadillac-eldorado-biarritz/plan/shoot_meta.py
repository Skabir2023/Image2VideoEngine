#!/usr/bin/env python3
"""Shoot this film's plates on Meta AI through the engine's Browser MCP bridge.

`tools/shoot_plates.py` fills `div[contenteditable=true]`, but the current meta.ai page has
three editors with that selector (two of them 0×0), so the fill is ambiguous. This runner
keeps the engine's rules — one chat for the whole film, one prompt at a time, a prompt is
never re-sent, the newest *new* image is the plate — and replaces the send with an explicit
insert into the one visible Lexical editor.

It also starts a NEW chat and refuses to run if that chat already holds images, so a stale
picture from an older chat can never be mistaken for a plate.

Run from the engine root:
    python3 video-projects/<page>/<film>/plan/shoot_meta.py video-projects/<page>/<film> \
        [--only FILE] [--limit N]
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ENGINE / "tools"))

import shoot_plates as sp  # noqa: E402

VISIBLE = ("[...document.querySelectorAll('div[contenteditable=true]')]"
           ".find(x => x.getBoundingClientRect().height > 0 && x.getBoundingClientRect().width > 0)")


def composer_text(bridge) -> str:
    return sp.js(bridge, "() => { const e = " + VISIBLE + "; return e ? (e.innerText || '') : '' }")


def new_chat(bridge) -> None:
    """Open a fresh chat with a real navigation, then prove it holds no generated image.

    The app is a SPA: clicking the sidebar's "New chat" link from script leaves the previous
    conversation mounted (15 images still in the DOM), so the plate detector would see old
    pictures. A full goto rebuilds the page on an empty composer.
    """
    out, err = bridge.run("goto https://meta.ai/", 120)
    if err:
        raise SystemExit(f"could not open meta.ai: {(out or '').strip()[:200]}")
    for _ in range(20):
        time.sleep(0.8)
        try:
            if composer_text(bridge).strip() == "" and not sp.find_images(bridge):
                return
        except Exception:
            pass
    raise SystemExit("meta.ai loaded but the chat is not empty — check the tab manually")


def send(bridge, prompt: str) -> None:
    clean = " ".join(prompt.split())
    payload = json.dumps(clean)
    expr = ("() => { const e = " + VISIBLE + "; if (!e) return 'no-composer';"
            " e.focus(); document.execCommand('selectAll'); document.execCommand('delete');"
            f" document.execCommand('insertText', false, {payload});"
            " return (e.innerText || '').length }")
    sp.js(bridge, expr)
    got = ""
    for _ in range(12):
        time.sleep(0.25)
        got = composer_text(bridge)
        if len(got) >= max(20, len(clean) // 2):
            break
    if len(got) < max(20, len(clean) // 2):
        sp.js(bridge, expr)
        time.sleep(1.0)
        got = composer_text(bridge)
    if len(got) < max(20, len(clean) // 2):
        raise RuntimeError(f"the composer holds {len(got)} characters — nothing sent")
    bridge.run("press Enter", 60)
    time.sleep(3)


def collect_new(bridge, seen: set[str], raw: Path) -> str:
    """Wait for a picture that was not on the page before this prompt."""
    time.sleep(sp.FIRST_CHECK)
    for k in range(sp.CHECKS + 1):
        pool = [s for s in sp.find_images(bridge) if s not in seen]
        if pool:
            time.sleep(sp.SETTLE)
            pool = [s for s in sp.find_images(bridge) if s not in seen]
        for cand in reversed(pool):
            seen.add(cand)
            try:
                sp.fetch_image(bridge, cand, raw)
            except Exception:
                continue
            if raw.exists() and raw.stat().st_size > 4000:
                return cand
        if k < sp.CHECKS:
            time.sleep(sp.POLL)
    return ""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("film")
    ap.add_argument("--only")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    film = (ENGINE / args.film).resolve()
    identity, shots = sp.parse_plates(film)
    stills = film / "stills"
    stills.mkdir(exist_ok=True)

    todo = []
    for sh in shots:
        plate = stills / sh["file"]
        if args.only and sh["file"] != args.only:
            continue
        if plate.exists() and not args.only:
            continue
        todo.append((sh, plate, sp.plate_prompt(identity, sh)))
    if args.limit:
        todo = todo[: args.limit]
    if not todo:
        print("every requested plate is already on disk")
        return

    bridge = sp.Bridge()
    tab = sp.pick_tab(bridge)
    new_chat(bridge)
    print(f"shooting {len(todo)} plate(s) in one fresh meta.ai chat ({tab})", flush=True)

    log = []
    seen: set[str] = set()
    for sh, plate, prompt in todo:
        print(f"\n  s{sh['n']:02d} {plate.name}", flush=True)
        raw = stills / (plate.stem + ".src.webp")
        try:
            send(bridge, prompt)
            src = collect_new(bridge, seen, raw)
            if not src:
                raise RuntimeError("no new image after the full wait — logged as missed, not re-sent")
            w, h = sp.to_still(raw, plate)
            (stills / (plate.stem + ".images.json")).write_text(json.dumps({
                "engine": "meta-ai/browser-mcp",
                "prompt": prompt,
                "source": [w, h],
                "size": [1080, 1920],
                "files": [plate.name],
                "scene": sh["scene"],
                "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
            }, indent=1) + "\n", encoding="utf-8")
            print(f"    {plate.name} {plate.stat().st_size // 1024} kB ({w}×{h})", flush=True)
            log.append({"shot": plate.name, "status": "ok"})
        except Exception as e:
            print(f"    {plate.name} — stopped: {e}", flush=True)
            log.append({"shot": plate.name, "status": "error", "reason": str(e)})

    bridge.close()
    (film / "plan" / "plates.log.json").write_text(json.dumps(log, indent=1) + "\n", encoding="utf-8")
    print(f"\n{sum(1 for r in log if r['status'] == 'ok')}/{len(log)} plates shot", flush=True)


if __name__ == "__main__":
    main()
