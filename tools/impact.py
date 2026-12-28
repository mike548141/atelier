"""impact - what a repo says a credential opens, and what that does to a finding.

Board `020/140`, part E6d. A scanner can say how sure it is that a string is a
credential (its CONFIDENCE). It cannot know what a home-grown one opens: only the
repo knows. So a repo may say so, for a credential it names by its KEY NAME:

  {"visibility": "private",
   "impact": {"secretscan": {"mesh_join_code": "estate"}}}

in `.atelier-floor.json`. The three levels are the principal's (2026-08-04):

  estate   it opens more than this repo: the whole estate, or a good part of it
  repo     it opens this repo and what it runs. What an undeclared name is.
  local    it opens something small and contained

The level applies to a finding on a line that names the key, whatever the
spelling (`mesh_join_code`, `MESH-JOIN-CODE`, `meshJoinCode`, `prod_mesh_join_code`).
A line that names two takes the higher.

WHY BY KEY NAME, not by rule or by path. The case it was ruled for is one
home-grown credential, in one repo, that opens the estate. The only low-confidence
rule on the ordinary path reports every digest and commit id, so `estate` on the
RULE would block every one of them in the repo, and on a PATH every one in the
file. The name is the narrowest of the three that reaches the case.

IT ONLY RAISES. `response` in `secretscan.py` never answers below what the rule
does with no declaration, so nothing here can quiet a finding, and no `why` or end
date is asked for (`docs/method/GUARDS.md` asks those of a lowering).

IN A PUBLIC REPO, CLASS WORDS ONLY (the review's EI2, ruled 2026-07-29). A
declaration is a published note of which credential matters most, so there a name
must be built from `CLASS_WORDS` and nothing else: a host, a person or a system is
not on the list, so its name is refused. A list of what is allowed, not a search
for what looks like a host, so a name nobody thought of is refused too. A repo
that does not declare itself `private` is held to the same rule. There is no
free-text field at all, because no machine can judge one.

WHAT IT CANNOT TELL. That a class word is also the name of something (a server
called `vault`); that a repo declared `private` is not; and that a top-level key
spelt some other way (`impcat`) was meant to be this one: the floor passes a
top-level key it does not know, so read the floor line, which counts what was
declared.

ONE READER. `secretscan.py` and `floor.py` both call `load`, so the two cannot
disagree about what a good declaration is. A bad one raises `ImpactError`.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

CONFIG_NAME = ".atelier-floor.json"
KEY = "impact"
# The guards whose response reads an impact. A name outside it is refused: a
# declaration no guard reads would look like one that works.
GUARDS = ("secretscan",)
ESTATE, REPO, LOCAL = "estate", "repo", "local"
LEVELS = (LOCAL, REPO, ESTATE)      # lowest first
UNDECLARED = REPO

NAME_RX = re.compile(r"[A-Za-z][A-Za-z0-9]*(?:[_.-][A-Za-z0-9]+)*")
NAME_MIN, NAME_MAX = 3, 64
_WORD_RX = re.compile(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|[0-9]+")

# Words that say what KIND of credential, or what kind of thing it opens. Never
# a product, a place or a person. Add one only if it is a class in that sense.
CLASS_WORDS = frozenset("""
    access account admin agent api apikey app auth backup bearer bootstrap ca cert
    certificate client cluster code cookie credential credentials database db
    default deploy device encryption enrol enroll enrolment enrollment estate
    fleet gateway global hash hmac host id identity internal
    invite join key keys local login machine main management master mesh network
    node oauth operator owner pairing pass passcode passphrase passwd password pin
    preshared primary private provisioning proxy psk pwd recovery refresh register
    registration registry remote repo root router salt secret secrets seed server
    service session setup shared sign signing site ssh sso storage super switch
    sync system tls token tokens totp tunnel unlock unseal user vault vpn webhook
    wifi wrapping
""".split())


class ImpactError(ValueError):
    """An impact declaration, or the file it sits in, that cannot be used."""


def _bad(where: str, what: str) -> ImpactError:
    return ImpactError(f"{CONFIG_NAME}: `{where}` {what}")


class _Object(dict):
    """A JSON object that remembers the keys it was given twice. Python keeps the
    last and says nothing, so `estate` and then `local` would read as `local`."""
    repeated: tuple = ()


def _object(pairs: list) -> _Object:
    out = _Object(pairs)
    if len(out) != len(pairs):
        names = [k for k, _ in pairs]
        out.repeated = tuple(sorted({k for k in names if names.count(k) > 1}))
    return out


def words(name: str) -> tuple[str, ...]:
    """The words of a key name, lower case: `meshJoin-code` is mesh, join, code."""
    return tuple(w.lower() for w in _WORD_RX.findall(name))


def _name_rx(parts: tuple[str, ...]) -> "re.Pattern[str]":
    """The name on a line, in any spelling: its words in order with one separator
    or none between them, starting and ending where a word does. A capital after
    a small letter starts a word (matched case-sensitively, or it would match
    inside any word)."""
    body = r"[_.\- ]?".join(re.escape(p) for p in parts)
    return re.compile(
        r"(?:(?<![A-Za-z0-9])|(?-i:(?<=[a-z0-9])(?=[A-Z])))"
        rf"(?:{body})"
        r"(?:(?![A-Za-z])|(?-i:(?<=[a-z0-9])(?=[A-Z])))", re.IGNORECASE)


class Impact:
    """One repo's declaration for one guard."""

    def __init__(self, levels: "dict[str, str] | None" = None):
        self.levels = dict(levels or {})
        # Highest level first, so the first name found on a line decides.
        self._names = [(_name_rx(words(name)), level) for name, level in sorted(
            self.levels.items(), key=lambda kv: -LEVELS.index(kv[1]))]

    def __bool__(self) -> bool:
        return bool(self.levels)

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Impact) and self.levels == other.levels

    def __hash__(self) -> int:
        return hash(frozenset(self.levels.items()))

    def of(self, line: str) -> str:
        """The impact of a finding on this line."""
        return next((level for rx, level in self._names if rx.search(line)),
                    UNDECLARED)

    def counts(self) -> dict[str, int]:
        """How many names are declared at each level, highest first, zeros kept.
        Counts and never names, so a line that prints them says no more than it
        has to."""
        said = list(self.levels.values())
        return {level: said.count(level) for level in reversed(LEVELS)}


NONE = Impact()


def higher(a: str, b: str) -> str:
    return max(a, b, key=LEVELS.index)


def summary(counts: dict[str, int]) -> str:
    """`1 estate, 0 repo, 0 local`."""
    return ", ".join(f"{n} {level}" for level, n in counts.items())


def _check_name(where: str, name: str, public: bool) -> None:
    if not (NAME_MIN <= len(name) <= NAME_MAX and NAME_RX.fullmatch(name)):
        raise _bad(where, f"has the name {name[:NAME_MAX]!r}: write the key as the "
                   f"code spells it, {NAME_MIN} to {NAME_MAX} letters and digits "
                   "with single `_`, `-` or `.` between words")
    if not public:
        return
    odd = sorted({w for w in words(name) if w not in CLASS_WORDS})
    if odd:
        raise _bad(where, f"has the name {name!r}, and this repo does not declare "
                   "itself private, so a name may hold class words only (what kind "
                   "of credential it is, never a host, a person or a system). Not "
                   f"class words: {', '.join(odd)}. The list is `CLASS_WORDS` in "
                   "atelier's tools/impact.py")


def parse(raw: object) -> dict[str, Impact]:
    """The declaration in a parsed `.atelier-floor.json`, guard -> `Impact`, or
    `ImpactError`. Every guard in `GUARDS` is present, declared or not."""
    if not isinstance(raw, dict):
        raise ImpactError(f"{CONFIG_NAME} must be a JSON object")
    out = {guard: NONE for guard in GUARDS}
    for key in raw:
        if key != KEY and re.sub(r"[^a-z]", "", key.lower()) in (KEY, KEY + "s"):
            raise ImpactError(f"{CONFIG_NAME}: the key {key!r} is not read; "
                              f"spell it `{KEY}`")
    repeated = getattr(raw, "repeated", ())
    if KEY in repeated:
        raise _bad(KEY, "is there twice, and only the last would be read")
    if KEY not in raw:
        return out
    block = raw[KEY]
    if "visibility" in repeated:
        raise _bad("visibility", f"is there twice, and `{KEY}` depends on it")
    shape = ('must be an object of {"secretscan": {"<key name>": "estate"}}, the '
             f"level one of {', '.join(repr(v) for v in reversed(LEVELS))}")
    if not isinstance(block, dict) or not block:
        raise _bad(KEY, shape)
    public = raw.get("visibility") != "private"
    for guard, names in block.items():
        where = f"{KEY}.{guard}"
        if guard not in GUARDS:
            raise _bad(KEY, f"names {guard!r}, which reads no impact (known: "
                       f"{', '.join(GUARDS)})")
        if not isinstance(names, dict) or not names:
            raise _bad(where, shape)
        said: dict[str, str] = {}
        twice = getattr(names, "repeated", ()) + getattr(block, "repeated", ())
        if twice:
            raise _bad(where, f"has {twice[0]!r} twice, and only the last would "
                       "be read")
        for name, level in names.items():
            _check_name(where, name, public)
            if not isinstance(level, str) or level not in LEVELS:
                raise _bad(where, f"gives {name!r} the level {level!r}; it is one "
                           f"of {', '.join(repr(v) for v in reversed(LEVELS))}")
            same = "".join(words(name))
            if same in said:
                raise _bad(where, f"has {said[same]!r} and {name!r}, two spellings "
                           "of one name: keep one")
            said[same] = name
        out[guard] = Impact(names)
    return out


def load(root: Path) -> dict[str, Impact]:
    """The declaration of the repo at `root`. No file is no declaration; a file
    that is there and cannot be read is an `ImpactError`, never none."""
    path = Path(root) / CONFIG_NAME
    if not os.path.lexists(path):
        return parse({})
    try:
        raw = json.loads(path.read_text(encoding="utf-8"),
                         object_pairs_hook=_object)
    except (OSError, ValueError) as e:
        raise ImpactError(f"{CONFIG_NAME} is unreadable: {e}") from e
    return parse(raw)
