#IMPORTANCE NOTICE ⚠️
#THERE CHANGE ONLY MAJORLOGIN 
# ═══════════════════════════════════════════════════════════════

import asyncio
import random
import json
import os
import time
import sys
import uuid
from datetime import datetime

import aiohttp
import httpx
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from google_play_scraper import app as play_scraper
from protobuf_decoder.protobuf_decoder import Parser

try:
    from cfonts import render
    _HAS_CFONTS = True
except Exception:
    _HAS_CFONTS = False
    def render(text, colors=None, align=None):
        return text

# ─── গেম-নির্দিষ্ট মডিউল (আলাদা ফাইল হিসেবে থাকতে হবে) ───
from xC4 import *
from xP import JoinSq, OpenCh, MsqSq, ExitSq
from byte import Encrypt_ID, encrypt_api
from Pb2 import (
    DEcwHisPErMsG_pb2,
    sQ_pb2,
    MajoRLoGinrEs_pb2,
    PorTs_pb2,
    MajoRLoGinrEq_pb2,
)

import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


# ═══════════════════════════════════════════════════════════════
#                    ★ প্রিমিয়াম কনসোল ডিজাইন ★
# ═══════════════════════════════════════════════════════════════

C = {
    "reset": "\033[0m",
    "bold": "\033[1m",
    "dim": "\033[2m",
    "cyan": "\033[1;36m",
    "green": "\033[1;32m",
    "yellow": "\033[1;33m",
    "red": "\033[1;31m",
    "magenta": "\033[1;35m",
    "white": "\033[1;37m",
    "gray": "\033[1;90m",
    "blue": "\033[1;34m",
    "pink": "\033[1;95m",
    "orange": "\033[38;5;208m",
    "purple": "\033[38;5;129m",
    "gold": "\033[38;5;220m",
    "mint": "\033[38;5;121m",
    "bg_red": "\033[41m",
    "bg_green": "\033[42m",
    "bg_blue": "\033[44m",
    "bg_magenta": "\033[45m",
    "bg_cyan": "\033[46m",
}


def c(text, color):
    return f"{C.get(color, '')}{text}{C['reset']}"


def log(level, msg):
    icons = {
        "INFO":  ("cyan",    "ℹ"),
        "OK":    ("green",   "✔"),
        "WAIT":  ("yellow",  "◌"),
        "WARN":  ("orange",  "⚠"),
        "ERROR": ("red",     "✘"),
        "BOT":   ("magenta", "★"),
        "NET":   ("blue",    "⇄"),
        "AUTH":  ("gold",    "🔑"),
        "CHAT":  ("pink",    "💬"),
        "CMD":   ("mint",    "⚡"),
    }
    color, icon = icons.get(level, ("white", "•"))
    ts = time.strftime("%H:%M:%S")
    tag = f"{c(f'[{ts}]', 'gray')} {c(f'{icon} {level:<5}', color)}"
    print(f" {tag} {c('│', 'gray')} {msg}")


def print_banner():
    banner = render('RAHAT ', colors=['red', 'yellow'], align='center')
    sub    = render('PREMIUM TCP BOT', colors=['cyan', 'magenta'], align='center')
    print()
    print(c("╔" + "═" * 62 + "╗", "magenta"))
    print(c("║", "magenta") + c(" " * 62, "magenta") + c("║", "magenta"))
    print(c("║", "magenta") + banner.center(70) + c("║", "magenta"))
    print(c("║", "magenta") + sub.center(68) + c("║", "magenta"))
    print(c("║", "magenta") + c(" " * 62, "magenta") + c("║", "magenta"))
    print(c("║", "magenta") + c("▌ Developed & Powered by RAHAT ▌".center(62), "gold") + c("║", "magenta"))
    print(c("║", "magenta") + c("Telegram: @CODEX_RM  |  YT: @CODEX_RM".center(62), "cyan") + c("║", "magenta"))
    print(c("╚" + "═" * 62 + "╝", "magenta"))
    print()


def print_line(title, value, icon="➤"):
    print(f"  {c(icon, 'cyan')}  {c(f'{title:<12}', 'white')} {c('›', 'gray')} {c(str(value), 'gold')}")


def print_box(title, lines, color="magenta"):
    if isinstance(lines, dict):
        lines = [f"{c(k, 'white')} {c('›', 'gray')} {c(v, 'green')}" for k, v in lines.items()]
    elif isinstance(lines, list) and lines and isinstance(lines[0], tuple):
        lines = [f"{c(k, 'white')} {c('›', 'gray')} {c(v, 'green')}" for k, v in lines]
    width = 56
    print()
    print(c(f"┌{'─' * width}┐", color))
    print(c("│", color) + c(f"  {title.center(width - 4)}  ", "gold") + c("│", color))
    print(c(f"├{'─' * width}┤", color))
    for line in lines:
        print(c("│", color) + f"  {line:<{width - 2}} " + c("│", color))
    print(c(f"└{'─' * width}┘", color))
    print()


def print_divider(char="─", color="gray", width=62):
    print(c(char * width, color))


def print_tag(text, color="cyan"):
    print(f"  {c('▸', color)} {c(text, color)}")


# ═══════════════════════════════════════════════════════════════
#                    ★ GLOBALS ★
# ═══════════════════════════════════════════════════════════════

online_writer = None
whisper_writer = None
bot_uid = None
ToKen = None
region = None
admin_uid = os.environ.get("RAHAT_ADMIN_UID") or os.environ.get("ADMIN_UID") or "6488311463"

evo_cycle_running = False
evo_cycle_task = None
bot_enabled = True

EVO_IDS = [
    909000063, 909000075, 909040010, 909000081, 909039011,
    909045001, 909038012, 909042008, 909051003, 909035012,
    909000098, 909033002, 909037011, 909049010, 909041005,
    909038010, 909033001, 909035007, 909000090, 909000085,
    909000068
]

AES_KEY = b'Yg&tc%DEuh6%Zc^8'
AES_IV  = b'6oyZDr22E3ychjM%'

BADGE_VALUES = {
    "s1": 1048576,
    "s2": 32768,
    "s3": 2048,
    "s4": 64,
    "s5": 262144,
}

REGION_LANG = {
    "BD": "bn", "IND": "hi", "PK": "ur", "SG": "en", "ID": "id",
    "ME": "ar", "VN": "vi", "TW": "zh", "CIS": "ru", "TH": "th",
    "EU": "en", "US": "en", "SAC": "es", "LK": "en", "BR": "pt",
}

DEFAULT_HEADERS = {
    'User-Agent': 'UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)',
    'Connection': 'Keep-Alive',
    'Accept-Encoding': 'gzip',
    'Content-Type': 'application/x-www-form-urlencoded',
    'Expect': '100-continue',
    'X-Unity-Version': '2018.4.12f1',
    'X-GA-SV': '1789535859',
    'X-GA': 'v1 1',
    'ReleaseVersion': 'OB55',
}


# ═══════════════════════════════════════════════════════════════
#              ★ EMOTE LOADING ★
# ═══════════════════════════════════════════════════════════════

try:
    with open("emotes.json", "r", encoding="utf-8") as _f:
        _emote_list = json.load(_f)

    GENERAL_EMOTES_MAP = {}
    EMOTE_MAP = {}
    for item in _emote_list:
        num_str = str(item["Number"]).strip()
        emote_id = int(item["Id"])
        GENERAL_EMOTES_MAP[num_str] = emote_id
        GENERAL_EMOTES_MAP[num_str.lower()] = emote_id
        if num_str.isdigit():
            EMOTE_MAP[int(num_str)] = emote_id

    print_tag(f"ইমোট লোড: {len(GENERAL_EMOTES_MAP)} টি (নাম্বার: {len(EMOTE_MAP)})", "green")
except Exception as _e:
    GENERAL_EMOTES_MAP = {}
    EMOTE_MAP = {}
    print_tag(f"ইমোট লোড ব্যর্থ: {_e}", "red")

NAME_EMOTES = {
    "ak": 909000063, "scar": 909000068, "mp40": 909000075,
    "m1014": 909000081, "xm8": 909000085, "famas": 909000090,
    "ump": 909000098, "m1887": 909035007, "woodpecker": 909042008,
    "groza": 909041005, "m4a1": 909033001, "thompson": 909038010,
    "g18": 909038012, "parafal": 909045001, "p90": 909049010,
    "m60": 909051003, "fist": 909037011, "ring": 909050009,
    "heart": 909038004, "love": 909000010, "dance": 909000027,
    "hello": 909000001, "hi": 909000001, "money": 909000129,
    "lol": 909000002, "sad": 909038005, "angry": 909000014,
    "chicken": 909000006, "dab": 909000005, "selfie": 909000040,
    "shower": 909051004, "flower": 909051002, "petals": 909051013,
}


# ═══════════════════════════════════════════════════════════════
# RAHAT — গ্লোবাল কী ও সেটিংস
# ═══════════════════════════════════════════════════════════════

AES_KEY = b'Yg&tc%DEuh6%Zc^8'
AES_IV  = b'6oyZDr22E3ychjM%'

REGION_LANG = {
    "BD": "bn", "IND": "hi", "PK": "ur", "SG": "en", "ID": "id",
    "ME": "ar", "VN": "vi", "TW": "zh", "CIS": "ru", "TH": "th",
    "EU": "en", "US": "en", "SAC": "es", "LK": "en", "BR": "pt",
}

DEFAULT_HEADERS = {
    'User-Agent': 'UnityPlayer/2018.4.12f1 (UnityWebRequest/1.0, libcurl/8.5.0-DEV)',
    'Connection': 'Keep-Alive',
    'Accept-Encoding': 'gzip',
    'Content-Type': 'application/x-www-form-urlencoded',
    'Expect': '100-continue',
    'X-Unity-Version': '2018.4.12f1',
    'X-GA': 'v1 1',
    'ReleaseVersion': 'OB55',
}


# ═══════════════════════════════════════════════════════════════
# RAHAT — প্রোটোবাফ সহায়ক ফাংশন
# ═══════════════════════════════════════════════════════════════

def _pb_varint(n):
    """RAHAT — ভ্যারিয়েন্ট এনকোড"""
    if n < 0:
        n = (1 << 64) + n
    out = bytearray()
    while True:
        b = n & 0x7F
        n >>= 7
        if n:
            b |= 0x80
        out.append(b)
        if not n:
            break
    return bytes(out)


def _pb_tag(f, w):
    """RAHAT — ট্যাগ তৈরি"""
    return _pb_varint((f << 3) | w)


def _pb_field(f, v):
    """RAHAT — প্রোটোবাফ ফিল্ড এনকোড"""
    if isinstance(v, bool):
        v = int(v)
    if isinstance(v, int):
        return _pb_tag(f, 0) + _pb_varint(v)
    if isinstance(v, str):
        d = v.encode('utf-8')
        return _pb_tag(f, 2) + _pb_varint(len(d)) + d
    if isinstance(v, (bytes, bytearray)):
        d = bytes(v)
        return _pb_tag(f, 2) + _pb_varint(len(d)) + d
    return b""


def _read_varint(data, pos):
    """RAHAT — ভ্যারিয়েন্ট পড়া"""
    r = 0
    s = 0
    while pos < len(data):
        b = data[pos]
        pos += 1
        r |= (b & 0x7F) << s
        if not (b & 0x80):
            break
        s += 7
    return r, pos


def _parse_protobuf(data: bytes) -> dict:
    """RAHAT — প্রোটোবাফ পার্সার"""
    fields = {}
    pos = 0
    n = len(data)
    while pos < n:
        try:
            key, pos = _read_varint(data, pos)
        except Exception:
            break
        fn = key >> 3
        wt = key & 7
        try:
            if wt == 0:
                v, pos = _read_varint(data, pos)
            elif wt == 2:
                ln, pos = _read_varint(data, pos)
                v = data[pos:pos + ln]
                pos += ln
            elif wt == 5:
                v = data[pos:pos + 4]
                pos += 4
            elif wt == 1:
                v = data[pos:pos + 8]
                pos += 8
            else:
                break
        except Exception:
            break
        fields.setdefault(fn, []).append(v)
    return fields


def _get_field(fields, n):
    """RAHAT — ফিল্ড মান বের করা"""
    v = fields.get(n)
    if v is None:
        return None
    return v[0] if isinstance(v, list) else v


# ═══════════════════════════════════════════════════════════════
# RAHAT — AES সহায়ক
# ═══════════════════════════════════════════════════════════════

async def aes_encrypt(payload: bytes, key: bytes, iv: bytes) -> bytes:
    """RAHAT — AES-CBC এনক্রিপশন"""
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return cipher.encrypt(pad(payload, AES.block_size))


def aes_decrypt(key, iv, cipher: bytes) -> bytes:
    """RAHAT — AES-CBC ডিক্রিপশন (ম্যানুয়াল প্যাডিং অপসারণ)"""
    d = AES.new(key, AES.MODE_CBC, iv).decrypt(cipher)
    pl = d[-1]
    if 1 <= pl <= 16:
        d = d[:-pl]
    return d


# ═══════════════════════════════════════════════════════════════
# RAHAT — গেস্ট OAuth (গেস্ট অ্যাক্সেস টোকেন)
# ═══════════════════════════════════════════════════════════════

async def get_access_token(client_http, uid, password):
    """RAHAT — গেস্ট OAuth টোকেন সংগ্রহ"""
    url = "https://100067.connect.garena.com/api/v2/oauth/guest/token:grant"
    headers = {
        "User-Agent": "GarenaMSDK/4.0.19P4(G011A ;Android 9;en;US;)",
        "Content-Type": "application/json; charset=utf-8",
    }
    payload = {
        "client_id": 100067,
        "client_secret": "2ee44819e9b4598845141067b281621874d0d5d7af9d8f7e00c1e54715b7d1e3",
        "client_type": 2,
        "device_id": "",
        "password": str(password),
        "response_type": "token",
        "uid": int(uid),
    }
    for attempt in range(3):
        try:
            r = await client_http.post(url, headers=headers, json=payload)
            if r.status_code in (200, 201):
                j = r.json()
                if j.get("code") == 0:
                    d = j.get("data", {})
                    return d.get("open_id"), d.get("access_token"), 4
            print(f"[RAHAT OAuth {attempt+1}] HTTP {r.status_code}: {r.text[:200]}")
        except Exception as e:
            print(f"[RAHAT OAuth {attempt+1}] সমস্যা: {e}")
        await asyncio.sleep(0.8)
    return None


# ═══════════════════════════════════════════════════════════════
# RAHAT — MajorLogin পেলোড তৈরি
# ═══════════════════════════════════════════════════════════════

async def build_majorlogin_payload(open_id, access_token, platform, client_version,
                                    client_ip=None, region="BD"):
    """RAHAT — MajorLogin এর জন্য সম্পূর্ণ প্রোটোবাফ পেলোড তৈরি"""
    P = {}
    P[3]  = time.strftime("%Y-%m-%d %H:%M:%S")
    P[4]  = "free fire"
    P[5]  = 1
    P[7]  = str(client_version)
    P[8]  = "Android OS 14 / API-34 (UP1A.231005.007/V816.0.15.0.UNQMIXM)"
    P[9]  = "Handheld"
    P[10] = "Grameenphone" if region == "BD" else "JIO"
    P[11] = "CarrierDataNetwork"
    P[12] = 1666
    P[13] = 750
    P[14] = "352"
    P[15] = "ARM64 FP ASIMD AES | 2400 | 8"
    P[16] = 5563
    P[17] = "Mali-G57 MC2"
    P[18] = "OpenGL ES 3.2 v1.r32p1-01eac0.0a0b917d9265b4c01be9925306306139"
    P[19] = f"Google|{str(uuid.uuid4())}"
    if client_ip:
        P[20] = str(client_ip)
    P[21] = REGION_LANG.get(region, "en")
    P[22] = str(open_id)
    P[23] = "4"
    P[24] = "Handheld"
    P[25] = _pb_field(6, 55) + _pb_field(8, 81)
    P[29] = str(access_token)
    P[30] = 1
    P[41] = P[10]
    P[42] = "Cellular"
    P[57] = "7428b253defc164018c604a1ebbfebdf"
    P[60] = 109685
    P[61] = 58294
    P[62] = 797
    P[63] = 18000
    P[64] = 58818
    P[65] = 109685
    P[66] = 58818
    P[67] = 109685
    P[73] = 2
    P[74] = "/data/app/~~cqQgpdMykLQEM3odipXatw==/com.dts.freefireth-G6e5yOt1dtuXG5Ambhj18g==/lib/arm64"
    P[76] = 1
    P[77] = "b8e0cd5e295eee42f5860d3c86e483dd|/data/app/~~cqQgpdMykLQEM3odipXatw==/com.dts.freefireth-G6e5yOt1dtuXG5Ambhj18g==/base.apk"
    P[78] = 3
    P[79] = 2
    P[81] = "64"
    P[83] = "2019121229"
    P[85] = 3
    P[86] = "OpenGLES2"
    P[87] = 4095
    P[88] = 8
    P[89] = b"FwQVTgUPX1UaUllDDwcWCRBpWAUOUgsvA1snWlBaO1kFYg=="
    P[90] = "Dhaka" if region == "BD" else "Mumbai"
    P[91] = "C"
    P[92] = 8043
    P[93] = "android"
    P[94] = ("KqsHT4XbSZhqerDNUhjbS3DxG/4+I62zQU2tZFJN91kBUICAlZ5yujshLKvjlk/"
             "KiShfKfis8EeB1PMhFHIodWPncZC4fCHYF3TcTwNj95aWY/S3")
    P[95] = 111207
    P[96] = '{"cur_rate":[60,90,120],"support_etc2":false}'
    P[97] = 1
    P[98] = 1
    P[99] = "4"
    P[100] = "4"
    P[102] = "GQ]        e"
    P[103] = 1
    P[104] = 45174
    P[105] = 1
    P[106] = ("https://dl-bs.ggpolarbear.com/live/ABHotUpdates/|"
              "https://core-bs.ggpolarbear.com/live/ABHotUpdates/|"
              "a4332cb1c1a84e51dd77441e4856ed5a")
    P[107] = "1.9393e7b8e53e8aeb"

    proto_bytes = b""
    for f, v in P.items():
        proto_bytes += _pb_field(f, v)

    return await aes_encrypt(proto_bytes, AES_KEY, AES_IV)


# ═══════════════════════════════════════════════════════════════
# RAHAT — MajorLogin কল
# ═══════════════════════════════════════════════════════════════

async def send_majorlogin(client_http, data, release_version, server_url):
    """RAHAT — MajorLogin অনুরোধ পাঠানো ও প্রতিক্রিয়া ডিকোড"""
    try:
        url = server_url.rstrip('/') + "/MajorLogin"
        hdrs = DEFAULT_HEADERS.copy()
        hdrs["ReleaseVersion"] = str(release_version)
        hdrs["X-GA-SV"] = str(int(time.time()))
        r = await client_http.post(url, headers=hdrs, data=data)
        print(f"[RAHAT MajorLogin] HTTP {r.status_code} | {len(r.content)} বাইট")
        if r.status_code not in (200, 201) or len(r.content) < 40:
            print(f"[RAHAT MajorLogin ব্যর্থ] {r.text[:300]}")
            return None

        raw = r.content
        fields = None
        # বিভিন্ন অফসেটে পার্স করার চেষ্টা
        for method, body in [("raw", raw), ("skip64", raw[64:]),
                             ("skip32", raw[32:]), ("skip16", raw[16:])]:
            try:
                parsed = _parse_protobuf(body)
                if 8 in parsed:
                    fields = parsed
                    print(f"[RAHAT MajorLogin] {method} দিয়ে ডিকোড সফল")
                    break
            except Exception:
                pass

        if not fields:
            for skip in (0, 16, 32, 64):
                try:
                    body = raw[skip:]
                    if len(body) % 16 != 0:
                        continue
                    dec = aes_decrypt(AES_KEY, AES_IV, body)
                    parsed = _parse_protobuf(dec)
                    if 8 in parsed:
                        fields = parsed
                        print(f"[RAHAT MajorLogin] aes_skip_{skip} দিয়ে ডিকোড সফল")
                        break
                except Exception:
                    pass

        if not fields:
            print("[RAHAT MajorLogin] ডিকোড ব্যর্থ")
            return None

        def _s(v):
            if v is None: return None
            if isinstance(v, bytes):
                try: return v.decode('utf-8')
                except UnicodeDecodeError: return None
            return str(v)

        return {
            "token":      _s(_get_field(fields, 8)),
            "url":        _s(_get_field(fields, 10)),
            "key":        _get_field(fields, 22) or AES_KEY,
            "iv":         _get_field(fields, 23) or AES_IV,
            "account_id": _get_field(fields, 1),
            "region":     _s(_get_field(fields, 2)),
            "timestamp":  _get_field(fields, 21) or int(time.time()),
        }
    except Exception as e:
        print(f"[RAHAT MajorLogin ত্রুটি] {e}")
        return None


# ═══════════════════════════════════════════════════════════════
# RAHAT — GetLoginData কল
# ═══════════════════════════════════════════════════════════════

async def send_getlogin(client_http, data, base_url, token, release_version):
    """RAHAT — GetLoginData অনুরোধ পাঠানো"""
    try:
        url = base_url.rstrip('/') + "/GetLoginData"
        hdrs = DEFAULT_HEADERS.copy()
        hdrs["ReleaseVersion"] = str(release_version)
        hdrs["Authorization"] = f"Bearer {token}"
        hdrs["X-GA-SV"] = str(int(time.time()))
        r = await client_http.post(url, headers=hdrs, data=data)
        print(f"[RAHAT GetLoginData] HTTP {r.status_code} | {len(r.content)} বাইট")
        if r.status_code not in (200, 201):
            return None

        raw = r.content
        fields = None
        for body in (raw, raw[64:], raw[32:]):
            try:
                parsed = _parse_protobuf(body)
                if parsed and len(parsed) > 3:
                    fields = parsed
                    break
            except Exception:
                pass

        if not fields:
            for skip in (0, 16, 32, 64):
                try:
                    body = raw[skip:]
                    if len(body) % 16 != 0:
                        continue
                    dec = aes_decrypt(AES_KEY, AES_IV, body)
                    parsed = _parse_protobuf(dec)
                    if parsed and len(parsed) > 3:
                        fields = parsed
                        break
                except Exception:
                    pass

        if not fields:
            return None

        def _s(v):
            if v is None: return None
            if isinstance(v, bytes):
                try: return v.decode('utf-8')
                except UnicodeDecodeError: return None
            return str(v)

        return {
            "online_addr":  _s(_get_field(fields, 14)) or "0.0.0.0:0",
            "chat_addr":    _s(_get_field(fields, 32)),
            "account_name": _s(_get_field(fields, 4)) or "অজানা",
        }
    except Exception as e:
        print(f"[RAHAT GetLoginData ত্রুটি] {e}")
        return None


# ═══════════════════════════════════════════════════════════════
# RAHAT — ভার্সন কনফিগারেশন
# ═══════════════════════════════════════════════════════════════

async def version_config(client_http, region="BD"):
    """RAHAT — সার্ভার ভার্সন তথ্য সংগ্রহ"""
    lang = REGION_LANG.get(region, "en")
    api_url = (f"https://version.ggwhitehawk.com/live/ver.php"
               f"?version=1.132.9&lang={lang}&device=android&channel=android"
               f"&appstore=googleplay&region={region}")
    try:
        r = await client_http.get(api_url)
        data = r.json()
        return (data.get("latest_release_version", "OB55"),
                data.get("remote_version", "1.132.9"),
                data.get("server_url", "https://loginbp.ggpolarbear.com"))
    except Exception as e:
        print(f"[RAHAT ভার্সন কনফিগ ত্রুটি] {e}")
        return ("OB55", "1.132.9", "https://loginbp.ggpolarbear.com")


# ═══════════════════════════════════════════════════════════════
# RAHAT — মূল লগইন প্রক্রিয়া
# ═══════════════════════════════════════════════════════════════

async def do_login(uid, password, region_pref="BD", client_ip=None):
    """RAHAT — সম্পূর্ণ লগইন প্রক্রিয়া (OAuth → MajorLogin → GetLoginData)"""
    async with httpx.AsyncClient(verify=False, timeout=20.0) as client:
        print("[RAHAT] ভার্সন কনফিগ সংগ্রহ হচ্ছে...")
        rel, cver, srv = await version_config(client, region_pref)
        print(f"[RAHAT] রিলিজ={rel} | ভার্সন={cver} | সার্ভার={srv}")

        print("[RAHAT] OAuth টোকেন সংগ্রহ হচ্ছে...")
        tg = await get_access_token(client, uid, password)
        if not tg:
            print("[RAHAT] ❌ OAuth ব্যর্থ হয়েছে")
            return None
        open_id, access_token, platform = tg
        print(f"[RAHAT] ✅ open_id={open_id}")

        print("[RAHAT] MajorLogin পেলোড তৈরি হচ্ছে...")
        payload = await build_majorlogin_payload(
            open_id, access_token, platform, cver,
            client_ip=client_ip, region=region_pref)

        print("[RAHAT] MajorLogin অনুরোধ পাঠানো হচ্ছে...")
        major = await send_majorlogin(client, payload, rel, srv)
        if not major or not major.get("token"):
            print("[RAHAT] ❌ MajorLogin ব্যর্থ হয়েছে")
            return None

        base = major.get("url") or srv
        if not base.startswith("http"):
            base = "https://" + base

        print("[RAHAT] GetLoginData অনুরোধ পাঠানো হচ্ছে...")
        gl = await send_getlogin(client, payload, base, major["token"], rel)
        if not gl:
            print("[RAHAT] ❌ GetLoginData ব্যর্থ হয়েছে")
            return None

        oa = gl["online_addr"]
        oip, oport = oa.split(":", 1) if ":" in oa else ("0.0.0.0", "0")
        ca = gl["chat_addr"] or oa
        cip, cport = ca.split(":", 1) if ":" in ca else (oip, oport)

        print(f"[RAHAT] ✅ লগইন সফল — অ্যাকাউন্ট: {gl.get('account_name', 'অজানা')}")
        print(f"[RAHAT] অনলাইন ঠিকানা: {oip}:{oport}")
        print(f"[RAHAT] চ্যাট ঠিকানা: {cip}:{cport}")

        return {
            "bot_uid":      str(major["account_id"]),
            "token":        major["token"],
            "region":       major.get("region") or region_pref,
            "key":          major.get("key") or AES_KEY,
            "iv":           major.get("iv") or AES_IV,
            "timestamp":    major.get("timestamp") or int(time.time()),
            "online_ip":    oip,
            "online_port":  oport,
            "chat_ip":      cip,
            "chat_port":    cport,
            "account_name": gl.get("account_name", "অজানা"),
            "clan_id":      None,
            "clan_data":    None,
            "server_url":   base,
        }
# ═══════════════════════════════════════════════════════════════
#              ★ HELPERS ★
# ═══════════════════════════════════════════════════════════════

def get_random_color():
    colors = [
        "[FF0000]", "[00FF00]", "[0000FF]", "[FFFF00]", "[FF00FF]", "[00FFFF]", "[FFFFFF]", "[FFA500]",
        "[A52A2A]", "[800080]", "[000000]", "[808080]", "[C0C0C0]", "[FFC0CB]", "[FFD700]", "[ADD8E6]",
        "[90EE90]", "[D2691E]", "[DC143C]", "[00CED1]", "[9400D3]", "[F08080]", "[20B2AA]", "[FF1493]",
        "[7CFC00]", "[B22222]", "[FF4500]", "[DAA520]", "[00BFFF]", "[00FF7F]", "[4682B4]", "[6495ED]",
        "[5F9EA0]", "[DDA0DD]", "[E6E6FA]", "[B0C4DE]", "[556B2F]", "[8FBC8F]", "[2E8B57]", "[3CB371]",
        "[6B8E23]", "[808000]", "[B8860B]", "[CD5C5C]", "[8B0000]", "[FF6347]", "[FF8C00]", "[BDB76B]"
    ]
    return random.choice(colors)


def build_ob55_online_auth(account_uid, token, kts, key, iv):
    token_bytes = token.encode("utf-8")
    cipher = AES.new(key, AES.MODE_CBC, iv)
    enc_token = cipher.encrypt(pad(token_bytes, 16))
    opcode = bytes.fromhex("830c")
    uid_bytes = int(account_uid).to_bytes(8, byteorder="big")
    kts_bytes = int(kts).to_bytes(4, byteorder="big")
    len_bytes = len(enc_token).to_bytes(8, byteorder="big")
    return opcode + uid_bytes + kts_bytes + len_bytes + enc_token, enc_token


def create_auth_token_chat(account_id, jwt_token, timestamp, key, iv):
    try:
        K = bytes.fromhex(key) if isinstance(key, str) else key
        V = bytes.fromhex(iv) if isinstance(iv, str) else iv
        jwt_bytes = jwt_token.encode('utf-8')
        ct = AES.new(K, AES.MODE_CBC, V).encrypt(pad(jwt_bytes, AES.block_size))
        uid_b = int(account_id).to_bytes(8, 'big')
        ts_b = int(timestamp).to_bytes(4, 'big')
        len_b = len(ct).to_bytes(4, 'big')
        header = bytes.fromhex('6d19') + uid_b + ts_b + len_b
        return (header + ct).hex()
    except Exception as e:
        print_tag(f"অথেনটিকেশন টোকেন সমস্যা: {e}", "red")
        return None


async def cHTypE(H):
    if not H: return 'Squid'
    elif H == 1 or H == 3: return 'CLan'
    elif H == 2: return 'PrivaTe'
    return 'Squid'


async def DecodeWhisperMessage(hex_packet):
    packet = bytes.fromhex(hex_packet)
    proto = DEcwHisPErMsG_pb2.DecodeWhisper()
    proto.ParseFromString(packet)
    return proto


async def GeTSQDaTa(D):
    try:
        return D['5']['data']['1']['data'], D['5']['data']['17']['data'], D['5']['data']['31']['data']
    except KeyError:
        return None, None, None


async def get_colorful_message(message_text, message_number):
    color_palette = ["FF0000", "FFFF00", "0000FF", "FF00FF", "00FFFF", "FFA500",
                     "FF1493", "00FF7F", "7B68EE", "FF66CC", "00CED1", "FF69B4",
                     "32CD32", "9370DB", "FF4500", "1E90FF", "ADFF2F", "FF6347"]
    color_index = (message_number - 1) % len(color_palette)
    return f"[C][B][{color_palette[color_index]}]{message_text}"


# ═══════════════════════════════════════════════════════════════
#              ★ PACKET BUILDERS ★
# ═══════════════════════════════════════════════════════════════

async def SEndMsG(H, message, Uid, chat_id, key, iv):
    TypE = await cHTypE(H)
    if TypE == 'Squid': msg_packet = await xSEndMsgsQ(message, chat_id, key, iv, region or "BD")
    elif TypE == 'CLan': msg_packet = await xSEndMsg(message, 1, chat_id, chat_id, key, iv)
    elif TypE == 'PrivaTe': msg_packet = await xSEndMsg(message, 2, Uid, Uid, key, iv)
    return msg_packet


async def SEndPacKeT(OnLinE, ChaT, TypE, PacKeT):
    if TypE == 'ChaT' and ChaT: whisper_writer.write(PacKeT); await whisper_writer.drain()
    elif TypE == 'OnLine': online_writer.write(PacKeT); await online_writer.drain()
    else: return 'সমর্থিত নয়'


async def safe_send_message(chat_type, message, target_uid, chat_id, key, iv, max_retries=3):
    for attempt in range(max_retries):
        try:
            P = await SEndMsG(chat_type, message, target_uid, chat_id, key, iv)
            await SEndPacKeT(whisper_writer, online_writer, 'ChaT', P)
            return True
        except Exception:
            if attempt < max_retries - 1:
                await asyncio.sleep(0.5)
    return False


async def Fixed_ChangeSquad(size, uid, K, V, region):
    fields = {
        1: 17,
        2: {1: int(uid), 2: 1, 3: int(size-1), 4: 62, 5: "\u001a", 8: 5, 13: 329}
    }
    if region.lower() == "ind": packet = '0514'
    elif region.lower() == "bd": packet = "0519"
    else: packet = "0515"
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), packet, K, V)


async def Fixed_SendInvite(size, target_uid, K, V, region):
    fields = {
        1: 2,
        2: {1: int(target_uid), 2: region.upper(), 4: int(size)}
    }
    if region.lower() == "ind": packet = '0514'
    elif region.lower() == "bd": packet = "0519"
    else: packet = "0515"
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), packet, K, V)


async def JoinSq_original(code, K, V):
    skinz = {1: 4, 2: {4: r"\u0001\u0007\t\n\u000b\u0012\u0019 '", 5: str(code), 6: 6, 8: 1,
        9: {1: "08FFF3BE903F27DF0203110111110000006B0003006800169194106F13CF106E4676251411010404dfe9e8b5ca3ca4f96a3119c00000004f03060301cacfa16d",
            2: 130, 3: r"tY_S\u0013\b\u0001M\u0002\u0000T\u0000\u0005\u000e\b\t\u0002\u0000\u0003U\u0003\u0001V\u000fR\u000e\tRQ\u0002\u0004\u0005US\u0003XS\u0005\u0001\u0002\u0011\u0001\u0002JuTAEN\u001e\u0002\u001c\u0002\u001f\u0013\b\u0003M\u001cDbz_Q@}p_QOgsC\u001dYVI\u0004UAAj_ga\u0004\u0012\u0000K\u001d\u0007_t\u0019b\bCx\u0002UeGat\u001fTTCBLER`\u0006\u0001\r\f\u0012\u0006\u0005N^^\u0002acH~r\u0004_\u0003RO|\u000bcd_@~`Rnqrgh\n\u0015\nL\\Nh\u0000~G\u000et\u0000eb]VQ\u0006t^F[ZIGxCdZD\u000b\u0011\u0002OA~LP@\u000fcSDyATQApaT^{|wa]\\\u0001E\u000f\u0013\nJfxve}\u0004J\u0003c{YL\u0007^^yDYQf\bhe\u0005_wg\r\u0010\u0007\bEHpX@||\u0002Z\\uTGyA\u0001JP\u0005t~VkTE\u0000J\\\u000b\u0013\nMr\u0018zTzK}qE]vnvwROuheYvwduvQ\r\u001a\u0005M\u0006z\u001dfXfzvHFc~dXUz}O\u001aB\u0005t\u0002i\u001co_\u0004\u0012\u0003\u0007J\u0006b\u0003\u000eqlfvbEstgu~wB\u0001v@`yI\u0002ZPx\f\u0014\u0003NR\u0002yBZvuD_cd\u0004q]lH]\u0007bD}pCe\t\u0004t\n",
            4: "w^_R", 6: 11, 7: r"\u0014\u0004aqrg\u0015\u0013", 8: "1.132.1", 9: 3, 10: 2,
            11: "\u0003bbSQ6wxegh9qAdV2KyoVleA17yPmYF+yTnOrl+JMknmppeUBe5ZsiHueP2mZZ4KOs6b2Ail1S9z3qIeU9hGFZ2M6PP39/zjIc/RFVPAkgDagySswMVmYaPhkzU5IqNPow2843fyQUz9xI10NdMhl1WiI4Y6wCXBotiUS9wSgujQ4j0fWXUyklCxBWo8r27hyoGSVrPdTPXFMnJJpPRRFFmWqc3fWvMg+BNfxSRJOZRSrkzG0nNvSIJ4uZB2pqAlHIPEYx7bI6zsgwUVDiLZJKTUTyuCGbOd1DegDUFfazFesTG1LJknT5WhgzCsrBIy+f2l+LeJe5DW7wEwNaHambM7ECXcJcLIhB9kJJsW0tFvXkk3HSdcQ8N1K6wjSKWhpkW0kV8Zrjj0jkhS/7AZ6T9GJRIA827YDtTorBvbx1UkXjYrqYI1nSa2GaMexGnqlurc5DE3v1R+mUBI9GqmjEPgTSYVBxyeCdQMHaMXGtspAhvkiO84ToU87sP45pylDEfFOVoc/rcmdzWeqlYPsv6txKRtIHcb0cO+MoVShoU8ZUVRDF3znbqzVrscPIfplBaa79lwvQqzRubLl9XY="},
        11: {1: "IDC4", 2: 281, 3: "ME"}, 13: "fr", 16: "7OR\u0019", 20: r"\b\u0015", 27: r"\bH\u0010\u0003"}}
    return await GeneRaTePk((await CrEaTe_ProTo(skinz)).hex(), '0515', K, V)


async def MahirAccepted(uid, code, K, V, region):
    fields = {1: 4, 2: {1: int(uid), 3: int(uid), 4: r"rYUW\u0017\t\u0007NR\u000f\u0005\u0004\\W\u0002\u000fV\u0004TPQ\u0003\u000f\u0005\u0004]\u0005\u000b\u0000\u0002W\u0005\r\nVY\u0004\u0007\u0007\u0007\u0017\u0001\bNQ\fS\u0005\u000e\u0006\f\u0005\rT\u0002\r\u0000TS\u0007U\u0004X\u0006RY\u0005\u0003\u0003SW\u0000\u000eQ\u0000^\u0014\u0003\u0004JXS\u000f\u0000g{gqfePblEZJp{_xU\bmQW\f\u0007\u000f\u0015\u0007H\\U^CHXh@Ax`\u000f~\rPN~Nz\\\u001fr_ckPU\u000b\u0015\u0005\u0003Ekfp\u07fcY\u0001nWV\u0002\u0005azE~N\u0007HTg\u0007w}@\u0002{\t\u0013\u0001NeNP]DUf|]ugINs{\u0001\\rAgB_\u0004fA]\u0004\r\u001a\u0000HpOv\\\u0005|gS\u0019\\A\u07fWW\u0003\u07fTqFGi\u0004Qr\u0019dW\u0004\u0011\rD\u0002yeZ]A\u0016a\u0007Ungeg\u0007E\\P\u001b\u000b\u0004\u0005dd\ff\r\u000f\u0017\t\u000fNRyZd\u0012tZ\fe\u0007AGv\u07fw]{P\u001c\u07f\u000ff\u0005ZJK\u0004\u0005\u0014\u0001Jgq\u001frymsB\u0001\u000fd`\u001bj~[}\u0004SDZ|IxKB\u0000\n\u0011\u0002J^`tjYN\u0007WQdE[PQ\u0002_{VP`S\t\u07f\u001dP\n\u000f\u000f\u0015\u0004\u0004L{V\u0003@yP[rgJ{Hpk\u0001\u000bw\u0001Agt_\u0003HxPc\u000b\u0017\u0005E`y\ngWoy\u0006S{A\u001b``Y\u0002Xzw}dDWOKsg\t\u0013\u000eNf\u000e\\`\u0005AwJc\u0003BM\u0001^\u0000R\u0002Qoh]tbS~`G\r\u001a\u0004HibAQ\u000f^XNt~kDUWaeaNqcLQ]Py[G\u0004",
            8: 1, 9: {1: "08FBA33CFF105FDD02030A01111100000003000100020000B687046B0D6D2083467625141101030175a63c900e748c3f6a311e04000000ff00040202cacfa16d",
            2: 197, 3: "735154531406054a035305025a0e50560f5100040250020f5e0401520653000303505e0d520302501500064d705548424e1f051a001e12040a441d45677f5a56477574565e4f6274451d585849005a4f456d5b64670c1400496d017842740c670100040069536e72586c02016e657e566b524403081500044d0d515b637f757c19095c7c510b00417f565e5e066f5b584d6e02400a160e4d58496d0177400e750763605c575d0f7d5f475e5f4c407f4b60534b0b140549751e66407a4860726e44400e6103557e515c646f43577106077b60051b0f4b4e474e58457e4f615c01406000051e0361516e7b67614e040102540c1609004a0e40730f62517f446a135179507e706850547f7e7a67795553597c0a1206445b456640046265725c4d505d446d50737b7c42035970486370645e0b12034d506f5c7a1c554f574b0e765a0f0a7364505203477569456c6c420f0a1604014b647149136c186f795f5d78755e550e7842545e53747b08705f7f5d0a14004a08666b5a5b5f00045c7f5e584d72584262705f56055c61475564790515004b76514178587f52797a0f077a070953507d7f4d784f794f667b4256081b0e4a75627d4778417a06717574747c4c78557b4b7a0a697f0e714573600a",
            4: "{Y_R", 6: 13, 7: "1c6f017306741513", 8: "2.126.22", 9: 2, 10: 1,
            11: "036262535136784d584e38742b416456324b796f566c6537392f763672324d4773683377706379634f6b6b6f7447397934523930517432797246474c464c624c777a7747344d4d5257623146756d2b6556777a62597736743973492b787059612f55596e43465a59485235713348705830306c485a6f3632565145574e7145705866414c38734a754646575247386d376f5444566a4c484c576e714c52576f4e653236437a734c346a4144482b71694b55384d71476c5936546669544863716c487a345568463869396a365233366d49774b71746c36714f797568513854367945714b69742f45466d2b3636634b787649304f384d6c41385166454b6253467366477a2f30684e6a543873305369722f3962635a2f4679376c752f61632f366765704d415734566b442b36374f535756473665377a775a79312b797a42334b70632b7571782b577437414d39727761644439575765704570567849526d66654f5847627775787a68574b5664344c49586f415a364b387063647450627953575857455135706a542b653669365a2f6177444a3179356f774d5a534f64487262392b7877424a4d444f7848565a7a483372547a30314a316738517675466b656c3042433746473630683456427041494457487956684e794b4f5145507139467a4a6272686b316146306768766578512f6a2f484767426a5268675134645243372b477a5a687a2b77505967376454746f2b494d56363774642b54435653314234346b4148395a6d415872763758615941626477644e664f533170484875736b7336346f72463452534d3772656345417661484e61484854314c5545686e786a5a616d4d4f303d"},
            10: str(code), 11: {1: "IDC3", 2: 84, 3: "BD"}, 13: "en", 16: "374f5219",
            20: {1: 21}, 23: "a_1477547277882450725", 27: {1: 2, 2: 8}}}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '0515', K, V)


async def leave_channel_req(channel_id, channel_type, key, iv):
    fields = {1: 4, 2: {1: int(channel_id), 2: int(channel_type), 3: "en"}}
    return await GeneRaTePk((await CrEaTe_ProTo(fields)).hex(), '1215', key, iv)


async def animation_packet(animation_id, key, iv):
    fields = {1: 88, 2: {1: {1: int(animation_id)}}}
    packet_hex = (await CrEaTe_ProTo(fields)).hex()
    encrypted = await encrypt_packet(packet_hex, key, iv)
    pl = len(encrypted) // 2
    hl = format(pl, 'x')
    final = "051500" + "0" * (6 - len(hl)) + hl + encrypted
    return bytes.fromhex(final)


async def Look_Changer(bundle_id, key, iv, look_type=1, region="bd"):
    fields = {1: 88, 2: {1: {1: bundle_id, 2: look_type}, 2: 2}}
    packet_hex = (await CrEaTe_ProTo(fields)).hex()
    encrypted = await encrypt_packet(packet_hex, key, iv)
    hl = await DecodE_HeX(len(encrypted) // 2)
    if region.lower() == "ind": pt = "0514"
    elif region.lower() == "bd": pt = "0519"
    else: pt = "0515"
    if len(hl) == 2: h = f"{pt}000000"
    elif len(hl) == 3: h = f"{pt}00000"
    elif len(hl) == 4: h = f"{pt}0000"
    elif len(hl) == 5: h = f"{pt}000"
    else: h = f"{pt}000000"
    return bytes.fromhex(h + hl + encrypted)


# ═══════════════════════════════════════════════════════════════
#              ★ BADGE PACKET & HANDLER (নতুন ছোট ডিজাইন) ★
# ═══════════════════════════════════════════════════════════════
async def request_join_with_badge(target_uid, badge_value, key, iv, region="IND"):
    try:
        avatar_id = int(await xBunnEr())
        fields = {
            1: 33,
            2: {
                1: int(target_uid),
                2: region.upper(),
                3: 1, 4: 1,
                5: bytes([1, 7, 9, 10, 11, 18, 25, 26, 32]),
                6: "RAHAT ",
                7: 330, 8: 1000,
                10: region.upper(),
                11: bytes([49,97,99,52,98,56,48,101,99,102,48,52,55,56,
                          97,52,52,50,48,51,98,102,56,102,97,99,54,49,
                          50,48,102,53]),
                12: 1,
                13: int(target_uid),
                14: {
                    1: 2203434355, 2: 8,
                    3: b"\x10\x15\x08\x0A\x0B\x13\x0C\x0F\x11\x04\x07\x02\x03\x0D\x0E\x12\x01\x05\x06"
                },
                16: 1, 17: 1, 18: 312, 19: 46,
                23: bytes([16, 1, 24, 1]),
                24: avatar_id,
                26: {},
                27: {1: 11, 2: int(bot_uid) if bot_uid else 12999994075, 3: 9999},
                28: {},
                31: {1: 1, 2: int(badge_value)},
                32: int(badge_value),
                34: {
                    1: int(target_uid), 2: 8,
                    3: b"\x0F\x06\x15\x08\x0A\x0B\x13\x0C\x11\x04\x0E\x14\x07\x02\x01\x05\x10\x03\x0D\x12"
                }
            },
            10: "en",
            13: {2: 1, 3: 1}
        }
        proto_hex = (await CrEaTe_ProTo(fields)).hex()
        if region.lower() == "ind": pt = "0514"
        elif region.lower() == "bd": pt = "0519"
        else: pt = "0515"
        return await GeneRaTePk(proto_hex, pt, key, iv)
    except Exception as e:
        print_tag(f"Badge packet error: {e}", "red")
        return None


async def handle_badge_command(cmd, inPuTMsG, uid, chat_id, key, iv, region, chat_type):
    parts = inPuTMsG.strip().split()
    badge_name = {
        "s1": "CRAFTLAND", "s2": "NEW V", "s3": "MODERATOR",
        "s4": "SMALL V", "s5": "PRO BADGE",
    }.get(cmd, "BADGE")

    # ── Usage ──
    if len(parts) < 2:
        msg = (
            f"[B][C][FFD700]✦ RAHAT  ✦\n"
            f"[B][C][FFFFFF]{badge_name}\n"
            f"[B][C][00FFFF]/{cmd} <uid>"
        )
        await safe_send_message(chat_type, msg, uid, chat_id, key, iv)
        return

    target_uid = parts[1].strip()
    if not target_uid.isdigit():
        msg = f"[B][C][FF0000]✦ RAHAT  ✦\n[B][C][FFFFFF]❌ শুধু সংখ্যা দাও"
        await safe_send_message(chat_type, msg, uid, chat_id, key, iv)
        return

    badge_value = BADGE_VALUES.get(cmd, 1048576)

    # ── Processing ──
    proc = (
        f"[B][C][00FFFF]✦ RAHAT  ✦\n"
        f"[B][C][FFFFFF]⏳ {badge_name}\n"
        f"[B][C][FFFFFF]🎯 {target_uid}"
    )
    await safe_send_message(chat_type, proc, uid, chat_id, key, iv)

    try:
        pkt = await request_join_with_badge(target_uid, badge_value, key, iv, region)
        if pkt:
            for i in range(5):
                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', pkt)
                await asyncio.sleep(0.2)
            ok = (
                f"[B][C][00FF00]✦ RAHAT  ✦\n"
                f"[B][C][FFFFFF]✅ {badge_name}\n"
                f"[B][C][FFFFFF]🎯 {target_uid}\n"
                f"[B][C][FFFFFF]📤 5 বার"
            )
            await safe_send_message(chat_type, ok, uid, chat_id, key, iv)
        else:
            fail = f"[B][C][FF0000]✦ RAHAT  ✦\n[B][C][FFFFFF]❌ প্যাকেট ব্যর্থ"
            await safe_send_message(chat_type, fail, uid, chat_id, key, iv)
    except Exception as e:
        err = f"[B][C][FF0000]✦ RAHAT  ✦\n[B][C][FFFFFF]❌ {str(e)[:20]}"
        await safe_send_message(chat_type, err, uid, chat_id, key, iv)


# ═══════════════════════════════════════════════════════════════
#              ★ API CALLS ★
# ═══════════════════════════════════════════════════════════════

async def send_friend_request(target_uid, token, region):
    try:
        encrypted_id = Encrypt_ID(target_uid)
        payload = f"08a7c4839f1e10{encrypted_id}1801"
        kb = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
        ib = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])
        cipher = AES.new(kb, AES.MODE_CBC, ib)
        ep = cipher.encrypt(pad(bytes.fromhex(payload), AES.block_size)).hex()
        url = "https://clientbp.ggpolarbear.com/RequestAddingFriend"
        headers = {"Authorization": f"Bearer {token}", "X-Unity-Version": "2018.4.11f1",
            "X-GA": "v1 1", "ReleaseVersion": "OB55",
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": "Dalvik/2.1.0 (Linux; Android 9)"}
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, data=bytes.fromhex(ep), ssl=False) as r:
                return (True, "✅ ফ্রেন্ড রিকোয়েস্ট পাঠানো হয়েছে") if r.status == 200 else (False, f"❌ স্টেটাস: {r.status}")
    except Exception as e:
        return False, f"❌ ত্রুটি: {str(e)}"


async def remove_friend(target_uid, token, region):
    try:
        import RemoveFriend_Req_pb2
        msg = RemoveFriend_Req_pb2.RemoveFriend()
        msg.AuthorUid = int(admin_uid); msg.TargetUid = int(target_uid)
        kb = bytes([89, 103, 38, 116, 99, 37, 68, 69, 117, 104, 54, 37, 90, 99, 94, 56])
        ib = bytes([54, 111, 121, 90, 68, 114, 50, 50, 69, 51, 121, 99, 104, 106, 77, 37])
        cipher = AES.new(kb, AES.MODE_CBC, ib)
        eb = cipher.encrypt(pad(msg.SerializeToString(), AES.block_size))
        url = "https://clientbp.ggpolarbear.com/RemoveFriend"
        headers = {'Authorization': f"Bearer {token}", 'User-Agent': "Dalvik/2.1.0 (Linux; Android 9)",
            'Content-Type': "application/x-www-form-urlencoded", 'X-Unity-Version': "2018.4.11f1",
            'X-GA': "v1 1", 'ReleaseVersion': "OB55"}
        async with aiohttp.ClientSession() as session:
            async with session.post(url, data=eb, headers=headers, ssl=False) as r:
                return (True, "✅ ফ্রেন্ড রিমুভ করা হয়েছে") if r.status == 200 else (False, f"❌ স্টেটাস: {r.status}")
    except Exception as e:
        return False, f"❌ ত্রুটি: {str(e)}"


async def check_banned(player_id):
    try:
        url = f"https://ff.garena.com/api/antihack/check_banned?lang=en&uid={player_id}"
        headers = {"User-Agent": "Mozilla/5.0 (Linux; Android 10)", "Accept": "application/json",
            "referer": "https://ff.garena.com/en/support/",
            "x-requested-with": "B6FksShzIgjfrYImLpTsadjS86sddhFH"}
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers, ssl=False) as r:
                if r.status == 200:
                    return True, await r.json()
                return False, f"ব্যর্থ: {r.status}"
    except Exception as e:
        return False, f"ত্রুটি: {str(e)}"


async def get_player_info(player_id):
    try:
        url = f"https://nirob-x-info.vercel.app/info?uid={player_id}"
        async with aiohttp.ClientSession() as session:
            async with session.get(url, ssl=False) as r:
                if r.status == 200:
                    return True, await r.json()
                return False, f"ব্যর্থ: {r.status}"
    except Exception as e:
        return False, f"ত্রুটি: {str(e)}"


def format_player_info(data):
    basic = data.get("basicInfo", {}); clan = data.get("clanBasicInfo", {})
    captain = data.get("captainBasicInfo", {}); pet = data.get("petInfo", {})
    social = data.get("socialInfo", {}); credit = data.get("creditScoreInfo", {})
    diamond = data.get("diamondCostRes", {})
    def x(v): return str(v) if v else "0"
    m1 = f"[b][c]{get_random_color()} 🎮 প্লেয়ার ইনফো\n[b][c][FFFFFF]নাম : {captain.get('nickname', basic.get('nickname', 'অজানা'))}\n[b][c][FFFFFF]ইউআইডি : {x(captain.get('accountId', basic.get('accountId', '0')))}\n[b][c][FFFFFF]লাইক : {x(captain.get('liked', basic.get('liked', '0')))}\n[b][c][FFFFFF]লেভেল : {captain.get('level', basic.get('level', '0'))}\n[b][c][FFFFFF]রিজিওন : {captain.get('region', basic.get('region', 'অজানা'))}"
    m2 = f"[b][c]{get_random_color()} 🏰 গিল্ড ইনফো\n[b][c][FFFFFF]গিল্ড : {clan.get('clanName', 'কোন গিল্ড নেই')}\n[b][c][FFFFFF]গিল্ড আইডি : {x(clan.get('clanId', '0'))}\n[b][c][FFFFFF]লিডার : {x(clan.get('captainId', 'অজানা'))}\n[b][c][FFFFFF]সদস্য : {clan.get('memberNum', '0')}/{clan.get('capacity', '0')}\n[b][c][FFFFFF]লেভেল : {clan.get('clanLevel', '0')}"
    m3 = f"[b][c]{get_random_color()} ℹ️ অতিরিক্ত তথ্য\n[b][c][FFFFFF]পেট : {pet.get('name', 'N/A')} (Lv {pet.get('level', 'N/A')})\n[b][c][FFFFFF]ক্রেডিট : {credit.get('creditScore', 'N/A')}\n[b][c][FFFFFF]ডায়মন্ড : {diamond.get('diamondCost', 'N/A')}\n[b][c][FFFFFF]বায়ো : {social.get('signature', 'N/A')}"
    return m1, m2, m3


def format_check_result(data):
    try:
        return f"[b][c]{get_random_color()} 🔍 ব্যান চেক\n[b][c][FFFFFF]ধরন: {data.get('ban_type', 'অজানা')}\n[b][c][FFFFFF]সময়কাল: {data.get('ban_duration', 'অজানা')}"
    except Exception as e:
        return f"[b][c]ত্রুটি: {str(e)}"


# ═══════════════════════════════════════════════════════════════
#              ★ EVO CYCLE LOOP ★
# ═══════════════════════════════════════════════════════════════

async def evo_gun_cycle(uids, evo_ids_list, key, iv, region):
    global evo_cycle_running
    while evo_cycle_running:
        for emote_id in evo_ids_list:
            if not evo_cycle_running: break
            for uid_str in uids:
                try:
                    H = await Emote_k(int(uid_str), int(emote_id), key, iv, region)
                    await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                except Exception:
                    pass
            if evo_cycle_running:
                for i in range(5):
                    if not evo_cycle_running: break
                    await asyncio.sleep(1)
        if evo_cycle_running:
            await asyncio.sleep(2)


# ═══════════════════════════════════════════════════════════════
#              ★ INVITE WELCOME MESSAGE ★
# ═══════════════════════════════════════════════════════════════

WELCOME_DELAY = 3
_welcomed = {}

async def send_welcome(chat_code, key, iv):
    try:
        now = time.time()
        if now - _welcomed.get(chat_code, 0) < 60:
            return
        _welcomed[chat_code] = now
        await asyncio.sleep(WELCOME_DELAY)
        msg = (
"[B][C][B][C][FF00FF] Welcome To RAHAT TCP BOT\n"
            "[B][C][00FFFF]New Updateএর জন্য Telegram এ Joinকরে রাখো\n"
            "[B][C][FFD700] Telegram:@CODEX_RM"
        )
        await safe_send_message(0, msg, None, chat_code, key, iv)
    except Exception:
        pass


# ═══════════════════════════════════════════════════════════════
#              ★ TCP ONLINE HANDLER ★
# ═══════════════════════════════════════════════════════════════

async def TcPOnLine(ip, port, key, iv, AutHToKen, reconnect_delay=0.5):
    global online_writer, whisper_writer, region, bot_uid
    while True:
        try:
            reader, writer = await asyncio.open_connection(ip, int(port))
            online_writer = writer
            token_bytes = bytes.fromhex(AutHToKen) if isinstance(AutHToKen, str) else AutHToKen
            writer.write(token_bytes); await writer.drain()
            print_tag(f"অনলাইন সার্ভারে সংযুক্ত: {ip}:{port}", "green")
            while True:
                data = await reader.read(9999)
                if not data: break
                hex_data = data.hex()
                if not hex_data.startswith("0500"): continue
                try: packet_json = json.loads(await DeCode_PackEt(hex_data[10:]))
                except Exception: continue

                try:
                    if ('5' in packet_json and 'data' in packet_json['5'] and '1' in packet_json['5']['data'] and '8' in packet_json['5']['data']):
                        owner = packet_json['5']['data']['1']['data']
                        code = packet_json['5']['data']['8']['data']
                        print_tag(f"স্কোয়াড ইনভাইট: {owner}", "yellow")
                        join_pkt = await MahirAccepted(owner, code, key, iv, region)
                        if join_pkt and online_writer:
                            await SEndPacKeT(whisper_writer, online_writer, 'OnLine', join_pkt)
                except Exception:
                    pass

                try:
                    uid_g, chat_code, squad_code = await GeTSQDaTa(packet_json)
                    if uid_g is not None:
                        INV_JOIN = await AutH_Chat(3, uid_g, chat_code, key, iv)
                        await SEndPacKeT(whisper_writer, online_writer, 'ChaT', INV_JOIN)
                        asyncio.create_task(send_welcome(uid_g, key, iv))
                except Exception:
                    pass

                try:
                    if packet_json.get('4', {}).get('data') == 8:
                        f5 = packet_json.get('5', {}).get('data', {})
                        if f5.get('2', {}).get('data') == 5:
                            chat_code = f5.get('17', {}).get('data')
                            if chat_code is not None:
                                LeAvE = await leave_channel_req(chat_code, 3, key, iv)
                                await SEndPacKeT(whisper_writer, online_writer, 'ChaT', LeAvE)
                                print_tag("কিক হয়েছে! চ্যানেল ছেড়ে যাওয়া হয়েছে", "red")
                except Exception:
                    pass
            writer.close(); await writer.wait_closed(); online_writer = None
        except Exception as e:
            print_tag(f"অনলাইন সার্ভার সমস্যা: {ip}:{port} - {e}", "red")
            online_writer = None
        await asyncio.sleep(reconnect_delay)


# ═══════════════════════════════════════════════════════════════
#              ★ TCP CHAT HANDLER ★
# ═══════════════════════════════════════════════════════════════

async def TcPChaT(ip, port, AutHToKen, key, iv, login_data, ready_event, region, reconnect_delay=0.5):
    global whisper_writer, online_writer, ToKen, bot_uid, bot_enabled
    global evo_cycle_running, evo_cycle_task

    print_tag(f"{region} → চ্যাট সার্ভারে সংযুক্ত হচ্ছে...", "cyan")
    while True:
        try:
            reader, writer = await asyncio.open_connection(ip, int(port))
            whisper_writer = writer
            bytes_payload = bytes.fromhex(AutHToKen) if isinstance(AutHToKen, str) else AutHToKen
            whisper_writer.write(bytes_payload); await whisper_writer.drain()
            ready_event.set()
            print_tag(f"চ্যাট সার্ভারে সংযুক্ত: {ip}:{port}", "green")

            clan_id = login_data.get("clan_id", 0)
            clan_data = login_data.get("clan_data", "")
            if clan_id:
                try:
                    pK = await AuthClan(int(clan_id), str(clan_data), key, iv)
                    if whisper_writer:
                        whisper_writer.write(pK)
                        await whisper_writer.drain()
                        print_tag(f"গিল্ড অথেনটিকেশন সফল! গিল্ড আইডি: {clan_id}", "green")
                except Exception as e:
                    print_tag(f"গিল্ড অথেনটিকেশন ব্যর্থ: {e}", "red")

            while True:
                data = await reader.read(9999)
                if not data: break
                if not data.hex().startswith("120000"): continue
                try:
                    response = await DecodeWhisperMessage(data.hex()[10:])
                    uid = response.Data.uid
                    chat_id = response.Data.Chat_ID
                    XX = response.Data.chat_type
                    inPuTMsG = response.Data.msg.lower()
                except Exception:
                    continue

                if not bot_enabled and not inPuTMsG.strip().startswith('/on'):
                    if inPuTMsG.strip() != '/on': continue

                # ═══════════════════════════════════════════════
                # HELP (আগের মতোই)
                # ═══════════════════════════════════════════════
                if inPuTMsG.strip() in ("/help", "help", "bot help"):
                    c = get_random_color()
                    box1 = f"""
[B][C][FF00FF]╭━━━━━━━━━━━━━━━╮
[B][C][00FFFF]       ⚡ RAHAT  ⚡
[B][C][FFD700]╰━━━━━━━━━━━━━━━╯

[B][C][00FFFF]➤ [FF4FA3]JOIN SQUAD       : [FFD700]/join <code>
[B][C][FFD700]➤ [8A5CFF]LEAVE SQUAD      : [00FF99]/exit
[B][C][FF8C32]➤ [00FFFF]3-PLAYER TEAM    : [FF4FA3]/3
[B][C][00FF99]➤ [FFD700]5-PLAYER TEAM    : [8A5CFF]/5
[B][C][FF4FA3]➤ [00FFFF]6-PLAYER TEAM    : [FFD700]/6

[B][C][FF00FF]━━━━━━━━━━━━━━━"""
                    await safe_send_message(XX, box1, uid, chat_id, key, iv)
                    await asyncio.sleep(0.5)

                    c = get_random_color()
                    box2 = f"""
[B][C][FF00FF]╭━━━━━━━━━━━━━━━╮
[B][C][00FFFF]       ⚡ RAHAT ⚡
[B][C][FFD700]╰━━━━━━━━━━━━━━━╯

[B][C][00FFFF]➤ [FF4FA3]EVO EMOTE        : [FFD700]/evo <uid> <num>
[B][C][FFD700]➤ [8A5CFF]EVO CYCLE        : [00FF99]/evos
[B][C][FF8C32]➤ [00FFFF]STOP EVO CYCLE   : [FF4FA3]/sevos
[B][C][00FF99]➤ [FFD700]SEND BUNDLE      : [8A5CFF]/b <1-12>
[B][C][FF4FA3]➤ [00FFFF]SEND EMOTE NAME  : [FFD700]/e <name>

[B][C][FF00FF]━━━━━━━━━━━━━━━"""
                    await safe_send_message(XX, box2, uid, chat_id, key, iv)
                    await asyncio.sleep(0.5)

                    c = get_random_color()
                    box3 = f"""
[B][C][FF00FF]╭━━━━━━━━━━━━━━━╮
[B][C][00FFFF]       ⚡ RAHAT  ⚡
[B][C][FFD700]╰━━━━━━━━━━━━━━━╯

[B][C][00FFFF]➤ [FF4FA3]SEND EMOTE NUM   : [FFD700]/e <num>
[B][C][FFD700]➤ [8A5CFF]LOVE MSG         : [00FF99]/love <name>
[B][C][FF8C32]➤ [00FFFF]GAALI            : [FF4FA3]/gali <name>
[B][C][00FF99]➤ [FFD700]ROAST            : [8A5CFF]/rt <name>
[B][C][FF4FA3]➤ [00FFFF]PRAISE           : [FFD700]/praisa <name>
[B][C][FFD700]➤ [8A5CFF]S5 PRO BADGE     : [00FF99]/s5 <uid>

[B][C][FF00FF]━━━━━━━━━━━━━━━"""
                    await safe_send_message(XX, box3, uid, chat_id, key, iv)
                    await asyncio.sleep(0.5)

                    c = get_random_color()
                    box4 = f"""
[B][C][FF00FF]╭━━━━━━━━━━━━━━━╮
[B][C][00FFFF]       ⚡ RAHAT  ⚡
[B][C][FFD700]╰━━━━━━━━━━━━━━━╯

[B][C][00FFFF]➤ [FF4FA3]LOVE LTR         : [FFD700]/later <name>
[B][C][FFD700]➤ [8A5CFF]LUCK             : [00FF99]/luck <name>
[B][C][FF8C32]➤ [00FFFF]JOKE             : [FF4FA3]/joke
[B][C][00FF99]➤ [FFD700]QUIZ             : [8A5CFF]/quiz
[B][C][FF4FA3]➤ [00FFFF]DICE ROLL        : [FFD700]/roll

[B][C][FF00FF]━━━━━━━━━━━━━━━"""
                    await safe_send_message(XX, box4, uid, chat_id, key, iv)
                    await asyncio.sleep(0.5)

                    c = get_random_color()
                    box5 = f"""
[B][C][FF00FF]╭━━━━━━━━━━━━━━━╮
[B][C][00FFFF]       ⚡ RAHAT  ⚡
[B][C][FFD700]╰━━━━━━━━━━━━━━━╯

[B][C][00FFFF]➤ [FF4FA3]RASHI            : [FFD700]/zodiac
[B][C][FFD700]➤ [8A5CFF]WEATHER          : [00FF99]/weather
[B][C][FF8C32]➤ [00FFFF]TRUTH            : [FF4FA3]/truth
[B][C][00FF99]➤ [FFD700]DARE             : [8A5CFF]/dare
[B][C][FF4FA3]➤ [00FFFF]CALCULATOR       : [FFD700]/mth <expr>
[B][C][00FFFF]➤ [FF4FA3]S4 SMALL V-BADGE : [FFD700]/s4 <uid>

[B][C][FF00FF]━━━━━━━━━━━━━━━"""
                    await safe_send_message(XX, box5, uid, chat_id, key, iv)
                    await asyncio.sleep(0.5)

                    c = get_random_color()
                    box6 = f"""
[B][C][FF00FF]╭━━━━━━━━━━━━━━━╮
[B][C][00FFFF]       ⚡ RAHAT  ⚡
[B][C][FFD700]╰━━━━━━━━━━━━━━━╯

[B][C][00FFFF]➤ [FF4FA3]PLAYER INFO      : [FFD700]/info <uid>
[B][C][FFD700]➤ [8A5CFF]BAN CHECK        : [00FF99]/check <uid>
[B][C][FF8C32]➤ [00FFFF]AI CHAT          : [FF4FA3]/ai <question>
[B][C][00FF99]➤ [FFD700]YOUTUBE INFO     : [8A5CFF]/yt <channel>
[B][C][FF4FA3]➤ [00FFFF]TIKTOK INFO      : [FFD700]/tt <username>

[B][C][FF00FF]━━━━━━━━━━━━━━━"""
                    await safe_send_message(XX, box6, uid, chat_id, key, iv)
                    await asyncio.sleep(0.5)

                    c = get_random_color()
                    box7 = f"""
[B][C][FF00FF]╭━━━━━━━━━━━━━━━╮
[B][C][00FFFF]       ⚡ RAHAT  ⚡
[B][C][FFD700]╰━━━━━━━━━━━━━━━╯

[B][C][00FFFF]➤ [FF4FA3]ADD FRIEND       : [FFD700]/add <uid>
[B][C][FFD700]➤ [8A5CFF]REMOVE FRIEND    : [00FF99]/remove <uid>
[B][C][FF8C32]➤ [00FFFF]S1 CRAFTLAND     : [FF4FA3]/s1 <uid>
[B][C][00FF99]➤ [FFD700]S2 NEW V-BADGE   : [8A5CFF]/s2 <uid>
[B][C][FF4FA3]➤ [00FFFF]S3 MODERATOR     : [FFD700]/s3 <uid>

[B][C][FF00FF]━━━━━━━━━━━━━━━"""
                    await safe_send_message(XX, box7, uid, chat_id, key, iv)
                    await asyncio.sleep(0.5)

                    c = get_random_color()
                    box9 = f"""
[B][C][00FFFF]██████╗ █████╗ ██╗  ██╗ █████╗ ████████╗
[B][C][00FFFF]██╔══██╗██╔══██╗██║  ██║██╔══██╗╚══██╔══╝
[B][C][FF00FF]██████╔╝███████║███████║███████║   ██║
[B][C][FF00FF]██╔══██╗██╔══██║██╔══██║██╔══██║   ██║
[B][C][FFD700]██║  ██║██║  ██║██║  ██║██║  ██║   ██║
[B][C][FFD700]╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝"""
                    await safe_send_message(XX, box9, uid, chat_id, key, iv)
                    await asyncio.sleep(0.5)

                    c = get_random_color()
                    box_badge = f"""
https://www.pella.app/home"""
                    await safe_send_message(XX, box_badge, uid, chat_id, key, iv)
                    await asyncio.sleep(0.5)

                    c = get_random_color()
                    box10 = f"""
https://www.pella.app/home"""
                    await safe_send_message(XX, box10, uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # ON/OFF
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip() == '/on':
                    if str(uid) != admin_uid:
                        await safe_send_message(XX, f"[B][C][FF0000]❌ শুধু অ্যাডমিন /on ব্যবহার করতে পারবে", uid, chat_id, key, iv)
                    else:
                        bot_enabled = True
                        await safe_send_message(XX, f"[B][C][FFFFFF]✅ বট এখন চালু হয়েছে", uid, chat_id, key, iv)

                elif inPuTMsG.strip() == '/off':
                    if str(uid) != admin_uid:
                        await safe_send_message(XX, f"[B][C][FF0000]❌ শুধু অ্যাডমিন /off ব্যবহার করতে পারবে", uid, chat_id, key, iv)
                    else:
                        bot_enabled = False
                        await safe_send_message(XX, f"[B][C][FF0000]⛔ বট এখন বন্ধ করা হয়েছে", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # CREATE TEAM & INVITE (/3, /5, /6)
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip() in ('/3', '/5', '/6'):
                    mode_size = int(inPuTMsG.strip()[1])
                    await safe_send_message(XX, f"[B][C][00FFFF]{mode_size} জনের টিম তৈরি করা হচ্ছে...\n", uid, chat_id, key, iv)
                    try:
                        PAc = await OpEnSq(key, iv, region)
                        await SEndPacKeT(whisper_writer, online_writer, 'OnLine', PAc)
                        await asyncio.sleep(1.0)

                        C = await Fixed_ChangeSquad(mode_size, uid, key, iv, region)
                        await SEndPacKeT(whisper_writer, online_writer, 'OnLine', C)
                        await asyncio.sleep(1.0)

                        V = await Fixed_SendInvite(mode_size, uid, key, iv, region)
                        await SEndPacKeT(whisper_writer, online_writer, 'OnLine', V)
                        await asyncio.sleep(1.0)

                        E = await ExiT(None, key, iv)
                        await asyncio.sleep(2.0)
                        await SEndPacKeT(whisper_writer, online_writer, 'OnLine', E)

                        await safe_send_message(XX, f"[B][C][00FF00]সফল! {mode_size} জনের টিমের ইনভাইট আপনার কাছে পাঠানো হয়েছে!\n", uid, chat_id, key, iv)
                    except Exception as e:
                        print_tag(f"Error in /{mode_size}: {e}", "red")

                # ═══════════════════════════════════════════════
                # JOIN
                # ═══════════════════════════════════════════════
                elif inPuTMsG.startswith('/join '):
                    try:
                        code = inPuTMsG.split('/join ')[1].strip()
                        EM = await JoinSq_original(code, key, iv)
                        await SEndPacKeT(whisper_writer, online_writer, 'OnLine', EM)
                        await safe_send_message(XX, f"[B][C]{get_random_color()}\n✅ স্কোয়াডে জয়েন করা হয়েছে: {code}", uid, chat_id, key, iv)
                    except Exception as e:
                        print_tag(f"স্কোয়াড জয়েনে সমস্যা: {e}", "red")

                # ═══════════════════════════════════════════════
                # EXIT
                # ═══════════════════════════════════════════════
                elif inPuTMsG.startswith('/exit') or inPuTMsG.startswith('/leave'):
                    await SEndPacKeT(whisper_writer, online_writer, 'OnLine', await ExiT(uid, key, iv))
                    await safe_send_message(XX, f"[B][C]{get_random_color()}\n✅ স্কোয়াড ত্যাগ করা হয়েছে", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # EVO CYCLE
                # ═══════════════════════════════════════════════
                elif inPuTMsG.startswith('/evos'):
                    parts = inPuTMsG.strip().split()
                    uids = [str(uid)]
                    for p in parts[1:]:
                        if p.isdigit() and len(p) >= 7: uids.append(p)
                    if evo_cycle_task and not evo_cycle_task.done():
                        evo_cycle_running = False
                        evo_cycle_task.cancel()
                        await asyncio.sleep(0.3)
                    evo_cycle_running = True
                    evo_cycle_task = asyncio.create_task(evo_gun_cycle(uids, EVO_IDS, key, iv, region))
                    await safe_send_message(XX, f"[B][C][FFFFFF]✅ ইভো সাইকেল চালু হয়েছে", uid, chat_id, key, iv)

                elif inPuTMsG.strip() == '/sevos':
                    if evo_cycle_task and not evo_cycle_task.done():
                        evo_cycle_running = False
                        evo_cycle_task.cancel()
                        await safe_send_message(XX, f"[B][C][FFFFFF]✅ ইভো সাইকেল বন্ধ করা হয়েছে", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # BADGE COMMANDS (/s1 – /s5) — নতুন ছোট ডিজাইন
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/s1'):
                    await handle_badge_command('s1', inPuTMsG, uid, chat_id, key, iv, region, XX)

                elif inPuTMsG.strip().startswith('/s2'):
                    await handle_badge_command('s2', inPuTMsG, uid, chat_id, key, iv, region, XX)

                elif inPuTMsG.strip().startswith('/s3'):
                    await handle_badge_command('s3', inPuTMsG, uid, chat_id, key, iv, region, XX)

                elif inPuTMsG.strip().startswith('/s4'):
                    await handle_badge_command('s4', inPuTMsG, uid, chat_id, key, iv, region, XX)

                elif inPuTMsG.strip().startswith('/s5'):
                    await handle_badge_command('s5', inPuTMsG, uid, chat_id, key, iv, region, XX)

                # ═══════════════════════════════════════════════
                # EVO EMOTE
                # ═══════════════════════════════════════════════
                elif inPuTMsG.startswith('/evo ') and not inPuTMsG.startswith('/evos'):
                    parts = inPuTMsG.strip().split()
                    try:
                        if len(parts) < 3:
                            await safe_send_message(XX, f"[B][C][FF0000]ব্যবহার: /evo <uid> <emote_number>", uid, chat_id, key, iv)
                            continue
                        emote_key = parts[-1].lower().strip()
                        uids_l = [p for p in parts[1:-1] if p.isdigit()]
                        if not uids_l:
                            await safe_send_message(XX, f"[B][C][FF0000]❌ কমপক্ষে একটি UID দাও", uid, chat_id, key, iv)
                            continue
                        emote_id = None
                        if emote_key in GENERAL_EMOTES_MAP:
                            emote_id = GENERAL_EMOTES_MAP[emote_key]
                        elif emote_key.isdigit() and int(emote_key) in EMOTE_MAP:
                            emote_id = EMOTE_MAP[int(emote_key)]
                        if emote_id is None:
                            await safe_send_message(XX, f"[B][C][FF0000]❌ ইমোট '{emote_key}' পাওয়া যায়নি", uid, chat_id, key, iv)
                            continue
                        for t in uids_l:
                            try:
                                H = await Emote_k(int(t), int(emote_id), key, iv, region)
                                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                await asyncio.sleep(0.1)
                            except Exception:
                                pass
                        await safe_send_message(XX, f"[B][C][FFFFFF]✅ ইভো ইমোট {emote_key} পাঠানো হয়েছে", uid, chat_id, key, iv)
                    except Exception as e:
                        print_tag(f"ইভো সমস্যা: {e}", "red")

                # ═══════════════════════════════════════════════
                # BUNDLE
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/b '):
                    parts = inPuTMsG.strip().split()
                    bundle_ids = {"1": 914000002, "2": 914000003, "3": 914038001, "4": 914039001, "5": 914042001, "6": 914044001, "7": 914047001, "8": 914047002, "9": 914048001, "10": 914050001, "11": 914051001, "12": 914053001}
                    if len(parts) < 2:
                        await safe_send_message(XX, f"[B][C][FFFFFF]ব্যবহার: /b <১-১২>", uid, chat_id, key, iv)
                    elif parts[1] in bundle_ids:
                        bid = bundle_ids[parts[1]]
                        try:
                            anim_pkt = await animation_packet(bid, key, iv)
                            if anim_pkt and online_writer:
                                online_writer.write(anim_pkt); await online_writer.drain()
                            await asyncio.sleep(3)
                            b_pkt = await Look_Changer(bid, key, iv, look_type=1, region=region)
                            if b_pkt and online_writer:
                                online_writer.write(b_pkt); await online_writer.drain()
                            await safe_send_message(XX, f"[B][C][FFFFFF]✅ বান্ডেল {parts[1]} পাঠানো হয়েছে!", uid, chat_id, key, iv)
                        except Exception as e:
                            print_tag(f"বান্ডেল সমস্যা: {e}", "red")
                    else:
                        await safe_send_message(XX, f"[B][C][FF0000]❌ বান্ডেল খুঁজে পাওয়া যায়নি", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /e — ইমোট
                # ═══════════════════════════════════════════════
                elif inPuTMsG.startswith('/e '):
                    parts = inPuTMsG.strip().split()
                    try:
                        if len(parts) < 2:
                            await safe_send_message(XX, f"[B][C][FF0000]ব্যবহার: /e <number> অথবা /e <uid> <number>", uid, chat_id, key, iv)
                            continue
                        last = parts[-1].lower().strip()
                        is_num = last in GENERAL_EMOTES_MAP
                        is_name = last in NAME_EMOTES
                        if not (is_num or is_name):
                            await safe_send_message(XX, f"[B][C][FF0000]❌ ইমোট '{last}' পাওয়া যায়নি", uid, chat_id, key, iv)
                            continue
                        tgt_uids = []
                        if len(parts) == 2:
                            tgt_uids.append(int(uid))
                        else:
                            for p in parts[1:-1]:
                                if p.isdigit():
                                    tgt_uids.append(int(p))
                        emote_id = GENERAL_EMOTES_MAP.get(last) if is_num else NAME_EMOTES.get(last)
                        sc = 0
                        for t in tgt_uids:
                            try:
                                H = await Emote_k(t, int(emote_id), key, iv, region)
                                await SEndPacKeT(whisper_writer, online_writer, 'OnLine', H)
                                sc += 1
                                await asyncio.sleep(0.1)
                            except Exception:
                                pass
                        if sc > 0:
                            await safe_send_message(XX, f"[B][C][FFFFFF]✅ {sc} জনকে ইমোট পাঠানো হয়েছে", uid, chat_id, key, iv)
                    except Exception as e:
                        print_tag(f"ইমোট সমস্যা: {e}", "red")

                # ═══════════════════════════════════════════════
                # /love
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/love '):
                    try:
                        name = inPuTMsG.strip()[6:].strip()
                        msgs = [
                            f"[B][C][FF1493]❤️ {name} তুমি আমার জান! ❤️",
                            f"[B][C][FF66CC]💕 {name} তোমাকে ছাড়া কিছু নেই! 💕",
                            f"[B][C][FF00FF]💖 {name} তুমিই আমার সব! 💖",
                            f"[B][C][FF69B4]💗 {name} তুমি আমার দুনিয়া! 💗",
                            f"[B][C][FF1493]💘 {name} আমি তোমাকে অনেক ভালোবাসি! 💘",
                            f"[B][C][FF66CC]💝 {name} তুমি আমার জীবন! 💝",
                        ]
                        for m in msgs:
                            await safe_send_message(XX, m, uid, chat_id, key, iv)
                            await asyncio.sleep(1.5)
                    except Exception as e:
                        print_tag(f"ভালোবাসা সমস্যা: {e}", "red")

                # ═══════════════════════════════════════════════
                # /gali
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/gali '):
                    try:
                        name = inPuTMsG.strip()[6:].strip()
                        blocked = ["MAYBERM", "RAHAT ", "maybeRahat"]
                        if name.lower() in blocked:
                            await safe_send_message(XX, f"[B][C][FF0000]⚠️ বট মালিককে টার্গেট করা যাবে না!", uid, chat_id, key, iv)
                            continue
                        msgs = [
                            f"[B][C][FF0000]{name} খা🫨নক🫨ির বা🫨চ🫨্চা! 🤬",
                            f"[B][C][FF0000]{name} নো😮ংরা নাল😮ার কী😮ট! 🐛",
                            f"[B][C][FF0000]{name} ভো😮স😮ড়ি😮র! 💢",
                            f"[B][C][FF0000]{name} মা😮দার😮চো😮দ! 😡",
                            f"[B][C][FF0000]{name} ভা😮ড়ু😮য়া! 🤬",
                            f"[B][C][FF0000]{name} র🫨ান্ড😮ির বা😮চ্চা! 😤",
                            f"[B][C][FF0000]{name} নালা😮য়ে😮ক কু😮ত্তা! 🐕",
                            f"[B][C][FF0000]{name} হ😮ার😮াম😮ী! 💀",
                        ]
                        for m in msgs:
                            await safe_send_message(XX, m, uid, chat_id, key, iv)
                            await asyncio.sleep(1.5)
                    except Exception as e:
                        print_tag(f"গালি সমস্যা: {e}", "red")

                # ═══════════════════════════════════════════════
                # /rt (Roast)
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/rt '):
                    try:
                        name = inPuTMsG.strip()[4:].strip()
                        msgs = [
                            f"[B][C][FF0000]😆 {name} তো বট, বট! 🤖",
                            f"[B][C][FF0000]🎮 {name} তো ট্রেনিং গ্রাউন্ডের পুতুল! 🗿",
                            f"[B][C][FF0000]💩 {name} এর হেডশট রেট মাইনাসে! 📉",
                            f"[B][C][FF0000]🏃 {name} তো শত্রু দেখে পালায়! 🏃‍♂️",
                            f"[B][C][FF0000]😂 {name} তো ফ্রি ফায়ারের সবচেয়ে বড় নুব! 🎯",
                            f"[B][C][FF0000]🤣 {name} এর গেমপ্লে দেখে বটরা হাসে! 😂",
                        ]
                        for m in msgs:
                            await safe_send_message(XX, m, uid, chat_id, key, iv)
                            await asyncio.sleep(1.5)
                    except Exception as e:
                        print_tag(f"রোস্ট সমস্যা: {e}", "red")

                # ═══════════════════════════════════════════════
                # /praisa
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/praisa '):
                    try:
                        name = inPuTMsG.strip()[8:].strip()
                        msgs = [
                            f"[B][C][FFFFFF]🌟 {name} তুমি অসাধারণ মানুষ! 🌟",
                            f"[B][C][FFFFFF]🔥 {name} তোমার পরিশ্রম একদিন রঙ দেবে! 🔥",
                            f"[B][C][FFFFFF]💎 {name} তুমি ইউনিক! 💎",
                            f"[B][C][FFFFFF]🚀 {name} তোমার ভবিষ্যৎ উজ্জ্বল! 🚀",
                            f"[B][C][FFFFFF]👑 {name} তুমি লিডার হওয়ার যোগ্য! 👑",
                            f"[B][C][FFFFFF]🌈 {name} তোমার হাসি সবার দিন ভালো করে দেয়! 🌈",
                        ]
                        for m in msgs:
                            await safe_send_message(XX, m, uid, chat_id, key, iv)
                            await asyncio.sleep(0.8)
                    except Exception as e:
                        print_tag(f"প্রশংসা সমস্যা: {e}", "red")

                # ═══════════════════════════════════════════════
                # /later
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/later '):
                    try:
                        name = inPuTMsG.strip()[7:].strip()
                        msg = f"[B][C][FF1493]💌 প্রিয় {name} 💌\n\nতোমার স্মৃতিতে দিন কেটে যায়,\nতোমাকে ছাড়া মন কাঁদে,\nতুমিই তো সে, যার জন্য,\nএই মন প্রতিক্ষণ ধকধক করে।\n\n💕 তোমার চিরকাল 💕"
                        await safe_send_message(XX, msg, uid, chat_id, key, iv)
                    except Exception as e:
                        print_tag(f"প্রেমপত্র সমস্যা: {e}", "red")

                # ═══════════════════════════════════════════════
                # /joke
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip() == '/joke':
                    jokes = [
                        "এক ছেলে ডাক্তারের কাছে গেল:\nডাক্তার: কী হয়েছে?\nছেলে: স্যার, যখন হাঁটি তখন ব্যথা হয়।\nডাক্তার: তাহলে হাঁটবেন না!\n😂😂",
                        "শিক্ষক: হোমওয়ার্ক কেন করনি?\nছাত্র: স্যার, কারেন্ট চলে গিয়েছিল।\nশিক্ষক: দিনে কেন করনি?\nছাত্র: দিনে তো ঘুম আসে।\n🤣",
                        "বস: তুমি ৫ বছরে কী শিখলে?\nকর্মচারী: স্যার, ৫ বছরে আমি শিখলাম যে ৫ বছর নষ্ট হয়ে গেছে!\n🤣🤣",
                        "বাচ্চা: মা, আমাকে একটা ভাই চাই।\nমা: ঠিক আছে, ভগবানের কাছে চাও।\nবাচ্চা: না, বাবার কাছে চাওয়াও, উনি ভগবানের চেয়েও বেশি দেন!\n😱😂",
                    ]
                    joke = random.choice(jokes)
                    await safe_send_message(XX, f"[B][C][FFFFFF]😂 জোকস 😂\n\n{joke}", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /luck
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/luck '):
                    try:
                        name = inPuTMsG.strip()[6:].strip().title()
                        predictions = [
                            f"🌟 {name} তুমি শীঘ্রই বড় সাফল্য পাবে!",
                            f"💰 {name} তোমার জীবনে অনেক টাকা আসবে!",
                            f"❤️ {name} তোমার সত্যিকারের ভালোবাসা খুব কাছে!",
                            f"🏆 {name} তুমি একদিন চ্যাম্পিয়ন হবে!",
                            f"🌈 {name} তোমার কঠিন দিন শেষ হচ্ছে!",
                            f"🎯 {name} তোমার স্বপ্ন পূরণ হবে!",
                        ]
                        p = random.choice(predictions)
                        await safe_send_message(XX, f"[B][C][FFFFFF]🔮 ভাগ্য 🔮\n\n[FFFFFF]👤 নাম: [FFFFFF]{name}\n\n[FFFFFF]{p}", uid, chat_id, key, iv)
                    except Exception as e:
                        print_tag(f"ভাগ্য সমস্যা: {e}", "red")

                # ═══════════════════════════════════════════════
                # /quiz
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip() == '/quiz':
                    quizzes = [
                        ("বাংলাদেশের রাজধানী?", "ঢাকা"),
                        ("পৃথিবীর সবচেয়ে বড় মহাসাগর?", "প্রশান্ত মহাসাগর"),
                        ("বাংলাদেশের জাতীয় পাখি?", "দোয়েল"),
                        ("১ কিলোমিটার = কত মিটার?", "১০০০"),
                        ("সূর্য কোন দিক থেকে ওঠে?", "পূর্ব"),
                        ("পানির রাসায়নিক সূত্র?", "H2O"),
                        ("মানব শরীরে কতটি হাড়?", "২০৬"),
                        ("ফ্রি ফায়ারে কতজন প্লেয়ার?", "৫০"),
                    ]
                    q, a = random.choice(quizzes)
                    await safe_send_message(XX, f"[B][C][FFFFFF]🧠 কুইজ 🧠\n\n[FFFFFF]❓ {q}\n\n[FFFFFF]✅ উত্তর: {a}", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /roll
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip() == '/roll':
                    d1 = random.randint(1, 6)
                    d2 = random.randint(1, 6)
                    total = d1 + d2
                    faces = {1: "⚀", 2: "⚁", 3: "⚂", 4: "⚃", 5: "⚄", 6: "⚅"}
                    await safe_send_message(XX, f"[B][C][FFFFFF]🎲 ডাইস রোল 🎲\n\n[FFFFFF]🎯 ডাইস ১: {faces[d1]} {d1}\n[FFFFFF]🎯 ডাইস ২: {faces[d2]} {d2}\n\n[FFFFFF]📊 মোট: {total}/12", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /zodiac
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip() in ('/zodiac', '/rashi'):
                    signs = ["মেষ ♈", "বৃষ ♉", "মিথুন ♊", "কর্কট ♋", "সিংহ ♌", "কন্যা ♍",
                             "তুলা ♎", "বৃশ্চিক ♏", "ধনু ♐", "মকর ♑", "কুম্ভ ♒", "মীন ♓"]
                    horos = [
                        "আজ তোমার দিন দুর্দান্ত যাবে!",
                        "ভালোবাসায় আজ সুখবর আসতে পারে!",
                        "আর্থিক বিষয়ে সতর্ক থাকো।",
                        "আজ নতুন কিছু শিখবে!",
                        "স্বাস্থ্যের যত্ন নাও।",
                    ]
                    s = random.choice(signs)
                    h = random.choice(horos)
                    await safe_send_message(XX, f"[B][C][FFFFFF]🌟 রাশিফল 🌟\n\n[FFFFFF]🔮 রাশি: [FFFFFF]{s}\n\n[FFFFFF]📜 {h}", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /weather
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip() in ('/weather', '/abohawa'):
                    cities = ["ঢাকা", "চট্টগ্রাম", "খুলনা", "রাজশাহী", "সিলেট", "বরিশাল"]
                    weathers = ["☀️ রোদ", "🌤️ আংশিক মেঘ", "⛅ মেঘ", "🌧️ বৃষ্টি", "🌦️ হালকা বৃষ্টি"]
                    city = random.choice(cities)
                    temp = f"{random.randint(20, 40)}°C"
                    w = random.choice(weathers)
                    hum = f"{random.randint(40, 95)}%"
                    await safe_send_message(XX, f"[B][C][FFFFFF]🌤️ আবহাওয়া 🌤️\n\n[FFFFFF]📍 শহর: [FFFFFF]{city}\n[FFFFFF]🌡️ তাপমাত্রা: [FFFFFF]{temp}\n[FFFFFF]☁️ আবহাওয়া: [FFFFFF]{w}\n[FFFFFF]💧 আর্দ্রতা: [FFFFFF]{hum}", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /truth
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip() == '/truth':
                    truths = [
                        "💕 তুমি কাকে সবচেয়ে বেশি ভালোবাসো?",
                        "🤫 তোমার সবচেয়ে বড় সিক্রেট কী?",
                        "😭 শেষ কবে কেঁদেছিলে?",
                        "💔 তোমার ক্রাশ কে?",
                        "🤥 শেষ কবে মিথ্যা বলেছিলে?",
                        "😱 তোমার সবচেয়ে বড় ভয় কী?",
                    ]
                    t = random.choice(truths)
                    await safe_send_message(XX, f"[B][C][FFFFFF]🤔 ট্রুথ 🤔\n\n{t}", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /dare
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip() == '/dare':
                    dares = [
                        "🔥 ৫ মিনিট চোখ বন্ধ করে রাখো!",
                        "😂 পরের ১০ মিনিট শুধু হাসতে থাকো!",
                        "🐔 মুরগির মতো ডাকো!",
                        "🎤 একটা গান গাও!",
                        "💃 ৩০ সেকেন্ড নাচো!",
                    ]
                    d = random.choice(dares)
                    await safe_send_message(XX, f"[B][C][FFFFFF]🎲 ডেয়ার 🎲\n\n{d}", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /mth
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/mth'):
                    parts = inPuTMsG.strip().split(maxsplit=1)
                    if len(parts) < 2:
                        await safe_send_message(XX, f"[B][C][FFFFFF]ব্যবহার: /mth 2+2", uid, chat_id, key, iv)
                    else:
                        expr = parts[1].strip().replace("×", "*").replace("÷", "/").replace("x", "*")
                        try:
                            import re as _re
                            if not _re.match(r'^[\d\s\+\-\*\/\.\(\)\%]+$', expr):
                                raise ValueError("Invalid")
                            result = eval(expr)
                            if isinstance(result, float) and result == int(result):
                                result = int(result)
                            await safe_send_message(XX, f"[B][C][FFFFFF]🧮 ফলাফল: [FFFFFF]{result}", uid, chat_id, key, iv)
                        except Exception:
                            await safe_send_message(XX, f"[B][C][FF0000]❌ ভুল এক্সপ্রেশন", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /info
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/info '):
                    parts = inPuTMsG.strip().split()
                    if len(parts) >= 2 and parts[1].isdigit():
                        await safe_send_message(XX, f"[B][C][FFFFFF]🔍 {parts[1]} এর তথ্য আনা হচ্ছে...", uid, chat_id, key, iv)
                        try:
                            ok, data = await get_player_info(parts[1])
                            if ok:
                                m1, m2, m3 = format_player_info(data)
                                for m in (m1, m2, m3):
                                    await safe_send_message(XX, m, uid, chat_id, key, iv)
                                    await asyncio.sleep(0.5)
                            else:
                                await safe_send_message(XX, f"[B][C][FF0000]❌ {data}", uid, chat_id, key, iv)
                        except Exception as e:
                            await safe_send_message(XX, f"[B][C][FF0000]❌ ত্রুটি: {e}", uid, chat_id, key, iv)
                    else:
                        await safe_send_message(XX, f"[B][C][FF0000]ব্যবহার: /info <uid>", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /check
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/check '):
                    parts = inPuTMsG.strip().split()
                    if len(parts) >= 2 and parts[1].isdigit():
                        try:
                            ok, result = await check_banned(parts[1])
                            reply = format_check_result(result) if ok else f"[B][C][FF0000]❌ {result}"
                        except Exception as e:
                            reply = f"[B][C][FF0000]❌ ত্রুটি: {e}"
                        await safe_send_message(XX, reply, uid, chat_id, key, iv)
                    else:
                        await safe_send_message(XX, f"[B][C][FF0000]ব্যবহার: /check <uid>", uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /ai
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/ai '):
                    question = inPuTMsG.strip()[4:].strip()
                    if question:
                        await safe_send_message(XX, f"[B][C][FFFFFF]🤖 এআই ভাবছে...", uid, chat_id, key, iv)
                        try:
                            ai_url = f"https://9x-ai.vercel.app/ask?key=NAHID_H4CKS&message={question}"
                            async with aiohttp.ClientSession() as session:
                                async with session.get(ai_url, timeout=aiohttp.ClientTimeout(total=15)) as r:
                                    if r.status == 200:
                                        answer = (await r.text()).strip()
                                        msg = f"[B][C][FFFFFF]🤖 এআই উত্তর:\n\n[FFFFFF]{answer}"
                                    else:
                                        msg = f"[B][C][FF0000]❌ এআই ত্রুটি: {r.status}"
                        except Exception as e:
                            msg = f"[B][C][FF0000]❌ ত্রুটি: {e}"
                        await safe_send_message(XX, msg, uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /yt
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/yt '):
                    channel = inPuTMsG.strip()[4:].strip()
                    if channel:
                        try:
                            url = f"https://youtube-api.vercel.app/yt?channel={channel.lstrip('@')}"
                            async with aiohttp.ClientSession() as session:
                                async with session.get(url, timeout=aiohttp.ClientTimeout(total=15)) as r:
                                    if r.status == 200:
                                        data = await r.json()
                                        stats = data.get("statistics", {})
                                        channel_title = data.get("channel_title", "Unknown")
                                        subscribers = stats.get("subscribers", "0")
                                        views = stats.get("views", "0")
                                        msg = (
                                            f"[B][C][FFFFFF]▶️ ইউটিউব\n\n"
                                            f"[FFFFFF]নাম: [FFFFFF]{channel_title}\n"
                                            f"[FFFFFF]সাবস্ক্রাইবার: [FFFFFF]{subscribers}\n"
                                            f"[FFFFFF]ভিউ: [FFFFFF]{views}"
                                        )
                                    else:
                                        msg = f"[B][C][FF0000]❌ ইউটিউব এপিআই ত্রুটি"
                        except Exception as e:
                            msg = f"[B][C][FF0000]❌ ত্রুটি: {e}"
                        await safe_send_message(XX, msg, uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /tt
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith('/tt '):
                    username = inPuTMsG.strip()[4:].strip()
                    if username:
                        try:
                            url = f"https://kawsar-tikto-info.vercel.app/tiktok?username={username}"
                            async with aiohttp.ClientSession() as session:
                                async with session.get(url, timeout=aiohttp.ClientTimeout(total=15)) as r:
                                    if r.status == 200:
                                        data = await r.json()
                                        ident = data.get("identity", {})
                                        stats = data.get("statistics", {})
                                        full_name = ident.get('full_name', 'Unknown')
                                        followers = stats.get('followers', '0')
                                        likes = stats.get('likes', '0')
                                        msg = (
                                            f"[B][C][FFFFFF]🎵 টিকটক\n\n"
                                            f"[FFFFFF]নাম: [FFFFFF]{full_name}\n"
                                            f"[FFFFFF]ফলোয়ার: [FFFFFF]{followers}\n"
                                            f"[FFFFFF]লাইক: [FFFFFF]{likes}"
                                        )
                                    else:
                                        msg = f"[B][C][FF0000]❌ টিকটক এপিআই ত্রুটি"
                        except Exception as e:
                            msg = f"[B][C][FF0000]❌ ত্রুটি: {e}"
                        await safe_send_message(XX, msg, uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /add
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith("/add ") and str(uid) == admin_uid:
                    parts = inPuTMsG.strip().split()
                    if len(parts) >= 2 and parts[1].isdigit():
                        try:
                            ok, msg = await send_friend_request(parts[1], ToKen, region)
                            reply = f"[B][C]{get_random_color()} {msg}"
                        except Exception as e:
                            reply = f"[B][C][FF0000]ত্রুটি: {e}"
                    else:
                        reply = f"[B][C][FF0000]ব্যবহার: /add <uid>"
                    await safe_send_message(XX, reply, uid, chat_id, key, iv)

                # ═══════════════════════════════════════════════
                # /remove
                # ═══════════════════════════════════════════════
                elif inPuTMsG.strip().startswith("/remove ") and str(uid) == admin_uid:
                    parts = inPuTMsG.strip().split()
                    if len(parts) >= 2 and parts[1].isdigit():
                        try:
                            ok, msg = await remove_friend(parts[1], ToKen, region)
                            reply = f"[B][C]{get_random_color()} {msg}"
                        except Exception as e:
                            reply = f"[B][C][FF0000]ত্রুটি: {e}"
                    else:
                        reply = f"[B][C][FF0000]ব্যবহার: /remove <uid>"
                    await safe_send_message(XX, reply, uid, chat_id, key, iv)

            writer.close(); await writer.wait_closed(); whisper_writer = None
        except Exception as e:
            print_tag(f"চ্যাট সমস্যা: {ip}:{port} - {e}", "red")
            whisper_writer = None
        await asyncio.sleep(reconnect_delay)


# ═══════════════════════════════════════════════════════════════
#              ★ MAIN ENTRY ★
# ═══════════════════════════════════════════════════════════════

async def MaiiiinE():
    global bot_uid, ToKen, region

    Uid = os.environ.get("RAHAT_BOT_UID") or os.environ.get("BOT_UID")
    Pw  = os.environ.get("RAHAT_BOT_PASSWORD") or os.environ.get("BOT_PASSWORD")
    if not Uid or not Pw:
        log("ERROR", "Game UID/Password environment variables are missing.")
        return
    REGION_PREF = os.environ.get("RAHAT_REGION") or os.environ.get("REGION") or "BD"

    print_banner()
    log("INFO", "লগইন প্রক্রিয়া শুরু হচ্ছে ...")
    log("INFO", f"লক্ষ্য অঞ্চল (Region) : {REGION_PREF}")
    print()

    try:
        result = await do_login(Uid, Pw, REGION_PREF)
    except Exception as e:
        log("ERROR", f"লগইনের সময় সমস্যা হয়েছে : {e}")
        return

    if not result:
        log("ERROR", "লগইন ব্যর্থ হয়েছে, ১০ সেকেন্ড পর পুনরায় চেষ্টা করা হবে ...")
        await asyncio.sleep(10)
        return

    bot_uid = result["bot_uid"]
    ToKen   = result["token"]
    region  = result["region"]

    key         = result["key"]
    iv          = result["iv"]
    timestamp   = result["timestamp"]
    online_ip   = result["online_ip"]
    online_port = result["online_port"]
    chat_ip     = result["chat_ip"]
    chat_port   = result["chat_port"]
    acc_name    = result["account_name"]

    log("OK", "লগইন সফলভাবে সম্পন্ন হয়েছে !")
    print_box(
        "RAHAT  — ACCOUNT INFORMATION",
        [
            f"\033[1;37mUID\033[0m      : \033[1;32m{result['bot_uid']}\033[0m",
            f"\033[1;37mName\033[0m     : \033[1;32m{acc_name}\033[0m",
            f"\033[1;37mRegion\033[0m   : \033[1;32m{result['region']}\033[0m",
            f"\033[1;37mServer\033[0m   : \033[1;32m{online_ip}:{online_port}\033[0m",
            f"\033[1;37mChat\033[0m     : \033[1;32m{chat_ip}:{chat_port}\033[0m",
        ]
    )

    log("INFO", "অথেনটিকেশন টোকেন তৈরি করা হচ্ছে ...")
    ChatAutH      = create_auth_token_chat(int(result["bot_uid"]), result["token"], int(timestamp), key, iv)
    OnlineAutH, _ = build_ob55_online_auth(int(result["bot_uid"]), result["token"], int(timestamp), key, iv)
    log("OK", "অথেনটিকেশন টোকেন সফলভাবে তৈরি হয়েছে।")

    log("WAIT", "চ্যাট সার্ভারের সাথে সংযোগ স্থাপন করা হচ্ছে ...")
    ready_event = asyncio.Event()

    t1 = asyncio.create_task(
        TcPChaT(chat_ip, chat_port, ChatAutH, key, iv, result, ready_event, result["region"])
    )
    await ready_event.wait()
    log("OK", "চ্যাট সার্ভার সংযোগ সফল হয়েছে।")

    await asyncio.sleep(1)

    log("WAIT", "অনলাইন সার্ভারের সাথে সংযোগ স্থাপন করা হচ্ছে ...")
    t2 = asyncio.create_task(
        TcPOnLine(online_ip, online_port, key, iv, OnlineAutH)
    )

    print()
    print(c("╔" + "═" * 60 + "╗", "green"))
    print(c("║", "green") + render('BOT ONLINE', colors=['green', 'cyan'], align='center').center(62) + c("║", "green"))
    print(c("╚" + "═" * 60 + "╝", "green"))
    print()
    print_line("Owner",  "RAHAT ")
    print_line("Telegram", "@Rahat_Mahmud007")
    print_line("YouTube",  "@fuckyou")
    print_line("Region", result['region'])
    print_line("Bot UID", result['bot_uid'])
    print_line("Name",   acc_name)
    print_line("Status", "\033[1;32m● RUNNING\033[0m")
    print()
    print(c("▌ RAHAT  — PREMIUM TCP BOT ▌", "gold").center(60))
    print(c("▌ সমস্ত সিস্টেম সচল ▌", "cyan").center(60))
    print()

    await asyncio.gather(t1, t2)


async def StarTinG():
    attempt = 0
    while True:
        attempt += 1
        try:
            log("BOT", f"সেশন #{attempt} শুরু হচ্ছে — RAHAT ")
            await asyncio.wait_for(MaiiiinE(), timeout=7 * 60 * 60)
        except asyncio.TimeoutError:
            log("WARN", "টোকেনের সময় শেষ হয়েছে, পুনরায় চালু করা হচ্ছে ...")
            await asyncio.sleep(3)
        except KeyboardInterrupt:
            log("WARN", "ব্যবহারকারী দ্বারা বন্ধ করা হয়েছে। বিদায় !")
            sys.exit(0)
        except Exception as e:
            log("ERROR", f"সমস্যা হয়েছে : {e} → ৫ সেকেন্ড পর পুনরায় চেষ্টা ...")
            await asyncio.sleep(5)


if __name__ == '__main__':
    try:
        asyncio.run(StarTinG())
    except KeyboardInterrupt:
        print(f"\n\033[1;31m▌ বট বন্ধ করা হয়েছে — RAHAT  ▌\033[0m\n")