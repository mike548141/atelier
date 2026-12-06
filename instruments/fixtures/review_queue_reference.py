#!/usr/bin/env python3
"""A reference review queue that keeps ccfleet's seal contract (man ccfleet,
THE QUEUE INTERFACE). Every name in it, and in any state it is given, is
fictional. It is small on purpose: the tests drive ccfleet against it, and an
adopter can read in one sitting what stops an unplanned paid pass.

The contract it keeps: until this run's ranking is sealed, `ranked`, `next`
and `take` refuse with exit 3, the contract's "not sealed" code, which a dry
drain reads as unsealed rather than broken; every other refusal exits 1. After it, `take` makes the checks `next` makes
(the route, default local; what the review fits; who wrote its brief), so a
pass started by hand (`ccfleet pass`) can take only what a drain's `next`
would offer on that route, in any order. A run is its --by id: the seal is
keyed by it, so a session with another id holds no seal, and `unknown`
(ccfleet's --by when none is given) is refused as a sealing id, so two
sessions that pass no id never share one. ccfleet never calls `seal`; the `/atelier:review run` skill
does, with the ranking its plan made. `unseal` ends the run's seal: ccfleet's
drain calls it as it ends, where the config sets queue.unseal.

One seal per run, never one per reset: two drains at once each hold their own
seal, keyed by their --by, and a second drain's `seal` never replaces the
first's. `unseal` ends only its own caller's. `ranked` and `unseal` name every
other sealer still open (a line "other seals still open: ID, ID"), so a drain
that ends last, or a close, sees who else has not closed.

`next` offers only what the sealed ranking routes to the route it is asked
for (--route, default local: every pass ccfleet launches is a local session),
in rank order, then the stated spill (skills/review/run.md, the route rule):
another route's review not yet started, but never from a budget that lapses
before the asking route's own, since that budget keeps its reviews, and
never one the seal marks not spillable (`"spillable": false` in its ranking
entry). Where either lapse time is unknown, nothing spills. A review briefed
after the seal runs last, on the local route only. On every route, a review
is offered only where its `fits` lists that route, and never to the run that
wrote its brief (`briefed_by` is the asking --by) or started the session that
wrote it (`started_by`, the brief's "Started by: <session id>" line).

State is one JSON file, named by $REVIEW_QUEUE_STATE:
  routes   {name: {"open": bool, "lapses_utc": "YYYY-MM-DDTHH:MM" or null}}
  reviews  [{repo, item, brief, title, fits (route names, cheapest first),
             briefed_by (the session id that wrote the brief),
             started_by (the session id that started that writer; optional)}]
  owed     [{repo, item, title, why}]   owed reviews with no brief yet
  claims   {"repo:item": {by, brief, ...}}   done  ["repo:item", ...]
  ended    {"repo:item": {what `update` recorded}}
  seals    {by: what `seal` wrote}, one per run still sealed
$REVIEW_QUEUE_NOW (YYYY-MM-DDTHH:MM, UTC) stands in for the clock.

Commands, the shape ccfleet.example.json calls:
  evidence [--fetch]          JSON array of the briefed, unrun reviews (read-only)
  owed [--fetch]              JSON array of the owed, unbriefed ones (read-only)
  seal --by ID --ranking FILE [--words TEXT]
                              FILE: JSON array of {repo, item, route, why,
                              why_not_cheaper (when not the best route),
                              spillable (optional; false keeps it on its route)}
  unseal --by ID              end ID's seal (nothing to end is not an error)
  ranked --by ID              exit 0 only while ID's seal holds
  next --skip-file PATH --by ID [--route NAME]
                              the next sealed review for route NAME (default
                              local) not in PATH, tab-separated
  take REPO:ITEM --by ID --brief PATH [--route NAME] [--set K=V ...]
                              claim it, only where `next` would offer it on
                              route NAME (default local)
  release REPO:ITEM --by ID
  update REPO:ITEM --by ID --set K=V ...
"""
import argparse
import datetime as dt
import fcntl
import json
import os
import sys


def now():
    t = os.environ.get("REVIEW_QUEUE_NOW")
    return (dt.datetime.strptime(t, "%Y-%m-%dT%H:%M") if t else
            dt.datetime.now(dt.timezone.utc).replace(tzinfo=None))


def lapse(route):
    t = (route or {}).get("lapses_utc")
    return dt.datetime.strptime(t, "%Y-%m-%dT%H:%M") if t else None


def key(repo, item):
    return f"{repo}:{item}"


NOT_SEALED = 3  # the contract's "refused: no seal held" exit code (man ccfleet)


def refuse(msg, code=1):
    print(f"refused: {msg}", file=sys.stderr)
    sys.exit(code)


def lapsed(s):
    return bool(s.get("expires")) and now() >= dt.datetime.strptime(s["expires"], "%Y-%m-%dT%H:%M")


def seals(state):
    """The seals held, one per run, keyed by its --by. A state written before
    seals were one per run holds a single "seal": it is read as its run's."""
    held = state.setdefault("seals", {})
    old = state.pop("seal", None)
    if old:
        held.setdefault(old["by"], old)
    return held


def open_others(state, by):
    """Every run other than `by` whose seal is still open (not lapsed)."""
    return sorted(b for b, s in seals(state).items() if b != by and not lapsed(s))


def others_line(state, by):
    others = open_others(state, by)
    return f"other seals still open: {', '.join(others)}" if others else ""


def sealed_for(state, by):
    """Why `by` holds no seal now, or "" when it does."""
    s = seals(state).get(by)
    if not s:
        others = open_others(state, by)
        return f"no ranking is sealed for {by}" + (f" (open seals: {', '.join(others)})" if others else "")
    if lapsed(s):
        return f"the seal lapsed at {s['expires']}"
    return ""


def barred(review, by):
    """Whether `by` may not run this brief: it wrote the brief, or started the
    session that wrote it (the brief's "Started by" line)."""
    return by in (review.get("briefed_by"), review.get("started_by"))


def ready(state):
    gone = set(state.get("claims", {})) | set(state.get("done", []))
    return [r for r in state.get("reviews", []) if key(r["repo"], r["item"]) not in gone]


def seal(state, by, ranking, words):
    """The seal's own rules (skills/review/run.md, The seal's own rules)."""
    if by == "unknown":
        refuse("`unknown` is no run's id: seal with the run's own --by")
    routes = state.get("routes", {})
    open_routes = [n for n, r in routes.items() if r.get("open")]
    if len(open_routes) > 1 and any(lapse(routes[n]) is None for n in open_routes):
        refuse("two budgets are open and a lapse time is unknown")
    ranked = {key(e.get("repo"), e.get("item")): e for e in ranking}
    for r in ready(state):
        k = key(r["repo"], r["item"])
        e = ranked.get(k)
        if e is None:
            refuse(f"{k} is ready and missing from the ranking")
        if not str(e.get("why") or "").strip():
            refuse(f"{k} is unreasoned")
        if not routes.get(e.get("route"), {}).get("open"):
            refuse(f"{k} is on a closed route ({e.get('route')})")
        fits = [f for f in r.get("fits") or ["local"] if routes.get(f, {}).get("open")]
        if e["route"] not in (r.get("fits") or ["local"]):
            refuse(f"{k} does not fit route {e['route']}")
        if fits and e["route"] != fits[0] and not str(e.get("why_not_cheaper") or "").strip():
            refuse(f"{k} is on {e['route']}, later than {fits[0]}, without saying why")
        if barred(r, by):
            refuse(f"{k}: this session ({by}) wrote its brief or started the session that did, "
                   f"so it may not run it")
    lapses = [lapse(routes[e["route"]]) for e in ranking if lapse(routes.get(e["route"]))]
    seals(state)[by] = {"by": by, "words": words, "at": now().strftime("%Y-%m-%dT%H:%M"),
                     "order": [[e["repo"], e["item"], e["route"]] for e in ranking],
                     "keep": [[e["repo"], e["item"]] for e in ranking if e.get("spillable") is False],
                     "expires": min(lapses).strftime("%Y-%m-%dT%H:%M") if lapses else None}


def may_spill(routes, own, other):
    """Whether route `own` may take a review sealed to route `other`: only
    when both lapse times are known and `other`'s is not before `own`'s (a
    budget that lapses first keeps its reviews)."""
    mine, theirs = lapse(routes.get(own)), lapse(routes.get(other))
    return mine is not None and theirs is not None and theirs >= mine


def fits(review):
    return review.get("fits") or ["local"]


def offered(state, by, route):
    """The reviews route `route` may run now, in the order it takes them:
    its own sealed reviews in rank order, then the spill (another route's,
    never from a budget that lapses first, never one sealed as not
    spillable), then a review briefed after the seal, on the local route
    only. Each must fit the route (`fits`), and none was briefed by `by`,
    the run asking: a session may not drain a brief it wrote, nor one whose
    writer it started (DP8, 210/730)."""
    rows = {(r["repo"], r["item"]): r for r in ready(state)}
    routes = state.get("routes", {})
    mine = seals(state)[by]
    keep = {tuple(k) for k in mine.get("keep", [])}
    sealed = [((repo, item), r) for repo, item, r in mine["order"]]
    order = [k for k, r in sealed if r == route]
    order += [k for k, r in sealed if r != route and k not in keep and may_spill(routes, route, r)]
    if route == "local":
        order += [k for k in rows if k not in {k for k, _ in sealed}]
    return [k for k in order
            if k in rows and route in fits(rows[k]) and not barred(rows[k], by)]


def next_pick(state, by, skip_file, route="local"):
    why = sealed_for(state, by)
    if why:
        refuse(why, NOT_SEALED)
    try:
        with open(skip_file, encoding="utf-8") as f:
            skip = {tuple(l.rstrip("\n").split("\t")[:2]) for l in f if l.strip()}
    except OSError:
        skip = set()
    rows = {(r["repo"], r["item"]): r for r in ready(state)}
    for k in offered(state, by, route):
        if k not in skip:
            print("\t".join([k[0], k[1], rows[k]["brief"]]))
            return


def sets(pairs):
    out = {}
    for p in pairs or []:
        k, _, v = p.partition("=")
        out[k] = v
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(prog="review_queue_reference")
    ap.add_argument("cmd", choices=["evidence", "owed", "seal", "unseal", "ranked", "next", "take", "release",
                                    "update"])
    ap.add_argument("target", nargs="?")
    ap.add_argument("--by")
    ap.add_argument("--brief")
    ap.add_argument("--ranking")
    ap.add_argument("--words", default="none given")
    ap.add_argument("--skip-file")
    ap.add_argument("--route", default="local")
    ap.add_argument("--set", action="append", dest="sets")
    ap.add_argument("--fetch", action="store_true")
    a = ap.parse_args(argv)
    path = os.environ.get("REVIEW_QUEUE_STATE")
    if not path:
        refuse("set REVIEW_QUEUE_STATE to the state file")
    with open(path + ".lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        with open(path, encoding="utf-8") as f:
            state = json.load(f)
        if a.cmd == "evidence":
            print(json.dumps([{k: r.get(k) for k in ("repo", "item", "brief", "title", "fits", "briefed_by",
                                                         "started_by")}
                              for r in ready(state)]))
            return 0
        if a.cmd == "owed":
            print(json.dumps(state.get("owed", [])))
            return 0
        if a.cmd in ("seal", "unseal", "ranked", "next", "take", "release", "update") and not a.by:
            refuse(f"{a.cmd} needs --by")
        if a.cmd == "seal":
            with open(a.ranking, encoding="utf-8") as f:
                seal(state, a.by, json.load(f), a.words)
        elif a.cmd == "unseal":
            seals(state).pop(a.by, None)  # its own only: others' seals stay open
            if others_line(state, a.by):
                print(others_line(state, a.by))
        elif a.cmd == "ranked":
            why = sealed_for(state, a.by)
            if why:
                refuse(why, NOT_SEALED)
            if others_line(state, a.by):
                print(others_line(state, a.by))
            return 0
        elif a.cmd == "next":
            next_pick(state, a.by, a.skip_file, a.route)
            return 0
        else:
            k = a.target or ""
            claims = state.setdefault("claims", {})
            if a.cmd == "take":
                why = sealed_for(state, a.by)
                if why:
                    refuse(why, NOT_SEALED)
                if k in claims or k in state.get("done", []):
                    refuse(f"{k} is held or done")
                if not any(key(r["repo"], r["item"]) == k for r in state.get("reviews", [])):
                    refuse(f"{k} is not in the queue")
                # The checks `next` makes, so a hand-run pass meets them too
                # (DP8): the route (default local, as every pass ccfleet
                # launches is), what the review fits, and who wrote its brief.
                if not any(key(*o) == k for o in offered(state, a.by, a.route)):
                    refuse(f"{k} is not route {a.route}'s to run now: sealed to another route that keeps it, "
                           f"briefed after the seal for another route, not fitting {a.route}, or briefed "
                           f"by this session ({a.by}) or by a writer it started")
                claims[k] = {"by": a.by, "brief": a.brief, **sets(a.sets)}
            elif a.cmd == "update":
                # ccfleet's `ended` runs after a release too: what it records
                # is kept per item, and on the claim while one is held.
                state.setdefault("ended", {}).setdefault(k, {}).update(sets(a.sets))
                if claims.get(k, {}).get("by") == a.by:
                    claims[k].update(sets(a.sets))
            elif k not in claims or claims[k]["by"] != a.by:
                refuse(f"{k} is not held by {a.by}")
            else:
                del claims[k]
                state.setdefault("done", []).append(k)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=1)
        os.replace(tmp, path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
