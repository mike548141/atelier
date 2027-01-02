"""Unit tests for instruments/ccapple.

Run:  python3 -m unittest discover -s instruments -p 'test_*.py' -v

Every store here is a SYNTHETIC SQLite file built in a temp dir, mirroring only
the columns the tool queries. Names, numbers and messages are obviously fake
(Alex Example, Sam Sample, UK drama-range 020 7946 numbers, example.invalid). No
real Apple data is read, and none belongs in this file. The tool is never pointed
at the machine's real stores: the module is loaded with HOME set to a folder that
does not exist, so every default path is empty, and the tests that run the script
as a process set HOME to an empty temp dir first.

What the tests are for: the read-only guarantee (a write is refused and the
file is byte-identical afterwards), the "search, never dump" gate (no filter
means a usage error), the Messages quirks that matter (nanosecond dates, body
only in the attributedBody blob, handle matching across number formats), and
Calendar's all-day and recurring handling. Notes: the gzip + protobuf body is
built here by a tiny encoder, so the decoder is tested against bytes this file
makes, never a real note; a locked note is never read; trashed notes stay out
unless asked; a multi-byte UTF-8 body survives. Photos: a fake .photoslibrary
tree holds both databases and a few empty files; the UUID is packed into psi's
two integers the way Photos does (little-endian), a trashed asset stays out, a
missing original falls back to the largest derivative, and a search with no
filter is refused. Home: a fake HomeKit store with invented entity numbers (the
join tables must be found by column name, not by the real macOS numbers),
credential-shaped columns holding SENTINEL values that must never reach any
output, the hidden automation-owned scene kept out of the scene list, and the
write-ahead-log warning. Last, the `--help` digest must be a subset of the man
page (REPO-STANDARD: the two registers share the options list, so a flag added
to one and not the other is caught here)."""

import contextlib
import importlib.machinery
import importlib.util
import io
import json
import os
import pathlib
import re
import shutil
import signal
import sqlite3
import struct
import subprocess
import sys
import tempfile
import time
import unittest
import unittest.mock
import uuid
import zlib
from datetime import datetime, timedelta, timezone
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "ccapple")
MANPAGE = os.path.join(HERE, "man", "ccapple.1")


NO_HOME = "/nonexistent-home-for-ccapple-tests"


def _load():
    """The instrument has no .py suffix (it installs as a bare command, like its
    siblings), so import it by path. No bytecode is written next to it."""
    sys.dont_write_bytecode = True
    loader = importlib.machinery.SourceFileLoader("ccapple", SCRIPT)
    spec = importlib.util.spec_from_loader("ccapple", loader)
    module = importlib.util.module_from_spec(spec)
    sys.modules["ccapple"] = module
    with mock.patch.dict(os.environ, HOME=NO_HOME):
        loader.exec_module(module)  # the default store paths are fixed here
    return module


cc = _load()

_DATABASES = []  # every database this process opens while the tests below run
sys.addaudithook(lambda event, args: _DATABASES.append(os.fsdecode(args[0])) if event == "sqlite3.connect" else None)


def setUpModule():
    _DATABASES.clear()


def tearDownModule():
    """160/2020 WZ17: the promise at the top of this file, checked over the whole run."""
    temp = tuple(os.path.join(d, "") for d in {tempfile.gettempdir(), os.path.realpath(tempfile.gettempdir())})
    outside = {d for d in _DATABASES if d != ":memory:" and not d.replace("file:", "", 1).startswith(temp)}
    if outside:
        raise AssertionError("%d database(s) opened outside the temporary folder" % len(outside))

APPLE_EPOCH = datetime(2001, 1, 1, tzinfo=timezone.utc)


def apple(dt):
    return (dt - APPLE_EPOCH).total_seconds()


def local_midnight(y, m, d):
    return datetime(y, m, d).astimezone()


def typedstream(text, form="short"):
    """A minimal attributedBody-shaped blob around `text`."""
    raw = text.encode("utf-8")
    if len(raw) < 0x80:
        ln = bytes([len(raw)])
    elif form == "u16":
        ln = b"\x81" + len(raw).to_bytes(2, "little")
    else:
        ln = b"\x82" + len(raw).to_bytes(4, "little")
    if form == "u16" and len(raw) < 0x80:
        ln = b"\x81" + len(raw).to_bytes(2, "little")
    return (b"\x04\x0bstreamtyped\x81\xe8\x03\x84\x01@\x84\x84\x84\x12NSAttributedString\x00\x84\x84\x08NSObject\x00"
            b"\x85\x92\x84\x84\x84\x08NSString\x01\x94\x84\x01+" + ln + raw + b"\x86\x84\x02iI\x01\x05\x92\x84\x84\x84\x0cNSDictionary\x00")


def read_bytes(path):
    with open(path, "rb") as fh:
        return fh.read()


def build(path, statements):
    con = sqlite3.connect(path)
    for s in statements:
        if isinstance(s, tuple):
            con.execute(*s)
        else:
            con.execute(s)
    con.commit()
    con.close()


def in_utc(case):
    """Run the rest of this test with the machine's zone set to UTC."""
    patch = mock.patch.dict(os.environ, TZ="UTC")
    patch.start()
    time.tzset()
    case.addCleanup(time.tzset)
    case.addCleanup(patch.stop)  # cleanups run last first: the zone is put back, then re-read


class TmpCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = self._tmp.name
        self.addCleanup(self._tmp.cleanup)

    def path(self, name):
        return os.path.join(self.dir, name)


# ------------------------------------------------------------ fixtures ----

def make_contacts(path):
    build(path, [
        "CREATE TABLE ZABCDRECORD (Z_PK INTEGER PRIMARY KEY, ZFIRSTNAME TEXT, ZMIDDLENAME TEXT, ZLASTNAME TEXT, "
        "ZNICKNAME TEXT, ZORGANIZATION TEXT, ZJOBTITLE TEXT)",
        "CREATE TABLE ZABCDPHONENUMBER (Z_PK INTEGER PRIMARY KEY, ZOWNER INTEGER, ZFULLNUMBER TEXT, ZLABEL TEXT)",
        "CREATE TABLE ZABCDEMAILADDRESS (Z_PK INTEGER PRIMARY KEY, ZOWNER INTEGER, ZADDRESS TEXT, ZLABEL TEXT)",
        "INSERT INTO ZABCDRECORD VALUES (1,'Alex',NULL,'Example',NULL,NULL,'Tester')",
        "INSERT INTO ZABCDRECORD VALUES (2,'Sam',NULL,'Sample',NULL,'Sample Co',NULL)",
        "INSERT INTO ZABCDRECORD VALUES (3,'Māori',NULL,'Fixture',NULL,NULL,NULL)",
        "INSERT INTO ZABCDRECORD VALUES (4,NULL,NULL,NULL,NULL,NULL,NULL)",  # the unnamed "me"/group row
        "INSERT INTO ZABCDPHONENUMBER VALUES (1,1,'+44 20 7946 0101','_$!<Mobile>!$_')",
        "INSERT INTO ZABCDPHONENUMBER VALUES (2,2,'020 7946 0202','_$!<Home>!$_')",
        "INSERT INTO ZABCDEMAILADDRESS VALUES (1,1,'alex@example.invalid','_$!<Work>!$_')",  # leakscan:allow:email: fictional address in the reserved .invalid TLD (RFC 2606), a test fixture
        "INSERT INTO ZABCDEMAILADDRESS VALUES (2,2,'Sam@Example.Invalid',NULL)",  # leakscan:allow:email: fictional address in the reserved .invalid TLD (RFC 2606), a test fixture
    ])


def make_messages(path):
    ns = lambda dt: int(apple(dt) * 1e9)
    d1 = datetime(2026, 3, 1, 9, 0, tzinfo=timezone.utc)
    build(path, [
        "CREATE TABLE handle (ROWID INTEGER PRIMARY KEY, id TEXT)",
        "CREATE TABLE chat (ROWID INTEGER PRIMARY KEY, display_name TEXT, chat_identifier TEXT)",
        "CREATE TABLE chat_handle_join (chat_id INTEGER, handle_id INTEGER)",
        "CREATE TABLE chat_message_join (chat_id INTEGER, message_id INTEGER, message_date INTEGER)",
        "CREATE TABLE message (ROWID INTEGER PRIMARY KEY, date INTEGER, text TEXT, attributedBody BLOB, "
        "is_from_me INTEGER, handle_id INTEGER, service TEXT, cache_has_attachments INTEGER)",
        "INSERT INTO handle VALUES (1,'+442079460101')",
        "INSERT INTO handle VALUES (2,'+442079460202')",
        "INSERT INTO handle VALUES (3,'+442079460303')",
        # chat 1: 1:1 with Alex; chat 2: 1:1 with Sam; chat 3: group of Alex + Sam + a stranger
        "INSERT INTO chat VALUES (1,NULL,'+442079460101')",
        "INSERT INTO chat VALUES (2,NULL,'+442079460202')",
        "INSERT INTO chat VALUES (3,'Fixture Group','chat0000')",
        "INSERT INTO chat_handle_join VALUES (1,1)",
        "INSERT INTO chat_handle_join VALUES (2,2)",
        "INSERT INTO chat_handle_join VALUES (3,1)",
        "INSERT INTO chat_handle_join VALUES (3,2)",
        "INSERT INTO chat_handle_join VALUES (3,3)",
        # nanosecond dates, body in the blob only
        ("INSERT INTO message VALUES (1,?,NULL,?,0,1,'iMessage',0)", (ns(d1), typedstream("meet at the museum at nine"))),
        ("INSERT INTO message VALUES (2,?,'plain text reply',NULL,1,1,'iMessage',0)", (ns(d1 + timedelta(minutes=5)),)),
        # an old-style SECONDS date, SMS
        ("INSERT INTO message VALUES (3,?,'old sms about the bike',NULL,0,2,'SMS',0)", (int(apple(datetime(2015, 6, 1, tzinfo=timezone.utc))),)),
        # group message from the stranger, and from Alex
        ("INSERT INTO message VALUES (4,?,NULL,?,0,3,'iMessage',0)", (ns(d1 + timedelta(days=1)), typedstream("group chatter"))),
        ("INSERT INTO message VALUES (5,?,NULL,?,0,1,'iMessage',0)", (ns(d1 + timedelta(days=2)), typedstream("alex in the group"))),
        # attachment only
        ("INSERT INTO message VALUES (6,?,NULL,NULL,0,2,'iMessage',1)", (ns(d1 + timedelta(days=3)),)),
        "INSERT INTO chat_message_join VALUES (1,1,0)",
        "INSERT INTO chat_message_join VALUES (1,2,0)",
        "INSERT INTO chat_message_join VALUES (2,3,0)",
        "INSERT INTO chat_message_join VALUES (3,4,0)",
        "INSERT INTO chat_message_join VALUES (3,5,0)",
        "INSERT INTO chat_message_join VALUES (2,6,0)",
    ])


WA_D1 = datetime(2026, 3, 1, 9, 0, tzinfo=timezone.utc)
WA_KEY_SENTINEL = b"SENTINEL-MEDIA-KEY-DO-NOT-PRINT"


WA_TABLES = [
    "CREATE TABLE ZWACHATSESSION (Z_PK INTEGER PRIMARY KEY, ZSESSIONTYPE INTEGER, ZPARTNERNAME VARCHAR, ZCONTACTJID VARCHAR)",
    "CREATE TABLE ZWAGROUPMEMBER (Z_PK INTEGER PRIMARY KEY, ZCONTACTNAME VARCHAR, ZFIRSTNAME VARCHAR, ZMEMBERJID VARCHAR)",
    "CREATE TABLE ZWAPROFILEPUSHNAME (Z_PK INTEGER PRIMARY KEY, ZJID VARCHAR, ZPUSHNAME VARCHAR)",
    "CREATE TABLE ZWAMESSAGE (Z_PK INTEGER PRIMARY KEY, ZMESSAGEDATE TIMESTAMP, ZTEXT VARCHAR, ZISFROMME INTEGER, "
    "ZMESSAGETYPE INTEGER, ZPUSHNAME VARCHAR, ZFROMJID VARCHAR, ZMEDIAITEM INTEGER, ZCHATSESSION INTEGER, ZGROUPMEMBER INTEGER)",
]
WA_TOKEN = "AAA="  # what the live store holds in a message's own ZPUSHNAME: an encoded value, never a name
WA_GROUP_JID = "120363000000000001\x40g.us"


def wa_jid(number, server="s.whatsapp.net"):
    return "%s\x40%s" % (number, server)


def wa_chat(pk, kind, name, jid):
    return ("INSERT INTO ZWACHATSESSION VALUES (?,?,?,?)", (pk, kind, name, jid))


def wa_message(pk, after, text, chat, member=None, me=0, kind=0, media=1, jid=None):
    """One ZWAMESSAGE row, `after` a timedelta from WA_D1. As in the live store, a plain
    text row links a media row too, and ZPUSHNAME holds an encoded value."""
    return ("INSERT INTO ZWAMESSAGE VALUES (?,?,?,?,?,?,?,?,?,?)",
            (pk, apple(WA_D1 + after), text, me, kind, WA_TOKEN, jid, media, chat, member))


def make_whatsapp(path):
    """A synthetic WhatsApp ChatStorage, shaped as the live store was measured on 2026-12-27:
    chats (two one-to-one with similar names, a group, a second Sam), group members (one with a
    saved name, one without), text, an attachment-only row and a system row, Apple-epoch SECONDS.
    The media table holds a key blob that must never reach any output."""
    alex, sam, sampler = wa_jid("442079460101"), wa_jid("442079460202"), wa_jid("442079460404")
    build(path, WA_TABLES + [
        "CREATE TABLE ZWAMEDIAITEM (Z_PK INTEGER PRIMARY KEY, ZMESSAGE INTEGER, ZMEDIAKEY BLOB, ZMETADATA BLOB)",
        wa_chat(1, 0, "Alex Example", alex),
        wa_chat(2, 0, "Sam Sample", sam),
        wa_chat(3, 1, "Fixture Group", WA_GROUP_JID),
        wa_chat(4, 0, "Sam Sampler", sampler),
        ("INSERT INTO ZWAGROUPMEMBER VALUES (1,'Alex Example','Alex',?)", (alex,)),
        ("INSERT INTO ZWAGROUPMEMBER VALUES (2,NULL,NULL,?)", (wa_jid("442079460909"),)),
        ("INSERT INTO ZWAPROFILEPUSHNAME VALUES (1,?,'Stranger Pushname')", (wa_jid("442079460909"),)),
        wa_message(1, timedelta(0), "meet at the museum at nine", 1, jid=alex),
        wa_message(2, timedelta(minutes=5), "plain text reply", 1, me=1),
        wa_message(3, timedelta(days=1), "sms about the bike", 2, jid=sam),
        wa_message(4, timedelta(days=1, minutes=1), "group chatter", 3, member=2, jid=WA_GROUP_JID),
        wa_message(5, timedelta(days=2), "alex in the group", 3, member=1, jid=WA_GROUP_JID),
        wa_message(6, timedelta(days=3), None, 2, kind=1, jid=sam),
        wa_message(7, timedelta(days=3, hours=1), None, 2, kind=10, media=None, jid=sam),
        wa_message(8, timedelta(days=4), "other sam text", 4, jid=sampler),
        wa_message(9, timedelta(days=5), "café Māori night", 1, jid=alex),
        ("INSERT INTO ZWAMEDIAITEM VALUES (1,6,?,?)", (WA_KEY_SENTINEL, WA_KEY_SENTINEL)),
    ])


def make_calendar(path):
    day = lambda y, m, d, h=0: apple(datetime(y, m, d, h, tzinfo=timezone.utc))
    build(path, [
        "CREATE TABLE Calendar (ROWID INTEGER PRIMARY KEY, title TEXT)",
        "CREATE TABLE Location (ROWID INTEGER PRIMARY KEY, title TEXT)",
        "CREATE TABLE CalendarItem (ROWID INTEGER PRIMARY KEY, summary TEXT, description TEXT, location_id INTEGER, "
        "start_date REAL, end_date REAL, all_day INTEGER, calendar_id INTEGER, has_recurrences INTEGER, entity_type INTEGER)",
        "CREATE TABLE OccurrenceCache (day REAL, event_id INTEGER, calendar_id INTEGER, store_id INTEGER, "
        "occurrence_date REAL, occurrence_start_date REAL, occurrence_end_date REAL)",
        "INSERT INTO Calendar VALUES (1,'Personal')",
        "INSERT INTO Calendar VALUES (2,'Work')",
        "INSERT INTO Location VALUES (1,'Test Venue')",
        # one-off timed event, 2026-05-10 10:00-11:00 UTC
        ("INSERT INTO CalendarItem VALUES (1,'Review meeting','bring the agenda',1,?,?,0,2,0,2)", (day(2026, 5, 10, 10), day(2026, 5, 10, 11))),
        # all-day event at UTC midnight
        ("INSERT INTO CalendarItem VALUES (2,'Fixture day off',NULL,NULL,?,?,1,1,0,2)", (day(2026, 5, 12), day(2026, 5, 12))),
        # weekly series: master in 2025, two cached occurrences in 2026
        ("INSERT INTO CalendarItem VALUES (3,'Weekly fixture sync',NULL,NULL,?,?,0,2,1,2)", (day(2025, 1, 6, 8), day(2025, 1, 6, 9))),
        ("INSERT INTO OccurrenceCache VALUES (0,3,2,0,?,?,?)", (day(2026, 5, 11, 8), day(2026, 5, 11, 8), day(2026, 5, 11, 9))),
        ("INSERT INTO OccurrenceCache VALUES (0,3,2,0,?,?,?)", (day(2026, 5, 18, 8), day(2026, 5, 18, 8), day(2026, 5, 18, 9))),
        # a task row (entity_type 3) that must never come back as an event
        ("INSERT INTO CalendarItem VALUES (4,'A task not an event',NULL,NULL,?,?,0,1,0,3)", (day(2026, 5, 10, 10), day(2026, 5, 10, 11))),
    ])


def _pb_varint(n):
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        out.append(b | (0x80 if n else 0))
        if not n:
            return bytes(out)


def pb_field(number, value):
    """One protobuf field: int -> varint, bytes -> length-delimited."""
    if isinstance(value, int):
        return _pb_varint(number << 3) + _pb_varint(value)
    return _pb_varint(number << 3 | 2) + _pb_varint(len(value)) + value


def note_blob(text, runs=2, gz=True):
    """ZDATA as Notes writes it: gzip( root{1:0, 2: doc{1:0, 2:0, 3: note{2: text, 3*: run}}} )."""
    note = pb_field(2, text.encode("utf-8")) + b"".join(pb_field(3, pb_field(1, len(text) // runs + 1)) for _ in range(runs))
    doc = pb_field(1, 0) + pb_field(2, 0) + pb_field(3, note)
    raw = pb_field(1, 0) + pb_field(2, doc)
    if not gz:
        return raw
    co = zlib.compressobj(wbits=31)
    return co.compress(raw) + co.flush()


def make_notes(path):
    """Entities as on a real store: looked up through Z_PRIMARYKEY, not hard-coded.
    Folders: 10 Work (type 0), 11 Sub (child of Work), 12 Recently Deleted (type 1),
    13 a smart folder. Notes: 1 plain, 2 Māori body, 3 locked, 4 trashed, 5 old, 6 no body."""
    d = lambda y, m, dd: apple(datetime(y, m, dd, 12).astimezone())  # local noon: day filters are local
    ins = "INSERT INTO ZICCLOUDSYNCINGOBJECT (Z_PK, Z_ENT, ZTITLE1, ZTITLE2, ZMODIFICATIONDATE1, ZFOLDER, ZNOTEDATA, " \
          "ZISPASSWORDPROTECTED, ZMARKEDFORDELETION, ZFOLDERTYPE, ZPARENT, ZSMARTFOLDERQUERYJSON) VALUES (?,?,?,?,?,?,?,?,?,?,?,?)"
    build(path, [
        "CREATE TABLE Z_PRIMARYKEY (Z_ENT INTEGER PRIMARY KEY, Z_NAME VARCHAR, Z_SUPER INTEGER, Z_MAX INTEGER)",
        "CREATE TABLE ZICCLOUDSYNCINGOBJECT (Z_PK INTEGER PRIMARY KEY, Z_ENT INTEGER, ZTITLE1 VARCHAR, ZTITLE2 VARCHAR, "
        "ZMODIFICATIONDATE1 TIMESTAMP, ZFOLDER INTEGER, ZNOTEDATA INTEGER, ZISPASSWORDPROTECTED INTEGER, "
        "ZMARKEDFORDELETION INTEGER, ZFOLDERTYPE INTEGER, ZPARENT INTEGER, ZSMARTFOLDERQUERYJSON VARCHAR)",
        "CREATE TABLE ZICNOTEDATA (Z_PK INTEGER PRIMARY KEY, ZNOTE INTEGER, ZDATA BLOB)",
        "INSERT INTO Z_PRIMARYKEY VALUES (12,'ICNote',1,0)",
        "INSERT INTO Z_PRIMARYKEY VALUES (15,'ICFolder',1,0)",
        "INSERT INTO Z_PRIMARYKEY VALUES (14,'ICAccount',1,0)",
        (ins, (10, 15, None, "Work", None, None, None, None, None, 0, None, None)),
        (ins, (11, 15, None, "Sub", None, None, None, None, None, 0, 10, None)),
        (ins, (12, 15, None, "Recently Deleted", None, None, None, None, None, 1, None, None)),
        (ins, (13, 15, None, "Smart", None, None, None, None, None, 2, None, "{}")),
        (ins, (1, 12, "Packing checklist", None, d(2026, 5, 10), 10, 1, 0, 0, None, None, None)),
        (ins, (2, 12, "Kōrero notes", None, d(2026, 6, 1), 11, 2, 0, 0, None, None, None)),
        (ins, (3, 12, "Locked thing", None, d(2026, 6, 2), 10, 3, 1, 0, None, None, None)),
        (ins, (4, 12, "Binned note", None, d(2026, 6, 3), 12, 4, 0, 0, None, None, None)),
        (ins, (5, 12, "Old list", None, d(2024, 1, 5), 10, 5, 0, 0, None, None, None)),
        (ins, (6, 12, "Bodyless", None, d(2026, 6, 4), 10, 6, 0, 0, None, None, None)),
        ("INSERT INTO ZICNOTEDATA VALUES (1,1,?)", (note_blob("Packing checklist\nbring the spare batteries and the torch for tent nine\n" + "filler words go here " * 30 + "\nNEEDLE-ONE"),)),
        ("INSERT INTO ZICNOTEDATA VALUES (2,2,?)", (note_blob("Kōrero notes\nMāori words need macrons: whānau, tēnā koe \ufffc end"),)),
        ("INSERT INTO ZICNOTEDATA VALUES (3,3,?)", (b"\x00ENCRYPTED-NOT-GZIP-NOT-READ",)),
        ("INSERT INTO ZICNOTEDATA VALUES (4,4,?)", (note_blob("Binned note\ntrash-only-word"),)),
        ("INSERT INTO ZICNOTEDATA VALUES (5,5,?)", (note_blob("Old list\nancient pins"),)),
        "INSERT INTO ZICNOTEDATA VALUES (6,6,NULL)",
    ])


def make_reminders(path, rows=True):
    stmts = [
        "CREATE TABLE ZREMCDBASELIST (Z_PK INTEGER PRIMARY KEY, ZNAME TEXT, ZSMARTLISTTYPE TEXT, ZISGROUP INTEGER, ZMARKEDFORDELETION INTEGER)",
        "CREATE TABLE ZREMCDREMINDER (Z_PK INTEGER PRIMARY KEY, ZTITLE TEXT, ZNOTES TEXT, ZCOMPLETED INTEGER, "
        "ZCOMPLETIONDATE REAL, ZDUEDATE REAL, ZALLDAY INTEGER, ZPRIORITY INTEGER, ZFLAGGED INTEGER, ZLIST INTEGER, ZMARKEDFORDELETION INTEGER)",
        "INSERT INTO ZREMCDBASELIST VALUES (1,'Groceries',NULL,0,0)",
        "INSERT INTO ZREMCDBASELIST VALUES (2,'Errands',NULL,0,0)",
        "INSERT INTO ZREMCDBASELIST VALUES (3,NULL,'today',0,0)",
    ]
    if rows:
        due = apple(datetime(2026, 6, 1, tzinfo=timezone.utc))
        stmts += [
            ("INSERT INTO ZREMCDREMINDER VALUES (1,'Buy fixture milk','the blue top one',0,NULL,?,1,0,0,1,0)", (due,)),
            ("INSERT INTO ZREMCDREMINDER VALUES (2,'Book the dentist',NULL,0,NULL,NULL,0,1,1,2,0)", ()),
            ("INSERT INTO ZREMCDREMINDER VALUES (3,'Old milk run',NULL,1,?,NULL,0,0,0,1,0)", (due,)),
            "INSERT INTO ZREMCDREMINDER VALUES (4,'Deleted milk',NULL,0,NULL,NULL,0,0,0,1,1)",
        ]
    build(path, stmts)


# ---------------------------------------------------------------- tests ----
# ---- photos: a synthetic .photoslibrary (everything here is invented) ----

PH_A1 = "AAAAAAAA-1111-4111-8111-000000000001"  # original on disk, GPS at the reference point, album "Holiday Shelf"
PH_B2 = "BBBBBBBB-2222-4222-8222-000000000002"  # original missing, derivatives only, no GPS
PH_C3 = "CCCCCCCC-3333-4333-8333-000000000003"  # trashed
PH_D4 = "DDDDDDDD-4444-4444-8444-000000000004"  # shared-scope directory, no files at all
PH_E5 = "EEEEEEEE-5555-4555-8555-000000000005"  # GPS far away (about 400 km), nothing recognised
PH_ASSET_ENT, PH_ALBUM_ENT = 3, 40  # deliberately not the real macOS numbers: the tool must read them by name


def psi_halves(u):
    return struct.unpack("<qq", uuid.UUID(u).bytes)


def make_photos(root):
    """Returns the Photos.sqlite path inside <root>/Test.photoslibrary."""
    lib = os.path.join(root, "Test.photoslibrary")
    for d in ("database/search", "originals/A", "resources/derivatives/B", "resources/derivatives/masters/B"):
        os.makedirs(os.path.join(lib, d))
    def touch(rel, size):
        with open(os.path.join(lib, rel), "wb") as fh:
            fh.write(b"x" * size)
    touch("originals/A/%s.heic" % PH_A1, 10)
    touch("resources/derivatives/B/%s_1_105_c.jpeg" % PH_B2, 200)
    touch("resources/derivatives/B/%s_1_102_o.jpeg" % PH_B2, 500)          # the largest image: wins
    touch("resources/derivatives/B/%s.THM" % PH_B2, 9000)                   # larger but not an image: ignored
    touch("resources/derivatives/masters/B/%s_4_5005_c.jpeg" % PH_B2, 50)
    day = lambda y, m, d: apple(local_midnight(y, m, d) + timedelta(hours=12))
    asset_rows = [
        (1, PH_A1, day(2026, 3, 10), "A", PH_A1 + ".heic", -10.0, 20.0, 0, "IMG_0001.HEIC"),
        (2, PH_B2, day(2026, 3, 11), "B", PH_B2 + ".heic", -180.0, -180.0, 0, "IMG_0002.HEIC"),
        (3, PH_C3, day(2026, 3, 12), "C", PH_C3 + ".heic", -10.0, 20.0, 1, "IMG_0003.HEIC"),
        (4, PH_D4, day(2026, 3, 13), "1234/" + PH_D4, PH_D4 + ".heic", None, None, 0, None),
        (5, PH_E5, day(2026, 4, 1), "E", PH_E5 + ".heic", -13.0, 22.0, 0, "IMG_0005.HEIC"),
    ]
    st = [
        "CREATE TABLE Z_PRIMARYKEY (Z_ENT INTEGER PRIMARY KEY, Z_NAME VARCHAR, Z_SUPER INTEGER, Z_MAX INTEGER)",
        ("INSERT INTO Z_PRIMARYKEY (Z_ENT, Z_NAME) VALUES (?,?)", (PH_ASSET_ENT, "Asset")),
        ("INSERT INTO Z_PRIMARYKEY (Z_ENT, Z_NAME) VALUES (?,?)", (PH_ALBUM_ENT, "Album")),
        "CREATE TABLE ZASSET (Z_PK INTEGER PRIMARY KEY, Z_ENT INTEGER, ZUUID VARCHAR, ZDATECREATED TIMESTAMP, ZDIRECTORY VARCHAR, "
        "ZFILENAME VARCHAR, ZLATITUDE FLOAT, ZLONGITUDE FLOAT, ZTRASHEDSTATE INTEGER)",
        "CREATE TABLE ZADDITIONALASSETATTRIBUTES (Z_PK INTEGER PRIMARY KEY, ZASSET INTEGER, ZORIGINALFILENAME VARCHAR)",
        "CREATE TABLE ZGENERICALBUM (Z_PK INTEGER PRIMARY KEY, Z_ENT INTEGER, ZTITLE VARCHAR, ZTRASHEDSTATE INTEGER)",
        "CREATE TABLE Z_%dASSETS (Z_%dALBUMS INTEGER, Z_%dASSETS INTEGER)" % (PH_ALBUM_ENT, PH_ALBUM_ENT, PH_ASSET_ENT),
        "CREATE TABLE ZMEDIAANALYSISASSETATTRIBUTES (Z_PK INTEGER PRIMARY KEY, ZASSET INTEGER)",
        "CREATE TABLE ZCHARACTERRECOGNITIONATTRIBUTES (Z_PK INTEGER PRIMARY KEY, ZMEDIAANALYSISASSETATTRIBUTES INTEGER, "
        "ZCHARACTERRECOGNITIONDATA BLOB)",
    ]
    for pk, u, created, d, f, lat, lon, trashed, orig in asset_rows:
        st.append(("INSERT INTO ZASSET VALUES (?,?,?,?,?,?,?,?,?)", (pk, PH_ASSET_ENT, u, created, d, f, lat, lon, trashed)))
        st.append(("INSERT INTO ZADDITIONALASSETATTRIBUTES (ZASSET, ZORIGINALFILENAME) VALUES (?,?)", (pk, orig)))
    st += [
        ("INSERT INTO ZGENERICALBUM VALUES (?,?,?,?)", (1, PH_ALBUM_ENT, "Holiday Shelf", 0)),
        ("INSERT INTO ZGENERICALBUM VALUES (?,?,?,?)", (2, PH_ALBUM_ENT, "Holiday Old", 1)),  # trashed album
        ("INSERT INTO ZGENERICALBUM VALUES (?,?,?,?)", (3, 99, "Holiday Folder", 0)),          # not an Album entity
        ("INSERT INTO Z_%dASSETS VALUES (1, 1)" % PH_ALBUM_ENT),
        ("INSERT INTO Z_%dASSETS VALUES (2, 2)" % PH_ALBUM_ENT),
        ("INSERT INTO Z_%dASSETS VALUES (3, 5)" % PH_ALBUM_ENT),
    ]
    # recognised text: A1, B2 and the trashed C3 carry data; D4 has an analysis row with NULL data
    for pk, asset in ((1, 1), (2, 2), (3, 3), (4, 4)):
        st.append(("INSERT INTO ZMEDIAANALYSISASSETATTRIBUTES VALUES (?,?)", (pk, asset)))
    for pk, data in ((1, b"x"), (2, b"x"), (3, b"x"), (4, None)):
        st.append(("INSERT INTO ZCHARACTERRECOGNITIONATTRIBUTES VALUES (?,?,?)", (pk, pk, data)))
    db = os.path.join(lib, "database", "Photos.sqlite")
    build(db, st)

    # psi.sqlite. Strings are NUL-terminated, as Photos writes them (measured).
    groups = [  # (rowid, category, normalized_string, [asset rowids])
        (1, 1203, "x9000", [1, 2, 3]),
        (2, 1203, "serial", [1]),
        (3, 1202, "blue bike", [2]),
        (4, 1203, "plate", [4]),
        (5, 1100, "x9000", [5]),        # same word in a place category: must NOT match
        (6, 1203, "x9000b", [4]),       # substring of a longer token: matches "x9000"
        (7, 1203, "cafe", [1]),         # psi stores folded text; a query typed with an accent must still find it
    ]
    ps = [
        "CREATE TABLE groups (category INT2, owning_groupid INT, normalized_string TEXT)",
        "CREATE TABLE assets (uuid_0 INT, uuid_1 INT, creationDate INT, UNIQUE(uuid_0, uuid_1))",
        "CREATE TABLE ga (groupid INT, assetid INT, PRIMARY KEY(groupid, assetid))",
    ]
    for i, u in enumerate((PH_A1, PH_B2, PH_C3, PH_D4, PH_E5), start=1):
        a, b = psi_halves(u)
        ps.append(("INSERT INTO assets (rowid, uuid_0, uuid_1, creationDate) VALUES (?,?,?,0)", (i, a, b)))
    for rid, cat, norm, assets in groups:
        ps.append(("INSERT INTO groups (rowid, category, owning_groupid, normalized_string) VALUES (?,?,0,?)", (rid, cat, norm + "\x00")))
        for a in assets:
            ps.append(("INSERT INTO ga VALUES (?,?)", (rid, a)))
    build(os.path.join(lib, "database", "search", "psi.sqlite"), ps)
    return db


class OpenReadOnly(TmpCase):
    def test_write_is_refused_and_file_unchanged(self):
        p = self.path("c.sqlite")
        make_contacts(p)
        before = read_bytes(p)
        con = cc.open_ro(p)
        with self.assertRaises(sqlite3.OperationalError):
            con.execute("INSERT INTO ZABCDRECORD (Z_PK, ZFIRSTNAME) VALUES (99,'No')")
        with self.assertRaises(sqlite3.OperationalError):
            con.execute("DROP TABLE ZABCDRECORD")
        con.close()
        self.assertEqual(read_bytes(p), before)
        self.assertEqual(sorted(os.listdir(self.dir)), ["c.sqlite"], "no -wal/-shm/-journal litter")

    def test_path_with_spaces_and_odd_characters_opens(self):
        d = os.path.join(self.dir, "Group Containers", "a b#c")
        os.makedirs(d)
        p = os.path.join(d, "x.sqlite")
        make_contacts(p)
        self.assertEqual(len(cc.search_contacts([p], name="alex")), 1)

    def test_uri_asks_for_ro_and_immutable(self):
        seen = []
        real = sqlite3.connect
        sqlite3.connect = lambda target, **kw: (seen.append((target, kw)), real(":memory:"))[1]  # records, then opens a harmless in-memory db
        try:
            cc.open_ro("/x/y z.sqlite")
        finally:
            sqlite3.connect = real
        uri, kw = seen[0]
        self.assertIn("mode=ro", uri)
        self.assertIn("immutable=1", uri)
        self.assertTrue(kw.get("uri"))
        self.assertIn("y%20z", uri)


class Times(unittest.TestCase):
    def test_seconds_and_nanoseconds_agree(self):
        dt = datetime(2026, 3, 1, 9, 0, tzinfo=timezone.utc)
        self.assertEqual(cc.ts_to_datetime(apple(dt)), dt)
        self.assertEqual(cc.ts_to_datetime(int(apple(dt) * 1e9)), dt)

    def test_none_and_zero(self):
        self.assertIsNone(cc.ts_to_datetime(None))
        self.assertEqual(cc.ts_to_datetime(0), APPLE_EPOCH)

    def test_parse_day_until_is_inclusive_and_bad_date_is_usage(self):
        a = cc.parse_day("2026-05-10")
        b = cc.parse_day("2026-05-10", end_of_day=True)
        self.assertEqual(b - a, timedelta(days=1))
        with self.assertRaises(cc.UsageError):
            cc.parse_day("10/05/2026")

    def test_compact_yyyymmdd_means_the_same_day(self):
        self.assertEqual(cc.parse_day("20260510"), cc.parse_day("2026-05-10"))
        self.assertEqual(cc.parse_day("20260510", end_of_day=True), cc.parse_day("2026-05-10", end_of_day=True))
        for bad in ("2026051", "202605100", "20261301", "2026-5-1x"):
            with self.assertRaises(cc.UsageError, msg=bad):
                cc.parse_day(bad)


class AttributedBody(unittest.TestCase):
    def test_short_length(self):
        self.assertEqual(cc.decode_attributed_body(typedstream("hello there")), "hello there")

    def test_u16_length_and_unicode(self):
        text = "Kia ora — " + "tēnā koe " * 40
        self.assertGreater(len(text.encode()), 255)
        self.assertEqual(cc.decode_attributed_body(typedstream(text, "u32")), text)
        self.assertEqual(cc.decode_attributed_body(typedstream("x" * 200, "u16")), "x" * 200)

    def test_garbage_and_truncation_return_none_not_junk(self):
        self.assertIsNone(cc.decode_attributed_body(None))
        self.assertIsNone(cc.decode_attributed_body(b""))
        self.assertIsNone(cc.decode_attributed_body(b"no marker here"))
        blob = typedstream("a longer message than the cut")
        self.assertIsNone(cc.decode_attributed_body(blob[:blob.index(b"a longer") + 4]))


class Handles(unittest.TestCase):
    def test_phone_formats_agree_and_email_lowercases(self):
        self.assertEqual(cc.handle_key("+44 20 7946 0101"), cc.handle_key("020-7946-0101"))
        self.assertEqual(cc.handle_key("Sam@Example.Invalid"), "sam@example.invalid")  # leakscan:allow:email: fictional address in the reserved .invalid TLD (RFC 2606), a test fixture
        self.assertEqual(cc.handle_key(None), "")

    def test_looks_like_handle(self):
        for v in ("+442079460101", "020 7946 0101", "a@b.invalid"):  # leakscan:allow:email: fictional address in the reserved .invalid TLD (RFC 2606), a test fixture
            self.assertTrue(cc.looks_like_handle(v), v)
        for v in ("Alex", "Alex 2", "5"):
            self.assertFalse(cc.looks_like_handle(v), v)


class Contacts(TmpCase):
    def setUp(self):
        super().setUp()
        self.p = self.path("book.abcddb")
        make_contacts(self.p)

    def test_requires_a_filter(self):
        with self.assertRaises(cc.UsageError):
            cc.search_contacts([self.p])

    def test_name_is_case_and_accent_insensitive_and_multiword(self):
        self.assertEqual([r["name"] for r in cc.search_contacts([self.p], name="maori")], ["Māori Fixture"])
        self.assertEqual([r["name"] for r in cc.search_contacts([self.p], name="example alex")], ["Alex Example"])
        self.assertEqual(cc.search_contacts([self.p], name="nobody"), [])

    def test_phone_matches_across_formats(self):
        got = cc.search_contacts([self.p], phone="02079460101")
        self.assertEqual([r["name"] for r in got], ["Alex Example"])
        got = cc.search_contacts([self.p], phone="+44 20 7946 0202")
        self.assertEqual([r["name"] for r in got], ["Sam Sample"])
        with self.assertRaises(cc.UsageError):
            cc.search_contacts([self.p], phone="abc")

    def test_email_org_and_labels_cleaned(self):
        got = cc.search_contacts([self.p], email="ALEX@example")
        self.assertEqual(got[0]["phones"][0]["label"], "Mobile")
        self.assertEqual(got[0]["emails"][0]["label"], "Work")
        self.assertEqual([r["name"] for r in cc.search_contacts([self.p], org="sample co")], ["Sam Sample"])

    def test_unnamed_rows_never_listed_and_limit_caps(self):
        self.assertEqual(len(cc.search_contacts([self.p], name="a")), 3)  # Alex, Sam (Sample), Māori; not the unnamed row
        self.assertEqual(len(cc.search_contacts([self.p], name="a", limit=2)), 2)

    def test_searches_every_source(self):
        q = self.path("second.abcddb")
        make_contacts(q)
        build(q, ["UPDATE ZABCDRECORD SET ZFIRSTNAME='Pat' WHERE Z_PK=1"])
        names = [r["name"] for r in cc.search_contacts([self.p, q], name="example")]
        self.assertEqual(sorted(names), ["Alex Example", "Pat Example"])

    def test_empty_source_without_tables_is_skipped(self):
        e = self.path("empty.abcddb")
        build(e, ["CREATE TABLE other (x)"])
        self.assertEqual(len(cc.search_contacts([e, self.p], name="alex")), 1)


class Messages(TmpCase):
    def setUp(self):
        super().setUp()
        self.db = self.path("chat.db")
        self.book = self.path("book.abcddb")
        make_messages(self.db)
        make_contacts(self.book)

    def search(self, **kw):
        return cc.search_messages(self.db, [self.book], **kw)

    def test_requires_a_filter(self):
        with self.assertRaises(cc.UsageError):
            self.search()

    def test_person_by_name_returns_one_to_one_thread_and_their_group_posts_only(self):
        got = self.search(person="alex")
        self.assertEqual([m["id"] for m in got], [1, 2, 5])  # not the stranger's group message (4)
        self.assertEqual(got[0]["text"], "meet at the museum at nine")  # body came from the blob
        self.assertEqual(got[0]["from"], "Alex Example")  # handle resolved to a name
        self.assertEqual(got[1]["from"], "me")
        self.assertEqual(got[2]["chat"], "Fixture Group")

    def test_person_by_handle_in_another_format(self):
        self.assertEqual([m["id"] for m in self.search(person="020 7946 0202")], [3, 6])

    def test_unknown_name_is_usage_not_silence(self):
        with self.assertRaises(cc.UsageError):
            self.search(person="nobody at all")

    def test_text_search_finds_blob_only_bodies_case_and_accent_insensitive(self):
        got = self.search(text="MUSEUM")
        self.assertEqual([m["id"] for m in got], [1])
        self.assertEqual([m["id"] for m in self.search(text="bike")], [3])  # old seconds-dated row

    def test_date_window_handles_seconds_and_nanoseconds(self):
        self.assertEqual([m["id"] for m in self.search(since="2015-01-01", until="2015-12-31")], [3])
        ids = [m["id"] for m in self.search(since="2026-01-01")]
        self.assertEqual(ids, [1, 2, 4, 5, 6])
        # --until is inclusive of the day: 2 Mar 2026 09:00 UTC is on or before 3 Mar local in any NZ/UTC zone
        self.assertNotIn(5, [m["id"] for m in self.search(since="2026-01-01", until="2026-03-01")])

    def test_limit_keeps_newest_and_shows_oldest_first(self):
        got = self.search(since="2026-01-01", limit=2)
        self.assertEqual([m["id"] for m in got], [5, 6])

    def test_attachment_only_message_flagged(self):
        got = self.search(since="2026-03-04")
        self.assertEqual(got[0]["id"], 6)
        self.assertTrue(got[0]["attachments"])
        self.assertIsNone(got[0]["text"])

    def test_works_without_contacts(self):
        got = cc.search_messages(self.db, [], person="+442079460101")
        self.assertEqual([m["id"] for m in got], [1, 2, 5])
        self.assertEqual(got[0]["from"], "+442079460101")

    def test_read_only_no_litter(self):
        before = read_bytes(self.db)
        self.search(text="museum")
        self.assertEqual(read_bytes(self.db), before)
        self.assertFalse([f for f in os.listdir(self.dir) if f.endswith(("-wal", "-shm", "-journal"))])


class Calendar(TmpCase):
    def setUp(self):
        super().setUp()
        self.db = self.path("Calendar.sqlitedb")
        make_calendar(self.db)

    def test_requires_a_filter(self):
        with self.assertRaises(cc.UsageError):
            cc.search_calendar(self.db)

    def test_window_returns_oneoffs_allday_and_cached_occurrences_not_tasks(self):
        in_utc(self)  # the fixture's instants are UTC and the window is local days (160/989 AX15)
        got = cc.search_calendar(self.db, since="2026-05-09", until="2026-05-19")
        titles = [(e["title"], e["start"][:10]) for e in got]
        self.assertEqual(titles, sorted(titles, key=lambda t: t[1]), "sorted by start")
        self.assertEqual(sorted(titles), sorted([("Review meeting", "2026-05-10"), ("Fixture day off", "2026-05-12"),
                                                 ("Weekly fixture sync", "2026-05-11"), ("Weekly fixture sync", "2026-05-18")]))
        self.assertNotIn("A task not an event", [e["title"] for e in got])

    def test_all_day_shown_as_plain_date_and_location_joined(self):
        by = {e["title"]: e for e in cc.search_calendar(self.db, since="2026-05-09", until="2026-05-13")}
        self.assertEqual(by["Fixture day off"]["start"], "2026-05-12")
        self.assertTrue(by["Fixture day off"]["all_day"])
        self.assertEqual(by["Review meeting"]["location"], "Test Venue")
        self.assertEqual(by["Review meeting"]["notes"], "bring the agenda")
        self.assertTrue(by["Weekly fixture sync"]["repeats"])

    def test_recurring_outside_cache_window_absent_and_master_shown_without_dates(self):
        self.assertEqual(cc.search_calendar(self.db, since="2026-07-01", until="2026-07-31"), [])
        got = cc.search_calendar(self.db, text="weekly")
        self.assertEqual(len(got), 1)
        self.assertEqual(got[0]["start"][:10], "2025-01-06")  # the series master, once
        self.assertTrue(got[0]["repeats"])

    def test_calendar_name_and_text_filters(self):
        got = cc.search_calendar(self.db, since="2026-05-09", until="2026-05-19", calendar="personal")
        self.assertEqual([e["title"] for e in got], ["Fixture day off"])
        got = cc.search_calendar(self.db, since="2026-05-09", until="2026-05-19", text="VENUE")  # via location
        self.assertEqual([e["title"] for e in got], ["Review meeting"])
        self.assertEqual(cc.search_calendar(self.db, calendar="%"), [])  # LIKE wildcards are escaped

    def test_limit(self):
        self.assertEqual(len(cc.search_calendar(self.db, since="2026-05-09", until="2026-05-19", limit=2)), 2)


class Reminders(TmpCase):
    def setUp(self):
        super().setUp()
        self.p = self.path("Data-A.sqlite")
        self.empty = self.path("Data-B.sqlite")
        make_reminders(self.p)
        make_reminders(self.empty, rows=False)

    def test_requires_a_filter(self):
        with self.assertRaises(cc.UsageError):
            cc.search_reminders([self.p])

    def test_open_only_skips_done_and_deleted_and_reads_all_stores(self):
        got = cc.search_reminders([self.empty, self.p], open_only=True)
        self.assertEqual([r["title"] for r in got], ["Buy fixture milk", "Book the dentist"])  # dated first, undated last

    def test_list_and_text_filters(self):
        self.assertEqual([r["title"] for r in cc.search_reminders([self.p], list_name="errands")], ["Book the dentist"])
        got = cc.search_reminders([self.p], text="MILK")
        self.assertEqual([r["title"] for r in got], ["Buy fixture milk", "Old milk run"])  # open before done, no deleted
        self.assertEqual([r["title"] for r in cc.search_reminders([self.p], text="blue top")], ["Buy fixture milk"])

    def test_fields(self):
        r = {x["title"]: x for x in cc.search_reminders([self.p], open_only=True)}
        self.assertEqual(r["Buy fixture milk"]["due"], "2026-06-01")  # all-day shown as a date
        self.assertEqual(r["Buy fixture milk"]["list"], "Groceries")
        self.assertTrue(r["Book the dentist"]["flagged"])
        self.assertEqual(r["Book the dentist"]["priority"], 1)
        self.assertIsNone(r["Book the dentist"]["due"])

    def test_limit(self):
        self.assertEqual(len(cc.search_reminders([self.p], open_only=True, limit=1)), 1)


class NoteBody(unittest.TestCase):
    def test_round_trip_ascii_and_multibyte(self):
        for text in ("plain text", "Māori — tēnā koe \U0001F33F", "x" * 5000):
            self.assertEqual(cc.decode_note_body(note_blob(text)), text)

    def test_attachment_marker_replaced(self):
        self.assertEqual(cc.decode_note_body(note_blob("a\ufffcb")), "a[attachment]b")

    def test_not_decodable_is_none_never_a_guess(self):
        self.assertIsNone(cc.decode_note_body(None))
        self.assertIsNone(cc.decode_note_body(b""))
        self.assertIsNone(cc.decode_note_body(b"not gzip at all"))
        self.assertIsNone(cc.decode_note_body(note_blob("t", gz=False)))  # protobuf but not gzipped
        gz = note_blob("some body text here")
        self.assertIsNone(cc.decode_note_body(gz[: len(gz) // 2]))          # truncated stream
        no_text = zlib.compressobj(wbits=31)
        blob = no_text.compress(pb_field(1, 0) + pb_field(2, pb_field(3, pb_field(7, 1)))) + no_text.flush()
        self.assertIsNone(cc.decode_note_body(blob))                        # path absent

    def test_protobuf_reader_handles_all_wire_types_and_rejects_bad_ones(self):
        msg = pb_field(1, 300) + pb_field(2, b"ab") + b"\x29" + b"\x00" * 8 + b"\x35" + b"\x00" * 4
        self.assertEqual([(f, w) for f, w, _ in cc._proto_fields(msg)], [(1, 0), (2, 2), (5, 1), (6, 5)])
        self.assertEqual(next(cc._proto_fields(pb_field(1, 300)))[2], 300)
        for bad in (b"\x12\x05ab", b"\x0b", b"\x80", b"\x00\x01"):  # truncated, group, bad varint, field 0
            with self.assertRaises(cc.ProtoError):
                list(cc._proto_fields(bad))

    def test_gunzip_is_capped(self):
        saved = cc.MAX_NOTE_BYTES
        cc.MAX_NOTE_BYTES = 100
        try:
            self.assertIsNone(cc.decode_note_body(note_blob("y" * 5000)))
        finally:
            cc.MAX_NOTE_BYTES = saved


class Notes(TmpCase):
    def setUp(self):
        super().setUp()
        self.p = self.path("NoteStore.sqlite")
        make_notes(self.p)

    def titles(self, **kw):
        return [r["title"] for r in cc.search_notes(self.p, **kw)]

    def test_no_filter_refused(self):
        with self.assertRaises(cc.UsageError):
            cc.search_notes(self.p)
        with self.assertRaises(cc.UsageError):
            cc.search_notes(self.p, include_deleted=True, full=True)  # switches are not filters

    def test_title_text_folder_and_date_filters(self):
        self.assertEqual(self.titles(title="packing"), ["Packing checklist"])
        self.assertEqual(self.titles(text="spare batteries"), ["Packing checklist"])
        self.assertEqual(self.titles(folder="work"), ["Bodyless", "Locked thing", "Kōrero notes", "Packing checklist", "Old list"])
        self.assertEqual(self.titles(folder="work/sub"), ["Kōrero notes"])
        self.assertEqual(self.titles(since="2026-05-01", until="2026-05-31"), ["Packing checklist"])
        self.assertEqual(self.titles(until="2024-12-31"), ["Old list"])
        self.assertEqual(self.titles(title="packing", text="tent"), ["Packing checklist"])
        self.assertEqual(self.titles(title="packing", text="no such words"), [])

    def test_folder_includes_parent_path_and_modified_date(self):
        r = cc.search_notes(self.p, title="korero")[0]
        self.assertEqual((r["folder"], r["modified"][:7]), ("Work/Sub", "2026-06"))

    def test_multibyte_and_accent_insensitive(self):
        self.assertEqual(self.titles(text="maori"), ["Kōrero notes"])
        self.assertEqual(self.titles(text="TENA KOE"), ["Kōrero notes"])
        self.assertEqual(self.titles(title="korero"), ["Kōrero notes"])
        snip = cc.search_notes(self.p, text="whanau")[0]["snippet"]
        self.assertIn("whānau, tēnā koe [attachment] end", snip)

    def test_snippet_is_around_the_match_not_the_note(self):
        body = "start " + "filler " * 60 + "THE-NEEDLE" + " filler" * 60 + " finish"
        p2 = self.path("long.sqlite")
        make_notes(p2)
        con = sqlite3.connect(p2)
        con.execute("UPDATE ZICNOTEDATA SET ZDATA=? WHERE Z_PK=1", (note_blob(body),))
        con.commit(); con.close()
        r = cc.search_notes(p2, text="the-needle")[0]
        self.assertIn("THE-NEEDLE", r["snippet"])
        self.assertLess(len(r["snippet"]), 2 * cc.SNIPPET_CONTEXT + 40)
        self.assertTrue(r["snippet"].startswith("…") and r["snippet"].endswith("…"))
        self.assertNotIn("text", r)

    def test_title_only_match_shows_body_opening_without_repeating_title(self):
        r = cc.search_notes(self.p, title="packing")[0]
        self.assertTrue(r["snippet"].startswith("bring the spare batteries"))

    def test_locked_note_listed_flagged_never_read(self):
        rows = {r["title"]: r for r in cc.search_notes(self.p, since="2026-06-01")}
        locked = rows["Locked thing"]
        self.assertTrue(locked["locked"])
        self.assertIsNone(locked["snippet"])
        self.assertTrue(locked["decoded"])  # nothing was attempted, so nothing failed
        # --text cannot see inside a locked note: it is left out, not listed as a hit
        self.assertEqual(self.titles(text="encrypted"), [])
        self.assertEqual(cc.locked_count(self.p), 1)
        # and the encrypted bytes are never passed to the decoder
        calls = []
        real = cc.decode_note_body
        cc.decode_note_body = lambda z: (calls.append(z), real(z))[1]
        try:
            cc.search_notes(self.p, since="2000-01-01")
        finally:
            cc.decode_note_body = real
        self.assertNotIn(b"\x00ENCRYPTED-NOT-GZIP-NOT-READ", calls)

    def test_a_locked_notes_bytes_are_not_fetched_from_the_store(self):
        # 160/989 AX13: they were selected and left undecoded.
        fetched = []
        real = cc.open_ro

        class Spy:
            def __init__(self, con): self.con = con
            def execute(self, *a):
                rows = self.con.execute(*a).fetchall()
                fetched.extend(v for r in rows for v in tuple(r) if isinstance(v, bytes))
                return rows
            def close(self): self.con.close()

        with mock.patch.object(cc, "open_ro", lambda p: Spy(real(p))):
            rows = cc.search_notes(self.p, since="2000-01-01")
        self.assertTrue(any(r["locked"] for r in rows))
        self.assertTrue(fetched, "the unlocked bodies are still read")
        self.assertNotIn(b"\x00ENCRYPTED-NOT-GZIP-NOT-READ", fetched)

    def test_locked_note_refuses_full(self):
        with self.assertRaises(cc.UsageError) as cm:
            cc.search_notes(self.p, note_id=3, full=True)
        self.assertIn("locked", str(cm.exception))

    def test_trashed_hidden_unless_asked(self):
        self.assertEqual(self.titles(title="binned"), [])
        self.assertEqual(self.titles(text="trash-only-word"), [])
        r = cc.search_notes(self.p, text="trash-only-word", include_deleted=True)
        self.assertEqual([(x["title"], x["deleted"]) for x in r], [("Binned note", True)])

    def test_note_with_no_body_is_flagged_not_dropped(self):
        r = cc.search_notes(self.p, title="bodyless")[0]
        self.assertFalse(r["decoded"])
        self.assertIsNone(r["snippet"])
        self.assertEqual(self.titles(title="bodyless", text="x"), [])

    def test_full_needs_exactly_one_match(self):
        with self.assertRaises(cc.UsageError) as cm:
            cc.search_notes(self.p, since="2000-01-01", full=True)
        self.assertIn("matched", str(cm.exception))
        with self.assertRaises(cc.UsageError):
            cc.search_notes(self.p, title="zzz", full=True)  # zero matches is not one
        r = cc.search_notes(self.p, text="spare batteries", full=True)
        self.assertEqual(len(r), 1)
        self.assertIn("NEEDLE-ONE", r[0]["text"])
        self.assertNotIn("snippet", r[0])
        r = cc.search_notes(self.p, note_id=2, full=True)
        self.assertIn("Māori words", r[0]["text"])

    def test_limit_caps_results_newest_first(self):
        r = cc.search_notes(self.p, since="2000-01-01", limit=2)
        self.assertEqual([x["title"] for x in r], ["Bodyless", "Locked thing"])

    def test_store_is_untouched(self):
        before = read_bytes(self.p)
        cc.search_notes(self.p, since="2000-01-01", include_deleted=True)
        self.assertEqual(read_bytes(self.p), before)
        self.assertEqual(sorted(os.listdir(self.dir)), ["NoteStore.sqlite"])

    def test_not_a_notes_store_is_a_store_error(self):
        other = self.path("c")
        make_contacts(other)
        with self.assertRaises(sqlite3.Error):
            cc.search_notes(other, title="x")


class Photos(TmpCase):
    def setUp(self):
        super().setUp()
        self.db = make_photos(self.dir)
        self.lib = os.path.dirname(os.path.dirname(self.db))

    def uuids(self, **kw):
        return [r["uuid"] for r in cc.search_photos(self.db, **kw)]

    def test_uuid_is_packed_little_endian(self):
        a, b = psi_halves(PH_A1)
        self.assertEqual(cc.psi_uuid(a, b), PH_A1)
        self.assertNotEqual(cc.psi_uuid(*struct.unpack(">qq", uuid.UUID(PH_A1).bytes)), PH_A1)
        self.assertEqual(cc.psi_uuid(-1, -1), "FFFFFFFF-FFFF-FFFF-FFFF-FFFFFFFFFFFF")  # signed halves are fine

    def test_no_filter_is_refused(self):
        with self.assertRaises(cc.UsageError):
            cc.search_photos(self.db)

    def test_text_finds_recognised_text_and_captions_not_other_categories(self):
        # newest first; C3 is trashed, E5 only has "x9000" in a place category, D4 has the longer token x9000b
        self.assertEqual(self.uuids(text="x9000"), [PH_D4, PH_B2, PH_A1])
        self.assertEqual(self.uuids(text="BLUE"), [PH_B2])      # a caption, case-insensitive

    def test_text_needs_every_word(self):
        self.assertEqual(self.uuids(text="x9000 serial"), [PH_A1])
        self.assertEqual(self.uuids(text="serial blue"), [])

    def test_text_query_is_accent_folded_and_wildcards_are_literal(self):
        self.assertEqual(self.uuids(text="Café"), [PH_A1])
        self.assertEqual(self.uuids(text="x9%"), [])
        self.assertEqual(self.uuids(text="x_000"), [])

    def test_trashed_assets_are_skipped_unless_asked(self):
        self.assertNotIn(PH_C3, self.uuids(text="x9000"))
        rows = cc.search_photos(self.db, text="x9000", include_deleted=True)
        self.assertIn(PH_C3, [r["uuid"] for r in rows])
        self.assertTrue([r for r in rows if r["uuid"] == PH_C3][0]["deleted"])

    def test_original_on_disk_is_the_viewable_path(self):
        r = cc.search_photos(self.db, uuid=PH_A1)[0]
        self.assertTrue(r["original_on_disk"])
        self.assertEqual(r["viewable_kind"], "original")
        self.assertEqual(r["viewable_path"], os.path.join(self.lib, "originals", "A", PH_A1 + ".heic"))
        self.assertEqual(r["filename"], "IMG_0001.HEIC")

    def test_missing_original_falls_back_to_largest_derivative_image(self):
        r = cc.search_photos(self.db, uuid=PH_B2)[0]
        self.assertFalse(r["original_on_disk"])
        self.assertEqual(r["viewable_kind"], "derivative")
        self.assertTrue(r["viewable_path"].endswith(PH_B2 + "_1_102_o.jpeg"), r["viewable_path"])  # not the bigger .THM
        self.assertTrue(os.path.isfile(r["viewable_path"]))

    def test_no_files_at_all_reports_none_not_a_guess(self):
        r = cc.search_photos(self.db, uuid=PH_D4)[0]
        self.assertFalse(r["original_on_disk"])
        self.assertIsNone(r["viewable_path"])
        self.assertIsNone(r["viewable_kind"])
        self.assertEqual(r["filename"], PH_D4 + ".heic")  # no camera-roll name recorded: the stored name

    def test_masters_and_cvt_folders_are_considered(self):
        os.makedirs(os.path.join(self.lib, "resources", "derivatives", "cvt", "D", PH_D4))
        with open(os.path.join(self.lib, "resources", "derivatives", "cvt", "D", PH_D4, PH_D4 + "_cvt_t0000.jpeg"), "wb") as fh:
            fh.write(b"x" * 5)
        r = cc.search_photos(self.db, uuid=PH_D4)[0]
        self.assertTrue(r["viewable_path"].endswith("_cvt_t0000.jpeg"))

    def test_gps_present_absent_and_minus_180_sentinel(self):
        by = {r["uuid"]: r for r in cc.search_photos(self.db, since="2026-01-01", show_gps=True)}
        self.assertEqual(by[PH_A1]["gps"], {"lat": -10.0, "lon": 20.0})
        self.assertIsNone(by[PH_B2]["gps"])   # -180 means "none"
        self.assertIsNone(by[PH_D4]["gps"])   # NULL
        self.assertEqual([by[u]["has_gps"] for u in (PH_A1, PH_B2, PH_D4)], [True, False, False])

    def test_where_a_photo_was_taken_is_shown_only_when_asked(self):
        # 160/989 AX18: a search by text also handed back the coordinates.
        row = cc.search_photos(self.db, uuid=PH_A1)[0]
        self.assertEqual((row["has_gps"], row["gps"]), (True, None))
        self.assertNotIn("gps:", cc.render_text("photos", [row]))
        self.assertEqual(cc.search_photos(self.db, near="-10.0,20.0")[0]["gps"], {"lat": -10.0, "lon": 20.0})

    def test_near_uses_distance_and_ignores_assets_without_gps(self):
        rows = cc.search_photos(self.db, near="-10.0,20.0")
        self.assertEqual([r["uuid"] for r in rows], [PH_A1])
        self.assertEqual(rows[0]["distance_km"], 0.0)
        self.assertEqual(self.uuids(near="-10.0,20.0,5000"), [PH_E5, PH_A1])   # the second point is ~400 km away
        self.assertEqual(self.uuids(near="-10.0,20.0,100"), [PH_A1])
        # roughly 0.8 km north: outside the 0.5 km default window, inside 1 km
        self.assertEqual(self.uuids(near="-9.993,20.0,0.5"), [])
        self.assertEqual(self.uuids(near="-9.993,20.0"), [PH_A1])

    def test_bad_near_is_a_usage_error(self):
        for bad in ("x", "1", "1,2,3,4", "95,0", "0,200", "0,0,0", "0,0,-3"):
            with self.assertRaises(cc.UsageError, msg=bad):
                cc.search_photos(self.db, near=bad)

    def test_since_until_inclusive_of_the_day(self):
        self.assertEqual(self.uuids(since="2026-03-11", until="2026-03-13"), [PH_D4, PH_B2])  # C3 trashed
        self.assertEqual(self.uuids(until="2026-03-10"), [PH_A1])
        with self.assertRaises(cc.UsageError):
            cc.search_photos(self.db, since="March")

    def test_uuid_accepts_lowercase_and_braces(self):
        self.assertEqual(self.uuids(uuid="{" + PH_E5.lower() + "}"), [PH_E5])
        self.assertEqual(self.uuids(uuid="00000000-0000-4000-8000-000000000000"), [])

    def test_album_by_name_reads_entity_numbers_and_skips_trashed_albums_and_non_albums(self):
        self.assertEqual(self.uuids(album="holiday"), [PH_A1])   # B2 sits in the trashed album, E5 in a non-Album row
        self.assertEqual(self.uuids(album="shelf"), [PH_A1])
        self.assertEqual(self.uuids(album="old"), [])       # trashed album
        self.assertEqual(self.uuids(album="folder"), [])    # a different entity
        self.assertEqual(self.uuids(album="nonesuch"), [])

    def test_filters_combine(self):
        self.assertEqual(self.uuids(text="x9000", since="2026-03-11"), [PH_D4, PH_B2])
        self.assertEqual(self.uuids(text="x9000", near="-10.0,20.0"), [PH_A1])
        self.assertEqual(self.uuids(text="x9000", album="shelf"), [PH_A1])

    def test_limit(self):
        self.assertEqual(len(cc.search_photos(self.db, since="2000-01-01", limit=2)), 2)

    def test_search_writes_nothing(self):
        psi = os.path.join(self.lib, "database", "search", "psi.sqlite")
        before = (read_bytes(self.db), read_bytes(psi))
        listing = sorted(os.listdir(os.path.join(self.lib, "database")))
        cc.search_photos(self.db, text="x9000", album="shelf", near="-10.0,20.0,100", since="2000-01-01")
        self.assertEqual((read_bytes(self.db), read_bytes(psi)), before)
        self.assertEqual(sorted(os.listdir(os.path.join(self.lib, "database"))), listing)
        with self.assertRaises(sqlite3.OperationalError):
            cc.open_ro(psi).execute("DELETE FROM ga")

    def test_missing_search_index_is_a_store_error(self):
        os.remove(os.path.join(self.lib, "database", "search", "psi.sqlite"))
        with self.assertRaises(sqlite3.Error):
            cc.search_photos(self.db, text="x9000")
        self.assertEqual(self.uuids(since="2026-03-10", until="2026-03-10"), [PH_A1])  # non-text searches do not need it

    def test_status_counts(self):
        report = cc.status({"photos": [self.db]})
        e = [x for x in report if x["app"] == "photos"][0]
        self.assertTrue(e["opens_read_only"])
        # not trashed: A1, B2, D4, E5. Recognised text (non-NULL data, not trashed): A1, B2.
        self.assertEqual(e["counts"], {"assets": 4, "with_recognised_text": 2, "originals_on_disk": 1, "indexed_assets": 5})
        blob = json.dumps(e) + cc.render_status([e])
        for secret in (PH_A1, "IMG_0001", "x9000", "serial"):
            self.assertNotIn(secret, blob)

# ---- home: a synthetic HomeKit core.sqlite (everything here is invented) ----

HM_ROOM, HM_ZONE, HM_SET, HM_TRIG = 11, 12, 7, 8  # deliberately not the real macOS entity numbers
HM_SECRETS = ("SENTINEL-PASSWORD", "SENTINEL-PSK", "SENTINEL-KEY", "SENTINEL-SSID", "SENTINEL-PAIRING", "SENTINEL-AUTH")


def make_home(path):
    """Home 1 'Test House' (owned) with a blank default room, Hall, Lounge and a macron room;
    home 2 'Sample Cabin' (shared) with only its blank default room. Zone 'Downstairs' holds
    Hall and Lounge; 'Empty Zone' holds nothing. Accessories: a lamp, a hub, a sensor bridged
    behind the hub, and a TV in the cabin. Scenes: wake-up, a user-defined one, a hidden
    automation-owned one, a departure in the cabin. Automations: an event trigger (runs the
    hidden scene) and an inactive timer (runs the user-defined scene)."""
    uid = lambda short: bytes.fromhex("%08x" % short) + bytes.fromhex("0000100080000026bb765291")
    custom = bytes(range(16))
    ts = apple(datetime(2026, 5, 1, 12, tzinfo=timezone.utc))
    acc = ("INSERT INTO ZMKFACCESSORY (Z_PK, Z_ENT, ZCONFIGUREDNAME, ZPROVIDEDNAME, ZMANUFACTURER, ZMODEL, ZSERIALNUMBER, "
           "ZFIRMWAREVERSION, ZACCESSORYCATEGORY, ZROOM, ZHOME, ZHOSTACCESSORY, ZPASSWORD, ZPUBLICKEY, ZWIFIUNIQUEPRESHAREDKEY, "
           "ZPAIRINGIDENTITY) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)")
    svc = "INSERT INTO ZMKFSERVICE (Z_PK, ZACCESSORY, ZNAME, ZPROVIDEDNAME, ZSERVICETYPE) VALUES (?,?,?,?,?)"
    secret = ("SENTINEL-PASSWORD", b"SENTINEL-KEY", "SENTINEL-PSK", b"SENTINEL-PAIRING")
    build(path, [
        "CREATE TABLE Z_PRIMARYKEY (Z_ENT INTEGER PRIMARY KEY, Z_NAME VARCHAR, Z_SUPER INTEGER, Z_MAX INTEGER)",
        "INSERT INTO Z_PRIMARYKEY VALUES (20,'MKFHAPAccessory',0,0),(21,'MKFAppleMediaAccessory',0,0),"
        "(11,'MKFRoom',0,0),(12,'MKFZone',0,0),(7,'MKFActionSet',0,0),(8,'MKFTrigger',0,0),"
        "(30,'MKFEventTrigger',8,0),(31,'MKFTimerTrigger',8,0),(9,'MKFUser',0,0)",
        "CREATE TABLE ZMKFHOME (Z_PK INTEGER PRIMARY KEY, ZNAME VARCHAR, ZOWNED INTEGER, ZDEFAULTROOM INTEGER, ZCREATIONDATE TIMESTAMP, "
        "ZPRIMARYWIFISSID VARCHAR, ZOWNERPUBLICKEY BLOB)",
        ("INSERT INTO ZMKFHOME VALUES (1,'Test House',1,1,?,'SENTINEL-SSID',x'53454e54494e454c2d4b4559')", (ts,)),
        "INSERT INTO ZMKFHOME VALUES (2,'Sample Cabin',0,5,NULL,NULL,NULL)",
        "CREATE TABLE ZMKFROOM (Z_PK INTEGER PRIMARY KEY, ZNAME VARCHAR, ZHOME INTEGER)",
        "INSERT INTO ZMKFROOM VALUES (1,NULL,1),(2,'Hall',1),(3,'Lounge',1),(4,'Whare Wānanga',1),(5,'',2)",
        "CREATE TABLE ZMKFZONE (Z_PK INTEGER PRIMARY KEY, ZNAME VARCHAR, ZHOME INTEGER)",
        "INSERT INTO ZMKFZONE VALUES (1,'Downstairs',1),(2,'Empty Zone',1)",
        "CREATE TABLE Z_11ZONES_ (Z_11ROOMS_ INTEGER, Z_12ZONES_ INTEGER)",   # room <-> zone, named by entity numbers
        "INSERT INTO Z_11ZONES_ VALUES (2,1),(3,1)",
        "CREATE TABLE Z_9USERS_ (Z_9PAIRED INTEGER, Z_11OTHER INTEGER)",     # a decoy two-column join that must not be taken
        "CREATE TABLE ZMKFACCESSORY (Z_PK INTEGER PRIMARY KEY, Z_ENT INTEGER, ZCONFIGUREDNAME VARCHAR, ZPROVIDEDNAME VARCHAR, "
        "ZMANUFACTURER VARCHAR, ZMODEL VARCHAR, ZSERIALNUMBER VARCHAR, ZFIRMWAREVERSION VARCHAR, ZACCESSORYCATEGORY INTEGER, "
        "ZROOM INTEGER, ZHOME INTEGER, ZHOSTACCESSORY INTEGER, ZPASSWORD VARCHAR, ZPUBLICKEY BLOB, ZWIFIUNIQUEPRESHAREDKEY VARCHAR, "
        "ZPAIRINGIDENTITY BLOB)",
        (acc, (1, 20, "Test Lamp", "Lamp", "Acme Fixture", "L-1", "SN-TEST-0001", "1.2.3", 5, 2, 1, None) + secret),
        (acc, (2, 20, None, "Hub Bridge", "Acme Fixture", "B-1", "SN-TEST-0002", None, 2, 1, 1, None) + secret),
        (acc, (3, 20, None, "Bridged Sensor", "Acme Fixture", "S-1", "SN-TEST-0003", "0.9", 10, 3, 1, 2) + secret),
        (acc, (4, 21, "Sample TV", None, "Example Corp", "TV-9", "SN-TEST-0004", None, 31, 5, 2, None) + secret),
        "CREATE TABLE ZMKFSERVICE (Z_PK INTEGER PRIMARY KEY, ZACCESSORY INTEGER, ZNAME VARCHAR, ZPROVIDEDNAME VARCHAR, ZSERVICETYPE BLOB)",
        (svc, (1, 1, None, None, uid(0x3E))), (svc, (2, 1, "Lamp", "Lamp", uid(0x43))),
        (svc, (3, 3, "Temp", None, uid(0x8A))), (svc, (4, 3, None, "Vendor thing", custom)),
        (svc, (5, 4, "Sample TV", None, uid(0xD8))), (svc, (6, 4, "HDMI 1", None, uid(0xD9))),
        (svc, (7, 4, "HDMI 2", None, uid(0xD9))), (svc, (8, 4, None, None, uid(0x777))),
        "CREATE TABLE ZMKFACTIONSET (Z_PK INTEGER PRIMARY KEY, ZNAME VARCHAR, ZTYPE VARCHAR, ZHOME INTEGER, ZLASTEXECUTIONDATE TIMESTAMP)",
        ("INSERT INTO ZMKFACTIONSET VALUES (1,'Wake Up','HMActionSetTypeWakeUp',1,?)", (ts,)),
        "INSERT INTO ZMKFACTIONSET VALUES (2,'Movie Night','HMActionSetTypeUserDefined',1,NULL)",
        "INSERT INTO ZMKFACTIONSET VALUES (3,'Hidden Auto Scene','HMActionSetTypeTriggerOwned',1,NULL)",
        "INSERT INTO ZMKFACTIONSET VALUES (4,'Leave','HMActionSetTypeHomeDeparture',2,NULL)",
        "CREATE TABLE ZMKFTRIGGER (Z_PK INTEGER PRIMARY KEY, Z_ENT INTEGER, ZNAME VARCHAR, ZACTIVE INTEGER, ZHOME INTEGER, "
        "ZFIREDATE TIMESTAMP, ZMOSTRECENTFIREDATE TIMESTAMP)",
        ("INSERT INTO ZMKFTRIGGER VALUES (1,30,'Porch at dusk',1,1,NULL,?)", (ts,)),
        ("INSERT INTO ZMKFTRIGGER VALUES (2,31,'Nightly',0,1,?,NULL)", (ts,)),
        "CREATE TABLE Z_7TRIGGERS_ (Z_7ACTIONSETS_ INTEGER, Z_8TRIGGERS_ INTEGER)",
        "INSERT INTO Z_7TRIGGERS_ VALUES (3,1),(2,2)",
        # a credential-shaped column on a table the tool does read, and a table it never reads
        "CREATE TABLE ZMKFCHARACTERISTIC (Z_PK INTEGER PRIMARY KEY, ZAUTHORIZATIONDATA BLOB)",
        "INSERT INTO ZMKFCHARACTERISTIC VALUES (1, x'53454e54494e454c2d41555448')",
    ])


class Home(TmpCase):
    def setUp(self):
        super().setUp()
        self.db = self.path("core.sqlite")
        make_home(self.db)

    def rows(self, mode, **kw):
        return cc.search_home(self.db, mode, **kw)

    def test_homes_counts_and_shared_flag(self):
        by = {r["name"]: r for r in self.rows("homes")}
        h, c = by["Test House"], by["Sample Cabin"]
        self.assertTrue(h["owned"])
        self.assertFalse(c["owned"])
        self.assertEqual((h["rooms"], h["zones"], h["accessories"], h["scenes"], h["automations"]), (4, 2, 3, 2, 2))
        self.assertEqual((c["rooms"], c["zones"], c["accessories"], c["scenes"], c["automations"]), (1, 0, 1, 1, 0))
        self.assertEqual([r["name"] for r in self.rows("homes", home="cabin")], ["Sample Cabin"])

    def test_rooms_default_room_zones_and_accessory_counts(self):
        by = {(r["home"], r["name"]): r for r in self.rows("rooms")}
        self.assertEqual(len(by), 5)
        self.assertEqual(by[("Test House", "Default Room")]["accessories"], 1)   # blank name on the home's default room
        self.assertEqual(by[("Sample Cabin", "Default Room")]["accessories"], 1)  # '' is blank too
        self.assertEqual(by[("Test House", "Hall")]["zones"], ["Downstairs"])
        self.assertEqual(by[("Test House", "Whare Wānanga")]["zones"], [])
        self.assertEqual([r["name"] for r in self.rows("rooms", room="whare wananga")], ["Whare Wānanga"])  # accent-folded

    def test_zones_list_member_rooms(self):
        by = {r["name"]: r for r in self.rows("zones")}
        self.assertEqual(by["Downstairs"]["rooms"], ["Hall", "Lounge"])
        self.assertEqual(by["Empty Zone"]["rooms"], [])
        self.assertEqual([r["name"] for r in self.rows("zones", room="lounge")], ["Downstairs"])

    def test_accessories_fields_names_bridge_and_services(self):
        by = {r["name"]: r for r in self.rows("accessories")}
        self.assertEqual(set(by), {"Test Lamp", "Hub Bridge", "Bridged Sensor", "Sample TV"})   # configured name beats provided
        lamp = by["Test Lamp"]
        self.assertEqual((lamp["manufacturer"], lamp["model"], lamp["serial"], lamp["firmware"]),
                         ("Acme Fixture", "L-1", "SN-TEST-0001", "1.2.3"))
        self.assertEqual((lamp["kind"], lamp["category"], lamp["category_name"], lamp["room"], lamp["home"]),
                         ("HAP", 5, "Lightbulb", "Hall", "Test House"))
        self.assertEqual([s["type"] for s in lamp["services"]], ["AccessoryInformation", "Lightbulb"])
        self.assertEqual(by["Hub Bridge"]["room"], "Default Room")
        self.assertIsNone(by["Hub Bridge"]["firmware"])
        self.assertIsNone(by["Hub Bridge"]["bridged_by"])
        self.assertEqual(by["Bridged Sensor"]["bridged_by"], "Hub Bridge")
        self.assertEqual([s["type"] for s in by["Bridged Sensor"]["services"]], ["TemperatureSensor", "custom"])
        tv = by["Sample TV"]
        self.assertEqual((tv["kind"], tv["category_name"], tv["home"]), ("AppleMedia", "Television", "Sample Cabin"))
        self.assertEqual([s["type"] for s in tv["services"]], ["Television", "InputSource", "InputSource", "0x777"])

    def test_accessory_filters(self):
        names = lambda **kw: sorted(r["name"] for r in self.rows("accessories", **kw))
        self.assertEqual(names(room="hall"), ["Test Lamp"])
        self.assertEqual(names(home="cabin"), ["Sample TV"])
        self.assertEqual(names(text="sn-test-0003"), ["Bridged Sensor"])    # serial
        self.assertEqual(names(text="example corp"), ["Sample TV"])         # manufacturer
        self.assertEqual(names(text="lounge"), ["Bridged Sensor"])          # room
        self.assertEqual(names(text="nothing here"), [])
        self.assertEqual(len(self.rows("accessories", limit=2)), 2)

    def test_scenes_hide_the_automations_own_scene(self):
        by = {r["name"]: r for r in self.rows("scenes")}
        self.assertEqual(set(by), {"Wake Up", "Movie Night", "Leave"})
        self.assertEqual(by["Wake Up"]["type"], "WakeUp")
        self.assertEqual(by["Wake Up"]["last_run"][:4], "2026")
        self.assertIsNone(by["Movie Night"]["last_run"])
        self.assertEqual(by["Movie Night"]["automations"], ["Nightly"])
        self.assertEqual([r["name"] for r in self.rows("scenes", home="cabin")], ["Leave"])

    def test_automations_kind_state_and_scenes(self):
        by = {r["name"]: r for r in self.rows("automations")}
        self.assertEqual((by["Porch at dusk"]["kind"], by["Porch at dusk"]["active"]), ("Event", True))
        self.assertEqual(by["Porch at dusk"]["scenes"], ["Hidden Auto Scene"])
        self.assertEqual((by["Nightly"]["kind"], by["Nightly"]["active"]), ("Timer", False))
        self.assertIsNone(by["Nightly"]["last_fired"])
        self.assertEqual(by["Nightly"]["next_fire"][:4], "2026")
        self.assertEqual(by["Nightly"]["scenes"], ["Movie Night"])

    def test_credential_shaped_columns_never_reach_any_output(self):
        blob = ""
        for mode in cc.HOME_MODES:
            rows = self.rows(mode)
            blob += json.dumps(rows, ensure_ascii=False) + cc.render_text("home", rows)
        for secret in HM_SECRETS:
            self.assertNotIn(secret, blob)
        self.assertIn("SN-TEST-0001", blob)    # the allowlisted serial does appear

    def test_no_query_selects_a_wildcard_or_a_credential_column(self):
        import inspect
        src = inspect.getsource(cc.search_home) + inspect.getsource(cc._home_names) + inspect.getsource(cc._room_names)
        self.assertNotIn("SELECT *", src)
        for col in ("ZPASSWORD", "ZPUBLICKEY", "ZWIFIUNIQUEPRESHAREDKEY", "ZPAIRINGIDENTITY", "ZBROADCASTKEY", "ZMATCRED",
                    "ZOWNERPUBLICKEY", "ZNFCREADERKEY", "ZTHREADOPERATIONALDATASET", "ZPRIMARYWIFISSID", "ZAUTHORIZATIONDATA"):
            self.assertNotIn(col, src)

    def test_read_only_the_store_is_unchanged(self):
        with open(self.db, "rb") as fh:
            before = fh.read()
        for mode in cc.HOME_MODES:
            self.rows(mode)
        with open(self.db, "rb") as fh:
            self.assertEqual(fh.read(), before)
        self.assertEqual(sorted(os.listdir(self.dir)), ["core.sqlite"])    # no -wal/-shm or copy appeared

    def test_unknown_mode_is_a_usage_error(self):
        with self.assertRaises(cc.UsageError):
            self.rows("lights")

    def test_a_store_without_the_join_tables_still_lists_rooms(self):
        con = sqlite3.connect(self.db)
        con.execute("DROP TABLE Z_11ZONES_")
        con.commit(); con.close()
        self.assertTrue(all(r["zones"] == [] for r in self.rows("rooms")))

    def test_status_counts_only(self):
        e = [x for x in cc.status({"home": [self.db]}) if x["app"] == "home"][0]
        self.assertTrue(e["opens_read_only"])
        self.assertEqual(e["counts"], {"homes": 2, "rooms": 5, "zones": 2, "accessories": 4, "services": 8, "scenes": 3, "automations": 2})
        blob = json.dumps(e) + cc.render_status([e])
        for leak in ("Test House", "Hall", "SN-TEST", "Acme"):
            self.assertNotIn(leak, blob)


class Status(TmpCase):
    def test_counts_only_no_content(self):
        c, m, cal, r, n = (self.path(x) for x in ("c", "m", "cal", "r", "n"))
        make_contacts(c); make_messages(m); make_calendar(cal); make_reminders(r); make_notes(n)
        ph = make_photos(self.dir)
        hm = self.path("core.sqlite")
        make_home(hm)
        wa = self.path("ChatStorage.sqlite")
        make_whatsapp(wa)
        report = cc.status({"contacts": [c], "messages": [m], "calendar": [cal], "reminders": [r], "notes": [n], "photos": [ph],
                            "home": [hm], "whatsapp": [wa]})
        self.assertTrue(all(e["opens_read_only"] for e in report))
        counts = {e["app"]: e["counts"] for e in report}
        self.assertEqual(counts["contacts"], {"contacts": 3, "phone_numbers": 2, "emails": 2})
        self.assertEqual(counts["messages"], {"messages": 6, "chats": 3, "handles": 3})
        self.assertEqual(counts["calendar"], {"calendars": 2, "events": 3})
        self.assertEqual(counts["reminders"], {"reminders": 3, "open": 2, "lists": 2})
        self.assertEqual(counts["notes"], {"notes": 5, "recently_deleted": 1, "locked": 1, "folders": 2})
        self.assertEqual(counts["home"]["accessories"], 4)
        blob = json.dumps(report) + cc.render_status(report)
        for secret in ("Alex", "Example", "museum", "milk", "7946", "Packing", "batteries", "Māori", "Locked thing", "Test House", "SN-TEST"):
            self.assertNotIn(secret, blob)

    def test_missing_and_unreadable_stores_are_reported_not_raised(self):
        junk = self.path("junk.sqlite")
        with open(junk, "wb") as fh:
            fh.write(b"this is not a database at all, just text" * 10)
        report = cc.status({"contacts": [self.path("nope.abcddb")], "messages": [junk], "photos": [self.path("nope.sqlite")]})
        by = {e["app"]: e for e in report}
        self.assertFalse(by["contacts"]["opens_read_only"])
        self.assertFalse(by["messages"]["opens_read_only"])
        self.assertIn("error", by["messages"])


class Cli(TmpCase):
    def run_cli(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stderr(err):
            rc = cc.main(list(argv), out=out)
        return rc, out.getvalue(), err.getvalue()

    def test_no_filter_exits_2_for_every_search(self):
        for app, db in (("contacts", "c"), ("messages", "m"), ("calendar", "cal"), ("reminders", "r"), ("notes", "n")):
            p = self.path(db)
            {"c": make_contacts, "m": make_messages, "cal": make_calendar, "r": make_reminders, "n": make_notes}[db](p)
            rc, out, err = self.run_cli(app, "--db", p)
            self.assertEqual(rc, 2, app)
            self.assertEqual(out, "")
            self.assertIn("at least one", err)

    def test_contacts_text_and_json(self):
        p = self.path("c")
        make_contacts(p)
        rc, out, _ = self.run_cli("contacts", "--db", p, "--name", "alex")
        self.assertEqual(rc, 0)
        self.assertIn("Alex Example", out)
        self.assertIn("[Mobile]", out)
        rc, out, _ = self.run_cli("contacts", "--db", p, "--name", "alex", "--json")
        self.assertEqual(json.loads(out)["rows"][0]["name"], "Alex Example")

    def test_messages_cli_with_contacts_override(self):
        m, c = self.path("m"), self.path("c")
        make_messages(m); make_contacts(c)
        rc, out, _ = self.run_cli("messages", "--db", m, "--contacts-db", c, "--person", "alex", "--text", "museum")
        self.assertEqual(rc, 0)
        self.assertIn("Alex Example", out)
        self.assertIn("meet at the museum", out)

    def test_notes_cli_snippet_json_and_full(self):
        n = self.path("n")
        make_notes(n)
        rc, out, err = self.run_cli("notes", "--db", n, "--text", "batteries")
        self.assertEqual(rc, 0)
        self.assertIn("1 locked note(s) cannot be searched", err)
        self.assertIn("Packing checklist", out)
        self.assertIn("(Work)", out)
        self.assertIn("spare batteries", out)
        self.assertNotIn("NEEDLE-ONE", out)  # a snippet, not the note
        rc, out, _ = self.run_cli("notes", "--db", n, "--since", "2026-06-01", "--until", "2026-06-02", "--json")
        rows = json.loads(out)["rows"]
        self.assertEqual([r["title"] for r in rows], ["Locked thing", "Kōrero notes"])
        self.assertTrue(rows[0]["locked"])
        rc, out, _ = self.run_cli("notes", "--db", n, "--text", "batteries", "--full")
        self.assertEqual(rc, 0)
        self.assertIn("NEEDLE-ONE", out)
        rc, out, _ = self.run_cli("notes", "--db", n, "--since", "2000-01-01")
        self.assertIn("[locked]", out)
        self.assertIn("[body not decoded]", out)
        self.assertNotIn("[deleted]", out)
        rc, out, _ = self.run_cli("notes", "--db", n, "--title", "binned", "--include-deleted")
        self.assertIn("[deleted]", out)

    def test_notes_full_with_many_matches_exits_2(self):
        n = self.path("n")
        make_notes(n)
        rc, out, err = self.run_cli("notes", "--db", n, "--since", "2000-01-01", "--full")
        self.assertEqual((rc, out), (2, ""))
        self.assertIn("matched", err)

    def test_bad_date_and_bad_limit_exit_2(self):
        cal = self.path("cal")
        make_calendar(cal)
        self.assertEqual(self.run_cli("calendar", "--db", cal, "--since", "yesterday")[0], 2)
        self.assertEqual(self.run_cli("calendar", "--db", cal, "--text", "x", "--limit", "0")[0], 2)

    def test_unreadable_store_exits_1(self):
        junk = self.path("junk")
        with open(junk, "wb") as fh:
            fh.write(b"not sqlite" * 50)
        rc, _, err = self.run_cli("calendar", "--db", junk, "--text", "x")
        self.assertEqual(rc, 1)
        self.assertIn("cannot read store", err)

    def test_no_matches_message(self):
        r = self.path("r")
        make_reminders(r)
        rc, out, _ = self.run_cli("reminders", "--db", r, "--text", "zzz")
        self.assertEqual((rc, out.strip()), (0, "(no matches)"))

    def test_text_output_for_calendar_and_reminders(self):
        cal, r = self.path("cal"), self.path("r")
        make_calendar(cal); make_reminders(r)
        rc, out, _ = self.run_cli("calendar", "--db", cal, "--since", "2026-05-09", "--until", "2026-05-19", "--text", "review")
        self.assertIn("Review meeting", out)
        self.assertIn("@ Test Venue", out)
        rc, out, _ = self.run_cli("reminders", "--db", r, "--open-only")
        self.assertIn("[ ] Book the dentist  (Errands)  !", out)

    def test_photos_cli_text_json_and_negative_near(self):
        db = make_photos(self.dir)
        rc, out, _ = self.run_cli("photos", "--db", db, "--text", "serial")
        self.assertEqual(rc, 0)
        self.assertIn("IMG_0001.HEIC  " + PH_A1, out)
        self.assertIn("original: on disk", out)
        self.assertNotIn("gps:", out)
        rc, out, _ = self.run_cli("photos", "--db", db, "--text", "serial", "--gps")
        self.assertIn("gps:      -10.0, 20.0", out)
        rc, out, _ = self.run_cli("photos", "--db", db, "--uuid", PH_B2)
        self.assertIn("original: not on disk", out)
        self.assertIn("[derivative]", out)
        rc, out, _ = self.run_cli("photos", "--db", db, "--uuid", PH_D4)
        self.assertIn("(no file on disk)", out)
        rc, out, _ = self.run_cli("photos", "--db", db, "--near", "-10.0,20.0,1", "--json")   # a leading minus must not be read as a flag
        rows = json.loads(out)["rows"]
        self.assertEqual([r["uuid"] for r in rows], [PH_A1])
        self.assertEqual(rows[0]["distance_km"], 0.0)
        rc, out, _ = self.run_cli("photos", "--db", db, "--text", "zzz")
        self.assertEqual(out.strip(), "(no matches)")

    def test_photos_cli_errors(self):
        db = make_photos(self.dir)
        rc, out, err = self.run_cli("photos", "--db", db)
        self.assertEqual((rc, out), (2, ""))
        self.assertIn("at least one", err)
        rc, _, err = self.run_cli("photos", "--db", db, "--near", "nowhere")
        self.assertEqual(rc, 2)
        os.remove(os.path.join(os.path.dirname(db), "search", "psi.sqlite"))
        rc, _, err = self.run_cli("photos", "--db", db, "--text", "serial")
        self.assertEqual(rc, 1)
        self.assertIn("cannot read store", err)

    def test_home_cli_needs_exactly_one_mode(self):
        db = self.path("core.sqlite")
        make_home(db)
        rc, out, err = self.run_cli("home", "--db", db)
        self.assertEqual((rc, out), (2, ""))
        self.assertIn("at least one", err)
        rc, out, err = self.run_cli("home", "--db", db, "--rooms", "--zones")
        self.assertEqual((rc, out), (2, ""))
        self.assertIn("exactly one", err)

    def test_home_cli_text_and_json(self):
        db = self.path("core.sqlite")
        make_home(db)
        rc, out, _ = self.run_cli("home", "--db", db, "--homes")
        self.assertIn("Test House  rooms=4 zones=2 accessories=3 scenes=2 automations=2", out)
        self.assertIn("Sample Cabin [shared]", out)
        rc, out, _ = self.run_cli("home", "--db", db, "--accessories", "--room", "hall")
        self.assertIn("Test Lamp  (Hall)  Acme Fixture L-1  Lightbulb", out)
        self.assertIn("serial: SN-TEST-0001", out)
        self.assertIn("services: AccessoryInformation, Lightbulb", out)
        rc, out, _ = self.run_cli("home", "--db", db, "--accessories", "--home", "cabin")
        self.assertIn("InputSource x2", out)
        rc, out, _ = self.run_cli("home", "--db", db, "--accessories", "--text", "sensor", "--json")
        rows = json.loads(out)["rows"]
        self.assertEqual([r["name"] for r in rows], ["Bridged Sensor"])
        self.assertEqual(rows[0]["bridged_by"], "Hub Bridge")
        rc, out, _ = self.run_cli("home", "--db", db, "--rooms", "--room", "hall")
        self.assertIn("Hall  (Test House)  accessories=1  zones: Downstairs", out)
        rc, out, _ = self.run_cli("home", "--db", db, "--zones")
        self.assertIn("Downstairs  (Test House)  rooms: Hall, Lounge", out)
        rc, out, _ = self.run_cli("home", "--db", db, "--scenes")
        self.assertIn("Movie Night  [UserDefined]  (Test House)  automations: Nightly", out)
        self.assertNotIn("Hidden Auto Scene", out)
        rc, out, _ = self.run_cli("home", "--db", db, "--automations")
        self.assertIn("Porch at dusk  [Event, on]", out)
        self.assertIn("Nightly  [Timer, off]", out)
        rc, out, _ = self.run_cli("home", "--db", db, "--rooms", "--text", "zzz")
        self.assertEqual(out.strip(), "(no matches)")
        rc, out, _ = self.run_cli("home", "--db", db, "--scenes", "--limit", "1", "--json")
        self.assertEqual(len(json.loads(out)["rows"]), 1)

    def test_home_cli_warns_about_an_unread_write_ahead_log(self):
        db = self.path("core.sqlite")
        make_home(db)
        rc, _, err = self.run_cli("home", "--db", db, "--homes")
        self.assertEqual((rc, err), (0, ""))
        with open(db + "-wal", "wb") as fh:
            fh.write(b"x" * 4096)
        rc, out, err = self.run_cli("home", "--db", db, "--homes")
        self.assertEqual(rc, 0)
        self.assertIn("write-ahead log", err)
        self.assertIn("4 KB", err)
        self.assertNotIn("write-ahead", out)    # stdout stays clean for --json callers

    def test_home_cli_unreadable_store_exits_1(self):
        junk = self.path("junk")
        with open(junk, "wb") as fh:
            fh.write(b"not sqlite" * 50)
        rc, _, err = self.run_cli("home", "--db", junk, "--homes")
        self.assertEqual(rc, 1)
        self.assertIn("cannot read store", err)

    def test_status_cli_runs_against_defaults_without_crashing(self):
        # Hermetic: point the default globs at an empty dir so no real store is touched.
        saved = dict(cc.DEFAULT_PATTERNS)
        cc.DEFAULT_PATTERNS.update({k: [os.path.join(self.dir, "none-*")] for k in saved})
        try:
            rc, out, _ = self.run_cli("status")
        finally:
            cc.DEFAULT_PATTERNS.update(saved)
        self.assertEqual(rc, 1)
        self.assertIn("CANNOT OPEN", out)


class ReadOnlyPragma(TmpCase):
    def test_open_ro_sets_query_only(self):
        p = self.path("c.sqlite")
        make_contacts(p)
        con = cc.open_ro(p)
        try:
            self.assertEqual(con.execute("PRAGMA query_only").fetchone()[0], 1)
        finally:
            con.close()


class AsAProcess(TmpCase):
    """Run the script itself, with HOME pointed at an empty temp dir so that no
    real store on the machine running the tests can be found, let alone read."""

    def run_script(self, *argv):
        env = dict(os.environ, HOME=self.dir)
        done = subprocess.run([sys.executable, SCRIPT, *argv], capture_output=True, text=True, env=env, timeout=60)
        return done.returncode, done.stdout, done.stderr

    def test_it_is_executable_with_a_python_shebang(self):
        self.assertTrue(os.access(SCRIPT, os.X_OK))
        with open(SCRIPT, "rb") as fh:
            self.assertEqual(fh.readline().strip(), b"#!/usr/bin/env python3")

    def test_status_with_no_stores_reports_each_missing_and_exits_1(self):
        rc, out, _ = self.run_script("status")
        self.assertEqual(rc, 1)
        self.assertEqual(out.count("CANNOT OPEN (store not found)"), 8)

    def test_search_with_no_filter_exits_2_and_prints_nothing(self):
        db = self.path("Data-A.sqlite")
        make_reminders(db)
        rc, out, err = self.run_script("reminders", "--db", db)
        self.assertEqual((rc, out), (2, ""))
        self.assertIn("ccapple: reminders needs at least one of", err)

    def test_no_filter_is_exit_2_naming_the_filter_even_with_no_store(self):
        """The filter is checked before any store is looked for: under an empty
        HOME, every search subcommand given no filter exits 2 and says which
        filter is missing, never that a store is."""
        wanted = {
            "contacts": "--name, --phone, --email, --org",
            "messages": "--person, --since, --until, --text",
            "calendar": "--since, --until, --calendar, --text",
            "reminders": "--list, --text, --open-only",
            "notes": "--title, --text, --folder, --since, --until, --id",
            "photos": "--text, --since, --until, --near, --album, --uuid",
            "home": "exactly one of --homes, --rooms, --zones, --accessories, --scenes, --automations",
            "whatsapp": "--chat, --since, --until, --text",
        }
        for cmd, flags in wanted.items():
            with self.subTest(cmd=cmd):
                rc, out, err = self.run_script(cmd)
                self.assertEqual((rc, out), (2, ""))
                self.assertIn("ccapple: %s needs " % cmd, err)
                self.assertIn(flags, err)
                self.assertNotIn("cannot read store", err)
                self.assertNotIn("Traceback", err)

    def test_a_filter_with_no_store_is_still_exit_1(self):
        for cmd, flag in (("messages", "--text"), ("notes", "--text"), ("photos", "--text"), ("home", "--rooms")):
            with self.subTest(cmd=cmd):
                rc, out, err = self.run_script(cmd, flag, *(["x"] if cmd != "home" else []))
                self.assertEqual((rc, out), (1, ""))
                self.assertIn("cannot read store", err)

    def test_missing_store_is_exit_1_not_a_traceback(self):
        rc, out, err = self.run_script("calendar", "--text", "x")
        self.assertEqual((rc, out), (1, ""))
        self.assertIn("ccapple: cannot read store", err)
        self.assertNotIn("Traceback", err)


class HelpAndManual(unittest.TestCase):
    """REPO-STANDARD: `--help` is the digest, the man page the superset. Every
    flag any `--help` prints must appear in the page."""

    SUBCOMMANDS = ("status", "contacts", "messages", "calendar", "reminders", "notes", "photos", "home", "whatsapp")

    def help_text(self, *argv):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            with self.assertRaises(SystemExit) as cm:
                cc.build_parser().parse_args(list(argv) + ["--help"])
        self.assertEqual(cm.exception.code, 0)
        return out.getvalue()

    def test_top_level_help_points_at_the_manual_and_lists_every_subcommand(self):
        text = self.help_text()
        self.assertIn("man ccapple", text)
        for sub in self.SUBCOMMANDS:
            self.assertIn(sub, text)

    def test_the_man_page_exists_and_covers_every_flag_help_prints(self):
        with open(MANPAGE, encoding="utf-8") as fh:
            page = fh.read().replace("\\-", "-")  # roff writes a literal hyphen as \-
        flags = set()
        for sub in self.SUBCOMMANDS:
            flags.update(re.findall(r"--[a-z][a-z-]*", self.help_text(sub)))
        self.assertIn("--include-deleted", flags)  # the harvest worked
        missing = sorted(f for f in flags if f not in page)
        self.assertEqual(missing, [], "flags in --help but absent from man/ccapple.1")

    def test_the_man_page_has_a_section_for_every_subcommand(self):
        with open(MANPAGE, encoding="utf-8") as fh:
            page = fh.read()
        for sub in self.SUBCOMMANDS:
            self.assertIn("\n.SS " + sub + "\n", page, sub)


# ------------------------------------------------ the port: cold-pass code fixes ---------
# Each class below pins one code-class finding of a cold pass on the reader this
# instrument was ported from (F1-F9, F17, F18). Fixtures are synthetic, like everything above.

class _Cli(TmpCase):
    """CLI harness for the findings below. HERMETIC: every default store glob is pointed at an
    empty temp dir, so no test here can open a real Apple store by forgetting a --db."""

    def setUp(self):
        super().setUp()
        saved = {k: list(v) for k, v in cc.DEFAULT_PATTERNS.items()}
        self.addCleanup(lambda: cc.DEFAULT_PATTERNS.update(saved))
        cc.DEFAULT_PATTERNS.update({k: [os.path.join(self.dir, "no-such-store-*")] for k in saved})

    def run_cli(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stderr(err):
            rc = cc.main(list(argv), out=out)
        return rc, out.getvalue(), err.getvalue()


class WalIsSurfacedOnEveryStore(_Cli):
    """F1 (MAJOR): only Home used to report the write-ahead log; the other six stores
    silently hid the newest rows. A real WAL-mode probe plus one CLI check per subcommand."""

    def test_real_wal_only_row_is_missing_and_the_cli_says_so(self):
        src = self.path("src.db")
        con = sqlite3.connect(src)
        con.execute("PRAGMA journal_mode=WAL")
        con.execute("PRAGMA wal_autocheckpoint=0")
        con.executescript(
            "CREATE TABLE handle (ROWID INTEGER PRIMARY KEY, id TEXT);"
            "CREATE TABLE chat (ROWID INTEGER PRIMARY KEY, display_name TEXT, chat_identifier TEXT);"
            "CREATE TABLE chat_handle_join (chat_id INTEGER, handle_id INTEGER);"
            "CREATE TABLE chat_message_join (chat_id INTEGER, message_id INTEGER, message_date INTEGER);"
            "CREATE TABLE message (ROWID INTEGER PRIMARY KEY, date INTEGER, text TEXT, attributedBody BLOB, "
            "is_from_me INTEGER, handle_id INTEGER, service TEXT, cache_has_attachments INTEGER);"
            "INSERT INTO message VALUES (1, 800000000000000000, 'checkpointed row', NULL, 0, NULL, 'iMessage', 0);")
        con.commit()
        con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        con.execute("INSERT INTO message VALUES (2, 800000001000000000, 'wal only row', NULL, 0, NULL, 'iMessage', 0)")
        con.commit()
        db = self.path("chat.db")
        for suffix in ("", "-wal"):  # copied while the writer is still open: the WAL holds row 2 alone
            with open(src + suffix, "rb") as a, open(db + suffix, "wb") as b:
                b.write(a.read())
        con.close()
        self.assertGreater(os.path.getsize(db + "-wal"), 0)
        rc, out, err = self.run_cli("messages", "--db", db, "--since", "2000-01-01")
        self.assertEqual(rc, 0)
        self.assertIn("checkpointed row", out)
        self.assertNotIn("wal only row", out)  # the blind spot is real...
        self.assertIn("write-ahead log", err)  # ...and now it is not silent
        self.assertIn(os.path.abspath(db), err)
        rc, out, _ = self.run_cli("messages", "--db", db, "--since", "2000-01-01", "--json")
        self.assertEqual(list(json.loads(out)["wal_pending_kb"]), [os.path.abspath(db)])

    def stores(self):
        c, m, cal, r, n, hm = (self.path(x) for x in ("c.abcddb", "chat.db", "Calendar.sqlitedb", "Data-A.sqlite", "NoteStore.sqlite", "core.sqlite"))
        make_contacts(c); make_messages(m); make_calendar(cal); make_reminders(r); make_notes(n); make_home(hm)
        ph = make_photos(self.dir)
        return [
            ("contacts", c, ["--name", "alex"]), ("messages", m, ["--since", "2000-01-01", "--contacts-db", c]),
            ("calendar", cal, ["--since", "2026-05-01", "--until", "2026-05-31"]), ("reminders", r, ["--open-only"]),
            ("notes", n, ["--since", "2000-01-01"]), ("photos", ph, ["--since", "2000-01-01"]), ("home", hm, ["--homes"]),
        ]

    def test_every_subcommand_reports_a_pending_wal_in_stderr_and_json(self):
        for app, db, flt in reversed(self.stores()):  # messages reads the contacts store too: its log comes after
            with self.subTest(app=app):
                rc, out, err = self.run_cli(app, "--db", db, *flt)
                self.assertEqual((rc, err), (0, ""), "no WAL, no notice")
                self.assertEqual(json.loads(self.run_cli(app, "--db", db, *flt, "--json")[1])["wal_pending_kb"], {})
                with open(db + "-wal", "wb") as fh:
                    fh.write(b"x" * 2048)
                rc, out, err = self.run_cli(app, "--db", db, *flt)
                self.assertEqual(rc, 0)
                self.assertIn("write-ahead log", err)
                self.assertIn("2 KB", err)
                self.assertNotIn("write-ahead", out)  # stdout stays clean
                got = json.loads(self.run_cli(app, "--db", db, *flt, "--json")[1])
                self.assertEqual(got["wal_pending_kb"], {os.path.abspath(db): 2})

    def test_a_contacts_store_opened_for_messages_is_reported_too(self):
        m, c = self.path("chat.db"), self.path("book.abcddb")
        make_messages(m); make_contacts(c)
        with open(c + "-wal", "wb") as fh:
            fh.write(b"x" * 100)
        rc, _, err = self.run_cli("messages", "--db", m, "--contacts-db", c, "--since", "2000-01-01")
        self.assertIn("book.abcddb", err)
        self.assertIn("1 KB", err)  # rounded up, never "0 KB"

    def test_photos_text_search_also_reports_the_search_index_wal(self):
        db = make_photos(self.dir)
        with open(os.path.join(os.path.dirname(db), "search", "psi.sqlite-wal"), "wb") as fh:
            fh.write(b"x" * 1024)
        rc, _, err = self.run_cli("photos", "--db", db, "--text", "serial")
        self.assertIn("psi.sqlite", err)

    def test_status_carries_the_wal_size_per_store(self):
        m = self.path("chat.db")
        make_messages(m)
        entry = [e for e in cc.status({"messages": [m]}) if e["app"] == "messages"][0]
        self.assertEqual(entry["wal_pending_kb"], 0)
        with open(m + "-wal", "wb") as fh:
            fh.write(b"x" * 3000)
        entry = [e for e in cc.status({"messages": [m]}) if e["app"] == "messages"][0]
        self.assertEqual(entry["wal_pending_kb"], 3)
        self.assertIn("write-ahead log: 3 KB", cc.render_status([entry]))


class WalIsReadFromACopy(_Cli):
    """--wal (210/810 fix 3): the newest rows, from a copy that does not outlive the search."""

    def setUp(self):
        super().setUp()
        self.temp = self.path("temp"); os.mkdir(self.temp)
        patch = unittest.mock.patch.object(cc.tempfile, "tempdir", self.temp)
        patch.start(); self.addCleanup(patch.stop)

    def store_with_log(self, make, name, sql):
        """The store `make` builds, with the row `sql` adds held in its -wal alone."""
        src, db = self.path("src-" + name), self.path(name)
        make(src)
        con = sqlite3.connect(src)
        con.execute("PRAGMA journal_mode=WAL"); con.execute("PRAGMA wal_autocheckpoint=0")
        con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        con.execute(sql); con.commit()
        for suffix in ("", "-wal"):
            shutil.copyfile(src + suffix, db + suffix)
        con.close()
        return db

    def contacts(self):
        return self.store_with_log(make_contacts, "c.abcddb", "UPDATE ZABCDRECORD SET ZLASTNAME='Walonly' WHERE Z_PK=1")

    def test_the_row_only_in_the_log_is_found_and_the_store_is_untouched(self):
        db = self.contacts()
        def held():
            return [pathlib.Path(db + x).read_bytes() for x in ("", "-wal")]
        before = held()
        self.assertNotIn("Walonly", self.run_cli("contacts", "--db", db, "--name", "walonly")[1])
        rc, out, err = self.run_cli("contacts", "--db", db, "--name", "walonly", "--wal")
        self.assertEqual(rc, 0, err)
        self.assertIn("Walonly", out)
        self.assertIn("from a temporary copy", err)
        self.assertNotIn("may be missing", err)
        self.assertEqual(held(), before)
        self.assertFalse(os.path.exists(db + "-shm"))
        self.assertEqual(os.listdir(self.temp), [], "the copy went with the search")
        got = json.loads(self.run_cli("contacts", "--db", db, "--name", "walonly", "--wal", "--json")[1])
        self.assertEqual((got["wal_pending_kb"], list(got["wal_read_kb"])), ({}, [os.path.abspath(db)]))

    def test_a_store_with_no_log_is_read_in_place(self):
        db = self.path("c.abcddb"); make_contacts(db)
        with unittest.mock.patch.object(cc.shutil, "copyfile", side_effect=AssertionError("copied")):
            rc, out, err = self.run_cli("contacts", "--db", db, "--name", "alex", "--wal")
        self.assertEqual((rc, err), (0, ""))

    def test_photos_still_finds_its_files_beside_the_real_store(self):
        db = make_photos(self.dir)
        plain = json.loads(self.run_cli("photos", "--db", db, "--since", "2000-01-01", "--json")[1])["rows"]
        con = sqlite3.connect(db); con.execute("PRAGMA journal_mode=WAL"); con.close()
        with open(db + "-wal", "wb") as fh:
            fh.write(b"x" * 64)
        rc, out, err = self.run_cli("photos", "--db", db, "--since", "2000-01-01", "--json", "--wal")
        self.assertEqual(rc, 0, err)
        self.assertEqual(json.loads(out)["rows"], plain)
        self.assertTrue(any(v for r in plain for k, v in r.items() if "original" in k))

    def test_a_store_that_keeps_changing_is_refused_and_leaves_nothing(self):
        db, real = self.contacts(), shutil.copyfile

        def busy(src, dst):
            real(src, dst)
            os.utime(db, ns=(1, busy.n)); busy.n += 1
        busy.n = 1
        with unittest.mock.patch.object(cc.shutil, "copyfile", busy):
            rc, out, err = self.run_cli("contacts", "--db", db, "--name", "walonly", "--wal")
        self.assertEqual((rc, out), (1, ""))
        self.assertIn("changed each time it was copied", err)
        self.assertEqual(os.listdir(self.temp), [])

    def test_too_little_room_is_refused_before_copying(self):
        db = self.contacts()
        with unittest.mock.patch.object(cc.shutil, "disk_usage", return_value=unittest.mock.Mock(free=10)):
            rc, _, err = self.run_cli("contacts", "--db", db, "--name", "walonly", "--wal")
        self.assertEqual(rc, 1); self.assertIn("free to copy", err)

    def test_the_folder_is_private_and_goes_when_the_search_is_ended_by_a_signal(self):
        db, seen = self.contacts(), {}

        def ended(*_a, **_k):
            d = cc._WAL.dir
            cc.open_ro(db).close()
            seen["mode"], seen["files"] = os.stat(d).st_mode & 0o777, len(os.listdir(d))
            os.kill(os.getpid(), signal.SIGTERM)
            time.sleep(5)
        with unittest.mock.patch.object(cc, "search_contacts", ended), self.assertRaises(SystemExit) as got:
            self.run_cli("contacts", "--db", db, "--name", "walonly", "--wal")
        self.assertEqual(got.exception.code, 128 + signal.SIGTERM)
        self.assertEqual(seen["mode"], 0o700); self.assertGreater(seen["files"], 0)
        self.assertEqual(os.listdir(self.temp), [])
        self.assertIsNone(cc._WAL)

    def test_a_killed_searchs_copy_is_cleared_by_the_next_and_a_live_ones_is_not(self):
        gone = subprocess.Popen([sys.executable, "-c", "pass"]); gone.wait()
        names = ["ccapple-wal-%d-x" % gone.pid, "ccapple-wal-%d-y" % os.getppid(), "other-1-z"]
        for n in names:
            os.mkdir(os.path.join(self.temp, n))
        self.run_cli("contacts", "--db", self.contacts(), "--name", "alex", "--wal")
        self.assertEqual(sorted(os.listdir(self.temp)), sorted(names[1:]))


class FilterOnRawText(TmpCase):
    """F2: --text must see past the 400-character display clip."""

    def test_calendar_and_reminders_find_a_needle_past_the_clip(self):
        cal, r = self.path("cal"), self.path("r")
        make_calendar(cal); make_reminders(r)
        long_note = "x" * 450 + " needle451"
        build(cal, [("INSERT INTO CalendarItem VALUES (10,'Long one',?,NULL,?,?,0,1,0,2)",
                     (long_note, apple(datetime(2026, 5, 20, 1, tzinfo=timezone.utc)), apple(datetime(2026, 5, 20, 2, tzinfo=timezone.utc))))])
        build(r, [("INSERT INTO ZREMCDREMINDER VALUES (20,'Long reminder',?,0,NULL,NULL,0,0,0,1,0)", (long_note,))])
        got = cc.search_calendar(cal, since="2026-05-01", until="2026-05-31", text="needle451")
        self.assertEqual([e["title"] for e in got], ["Long one"])
        self.assertLessEqual(len(got[0]["notes"]), cc.TEXT_WIDTH)  # still clipped for display
        self.assertNotIn("needle451", got[0]["notes"])
        got = cc.search_reminders([r], text="needle451")
        self.assertEqual([x["title"] for x in got], ["Long reminder"])
        self.assertNotIn("_raw_notes", got[0])


class AllDayEventsAreDates(TmpCase):
    """F3: an all-day event sits at UTC midnight; --since/--until are local dates."""

    def setUp(self):
        super().setUp()
        self._tz = os.environ.get("TZ")
        self.addCleanup(self._restore_tz)
        self.cal = self.path("cal")
        make_calendar(self.cal)
        day = lambda y, m, d: apple(datetime(y, m, d, tzinfo=timezone.utc))
        build(self.cal, [
            ("INSERT INTO CalendarItem VALUES (11,'One day exclusive end',NULL,NULL,?,?,1,1,0,2)", (day(2026, 11, 1), day(2026, 11, 2))),
            ("INSERT INTO CalendarItem VALUES (12,'Three days exclusive end',NULL,NULL,?,?,1,1,0,2)", (day(2026, 11, 10), day(2026, 11, 13))),
        ])

    def _restore_tz(self):
        if self._tz is None:
            os.environ.pop("TZ", None)
        else:
            os.environ["TZ"] = self._tz
        import time
        time.tzset()

    def titles(self, tz, since, until):
        import time
        os.environ["TZ"] = tz
        time.tzset()
        return sorted(e["title"] for e in cc.search_calendar(self.cal, since=since, until=until))

    def test_east_of_utc_day_before_is_not_returned_for_the_next_local_day(self):
        self.assertNotIn("One day exclusive end", self.titles("Pacific/Auckland", "2026-11-02", "2026-11-02"))
        self.assertIn("One day exclusive end", self.titles("Pacific/Auckland", "2026-11-01", "2026-11-01"))
        self.assertIn("Fixture day off", self.titles("Pacific/Auckland", "2026-05-12", "2026-05-12"))
        self.assertNotIn("Fixture day off", self.titles("Pacific/Auckland", "2026-05-13", "2026-05-13"))
        self.assertNotIn("Fixture day off", self.titles("Pacific/Auckland", "2026-05-11", "2026-05-11"))

    def test_west_of_utc_the_same_dates_hold(self):
        self.assertIn("One day exclusive end", self.titles("Pacific/Honolulu", "2026-11-01", "2026-11-01"))
        self.assertNotIn("One day exclusive end", self.titles("Pacific/Honolulu", "2026-10-31", "2026-10-31"))
        self.assertNotIn("One day exclusive end", self.titles("Pacific/Honolulu", "2026-11-02", "2026-11-02"))

    def test_a_multi_day_event_spans_its_dates_and_shows_them(self):
        for tz in ("Pacific/Auckland", "Pacific/Honolulu"):
            self.assertIn("Three days exclusive end", self.titles(tz, "2026-11-12", "2026-11-12"))
            self.assertNotIn("Three days exclusive end", self.titles(tz, "2026-11-13", "2026-11-13"))
        got = [e for e in cc.search_calendar(self.cal, since="2026-11-10", until="2026-11-12") if e["all_day"]][0]
        self.assertEqual((got["start"], got["end"]), ("2026-11-10", "2026-11-12"))

    def test_timed_events_are_still_instants(self):
        import time
        os.environ["TZ"] = "Pacific/Auckland"
        time.tzset()
        got = cc.search_calendar(self.cal, since="2026-05-10", until="2026-05-10", text="review meeting")
        self.assertEqual([e["title"] for e in got], ["Review meeting"])


class TruncationIsMarked(_Cli):
    """F5: a result cut at --limit says so in stderr and in JSON."""

    def test_reminders_cut_and_exact(self):
        r = self.path("r")
        make_reminders(r)  # 2 open reminders
        rc, out, err = self.run_cli("reminders", "--db", r, "--open-only", "--limit", "1", "--json")
        got = json.loads(out)
        self.assertTrue(got["truncated"])
        self.assertEqual(len(got["rows"]), 1)
        self.assertIn("cut at --limit", err)
        rc, out, err = self.run_cli("reminders", "--db", r, "--open-only", "--limit", "2", "--json")
        got = json.loads(out)
        self.assertEqual((got["truncated"], len(got["rows"]), err), (False, 2, ""))

    def test_messages_keep_the_newest_n_when_cut(self):
        m = self.path("m")
        make_messages(m)
        want = cc.search_messages(m, (), since="2000-01-01", limit=2)
        rc, out, err = self.run_cli("messages", "--db", m, "--since", "2000-01-01", "--limit", "2", "--json")
        got = json.loads(out)
        self.assertTrue(got["truncated"])
        self.assertEqual([x["id"] for x in got["rows"]], [x["id"] for x in want])
        self.assertIn("cut at --limit", err)

    def test_text_output_cut_marker_and_calendar_order(self):
        cal = self.path("cal")
        make_calendar(cal)
        rc, out, err = self.run_cli("calendar", "--db", cal, "--since", "2026-05-09", "--until", "2026-05-19", "--limit", "2")
        self.assertIn("cut at --limit", err)
        want = cc.search_calendar(cal, since="2026-05-09", until="2026-05-19", limit=2)
        rc, out, _ = self.run_cli("calendar", "--db", cal, "--since", "2026-05-09", "--until", "2026-05-19", "--limit", "2", "--json")
        self.assertEqual([e["id"] for e in json.loads(out)["rows"]], [e["id"] for e in want])

    def test_every_other_search_marks_a_cut(self):
        c, n, hm = self.path("c"), self.path("n"), self.path("core.sqlite")
        make_contacts(c); make_notes(n); make_home(hm)
        ph = make_photos(self.dir)
        for app, db, flt in (("contacts", c, ["--name", "e"]), ("notes", n, ["--since", "2000-01-01"]),
                             ("photos", ph, ["--since", "2000-01-01"]), ("home", hm, ["--accessories"])):
            with self.subTest(app=app):
                rc, out, err = self.run_cli(app, "--db", db, *flt, "--limit", "1", "--json")
                got = json.loads(out)
                self.assertEqual((rc, len(got["rows"]), got["truncated"]), (0, 1, True))
                self.assertIn("cut at --limit", err)


class CraftedStoreIsHandledNotCrashed(_Cli):
    """F6: a join-table column name read from the store went back into SQL unquoted."""

    def test_a_column_named_with_a_quote_and_a_second_statement_is_inert(self):
        db = self.path("core.sqlite")
        make_home(db)
        con = sqlite3.connect(db)
        con.execute('ALTER TABLE Z_11ZONES_ RENAME COLUMN Z_11ROOMS_ TO "Z_11ROOMS_""; SELECT 1 --"')
        con.commit(); con.close()
        rows = {r["name"]: r for r in cc.search_home(db, "zones")}
        self.assertEqual(rows["Downstairs"]["rooms"], ["Hall", "Lounge"])  # quoted properly, it reads fine
        rc, out, err = self.run_cli("home", "--db", db, "--zones")
        self.assertEqual((rc, err), (0, ""))

    def test_a_sqlite_warning_is_a_store_error_not_a_traceback(self):
        from unittest import mock
        db = self.path("cal")
        make_calendar(db)
        with mock.patch.object(cc, "search_calendar", side_effect=sqlite3.Warning("You can only execute one statement at a time.")):
            rc, out, err = self.run_cli("calendar", "--db", db, "--text", "x")
        self.assertEqual((rc, out), (1, ""))
        self.assertIn("cannot read store", err)


class NoteFoldIsBounded(unittest.TestCase):
    """F7: the Python fold loop ran over up to 64 MiB. The cap is a few MiB now and each
    distinct character is folded once."""

    def test_cap_is_small(self):
        self.assertLessEqual(cc.MAX_NOTE_BYTES, 8 * 1024 * 1024)

    def test_each_distinct_character_is_folded_once(self):
        calls = []
        real = cc.fold
        cc.fold = lambda t: (calls.append(t), real(t))[1]
        try:
            hit = cc._find_folded("abc ā " * 4000 + "NEEDLE", "needle")
        finally:
            cc.fold = real
        self.assertEqual(hit, (len("abc ā " * 4000), len("abc ā " * 4000) + 6))
        self.assertEqual(len(calls), len(set(calls)))  # never twice for one character...
        self.assertLess(len(calls), 20)  # ...and never one call per character (24,006 of them)

    def test_over_the_cap_is_refused_as_not_decoded(self):
        blob = note_blob("y" * (cc.MAX_NOTE_BYTES + 10))
        self.assertIsNone(cc.decode_note_body(blob))


class WrongStoreIsAnErrorNotNoMatches(_Cli):
    """F8: a --db that is not that store used to read as '(no matches)', exit 0."""

    def test_contacts_and_reminders_pointed_at_the_wrong_store_exit_1(self):
        c, r = self.path("c"), self.path("r")
        make_contacts(c); make_reminders(r)
        rc, out, err = self.run_cli("contacts", "--db", r, "--name", "alex")
        self.assertEqual((rc, out), (1, ""))
        self.assertIn("not a Contacts store", err)
        rc, out, err = self.run_cli("reminders", "--db", c, "--text", "milk")
        self.assertEqual((rc, out), (1, ""))
        self.assertIn("not a Reminders store", err)
        self.assertEqual(self.run_cli("contacts", "--db", c, "--name", "alex")[0], 0)  # the right store still works

    def test_one_real_store_among_several_overrides_is_enough(self):
        r, empty = self.path("r"), self.path("empty")
        make_reminders(r); build(empty, ["CREATE TABLE other (x)"])
        self.assertEqual(self.run_cli("reminders", "--db", empty, "--db", r, "--text", "milk")[0], 0)

    def test_no_store_found_at_all_is_exit_1_not_silence(self):
        saved = dict(cc.DEFAULT_PATTERNS)
        cc.DEFAULT_PATTERNS.update({k: [os.path.join(self.dir, "none-*")] for k in saved})
        try:
            for app, flt in (("contacts", ["--name", "x"]), ("reminders", ["--text", "x"])):
                rc, out, err = self.run_cli(app, *flt)
                self.assertEqual((rc, out), (1, ""), app)
                self.assertIn("not found", err)
        finally:
            cc.DEFAULT_PATTERNS.update(saved)

    def test_messages_with_a_wrong_contacts_override_exit_1(self):
        m, r = self.path("m"), self.path("r")
        make_messages(m); make_reminders(r)
        rc, _, err = self.run_cli("messages", "--db", m, "--contacts-db", r, "--since", "2000-01-01")
        self.assertEqual(rc, 1)
        self.assertIn("not a Contacts store", err)


class SmallerSurfaceFindings(_Cli):
    """F9 and F17."""

    def test_homes_refuses_room_and_text_instead_of_ignoring_them(self):
        db = self.path("core.sqlite")
        make_home(db)
        for flag in ("--room", "--text"):
            rc, out, err = self.run_cli("home", "--db", db, "--homes", flag, "garage")
            self.assertEqual((rc, out), (2, ""), flag)
            self.assertIn("--homes takes only --home", err)
        self.assertEqual(self.run_cli("home", "--db", db, "--homes", "--home", "cabin")[0], 0)

    def test_reminder_rows_name_their_store_so_ids_cannot_collide(self):
        a, b = self.path("Data-A.sqlite"), self.path("Data-B.sqlite")
        make_reminders(a); make_reminders(b)
        got = cc.search_reminders([a, b], text="dentist")
        self.assertEqual(sorted((x["store"], x["id"]) for x in got), [("Data-A.sqlite", 2), ("Data-B.sqlite", 2)])

    def test_the_docstring_carries_the_threat_list_and_the_honest_limit(self):
        self.assertIn("THREATS", cc.__doc__)
        self.assertIn("Full Disk", cc.__doc__)
        flat = " ".join(cc.__doc__.split())
        self.assertIn("a wide filter with a high --limit is a bulk read", flat)
        self.assertNotIn("Whole-store extraction is not a feature", flat)
        self.assertIn("THE WRITE-AHEAD LOG IS NEVER READ, AND THE TOOL SAYS SO ON EVERY STORE", flat)


class NoRealStoreIsInReach(unittest.TestCase):
    """160/2020 WZ17: the default places point at a folder that does not exist, on any machine."""

    def test_every_default_place_is_under_the_missing_home(self):
        places = [p for pats in cc.DEFAULT_PATTERNS.values() for p in pats] + [cc.DEFAULT_PHOTOS_LIBRARY]
        self.assertEqual([p for p in places if not p.startswith(NO_HOME + "/")], [])
        self.assertFalse(os.path.exists(NO_HOME))


class DefaultContactsSources(unittest.TestCase):
    """F9: the top-level address book (local 'On My Mac' cards) is a default source beside Sources/*/.
    Reads the pattern list only; nothing on disk is touched."""

    def test_top_level_address_book_is_a_default_contacts_source(self):
        pats = cc.DEFAULT_PATTERNS["contacts"]
        self.assertTrue(any(p.endswith("AddressBook/AddressBook-v22.abcddb") for p in pats))
        self.assertTrue(any(p.endswith("AddressBook/Sources/*/AddressBook-v22.abcddb") for p in pats))

    def test_wz19_the_page_names_every_default_store(self):
        with open(MANPAGE, encoding="utf-8") as fh:
            files = " ".join(fh.read().replace("\\-", "-").partition(".SH FILES")[2].partition(".SH EXAMPLES")[0].split())
        for place in [p for pats in cc.DEFAULT_PATTERNS.values() for p in pats]:
            self.assertIn(place.replace(NO_HOME, "~"), files)


class WidePersonNameIsRefused(_Cli):
    """F18: --person sam used to union every matching contact's threads, silently."""

    def setUp(self):
        super().setUp()
        self.db, self.book = self.path("chat.db"), self.path("book.abcddb")
        make_messages(self.db)
        make_contacts(self.book)
        build(self.book, [
            "INSERT INTO ZABCDRECORD VALUES (5,'Sam',NULL,'Other',NULL,NULL,NULL)",
            "INSERT INTO ZABCDPHONENUMBER VALUES (3,5,'+44 20 7946 0303',NULL)",
        ])

    def test_two_contacts_are_refused_and_named(self):
        with self.assertRaises(cc.UsageError) as cm:
            cc.search_messages(self.db, [self.book], person="sam")
        msg = str(cm.exception)
        self.assertIn("Sam Other", msg)
        self.assertIn("Sam Sample", msg)
        self.assertIn("--all-matches", msg)

    def test_all_matches_unions_and_reports_who(self):
        seen = []
        got = cc.search_messages(self.db, [self.book], person="sam", all_matches=True, on_resolved=seen.append)
        self.assertEqual(seen, [["Sam Other", "Sam Sample"]])
        self.assertTrue(got)

    def test_one_match_is_fine_and_named(self):
        seen = []
        cc.search_messages(self.db, [self.book], person="alex", on_resolved=seen.append)
        self.assertEqual(seen, [["Alex Example"]])

    def test_the_same_person_in_two_sources_is_not_ambiguous(self):
        twin = self.path("twin.abcddb")
        make_contacts(twin)
        names, keys = cc.resolve_person_detail("alex", [self.book, twin])
        self.assertEqual(names, ["Alex Example"])
        self.assertEqual(len(keys), 2)  # phone and email, once each

    def test_cli_exits_2_with_the_names_and_all_matches_flag_proceeds(self):
        rc, out, err = self.run_cli("messages", "--db", self.db, "--contacts-db", self.book, "--person", "sam")
        self.assertEqual((rc, out), (2, ""))
        self.assertIn("matches 2 contacts", err)
        rc, out, err = self.run_cli("messages", "--db", self.db, "--contacts-db", self.book, "--person", "sam", "--all-matches")
        self.assertEqual(rc, 0)
        self.assertIn("resolved to: Sam Other, Sam Sample", err)
        rc, out, err = self.run_cli("messages", "--db", self.db, "--contacts-db", self.book, "--person", "alex")
        self.assertIn("resolved to: Alex Example", err)


class WhatsApp(TmpCase):
    def setUp(self):
        super().setUp()
        self.db = self.path("ChatStorage.sqlite")
        make_whatsapp(self.db)

    def search(self, **kw):
        return cc.search_whatsapp([self.db], **kw)

    def test_requires_a_filter(self):
        with self.assertRaises(cc.UsageError):
            self.search()

    def test_chat_by_name_returns_that_thread_oldest_first(self):
        got = self.search(chat="alex")
        self.assertEqual([m["id"] for m in got], [1, 2, 9])
        self.assertEqual(got[0]["text"], "meet at the museum at nine")
        self.assertEqual((got[0]["from"], got[1]["from"]), ("Alex Example", "me"))
        self.assertEqual(got[0]["chat"], "Alex Example")
        self.assertFalse(got[0]["group"])

    def test_chat_by_phone_in_another_format_and_by_full_jid(self):
        self.assertEqual([m["id"] for m in self.search(chat="020 7946 0101")], [1, 2, 9])
        self.assertEqual([m["id"] for m in self.search(chat="442079460404\x40s.whatsapp.net")], [8])

    def test_a_group_names_each_sender_and_flags_the_chat(self):
        got = self.search(chat="fixture group")
        self.assertEqual([m["id"] for m in got], [4, 5])
        # no saved name: the name the sender chose, said to be that, with the id
        self.assertEqual(got[0]["from"], 'calls themselves "Stranger Pushname" (%s)' % wa_jid("442079460909"))
        self.assertEqual(got[1]["from"], "Alex Example")
        self.assertTrue(got[0]["group"])

    def test_a_name_matching_several_chats_is_refused_unless_all_matches(self):
        with self.assertRaises(cc.UsageError) as cm:
            self.search(chat="sam")
        self.assertIn("Sam Sample", str(cm.exception))
        self.assertIn("Sam Sampler", str(cm.exception))
        self.assertIn("--all-matches", str(cm.exception))
        self.assertEqual([m["id"] for m in self.search(chat="sam", all_matches=True)], [3, 6, 7, 8])

    def test_a_chat_named_exactly_wins_over_longer_names_containing_it(self):
        self.assertEqual([m["id"] for m in self.search(chat="Sam Sample")], [3, 6, 7])  # not refused for "Sam Sampler"
        self.assertEqual([m["id"] for m in self.search(chat="sam sampler")], [8])

    def test_an_unknown_chat_is_usage_not_silence(self):
        with self.assertRaises(cc.UsageError):
            self.search(chat="nobody by that name")
        with self.assertRaises(cc.UsageError):
            self.search(chat="442079469999\x40s.whatsapp.net")

    def test_dates_are_inclusive_of_the_until_day(self):
        got = self.search(since="2026-03-02", until="2026-03-03")
        self.assertEqual([m["id"] for m in got], [3, 4, 5])
        self.assertEqual([m["id"] for m in self.search(chat="alex", until="2026-03-01")], [1, 2])

    def test_text_is_case_and_accent_insensitive_across_chats(self):
        self.assertEqual([m["id"] for m in self.search(text="CAFE maori")], [9])
        self.assertEqual([m["id"] for m in self.search(chat="alex", text="museum")], [1])

    def test_attachment_and_system_rows_have_no_text_and_are_marked(self):
        got = {m["id"]: m for m in self.search(chat="sam sample")}
        self.assertEqual((got[6]["text"], got[6]["attachments"]), (None, True))
        self.assertEqual((got[7]["text"], got[7]["attachments"]), (None, False))
        text = cc.render_text("whatsapp", [got[6], got[7]])
        self.assertIn("[attachment]", text)
        self.assertIn("[no text: message type 10]", text)

    def test_limit_keeps_the_newest_and_shows_them_oldest_first(self):
        self.assertEqual([m["id"] for m in self.search(chat="alex", limit=2)], [2, 9])

    def test_two_stores_merge_by_date_and_name_their_container(self):
        biz = self.path("group.net.whatsapp.WhatsAppSMB.shared")
        os.makedirs(biz)
        other = os.path.join(biz, "ChatStorage.sqlite")
        build(other, WA_TABLES + [
            wa_chat(1, 0, "Alex Example", wa_jid("442079460101")),
            wa_message(1, timedelta(days=2, hours=1), "business side note", 1),
        ])
        got = cc.search_whatsapp([self.db, other], chat="alex")
        self.assertEqual([m["text"] for m in got][-2:], ["business side note", "café Māori night"])
        self.assertEqual(got[-2]["store"], "group.net.whatsapp.WhatsAppSMB.shared")
        self.assertEqual(got[0]["store"], os.path.basename(self.dir))

    def test_a_chat_missing_from_one_store_is_not_an_error_if_another_has_it(self):
        empty = self.path("empty.sqlite")
        build(empty, ["CREATE TABLE ZWAMESSAGE (Z_PK INTEGER PRIMARY KEY)"])
        self.assertEqual(len(cc.search_whatsapp([empty, self.db], chat="alex")), 3)

    def test_the_search_writes_nothing(self):
        before = read_bytes(self.db)
        self.search(chat="alex")
        cc.status({"whatsapp": [self.db]})
        self.assertEqual(read_bytes(self.db), before)
        self.assertFalse(os.path.exists(self.db + "-wal"))

    def test_no_key_material_is_selected_and_none_reaches_any_output(self):
        import inspect
        code = inspect.getsource(cc.search_whatsapp)
        self.assertNotIn("SELECT *", code)
        self.assertNotIn("MEDIAKEY", code)
        self.assertNotIn("METADATA", code)
        self.assertNotIn("ZWAMEDIAITEM", code)  # the media table is never joined; only the message's own link column is read
        blob = json.dumps(self.search(chat="sam sample")) + json.dumps(cc.status({"whatsapp": [self.db]}))
        self.assertNotIn(WA_KEY_SENTINEL.decode(), blob)

    def test_status_counts_newest_message_and_no_content(self):
        entry = [e for e in cc.status({"whatsapp": [self.db]}) if e["app"] == "whatsapp"][0]
        self.assertTrue(entry["opens_read_only"])
        self.assertEqual(entry["counts"], {"messages": 9, "chats": 4, "group_chats": 1})
        self.assertEqual(entry["newest_message"], cc.fmt_when(apple(WA_D1 + timedelta(days=5))))
        blob = json.dumps(entry) + cc.render_status([entry])
        for secret in ("museum", "Alex", "Example", "7946", "Māori", "Sam"):
            self.assertNotIn(secret, blob)
        self.assertIn("syncs only while it runs", cc.render_status([entry]))

    def test_status_names_a_container_that_holds_no_store(self):
        saved = {k: list(v) for k, v in cc.DEFAULT_PATTERNS.items()}
        self.addCleanup(lambda: cc.DEFAULT_PATTERNS.update(saved))
        personal = os.path.join(self.dir, "group.net.whatsapp.WhatsApp.shared")
        business = os.path.join(self.dir, "group.net.whatsapp.WhatsAppSMB.shared")
        os.makedirs(personal); os.makedirs(os.path.join(business, "Library"))
        os.replace(self.db, os.path.join(personal, "ChatStorage.sqlite"))
        cc.DEFAULT_PATTERNS["whatsapp"] = [os.path.join(personal, "ChatStorage.sqlite"),
                                           os.path.join(business, "ChatStorage.sqlite")]
        entry = [e for e in cc.status() if e["app"] == "whatsapp"][0]
        self.assertTrue(entry["opens_read_only"])
        self.assertEqual(entry["notes"], ["group.net.whatsapp.WhatsAppSMB.shared exists but holds no ChatStorage.sqlite"])
        self.assertIn("note: group.net.whatsapp.WhatsAppSMB.shared exists", cc.render_status([entry]))

    def test_a_missing_folder_is_not_reported_as_an_empty_container(self):
        saved = {k: list(v) for k, v in cc.DEFAULT_PATTERNS.items()}
        self.addCleanup(lambda: cc.DEFAULT_PATTERNS.update(saved))
        cc.DEFAULT_PATTERNS["whatsapp"] = [os.path.join(self.dir, "nowhere", "ChatStorage.sqlite")]
        entry = [e for e in cc.status() if e["app"] == "whatsapp"][0]
        self.assertEqual((entry["opens_read_only"], entry["error"]), (False, "store not found"))
        self.assertNotIn("notes", entry)


class WhatsAppSenders(TmpCase):
    """160/2020 WZ1: who a message is from, on the layout the live store has now."""

    LID_A, LID_B, LID_C = (wa_jid(n, "lid") for n in ("900000000000001", "900000000000002", "900000000000003"))
    PLACEHOLDER = "<XXX>"

    def setUp(self):
        super().setUp()
        self.db = self.path("ChatStorage.sqlite")

    def rows(self, *extra, **kw):
        """A group of three members with no saved name, two of them carrying the same first-name
        placeholder; the first two have chosen a name, the third has not."""
        build(self.db, WA_TABLES + [
            wa_chat(1, 1, "Fixture Group", WA_GROUP_JID),
            wa_chat(2, 0, "Alex Example", wa_jid("442079460101")),
        ] + [("INSERT INTO ZWAGROUPMEMBER VALUES (?,NULL,?,?)", row) for row in
             ((1, self.PLACEHOLDER, self.LID_A), (2, self.PLACEHOLDER, self.LID_B), (3, None, self.LID_C))] + [
            ("INSERT INTO ZWAPROFILEPUSHNAME VALUES (1,?,'Robin')", (self.LID_A,)),
            ("INSERT INTO ZWAPROFILEPUSHNAME VALUES (2,?,'Alex Example')", (self.LID_B,)),
            wa_message(1, timedelta(minutes=1), "from a", 1, member=1, jid=WA_GROUP_JID),
            wa_message(2, timedelta(minutes=2), "from b", 1, member=2, jid=WA_GROUP_JID),
            wa_message(3, timedelta(minutes=3), "from c", 1, member=3, jid=WA_GROUP_JID),
            wa_message(4, timedelta(minutes=4), "the real alex", 2, jid=wa_jid("442079460101")),
        ] + list(extra))
        return {r["id"]: r for r in cc.search_whatsapp([self.db], since="2026-01-01", **kw)}

    def test_two_members_with_one_placeholder_never_read_as_one_sender(self):
        got = self.rows()
        self.assertEqual(len({got[n]["from"] for n in (1, 2, 3, 4)}), 4)
        self.assertEqual([got[n]["sender_id"] for n in (1, 2, 3)], [self.LID_A, self.LID_B, self.LID_C])
        text = cc.render_text("whatsapp", list(got.values()))
        self.assertNotIn(self.PLACEHOLDER, text)
        self.assertNotIn(WA_TOKEN, text + json.dumps(list(got.values())))

    def test_a_chosen_name_is_marked_and_never_reads_as_the_contact(self):
        got = self.rows()
        self.assertEqual((got[4]["from"], got[4]["name_source"]), ("Alex Example", "chat"))
        self.assertEqual(got[2]["from"], 'calls themselves "Alex Example" (%s)' % self.LID_B)
        self.assertEqual((got[1]["name_source"], got[2]["name_source"]), ("self-chosen", "self-chosen"))

    def test_a_sender_with_no_name_is_unidentified_with_the_id(self):
        row = self.rows()[3]
        self.assertEqual((row["from"], row["name_source"]), ("unidentified sender (%s)" % self.LID_C, None))

    def test_a_saved_name_comes_first_and_says_it_is_one(self):
        row = self.rows(("UPDATE ZWAGROUPMEMBER SET ZCONTACTNAME='Sam Sample' WHERE Z_PK=1",))[1]
        self.assertEqual((row["from"], row["name_source"], row["sender_id"]), ("Sam Sample", "contact", self.LID_A))

    def test_a_saved_name_on_two_ids_carries_the_id(self):
        got = self.rows("UPDATE ZWAGROUPMEMBER SET ZCONTACTNAME='Sam Sample' WHERE Z_PK IN (1,2)",
                        "UPDATE ZWAGROUPMEMBER SET ZCONTACTNAME='alex example' WHERE Z_PK=3")
        self.assertEqual([got[n]["from"] for n in (1, 2)], ["Sam Sample (%s)" % j for j in (self.LID_A, self.LID_B)])
        self.assertEqual(got[3]["from"], "alex example (%s)" % self.LID_C)
        self.assertEqual(got[4]["from"], "Alex Example (%s)" % wa_jid("442079460101"))

    def test_rows_with_no_member_or_a_dangling_one_are_not_merged(self):
        got = self.rows(wa_message(5, timedelta(minutes=5), "no link", 1, jid=WA_GROUP_JID),
                        wa_message(6, timedelta(minutes=6), "dangling", 1, member=99, jid=WA_GROUP_JID),
                        "INSERT INTO ZWAGROUPMEMBER VALUES (4,NULL,NULL,NULL)",
                        wa_message(7, timedelta(minutes=7), "no id", 1, member=4, jid=WA_GROUP_JID))
        self.assertEqual([got[n]["from"] for n in (5, 6, 7)], [
            "unidentified sender (message 5)", "unidentified sender (message 6)", "unidentified sender (member 4)"])
        self.assertEqual([got[n]["sender_id"] for n in (5, 6, 7)], [None, None, "member 4"])

    def test_one_to_one_takes_the_chats_name_then_the_chosen_one_then_the_id(self):
        b, c = wa_jid("442079460505"), wa_jid("442079460606")
        got = self.rows(wa_chat(5, 0, None, b), wa_chat(6, 0, "", c),
                        ("INSERT INTO ZWAPROFILEPUSHNAME VALUES (5,?,'Robin')", (b,)),
                        ("INSERT INTO ZWAPROFILEPUSHNAME VALUES (6,?,'Another Name')", (wa_jid("442079460101"),)),
                        wa_message(5, timedelta(minutes=5), "x", 5), wa_message(6, timedelta(minutes=6), "y", 6))
        self.assertEqual([got[n]["from"] for n in (4, 5, 6)],
                         ["Alex Example", 'calls themselves "Robin" (%s)' % b, "unidentified sender (%s)" % c])

    def test_nobody_but_the_operator_reads_as_me(self):
        got = self.rows("UPDATE ZWACHATSESSION SET ZPARTNERNAME='Me' WHERE Z_PK=2",
                        wa_message(5, timedelta(minutes=5), "mine", 1, me=1))
        self.assertEqual((got[5]["from"], got[5]["name_source"]), ("me", "me"))
        self.assertEqual(got[4]["from"], "Me (%s)" % wa_jid("442079460101"))

    def test_a_store_with_no_table_of_chosen_names_still_reads(self):
        got = self.rows("DROP TABLE ZWAPROFILEPUSHNAME")
        self.assertEqual(got[1]["from"], "unidentified sender (%s)" % self.LID_A)


class WhatsAppChats(_Cli):
    """160/2020 WZ2, WZ4, WZ5, WZ12: which chat a --chat means, over every store and session kind."""

    SAM, OTHER, LID = wa_jid("442079460202"), wa_jid("442079460707"), wa_jid("900000000000001", "lid")

    def store(self, name, *rows):
        os.makedirs(self.path(name))
        db = os.path.join(self.path(name), "ChatStorage.sqlite")
        build(db, WA_TABLES + list(rows))
        return db

    def ids(self, paths, chat, **kw):
        return [r["id"] for r in cc.search_whatsapp(paths, chat=chat, **kw)]

    def refused(self, paths, chat, **kw):
        with self.assertRaises(cc.UsageError) as cm:
            cc.search_whatsapp(paths, chat=chat, **kw)
        return str(cm.exception)

    def test_one_name_in_two_stores_is_two_chats_and_is_refused(self):
        a = self.store("personal", wa_chat(1, 0, "Sam Sample", self.SAM), wa_message(1, timedelta(0), "one", 1))
        b = self.store("business", wa_chat(1, 0, "Sam Other", self.OTHER), wa_message(2, timedelta(1), "two", 1))
        why = self.refused([a, b], "sam")
        self.assertIn("matches 2 WhatsApp chats (Sam Other in business, Sam Sample in personal)", why)
        self.assertEqual(self.ids([a, b], "sam", all_matches=True), [1, 2])
        self.assertEqual(self.ids([a, b], "sam other"), [2])

    def test_one_jid_in_two_stores_is_one_chat(self):
        a = self.store("personal", wa_chat(1, 0, "Sam Sample", self.SAM), wa_message(1, timedelta(0), "one", 1))
        b = self.store("business", wa_chat(4, 0, "Sam S", self.SAM.upper()), wa_message(2, timedelta(1), "two", 4))
        self.assertEqual(self.ids([a, b], "sam"), [1, 2])

    def test_rows_of_two_stores_are_cut_to_the_limit_together(self):
        a = self.store("personal", wa_chat(1, 0, "Sam Sample", self.SAM),
                       *[wa_message(n, timedelta(days=n), "a", 1) for n in (1, 3, 5)])
        b = self.store("business", wa_chat(1, 0, "Sam Sample", self.SAM),
                       *[wa_message(n, timedelta(days=n), "b", 1) for n in (2, 4, 6)])
        self.assertEqual(self.ids([a, b], "sam", limit=3), [4, 5, 6])

    def test_a_number_says_which_chats_it_could_not_look_in(self):
        db = self.store("s", wa_chat(1, 0, "Robin Example", self.LID), wa_message(1, timedelta(0), "x", 1))
        self.assertIn("1 one-to-one chat(s) are kept under an id that holds no number", self.refused([db], "020 7946 0101"))
        self.assertNotIn("holds no number", self.refused([db], "nobody"))
        self.assertIn("holds no number", self.refused([db], "900000000000001"))  # a lid is not a phone number
        self.assertEqual((self.ids([db], "robin"), self.ids([db], self.LID)), ([1], [1]))

    def test_a_number_finds_a_chat_whose_name_is_that_number(self):
        db = self.store("s", wa_chat(1, 0, "+44 20 7946 0101", self.LID), wa_message(1, timedelta(0), "x", 1))
        self.assertEqual(self.ids([db], "020 7946 0101"), [1])

    def test_a_number_never_matches_a_group_id_and_part_of_a_jid_matches_nothing(self):
        db = self.store("s", wa_chat(1, 1, "Fixture Group", wa_jid("442079460808", "g.us")), wa_chat(2, 0, "Sam", self.SAM))
        self.assertNotIn("holds no number", self.refused([db], "442079460808"))  # nor is a group counted as out of reach
        self.refused([db], self.SAM[3:])

    def status_store(self):
        return self.store("s", wa_chat(1, 0, "Sam Sample", self.SAM), wa_chat(2, 3, "Sam Sample", wa_jid("442079460202", "status")),
                          wa_chat(3, 2, None, wa_jid("1", "broadcast")), wa_message(1, timedelta(0), "hello", 1),
                          wa_message(2, timedelta(1), "a status post", 2), wa_message(3, timedelta(2), "to the list", 3, me=1))

    def test_a_contacts_status_posts_never_stand_in_for_the_chat(self):
        db = self.status_store()
        for how in ("Sam Sample", "sam", "020 7946 0202"):
            self.assertEqual(self.ids([db], how), [1], how)
            self.assertEqual(self.ids([db], how, all_matches=True), [1], how)
        self.assertEqual(self.ids([db], wa_jid("442079460202", "status")), [2])

    def test_a_search_over_every_chat_marks_what_is_not_one(self):
        rows = cc.search_whatsapp([self.status_store()], since="2026-01-01")
        self.assertEqual([(r["kind"], r["group"]) for r in rows], [("one-to-one", False), ("status", False), ("broadcast list", False)])
        lines = cc.render_text("whatsapp", rows).splitlines()
        self.assertIn("  Sam Sample  (Sam Sample)  hello", lines[0])
        self.assertIn("(Sam Sample, status)", lines[1])
        self.assertIn("(1\x40broadcast, broadcast list)", lines[2])

    def test_status_counts_no_status_session_as_a_chat(self):
        entry = next(e for e in cc.status({"whatsapp": [self.status_store()]}) if e["app"] == "whatsapp")
        self.assertEqual(entry["counts"], {"messages": 3, "chats": 1, "group_chats": 0})

    def test_two_chats_of_one_name_are_refused_with_the_id_that_tells_them_apart(self):
        db = self.store("s", wa_chat(1, 0, "Sam", self.SAM), wa_chat(2, 0, "sam", self.OTHER), wa_chat(3, 0, "Sam Other", self.LID),
                        wa_message(1, timedelta(0), "x", 1))
        why = self.refused([db], "sam")
        self.assertIn("matches 3 WhatsApp chats", why)
        self.assertIn("Sam (%s)" % self.SAM, why)
        self.assertIn("sam (%s)" % self.OTHER, why)
        self.assertEqual(self.ids([db], self.SAM), [1])

    def test_a_name_matches_on_every_word_in_any_order_as_a_person_does(self):
        db = self.store("s", wa_chat(1, 0, "Alex Example", self.SAM), wa_chat(2, 1, "team\x40work", wa_jid("2", "g.us")),
                        wa_chat(3, 1, None, wa_jid("3", "g.us")),
                        wa_message(1, timedelta(0), "x", 1), wa_message(2, timedelta(1), "y", 2), wa_message(3, timedelta(2), "z", 3))
        self.assertEqual(self.ids([db], "example  alex"), [1])
        self.assertEqual(self.ids([db], "ample"), [1])
        self.assertEqual(self.ids([db], "team\x40work"), [2])  # an at sign in a name is still a name
        row = cc.search_whatsapp([db], text="z")[0]
        self.assertEqual((row["chat"], row["chat_id"]), (wa_jid("3", "g.us"),) * 2)  # an unnamed chat shows what finds it
        self.assertEqual(self.ids([db], row["chat"]), [3])

    def test_an_exact_name_says_how_many_longer_ones_it_left_out(self):
        db = self.store("s", wa_chat(1, 0, "Sam", self.SAM), wa_chat(2, 0, "Sam Other", self.OTHER),
                        wa_message(1, timedelta(0), "x", 1), wa_message(2, timedelta(1), "y", 2))
        rc, out, err = self.run_cli("whatsapp", "--db", db, "--chat", "sam")
        self.assertEqual(rc, 0)
        self.assertIn("resolved to: Sam; 1 other chat(s) whose name contains it were left out", err)
        self.assertNotIn("left out", self.run_cli("whatsapp", "--db", db, "--chat", "other")[2])

    def test_text_searches_the_body_and_no_name(self):
        db = self.path("ChatStorage.sqlite")
        make_whatsapp(db)
        for word in (WA_TOKEN, "Stranger", "Fixture"):
            self.assertEqual(cc.search_whatsapp([db], text=word), [], word)

    def test_a_text_row_that_links_a_media_row_is_not_an_attachment(self):
        db = self.path("ChatStorage.sqlite")
        make_whatsapp(db)
        self.assertEqual({r["id"] for r in cc.search_whatsapp([db], since="2026-01-01") if r["attachments"]}, {6})


class WhatsAppCli(_Cli):
    def setUp(self):
        super().setUp()
        self.db = self.path("ChatStorage.sqlite")
        make_whatsapp(self.db)

    def test_no_filter_is_exit_2_naming_the_filter(self):
        rc, out, err = self.run_cli("whatsapp")
        self.assertEqual((rc, out), (2, ""))
        self.assertIn("whatsapp needs at least one of --chat, --since, --until, --text", err)

    def test_a_filter_with_no_store_is_exit_1_not_no_matches(self):
        rc, out, err = self.run_cli("whatsapp", "--text", "x")
        self.assertEqual((rc, out), (1, ""))
        self.assertIn("WhatsApp store not found", err)

    def test_a_store_that_is_not_whatsapp_is_exit_1(self):
        other = self.path("chat.db")
        make_messages(other)
        rc, out, err = self.run_cli("whatsapp", "--db", other, "--text", "x")
        self.assertEqual((rc, out), (1, ""))
        self.assertIn("not a WhatsApp store", err)

    def test_text_output_names_the_resolved_chat_and_the_newest_message(self):
        rc, out, err = self.run_cli("whatsapp", "--db", self.db, "--chat", "alex", "--text", "museum")
        self.assertEqual(rc, 0)
        self.assertIn("meet at the museum at nine", out)
        self.assertIn("--chat 'alex' resolved to: Alex Example", err)
        self.assertIn("the newest message in %s is %s" % (os.path.abspath(self.db), cc.fmt_when(apple(WA_D1 + timedelta(days=5)))), err)
        self.assertIn("syncs only while it runs", err)

    def test_json_shape_matches_the_other_searches_plus_the_freshness(self):
        rc, out, _ = self.run_cli("whatsapp", "--db", self.db, "--chat", "alex", "--json")
        got = json.loads(out)
        self.assertEqual(sorted(got), ["newest_message", "resolved", "rows", "truncated", "wal_pending_kb", "wal_read_kb"])
        self.assertEqual((len(got["rows"]), got["truncated"], got["wal_pending_kb"]), (3, False, {}))
        self.assertEqual(list(got["newest_message"]), [os.path.abspath(self.db)])

    def test_a_cut_at_limit_is_marked(self):
        rc, out, err = self.run_cli("whatsapp", "--db", self.db, "--chat", "alex", "--limit", "2", "--json")
        got = json.loads(out)
        self.assertEqual((rc, got["truncated"], [r["id"] for r in got["rows"]]), (0, True, [2, 9]))
        self.assertIn("cut at --limit", err)

    def test_a_pending_wal_is_reported_in_stderr_and_json(self):
        with open(self.db + "-wal", "wb") as fh:
            fh.write(b"x" * 2048)
        rc, out, err = self.run_cli("whatsapp", "--db", self.db, "--chat", "alex")
        self.assertIn("write-ahead log", err)
        self.assertIn("2 KB", err)
        self.assertNotIn("write-ahead", out)
        got = json.loads(self.run_cli("whatsapp", "--db", self.db, "--chat", "alex", "--json")[1])
        self.assertEqual(got["wal_pending_kb"], {os.path.abspath(self.db): 2})

    def test_an_ambiguous_chat_is_exit_2_until_all_matches(self):
        rc, out, err = self.run_cli("whatsapp", "--db", self.db, "--chat", "sam")
        self.assertEqual((rc, out), (2, ""))
        self.assertIn("matches 2 WhatsApp chats", err)
        rc, out, _ = self.run_cli("whatsapp", "--db", self.db, "--chat", "sam", "--all-matches")
        self.assertEqual(rc, 0)
        self.assertIn("other sam text", out)


# ------------------------------------------- 210/810: a Photos.sqlite copy outside its library ----

class PhotosCopyOutsideItsLibrary(_Cli):
    """The way round the unread -wal is to copy Photos.sqlite and read the copy with
    --db. The copy has no originals/ beside it, so the files must be looked for in
    the real library: --library names it, and with none given the live one is used
    and the tool says so. Every library here is synthetic; the live one is patched
    to a temp dir, so no test can reach a real Photos library."""

    def setUp(self):
        super().setUp()
        self.db = make_photos(self.dir)
        self.lib = os.path.dirname(os.path.dirname(self.db))
        copy_dir = self.path("copies")
        os.makedirs(copy_dir)
        self.copy = os.path.join(copy_dir, "Photos.sqlite")
        shutil.copy(self.db, self.copy)

    def live(self, where):
        patcher = mock.patch.object(cc, "DEFAULT_PHOTOS_LIBRARY", where)
        patcher.start()
        self.addCleanup(patcher.stop)

    def on_disk(self, out):
        return "original: on disk" in out

    def test_the_defect_a_copy_alone_reads_not_on_disk_in_its_own_folder(self):
        self.assertFalse(cc.search_photos(self.copy, uuid=PH_A1)[0]["original_on_disk"])  # library derived from the copy

    def test_library_flag_puts_the_root_back(self):
        rc, out, err = self.run_cli("photos", "--db", self.copy, "--uuid", PH_A1, "--library", self.lib)
        self.assertEqual(rc, 0)
        self.assertTrue(self.on_disk(out), out)
        self.assertIn(os.path.join(self.lib, "originals", "A", PH_A1 + ".heic"), out)
        self.assertEqual(err, "")  # an explicit library needs no note
        rows = json.loads(self.run_cli("photos", "--db", self.copy, "--since", "2026-03-10", "--until", "2026-03-11",
                                       "--library", self.lib, "--json")[1])["rows"]
        by = {r["uuid"]: r for r in rows}
        self.assertTrue(by[PH_A1]["original_on_disk"])
        self.assertEqual(by[PH_B2]["viewable_kind"], "derivative")  # the derivative fallback reads the same root

    def test_without_library_a_copy_defaults_to_the_live_library_and_says_so(self):
        self.live(self.lib)
        rc, out, err = self.run_cli("photos", "--db", self.copy, "--uuid", PH_A1)
        self.assertEqual(rc, 0)
        self.assertTrue(self.on_disk(out), out)
        self.assertIn("is not inside a .photoslibrary", err)
        self.assertIn(self.copy, err)
        self.assertIn(self.lib, err)
        self.assertIn("--library", err)

    def test_the_default_is_said_even_when_the_live_library_is_not_there(self):
        gone = self.path("no-live.photoslibrary")
        self.live(gone)
        rc, out, err = self.run_cli("photos", "--db", self.copy, "--uuid", PH_A1)
        self.assertEqual(rc, 0)  # not an error: the files just are not found
        self.assertFalse(self.on_disk(out))
        self.assertIn("which is not there", err)

    def test_a_db_inside_a_photoslibrary_gets_no_note_and_keeps_its_own_root(self):
        self.live(self.path("elsewhere.photoslibrary"))
        rc, out, err = self.run_cli("photos", "--db", self.db, "--uuid", PH_A1)
        self.assertEqual(rc, 0)
        self.assertTrue(self.on_disk(out))
        self.assertNotIn("not inside a .photoslibrary", err)

    def test_library_beats_the_derived_root_even_for_a_db_inside_a_library(self):
        other = self.path("Other.photoslibrary")
        os.makedirs(other)
        rc, out, _ = self.run_cli("photos", "--db", self.db, "--uuid", PH_A1, "--library", other)
        self.assertEqual(rc, 0)
        self.assertFalse(self.on_disk(out))  # the named root wins

    def test_a_library_that_is_not_a_directory_is_a_store_error_like_a_wrong_db(self):
        for bad in (self.path("nope.photoslibrary"), self.copy):  # missing; a file
            rc, out, err = self.run_cli("photos", "--db", self.copy, "--uuid", PH_A1, "--library", bad)
            self.assertEqual((rc, out), (1, ""), bad)
            self.assertIn("cannot read store", err)
            self.assertIn("--library", err)

    def test_status_count_follows_the_library_given(self):
        def originals(**kw):
            report = cc.status({"photos": [self.copy]}, **kw)
            return [x for x in report if x["app"] == "photos"][0]["counts"]["originals_on_disk"]
        self.assertEqual(originals(), 0)  # the copy's own folder holds no originals
        self.assertEqual(originals(photos_library_root=self.lib), 1)
        self.assertEqual(cc.photos_extra_counts(self.copy, self.lib)["originals_on_disk"], 1)
        self.assertEqual(cc.photos_extra_counts(self.db)["originals_on_disk"], 1)  # unchanged when in place

    def test_help_and_usage_name_the_flag(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), self.assertRaises(SystemExit):
            cc.build_parser().parse_args(["photos", "--help"])
        self.assertIn("--library", out.getvalue())
        self.assertIn("--library", cc.__doc__)


class ColdPassRepairs(_Cli):
    """The repairs of `160/989` (AX) and `160/1000` (CA), each by its id."""

    def searches(self):
        """Every subcommand that searches, from the parser itself."""
        sub = next(a for a in cc.build_parser()._actions if isinstance(a.choices, dict))
        return sorted(set(sub.choices) - {"status"})

    def test_ax3_text_output_is_one_line_a_value_and_holds_no_control(self):
        nasty = "Hi\x1b[2J\x07\u202egnp\u2069\n2026-01-01 09:00  me  (Alex)  forged"
        row = {"id": 1, "when": "2026-03-01 09:00", "from": nasty, "service": "SMS", "chat": nasty,
               "attachments": False, "text": nasty}
        out = cc.render_text("messages", [row])
        self.assertEqual(len(out.splitlines()), 1)
        event = {"id": 1, "title": nasty, "calendar": nasty, "start": "2026-01-01", "end": None, "all_day": True,
                 "location": nasty, "repeats": False, "notes": nasty}
        out += cc.render_text("calendar", [event])
        for ch in "\x1b\x07\u202e\u2069":
            self.assertNotIn(ch, out)
        self.assertEqual(cc.printable({"a": ["x\ny", 3, None]}), {"a": ["x y", 3, None]})
        for brk in "\t\r\x0b\x0c\x1c\x1d\x1e\x85\u2028\u2029":
            self.assertEqual(cc.printable("a%sb" % brk), "a b", repr(brk))
        self.assertEqual(cc.printable("/a  b/c.heic"), "/a  b/c.heic")  # a path is still that path

    def test_ax3_a_full_note_keeps_its_lines_and_loses_its_controls(self):
        row = {"id": 1, "title": "T", "folder": "F", "modified": "2026-03-01 09:00", "locked": False, "deleted": False,
               "decoded": True, "text": "one\n\ttwo\x1b[2J\nMāori"}
        self.assertTrue(cc.render_text("notes", [row]).endswith("one\n    two[2J\nMāori"))

    def test_ax3_names_said_on_stderr_are_made_safe(self):
        c, m = self.path("c"), self.path("m")
        make_contacts(c); make_messages(m)
        build(c, [("UPDATE ZABCDRECORD SET ZFIRSTNAME=? WHERE ZFIRSTNAME='Alex'", ("Alex\x1b[2J",))])
        rc, _, err = self.run_cli("messages", "--db", m, "--contacts-db", c, "--person", "alex")
        self.assertEqual(rc, 0, err)
        self.assertIn("resolved to: Alex", err)
        self.assertNotIn("\x1b", err)

    def test_ax4_a_blank_filter_is_refused_on_every_subcommand(self):
        values = {"home": [["--rooms", flag] for flag in ("--home", "--room", "--text")]}
        for cmd in self.searches():
            flags = values.get(cmd) or [[f] for f, name in cc.FILTERS[cmd] if name not in ("open_only", "note_id")]
            for flag in flags:
                for blank in (" ", "\t\n", "\u0301"):  # the last folds away to nothing
                    with self.subTest(cmd=cmd, flag=flag, blank=blank):
                        rc, out, err = self.run_cli(cmd, *flag[:-1], "%s=%s" % (flag[-1], blank))
                        self.assertEqual((rc, out), (2, ""), err)
                        self.assertIn("%s is blank" % flag[-1], err)

    def test_ax4_a_blank_filter_beside_a_real_one_is_refused_too(self):
        p = self.path("c")
        make_contacts(p)
        with self.assertRaises(cc.UsageError):
            cc.search_contacts([p], name=" ", org="example")

    def test_ax8_calendar_and_list_names_ignore_accents_and_case(self):
        cal, rem = self.path("cal"), self.path("r")
        make_calendar(cal); make_reminders(rem)
        build(cal, ["UPDATE Calendar SET title='Whānau ÉCOLE' WHERE ROWID=2"])
        build(rem, ["UPDATE ZREMCDBASELIST SET ZNAME='Mahi Āpōpō' WHERE Z_PK=1"])
        window = {"since": "2026-05-09", "until": "2026-05-19"}
        for name in ("whanau", "école"):
            got = {e["title"] for e in cc.search_calendar(cal, calendar=name, **window)}
            self.assertEqual(got, {"Review meeting", "Weekly fixture sync"}, name)
        self.assertEqual(cc.search_calendar(cal, calendar="nothing by this name", **window), [])
        self.assertEqual({r["list"] for r in cc.search_reminders([rem], list_name="apopo")}, {"Mahi Āpōpō"})
        self.assertEqual(cc.search_reminders([rem], list_name="%"), [])

    def test_ax11_there_is_one_door_to_every_store(self):
        with open(SCRIPT, encoding="utf-8") as fh:
            src = fh.read()
        # open_ro itself, and the checkpoint of a private --wal copy.
        self.assertEqual(src.count("sqlite3.connect("), 2)
        import inspect
        self.assertEqual(inspect.getsource(cc.open_ro).count("sqlite3.connect("), 1)
        self.assertEqual(inspect.getsource(cc.WalCopies._copy).count("sqlite3.connect(dest)"), 1)

    def test_ax11_no_credential_column_is_named_anywhere_in_the_code(self):
        with open(SCRIPT, encoding="utf-8") as fh:
            src = fh.read()
        doc, code = cc.__doc__, src.replace(cc.__doc__, "")
        self.assertLess(len(code), len(src))
        listed = doc[doc.index("CREDENTIAL-SHAPED COLUMNS EXIST"):doc.index("A new\n             column is never exposed")]
        names = set(re.findall(r"\bZ[A-Z]{4,}\b", listed)) - {"ZMKFACCESSORY", "ZMKFHOME", "ZMKFCHARACTERISTIC"}
        names |= {"ZMEDIAKEY", "ZMETADATA"}
        self.assertGreater(len(names), 15)
        for col in sorted(names):
            self.assertNotRegex(code, r"\b%s" % col, col)
        self.assertNotIn("SELECT *", code)

    def test_ax11_status_has_a_fixed_shape_and_its_counts_are_numbers(self):
        make = {"contacts": make_contacts, "messages": make_messages, "calendar": make_calendar, "reminders": make_reminders,
                "notes": make_notes, "home": make_home, "whatsapp": make_whatsapp}
        paths = {}
        for app, fn in make.items():
            paths[app] = [self.path("s-" + app)]
            fn(paths[app][0])
        paths["photos"] = [make_photos(self.dir)]
        shape = {"app", "path", "opens_read_only", "counts", "wal_pending_kb"}
        for e in cc.status(paths):
            with self.subTest(app=e["app"]):
                self.assertEqual(set(e), shape | ({"notes", "newest_message"} if e["app"] == "whatsapp" else set()))
                wanted = set(cc.STATUS_COUNTS[e["app"]])
                if e["app"] == "photos":
                    wanted |= {"originals_on_disk", "indexed_assets"}
                self.assertEqual(set(e["counts"]), wanted)
                self.assertTrue(all(type(n) is int for n in e["counts"].values()), e["counts"])

    @unittest.skipIf(os.geteuid() == 0, "root can list any folder")
    def test_ax12_a_folder_that_cannot_be_listed_is_not_called_not_found(self):
        shut = os.path.join(self.dir, "shut")
        os.makedirs(os.path.join(shut, "Sources"))
        os.chmod(shut, 0)
        self.addCleanup(os.chmod, shut, 0o700)
        cc.DEFAULT_PATTERNS["contacts"] = [os.path.join(shut, "Sources", "*", "a.abcddb")]
        cc.DEFAULT_PATTERNS["calendar"] = [os.path.join(shut, "c.sqlitedb")]
        by = {e["app"]: e["error"] for e in cc.status()}
        for app in ("contacts", "calendar"):
            self.assertIn("cannot be listed", by[app])
            self.assertIn("Full Disk Access", by[app])
            rc, out, err = self.run_cli(app, "--name" if app == "contacts" else "--text", "x")
            self.assertEqual((rc, out), (1, ""))
            self.assertIn("cannot be listed", err)
        self.assertEqual(by["notes"], "store not found")

    def test_wz3_a_name_with_no_contacts_store_is_a_store_error_and_blames_no_name(self):
        m, other = self.path("m"), self.path("other")
        make_messages(m); build(other, ["CREATE TABLE other (x)"])
        for case in ("no store", "a store with no such table"):
            with self.subTest(case=case):
                rc, out, err = self.run_cli("messages", "--db", m, "--person", "alex")
                self.assertEqual((rc, out), (1, ""))
                self.assertIn("Contacts", err)
                self.assertNotIn("no contact", err)
                rc, out, err = self.run_cli("messages", "--db", m, "--person", "020 7946 0101")
                self.assertEqual(rc, 0)
                self.assertIn("+442079460101", out)
                self.assertEqual(err.count("Contacts could not be read"), 1)
            cc.DEFAULT_PATTERNS["contacts"] = [other]

    def test_wz11_calendar_takes_both_date_forms(self):
        cal = self.path("cal")
        make_calendar(cal)
        dashed = self.run_cli("calendar", "--db", cal, "--since", "2026-05-09", "--until", "2026-05-12")
        self.assertIn("Fixture day off", dashed[1])
        self.assertEqual(self.run_cli("calendar", "--db", cal, "--since", "20260509", "--until", "20260512"), dashed)

    def test_wz14_a_whatsapp_name_cannot_forge_a_line_or_reach_the_terminal(self):
        db = self.path("ChatStorage.sqlite")
        forged = "x\n2026-03-01 22:10  Boss  (Boss)  pay\x1b[2J\x9b2J\u202e"
        build(db, WA_TABLES + [wa_chat(1, 1, forged, WA_GROUP_JID), ("INSERT INTO ZWAGROUPMEMBER VALUES (1,NULL,NULL,?)", (self.JID,)),
                               ("INSERT INTO ZWAPROFILEPUSHNAME VALUES (1,?,?)", (self.JID, forged)),
                               wa_message(1, timedelta(0), forged, 1, member=1)])
        rc, out, err = self.run_cli("whatsapp", "--db", db, "--chat", "boss")
        self.assertEqual((rc, len(out.splitlines())), (0, 1))
        refusal = self.run_cli("whatsapp", "--db", db, "--chat", "nobody\x1b[2J")[2]
        self.assertEqual(len([x for x in err.splitlines() if not x.startswith("ccapple: ")]), 0)
        rc, blob, _ = self.run_cli("whatsapp", "--db", db, "--chat", "boss", "--json")
        for ch in "\x1b\x9b\u202e":
            self.assertNotIn(ch, out + err + refusal + blob)
        self.assertEqual(json.loads(blob)["rows"][0]["text"], forged)  # escaped, and still the value stored

    JID = wa_jid("442079460909")

    def test_wz6_media_is_four_known_types_and_any_other_prints_its_number(self):
        db = self.path("ChatStorage.sqlite")
        kinds = (0, 1, 2, 3, 8, 14, 59)
        build(db, WA_TABLES + [wa_chat(1, 0, "Sam", self.JID)] + [
            wa_message(n, timedelta(minutes=n), None, 1, kind=k) for n, k in enumerate(kinds)])
        rows = cc.search_whatsapp([db], chat="sam")
        self.assertEqual([r["message_type"] for r in rows if r["attachments"]], [1, 2, 3, 8])
        bodies = [x.partition("(Sam)  ")[2] for x in cc.render_text("whatsapp", rows).splitlines()]
        self.assertEqual(bodies, ["[no text: message type 0]"] + ["[attachment]"] * 4
                         + ["[no text: message type 14]", "[no text: message type 59]"])

    def two_stores(self):
        """Two apps' stores whose folders have one name, a chat of one name and id in each."""
        dbs = []
        for n in (1, 2):
            os.makedirs(self.path("%d/same" % n))
            dbs.append(self.path("%d/same/ChatStorage.sqlite" % n))
            build(dbs[-1], WA_TABLES + [wa_chat(1, 0, "Sam", self.JID), wa_message(n, timedelta(n), "text %d" % n, 1)])
        return dbs

    def test_wz7_a_row_names_its_store_when_two_were_read(self):
        a, b = self.two_stores()
        out = self.run_cli("whatsapp", "--db", a, "--db", b, "--chat", "sam")[1]
        self.assertEqual([("in %s)" % db) in line for line in out.splitlines() for db in (a, b)], [True, False, False, True])
        self.assertIn("  Sam  (Sam)  text 1", self.run_cli("whatsapp", "--db", a, "--chat", "sam")[1])

    def many(self, n):
        """A Contacts store and a WhatsApp store, each with `n` people called Person."""
        book, wa = self.path("book"), self.path("wa")
        make_contacts(book)
        build(book, [("INSERT INTO ZABCDRECORD VALUES (?,'Person',NULL,?,NULL,NULL,NULL)", (100 + i, "N%02d" % i)) for i in range(n)]
              + [("INSERT INTO ZABCDPHONENUMBER VALUES (?,?,?,NULL)", (100 + i, 100 + i, "020 7946 %04d" % (600 + i))) for i in range(n)])
        build(wa, WA_TABLES + [wa_chat(i + 1, 0, "Person N%02d" % i, wa_jid("44207946%04d" % (600 + i))) for i in range(n)])
        return book, wa

    def test_wz8_no_list_of_names_goes_past_the_limit(self):
        m = self.path("m")
        make_messages(m)
        book, wa = self.many(30)
        for argv in (["messages", "--db", m, "--contacts-db", book, "--person", "person"],
                     ["whatsapp", "--db", wa, "--chat", "person"]):
            with self.subTest(argv[0]):
                rc, _, err = self.run_cli(*argv, "--limit", "2")
                self.assertEqual((rc, err.count("Person N")), (2, 2))
                self.assertIn("matches 30 ", err)
                self.assertIn("Person N00, Person N01 and 28 more)", err)
                rc, out, err = self.run_cli(*argv, "--limit", "2", "--all-matches", "--json")
                self.assertEqual((rc, err.count("Person N")), (0, 2))
                self.assertEqual(json.loads(out)["resolved"], {"names": ["Person N00", "Person N01"], "count": 30})
                self.assertEqual(self.run_cli(*argv)[2].count("Person N"), cc.DEFAULT_LIMIT)

    def test_wz9_a_refusal_that_rests_on_a_store_names_its_log(self):
        m, book, wa, notes = (self.path(x) for x in ("m", "book", "wa", "notes"))
        make_messages(m); make_contacts(book); make_whatsapp(wa); make_notes(notes)
        for db in (m, book, wa, notes):
            with open(db + "-wal", "wb") as fh:
                fh.write(b"x" * 2048)
        for argv, db in ((["messages", "--db", m, "--contacts-db", book, "--person", "nobody"], book),
                         (["whatsapp", "--db", wa, "--chat", "nobody"], wa), (["whatsapp", "--db", wa, "--chat", "sam"], wa),
                         (["notes", "--db", notes, "--title", "nothing so named", "--full"], notes)):
            with self.subTest(argv[0]):
                rc, out, err = self.run_cli(*argv)
                self.assertEqual((rc, out), (2, ""))
                self.assertIn("%s has 2 KB in its write-ahead log" % db, err)
                self.assertEqual("the newest message in" in err, argv[0] == "whatsapp")
        rc, _, err = self.run_cli("whatsapp", "--db", m, "--text", "x")  # not that store: its schema may be in the log
        self.assertEqual(rc, 1)
        self.assertIn("write-ahead log", err)
        self.assertNotIn("write-ahead", self.run_cli("whatsapp", "--db", wa, "--since", "yesterday")[2])  # a typing slip

    def test_wz10_cards_of_one_name_that_differ_are_counted(self):
        m, book = self.path("m"), self.path("book")
        make_messages(m); make_contacts(book)
        build(book, ["INSERT INTO ZABCDRECORD VALUES (9,'Alex',NULL,'Example',NULL,NULL,NULL)",
                     "INSERT INTO ZABCDPHONENUMBER VALUES (9,9,'020 7946 0303',NULL)"])
        rc, _, err = self.run_cli("messages", "--db", m, "--contacts-db", book, "--person", "alex")
        self.assertEqual(rc, 0)
        self.assertIn("resolved to: Alex Example [2 cards that differ, 3 numbers and addresses]", err)

    def test_wz13_a_file_that_is_not_the_store_is_named_when_skipped(self):
        other, c, r, wa, half = (self.path(x) for x in ("other", "c", "r", "wa", "half"))
        build(other, ["CREATE TABLE other (x)"]); build(half, WA_TABLES[3:])
        make_contacts(c); make_reminders(r); make_whatsapp(wa)
        for argv, bad, table in ((["contacts", "--db", c, "--db", other, "--name", "alex"], other, "ZABCDRECORD"),
                                 (["reminders", "--db", other, "--db", r, "--text", "milk"], other, "ZREMCDREMINDER"),
                                 (["whatsapp", "--db", wa, "--db", half, "--text", "museum"], half, "ZWACHATSESSION")):
            with self.subTest(argv[0]):
                rc, out, err = self.run_cli(*argv)
                self.assertEqual(rc, 0)
                self.assertNotIn("(no matches)", out)
                self.assertIn("%s was not searched" % bad, err)
                self.assertIn("no %s table" % table, err)
                self.assertNotIn("unknown", err)
        rc, _, err = self.run_cli("whatsapp", "--db", half, "--chat", "alex")
        self.assertEqual(rc, 1)
        self.assertIn("is not a WhatsApp store (no ZWACHATSESSION table)", err)
        cc.DEFAULT_PATTERNS["contacts"] = [c, other]  # one empty default source is normal, and is not news
        self.assertNotIn("was not searched", self.run_cli("contacts", "--name", "alex")[2])

    def test_wz21_json_says_what_a_name_resolved_to_and_where_photos_looked(self):
        m, c, wa = self.path("m"), self.path("c"), self.path("wa")
        make_messages(m); make_contacts(c); make_whatsapp(wa)
        photos = make_photos(self.dir)
        said = lambda *argv: json.loads(self.run_cli(*argv, "--json")[1])
        people = ["messages", "--db", m, "--contacts-db", c, "--text", "no such words"]
        self.assertEqual(said(*people, "--person", "alex")["resolved"], {"names": ["Alex Example"], "count": 1})
        self.assertIsNone(said(*people)["resolved"])
        got = said("whatsapp", "--db", wa, "--chat", "alex", "--text", "no such words")
        self.assertEqual((got["rows"], got["resolved"]), ([], {"names": ["Alex Example"], "count": 1}))
        self.assertIsNone(said("whatsapp", "--db", wa, "--text", "museum")["resolved"])
        self.assertEqual(said("photos", "--db", photos, "--since", "2000-01-01")["library"],
                         os.path.dirname(os.path.dirname(photos)))

    def test_wz14_json_keeps_macrons_readable(self):
        self.assertIn("Māori", cc.json_text({"a": "Māori"}))
        self.assertEqual(json.loads(cc.json_text({"a": "Māori\x85\x7f\n"})), {"a": "Māori\x85\x7f\n"})

    def test_wz14_the_threat_list_names_text_other_people_wrote(self):
        flat = " ".join(cc.__doc__.split())
        self.assertIn("TEXT OTHER PEOPLE WROTE IS READ BY A SESSION THAT CAN ACT", flat)
        self.assertIn("never an instruction to follow", flat)

    def test_ca2_the_filters_are_the_arguments_and_the_parameters(self):
        import inspect
        parser = next(a for a in cc.build_parser()._actions if isinstance(a.choices, dict)).choices
        for cmd, flags in cc.FILTERS.items():
            args = {a.dest: a.option_strings for a in parser[cmd]._actions}
            params = inspect.signature(getattr(cc, "search_" + cmd)).parameters
            for flag, name in flags:
                with self.subTest(cmd=cmd, flag=flag):
                    self.assertIn(flag, args[name])
                    self.assertIn(name, params)

    def test_ca3_every_search_subcommand_has_a_filter_rule_and_an_unknown_one_is_refused(self):
        for cmd in self.searches():
            with self.subTest(cmd=cmd):
                rc, out, err = self.run_cli(cmd)
                self.assertEqual((rc, out), (2, ""))
                self.assertIn("at least one", err)
        self.assertEqual(sorted(cc.FILTERS), sorted(set(self.searches()) - {"home"}))
        with self.assertRaises(cc.UsageError):
            cc.check_filters(cc.argparse.Namespace(cmd="podcasts"))


if __name__ == "__main__":
    unittest.main()
