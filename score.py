#!/usr/bin/env python3
"""Scores the software wallet pilot and writes results/results.md.

Usage:
    python score.py

Inputs (all local files, no network, no external services):
    logs/<wallet>-<mobile|extension>.json   structured hands-on logs
    data/public_facts.csv                   public facts with source and date
    data/asset_universe.csv                 fixed top-20 asset list

Output:
    results/results.md                      the full comparison
    SUBMISSION.md and pitch/deck.md         only the result tables between the
                                            "score.py" marker comments are refreshed,
                                            so those files never show stale numbers

The scoring rules are those of MATRIX.md, version 1.0-pilot. No score is typed
in by hand. The same inputs always give the same output files.
"""

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOG_DIR = ROOT / "logs"
FACTS_FILE = ROOT / "data" / "public_facts.csv"
ASSETS_FILE = ROOT / "data" / "asset_universe.csv"
OUT_FILE = ROOT / "results" / "results.md"

MATRIX_VERSION = "1.0-pilot"
WALLETS = [("coinbase-wallet", "Coinbase Wallet"), ("metamask", "MetaMask"), ("phantom", "Phantom")]
# Every wallet has two scorecards: the mobile app and what was tested in the desktop browser.
# Coinbase Wallet was first looked at as the web app in the browser. Those notes are an unscored reference.
DESKTOP = {
    "coinbase-wallet": ("extension", "Chrome extension"),
    "metamask": ("extension", "Chrome extension"),
    "phantom": ("extension", "Chrome extension"),
}
# Logs that are kept for reference only and never scored: (wallet, file key, label).
REFERENCE_LOGS = [("coinbase-wallet", "webapp", "Coinbase Wallet as the web app in the desktop browser")]
REFERENCE_NOTE = ("Before the Chrome extension, Coinbase Wallet was looked at as the web app in the desktop "
                  "browser. Those notes are kept as an unscored reference (logs/coinbase-wallet-webapp.md).")


def platforms_of(wallet):
    return [("mobile", "Mobile app"), DESKTOP[wallet]]


def low(label):
    """Label for the middle of a sentence: 'mobile app', 'desktop browser (web app)', 'Chrome extension'."""
    return label if label.startswith("Chrome") else label[0].lower() + label[1:]


WALLET_NAME = dict(WALLETS)

SCORED = "Scored"
ABSENT = "FEATURE ABSENT"
NA = "NOT APPLICABLE"
NV = "NOT VERIFIED"
OBS = "OBSERVATION"
FACT = "PUBLIC FACT"
RELIABLE_COVERAGE = 60.0

CATEGORIES = [("U", "Usability"), ("N", "Networks and coins"), ("F", "Fees"), ("S", "Support")]
CRITERIA = [
    ("U1", "Time from download to first receiving address", 10),
    ("U2", "Backup guidance", 7),
    ("U3", "Backup verification", 3),
    ("U4", "User interface clarity", 5),
    ("U5", "German language", 5),
    ("U6", "Platforms", 5),
    ("N1", "Natively supported networks", 10),
    ("N2", "Coverage of the top 20 assets", 10),
    ("F1", "Sending fee shown before you confirm", 10),
    ("F2", "Swap fee transparency", 10),
    ("F3", "Adjustable network fee", 5),
    ("S1", "Support channels", 5),
    ("S2", "Support in German", 5),
    ("S3", "Documentation", 5),
    ("S4", "Help reachable from inside the app", 5),
]
CRITERION_NAME = {cid: name for cid, name, _ in CRITERIA}
CRITERION_MAX = {cid: mx for cid, _, mx in CRITERIA}
assert sum(CRITERION_MAX.values()) == 100, "criteria must add up to 100 points"

# ---------------------------------------------------------------- scoring rules

TIME_BANDS = [(180, 10), (300, 8), (480, 6), (720, 4), (1200, 2)]  # seconds, points; above: 0
NETWORK_BANDS = [(1, 1.25), (2, 2.5), (3, 3.75), (4, 5), (5, 6.25), (10, 7.5), (50, 8.75)]  # above: 10

# value -> (points, outcome). Used for observations and, where allowed, public facts.
MAP_BACKUP_GUIDANCE = {"enforced": (7, SCORED), "prompted": (4, SCORED), "skippable": (2, SCORED), "none": (0, SCORED)}
MAP_BACKUP_VERIFICATION = {"yes": (3, SCORED), "no": (0, ABSENT), "not_applicable": (None, NA)}
MAP_UI = {"clear": (5, SCORED), "acceptable": (2.5, SCORED), "not_clear": (0, SCORED)}
MAP_GERMAN_UI = {"full": (5, SCORED), "partly": (2.5, SCORED), "not_available": (0, ABSENT),
                 # German is there, but the tester did not say how complete: scored as the lower result.
                 "available_extent_not_specified": (2.5, SCORED)}
DISPLAY = {"available_extent_not_specified": "available, extent not specified (scored as partly, the lower result)"}
MAP_SEND_FEE = {"shown_on_confirm": (10, SCORED), "only_in_details": (5, SCORED), "not_shown": (0, SCORED)}
MAP_SWAP_DISPLAY = {"itemized": (6, SCORED), "total_only": (3, SCORED), "not_shown": (0, SCORED),
                    "no_swap_function": (None, NA)}
MAP_SWAP_PUBLISHED = {"exact_rate": (4, SCORED), "no_fee": (4, SCORED), "range_only": (2, SCORED),
                      "unpublished": (0, SCORED)}
MAP_CUSTOM_FEE = {"own_value": (5, SCORED), "presets_only": (3, SCORED), "not_possible": (0, ABSENT)}
MAP_GERMAN_SUPPORT = {"stated": (5, SCORED), "articles_only": (2.5, SCORED), "not_listed": (0, ABSENT)}
MAP_IN_APP_HELP = {"found_3_or_fewer": (5, SCORED), "found_more_or_website": (3, SCORED),
                   "not_found_2min": (0, SCORED)}
BLOCKED = "blocked_empty_wallet"
NOT_FOUND = "not_found_by_tester"   # the tester looked and could not find it: recorded, never scored as absent
ESTIMATE = "ESTIMATE"

PLATFORM_ITEMS = [("ios", "iOS app"), ("android", "Android app"), ("chrome_extension", "Chrome extension"),
                  ("other_browser_extension", "Extension for another browser"), ("desktop_app", "Desktop program")]
CHANNEL_ITEMS = [("email_or_ticket", "E-mail or ticket form", 2), ("chat", "Chat", 2), ("phone", "Phone", 1)]
DOC_ITEMS = [("create_wallet", "Article: creating a wallet", 2), ("backup_recovery", "Article: backup and recovery", 2),
             ("fees", "Article: fees", 1)]

LOG_ALLOWED = {
    "onboarding_method": ["recovery_phrase", "passkey", "email_or_social_login", "other"],
    "backup_guidance": list(MAP_BACKUP_GUIDANCE),
    "backup_skip_offered": ["yes", "no"],
    "backup_verification": list(MAP_BACKUP_VERIFICATION),
    "ui_clarity": list(MAP_UI),
    "send_fee_display": list(MAP_SEND_FEE) + [BLOCKED],
    "custom_fee": list(MAP_CUSTOM_FEE) + [BLOCKED],
    "swap_fee_display": list(MAP_SWAP_DISPLAY) + [BLOCKED],
    "german_ui": list(MAP_GERMAN_UI) + [NOT_FOUND],
    "in_app_help": list(MAP_IN_APP_HELP),
}
LOG_NUMBERS = ["time_to_address_seconds", "time_estimate_max_seconds", "backup_seconds", "help_steps"]
LOG_HEADER_FIELDS = ["tester", "date", "device_os", "app_version", "store_product_name", "test_order",
                     "total_minutes"]

# Optional notes from the tester. They are shown in the results but earn no points.
NOTED_ALLOWED = {
    "backup_options_offered": ["manual_words", "encrypted_cloud", "both", "other", "none"],
    "backup_option_pushed": ["manual_words", "encrypted_cloud", "neither", "other"],
    "backup_method_used": ["manual_words", "encrypted_cloud", "both", "other", "none"],
}
# Coins the tester looks for under "Receive": symbol, network, names the public network list may use.
RECEIVE_COINS = [("BTC", "Bitcoin", ["bitcoin"]), ("ETH", "Ethereum", ["ethereum"]), ("SOL", "Solana", ["solana"]),
                 ("XRP", "XRP Ledger", ["xrp ledger", "xrp", "ripple"]), ("XLM", "Stellar", ["stellar"]),
                 ("DOGE", "Dogecoin", ["dogecoin"]), ("LTC", "Litecoin", ["litecoin"])]
RECEIVE_SYMBOLS = [symbol for symbol, _network, _aliases in RECEIVE_COINS]

FACT_COLUMNS = ["wallet", "platform", "criterion", "item", "value", "evidence_type", "status", "source_url",
                "access_date", "notes"]
FACT_ALLOWED = {
    ("U5", "german_ui"): list(MAP_GERMAN_UI),
    ("F1", "send_fee_display"): list(MAP_SEND_FEE),
    ("F2a", "wallet_swap_fee"): list(MAP_SWAP_PUBLISHED),
    ("F2b", "swap_fee_display"): list(MAP_SWAP_DISPLAY),
    ("F3", "custom_fee"): list(MAP_CUSTOM_FEE),
    ("S2", "german_support"): list(MAP_GERMAN_SUPPORT),
}
for _item, _label in PLATFORM_ITEMS:
    FACT_ALLOWED[("U6", _item)] = ["yes", "no"]
for _item, _label, _pts in CHANNEL_ITEMS:
    FACT_ALLOWED[("S1", _item)] = ["yes", "no"]
for _item, _label, _pts in DOC_ITEMS:
    FACT_ALLOWED[("S3", _item)] = ["yes", "no"]
FACT_CRITERIA = ["U5", "U6", "N1", "N2", "F1", "F2a", "F2b", "F3", "S1", "S2", "S3", "INFO"]
N2_VALUES = ["native", "third_party_only", "no"]


class InputError(Exception):
    """A problem in an input file that a person has to fix."""


def fmt(number):
    """Points without trailing zeros: 7.5, 10, 1.25."""
    text = "%.2f" % number
    return text.rstrip("0").rstrip(".") if "." in text else text


def mmss(seconds):
    return "%d:%02d" % (seconds // 60, seconds % 60)


def words(value):
    if isinstance(value, str) and value in DISPLAY:
        return DISPLAY[value]
    return str(value).replace("_", " ")


def cell(text):
    """Make free text safe inside a Markdown table cell."""
    return str(text).replace("|", "/").replace("\r", " ").replace("\n", " ").strip()


# ---------------------------------------------------------------- reading inputs

def read_assets():
    if not ASSETS_FILE.exists():
        raise InputError("%s is missing." % ASSETS_FILE.relative_to(ROOT))
    with open(ASSETS_FILE, newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    if len(rows) != 20:
        raise InputError("data/asset_universe.csv must list exactly 20 assets, found %d." % len(rows))
    return rows


def read_facts(asset_symbols):
    if not FACTS_FILE.exists():
        raise InputError("data/public_facts.csv is missing.")
    with open(FACTS_FILE, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FACT_COLUMNS:
            raise InputError("data/public_facts.csv: header must be exactly: %s" % ",".join(FACT_COLUMNS))
        rows = list(reader)
    seen = {}
    for number, row in enumerate(rows, start=2):
        where = "data/public_facts.csv line %d" % number
        for column in FACT_COLUMNS:
            row[column] = (row[column] or "").strip()
        if row["wallet"] not in WALLET_NAME:
            raise InputError("%s: unknown wallet '%s'." % (where, row["wallet"]))
        if row["platform"] not in ("all", "mobile", "extension", "webapp"):
            raise InputError("%s: platform must be all, mobile, extension or webapp." % where)
        if row["criterion"] not in FACT_CRITERIA:
            raise InputError("%s: unknown criterion '%s'." % (where, row["criterion"]))
        if not row["item"]:
            raise InputError("%s: item is empty." % where)
        if row["evidence_type"] not in (FACT, NV):
            raise InputError("%s: evidence_type must be '%s' or '%s'." % (where, FACT, NV))
        if row["status"] not in ("VERIFIED", ABSENT, NA, NV):
            raise InputError("%s: unknown status '%s'." % (where, row["status"]))
        if row["access_date"] != "" and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", row["access_date"]):
            raise InputError("%s: access_date must look like 2026-11-28." % where)
        usable = row["status"] in ("VERIFIED", ABSENT)
        if usable:
            if row["evidence_type"] != FACT:
                raise InputError("%s: a verified row must have evidence_type '%s'." % (where, FACT))
            if not row["source_url"].startswith(("http://", "https://")):
                raise InputError("%s: a verified public fact needs a source URL." % where)
            if not row["access_date"]:
                raise InputError("%s: a verified public fact needs an access date." % where)
            allowed = FACT_ALLOWED.get((row["criterion"], row["item"]))
            if row["criterion"] == "N2":
                allowed = N2_VALUES
                if row["item"] not in asset_symbols:
                    raise InputError("%s: '%s' is not in data/asset_universe.csv." % (where, row["item"]))
            if row["criterion"] == "N1" and not row["item"].startswith("_") and row["value"] != "yes":
                raise InputError("%s: an N1 network row must have value 'yes'." % where)
            if allowed is not None and row["value"] not in allowed:
                raise InputError("%s: value '%s' not allowed for %s %s. Allowed: %s."
                                 % (where, row["value"], row["criterion"], row["item"], ", ".join(allowed)))
            if row["criterion"] not in ("N1", "N2", "INFO") and allowed is None:
                raise InputError("%s: unknown item '%s' for criterion %s." % (where, row["item"], row["criterion"]))
        key = (row["wallet"], row["platform"], row["criterion"], row["item"].lower())
        if key in seen:
            raise InputError("%s: duplicate of line %d (same wallet, platform, criterion and item)."
                             % (where, seen[key]))
        seen[key] = number
        row["usable"] = usable
    return rows


def read_log(wallet, platform):
    """Return (log dict or None, list of problems that are not fatal)."""
    name = "%s-%s.json" % (wallet, platform)
    path = LOG_DIR / name
    if not path.exists():
        return None, ["logs/%s is missing: no hands-on test recorded for this scorecard." % name]
    try:
        log = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as error:
        raise InputError("logs/%s is not valid JSON: %s" % (name, error))
    if not isinstance(log, dict) or not isinstance(log.get("scored"), dict):
        raise InputError("logs/%s: must be an object with a 'scored' section (see logs/LOG_FORM.json)." % name)
    if log.get("wallet") != wallet or log.get("platform") != platform:
        raise InputError("logs/%s: 'wallet' and 'platform' inside the file must match the file name." % name)
    scored = log["scored"]
    for field, allowed in LOG_ALLOWED.items():
        value = scored.get(field)
        if value is not None and value not in allowed:
            raise InputError("logs/%s: scored.%s is '%s'. Allowed: %s, or null if not observed."
                             % (name, field, value, ", ".join(allowed)))
    for field in LOG_NUMBERS:
        value = scored.get(field)
        if value is not None and (isinstance(value, bool) or not isinstance(value, int) or value < 0):
            raise InputError("logs/%s: scored.%s must be a whole number of 0 or more, or null." % (name, field))
    receive = scored.get("receive_list")
    if receive is not None:
        if not isinstance(receive, dict):
            raise InputError("logs/%s: scored.receive_list must be an object such as {\"BTC\": \"yes\"}." % name)
        for symbol, value in receive.items():
            if symbol not in RECEIVE_SYMBOLS:
                raise InputError("logs/%s: scored.receive_list has unknown coin '%s'. Allowed: %s."
                                 % (name, symbol, ", ".join(RECEIVE_SYMBOLS)))
            if value not in ("yes", "no", None):
                raise InputError("logs/%s: scored.receive_list.%s must be yes, no or null." % (name, symbol))
    noted = log.get("noted")
    if noted is not None:
        if not isinstance(noted, dict):
            raise InputError("logs/%s: 'noted' must be an object (see logs/LOG_FORM.json)." % name)
        for field, allowed in NOTED_ALLOWED.items():
            value = noted.get(field)
            if value is not None and value not in allowed:
                raise InputError("logs/%s: noted.%s is '%s'. Allowed: %s, or null."
                                 % (name, field, value, ", ".join(allowed)))
    problems = []
    for field in LOG_HEADER_FIELDS:
        if log.get(field) in (None, ""):
            problems.append("logs/%s: header field '%s' is empty." % (name, field))
    for field in list(LOG_ALLOWED) + ["time_to_address_seconds"]:
        if field == "time_to_address_seconds" and scored.get(field) is None \
                and scored.get("time_estimate_max_seconds") is not None:
            problems.append("logs/%s: no stopwatch time. The setup time is an estimate from clock times." % name)
        elif scored.get(field) is None:
            problems.append("logs/%s: '%s' was not observed." % (name, field))
    return log, problems


# ---------------------------------------------------------------- scoring

class Facts:
    def __init__(self, rows):
        self.rows = rows

    def get(self, wallet, platform, criterion, item):
        """The row for this platform if there is one, otherwise the row for all platforms."""
        for wanted in (platform, "all"):
            for row in self.rows:
                if (row["wallet"], row["platform"], row["criterion"], row["item"].lower()) == \
                        (wallet, wanted, criterion, item.lower()):
                    return row
        return None

    def networks(self, wallet, platform):
        found = {}
        for row in self.rows:
            if row["wallet"] == wallet and row["criterion"] == "N1" and row["platform"] in (platform, "all") \
                    and row["usable"] and not row["item"].startswith("_") and row["value"] == "yes":
                found.setdefault(row["item"].lower(), row)
        return [found[key] for key in sorted(found)]

    def info(self, wallet):
        rows = [row for row in self.rows if row["wallet"] == wallet and row["criterion"] == "INFO"]
        return sorted(rows, key=lambda row: (row["item"].lower(), row["platform"]))


def part(criterion, label, maximum, points, outcome, evidence, reference, value):
    return {"criterion": criterion, "label": label, "max": maximum, "points": points, "outcome": outcome,
            "evidence": evidence, "ref": reference, "value": value}


def fact_ref(row):
    return "%s (accessed %s)" % (row["source_url"], row["access_date"])


def log_ref(wallet, platform, field):
    return "logs/%s-%s.md, field `%s`" % (wallet, platform, field)


def observed(log, field):
    return None if log is None else log["scored"].get(field)


def from_observation(criterion, label, maximum, log, wallet, platform, field, mapping):
    value = observed(log, field)
    if value is None:
        return part(criterion, label, maximum, None, NV, NV, "no observation recorded", "not observed")
    points, outcome = mapping[value]
    return part(criterion, label, maximum, points, outcome, OBS, log_ref(wallet, platform, field), words(value))


def from_fact(criterion, label, maximum, facts, wallet, platform, fact_criterion, item, mapping, note=""):
    row = facts.get(wallet, platform, fact_criterion, item)
    if row is None or not row["usable"] or row["value"] not in mapping:
        text = "no public source established"
        return part(criterion, label, maximum, None, NV, NV, text, (note + "; " if note else "") + "not verified")
    points, outcome = mapping[row["value"]]
    value = words(row["value"]) + (" (%s)" % note if note else "")
    return part(criterion, label, maximum, points, outcome, FACT, fact_ref(row), value)


def observation_then_fact(criterion, label, maximum, log, facts, wallet, platform, field, obs_map,
                          fact_criterion, item, fact_map, conflicts):
    value = observed(log, field)
    if value == NOT_FOUND:
        result = from_fact(criterion, label, maximum, facts, wallet, platform, fact_criterion, item, fact_map,
                           "the tester looked and could not find it")
        row = facts.get(wallet, platform, fact_criterion, item)
        if result["outcome"] == NV:
            conflicts.append("%s %s: the tester looked and could not find it (%s). No public source settles it, "
                             "so it stays NOT VERIFIED." % (criterion, label, log_ref(wallet, platform, field)))
        else:
            conflicts.append("%s %s: the public source says \"%s\" (%s). The tester looked and could not find it "
                             "(%s). Scored from the public source, not as absent. The gap between \"it exists\" "
                             "and \"a beginner can find it\" is a finding of its own."
                             % (criterion, label, words(row["value"]), fact_ref(row),
                                log_ref(wallet, platform, field)))
        return result
    if value is not None and value != BLOCKED:
        points, outcome = obs_map[value]
        row = facts.get(wallet, platform, fact_criterion, item)
        if row is not None and row["usable"] and row["value"] != value:
            conflicts.append("%s %s: the tester saw \"%s\", the public source says \"%s\" (%s). "
                             "The observation is scored." % (criterion, label, words(value), words(row["value"]),
                                                             fact_ref(row)))
        return part(criterion, label, maximum, points, outcome, OBS, log_ref(wallet, platform, field), words(value))
    note = "tester: blocked, empty wallet" if value == BLOCKED else "no observation"
    return from_fact(criterion, label, maximum, facts, wallet, platform, fact_criterion, item, fact_map, note)


def yes_no_fact(criterion, label, maximum, facts, wallet, platform, item):
    return from_fact(criterion, label, maximum, facts, wallet, platform, criterion, item,
                     {"yes": (maximum, SCORED), "no": (0, ABSENT)})


def band(value, bands, above):
    for limit, points in bands:
        if value <= limit:
            return points
    return above


def score_card(wallet, platform, log, facts, assets):
    """Return (parts, conflicts, agreed) for one wallet on one platform."""
    parts = []
    conflicts = []
    agreed = []

    seconds = observed(log, "time_to_address_seconds")
    slowest = observed(log, "time_estimate_max_seconds")
    if seconds is None and slowest is not None:
        note = observed(log, "time_estimate_note") or "from clock times, no stopwatch"
        parts.append(part("U1", CRITERION_NAME["U1"], 10, band(slowest, TIME_BANDS, 0), SCORED, ESTIMATE,
                          log_ref(wallet, platform, "time_estimate_max_seconds"),
                          "%s; scored at the slowest time this allows, %s min" % (note, mmss(slowest))))
    elif seconds is None:
        parts.append(part("U1", CRITERION_NAME["U1"], 10, None, NV, NV, "no observation recorded", "not observed"))
    else:
        parts.append(part("U1", CRITERION_NAME["U1"], 10, band(seconds, TIME_BANDS, 0), SCORED, OBS,
                          log_ref(wallet, platform, "time_to_address_seconds"), mmss(seconds) + " min"))
    parts.append(from_observation("U2", CRITERION_NAME["U2"], 7, log, wallet, platform, "backup_guidance",
                                  MAP_BACKUP_GUIDANCE))
    parts.append(from_observation("U3", CRITERION_NAME["U3"], 3, log, wallet, platform, "backup_verification",
                                  MAP_BACKUP_VERIFICATION))
    parts.append(from_observation("U4", CRITERION_NAME["U4"], 5, log, wallet, platform, "ui_clarity", MAP_UI))
    parts.append(observation_then_fact("U5", CRITERION_NAME["U5"], 5, log, facts, wallet, platform, "german_ui",
                                       MAP_GERMAN_UI, "U5", "german_ui", MAP_GERMAN_UI, conflicts))
    for item, label in PLATFORM_ITEMS:
        parts.append(yes_no_fact("U6", label, 1, facts, wallet, platform, item))

    # What the tester saw under "Receive" comes before the public list (MATRIX.md, evidence rules).
    receive = observed(log, "receive_list") or {}
    receive_ref = log_ref(wallet, platform, "receive_list")
    networks = facts.networks(wallet, platform)
    if not networks:
        parts.append(part("N1", CRITERION_NAME["N1"], 10, None, NV, NV, "no official network list established",
                          "not verified"))
    else:
        sources = sorted({fact_ref(row) for row in networks})
        names = {row["item"].lower(): row["item"] for row in networks}
        added, removed = [], []
        for symbol, network, aliases in RECEIVE_COINS:
            listed = [alias for alias in aliases if alias in names]
            if receive.get(symbol) == "yes" and not listed:
                names[network.lower()] = network
                added.append(network)
                conflicts.append("N1 %s: the tester saw %s under Receive, the public network list does not name "
                                 "it. Counted as a network (observation)." % (network, symbol))
            elif receive.get(symbol) == "no" and listed:
                for alias in listed:
                    del names[alias]
                removed.append(network)
                conflicts.append("N1 %s: the public network list names it, the tester did not find %s under "
                                 "Receive. Not counted (observation)." % (network, symbol))
            elif receive.get(symbol) in ("yes", "no"):
                agreed.append(symbol)
        reference = "; ".join(sources)
        if added or removed:
            reference += "; corrected by observation (%s):%s%s" % (
                receive_ref, " added " + ", ".join(added) if added else "",
                " removed " + ", ".join(removed) if removed else "")
        ordered = [names[key] for key in sorted(names)]
        parts.append(part("N1", CRITERION_NAME["N1"], 10, band(len(ordered), NETWORK_BANDS, 10) if ordered else 0,
                          SCORED, FACT, reference, "%d networks: %s" % (len(ordered), ", ".join(ordered))))
    for asset in assets:
        symbol = asset["symbol"]
        label = "%s (%s)" % (asset["name"], symbol)
        row = facts.get(wallet, platform, "N2", symbol)
        seen = receive.get(symbol)
        if seen in ("yes", "no"):
            fact_says = None if row is None or not row["usable"] else ("yes" if row["value"] == "native" else "no")
            if fact_says is not None and fact_says != seen:
                conflicts.append("N2 %s: under Receive the tester saw \"%s\", the public source says \"%s\" (%s). "
                                 "The observation is scored." % (label, seen, words(row["value"]), fact_ref(row)))
            if seen == "yes":
                parts.append(part("N2", label, 0.5, 0.5, SCORED, OBS, receive_ref, "covered"))
            else:
                parts.append(part("N2", label, 0.5, 0, SCORED, OBS, receive_ref, "not seen under Receive"))
        elif row is None or not row["usable"]:
            parts.append(part("N2", label, 0.5, None, NV, NV, "no public source established", "not verified"))
        elif row["value"] == "native":
            parts.append(part("N2", label, 0.5, 0.5, SCORED, FACT, fact_ref(row), "covered"))
        elif row["value"] == "third_party_only":
            parts.append(part("N2", label, 0.5, 0, SCORED, FACT, fact_ref(row), "only through a plug-in or other app"))
        else:
            parts.append(part("N2", label, 0.5, 0, ABSENT, FACT, fact_ref(row), "not covered"))

    parts.append(observation_then_fact("F1", CRITERION_NAME["F1"], 10, log, facts, wallet, platform,
                                       "send_fee_display", MAP_SEND_FEE, "F1", "send_fee_display", MAP_SEND_FEE,
                                       conflicts))
    swap_display = observation_then_fact("F2", "Fee display in the swap quote", 6, log, facts, wallet, platform,
                                         "swap_fee_display", MAP_SWAP_DISPLAY, "F2b", "swap_fee_display",
                                         MAP_SWAP_DISPLAY, conflicts)
    if swap_display["outcome"] == NA:
        parts.append(part("F2", "Published wallet swap fee", 4, None, NA, swap_display["evidence"],
                          swap_display["ref"], "no swap function"))
    else:
        parts.append(from_fact("F2", "Published wallet swap fee", 4, facts, wallet, platform, "F2a",
                               "wallet_swap_fee", MAP_SWAP_PUBLISHED))
    parts.append(swap_display)
    parts.append(observation_then_fact("F3", CRITERION_NAME["F3"], 5, log, facts, wallet, platform, "custom_fee",
                                       MAP_CUSTOM_FEE, "F3", "custom_fee", MAP_CUSTOM_FEE, conflicts))

    for item, label, points in CHANNEL_ITEMS:
        parts.append(yes_no_fact("S1", label, points, facts, wallet, platform, item))
    parts.append(from_fact("S2", CRITERION_NAME["S2"], 5, facts, wallet, platform, "S2", "german_support",
                           MAP_GERMAN_SUPPORT))
    for item, label, points in DOC_ITEMS:
        parts.append(yes_no_fact("S3", label, points, facts, wallet, platform, item))
    parts.append(from_observation("S4", CRITERION_NAME["S4"], 5, log, wallet, platform, "in_app_help",
                                  MAP_IN_APP_HELP))

    total = sum(p["max"] for p in parts)
    if abs(total - 100) > 1e-9:
        raise AssertionError("internal error: parts add up to %s, not 100" % total)
    return parts, conflicts, agreed


def totals(parts):
    applicable = sum(p["max"] for p in parts if p["outcome"] != NA)
    verified = sum(p["max"] for p in parts if p["outcome"] in (SCORED, ABSENT))
    earned = sum(p["points"] for p in parts if p["outcome"] in (SCORED, ABSENT))
    coverage = 100.0 * verified / applicable if applicable else 0.0
    adjusted = 100.0 * earned / verified if verified else None
    return {"applicable": applicable, "verified": verified, "earned": earned, "coverage": coverage,
            "adjusted": adjusted}


def by_criterion(parts, criterion):
    return [p for p in parts if p["criterion"] == criterion]


def criterion_cell(parts, criterion):
    """Short text such as '7.5 / 10' for one criterion."""
    t = totals(by_criterion(parts, criterion))
    if t["applicable"] == 0:
        return "not applicable"
    if t["verified"] == 0:
        return "not verified"
    text = "%s / %s" % (fmt(t["earned"]), fmt(t["applicable"]))
    if t["verified"] < t["applicable"]:
        text += " (%s pts not verified)" % fmt(t["applicable"] - t["verified"])
    return text


def rating_text(t):
    """LIGHT UP format: rating = points / 10. With a smaller maximum the divisor shrinks with it
    (LIGHT UP: 80 points -> points / 8), so the rating is always out of 10. Presentation only."""
    if not t["applicable"]:
        return "-"
    return "%.1f" % (t["earned"] * 10.0 / t["applicable"])


def adjusted_text(t):
    if t["adjusted"] is None:
        return "none (nothing verified)"
    text = "%.1f" % t["adjusted"]
    if t["coverage"] < RELIABLE_COVERAGE:
        text += " (not reliable: low coverage)"
    return text


# ---------------------------------------------------------------- report

def build_report(cards, logs, problems, facts, assets, conflicts, agreed, references):
    out = []
    add = out.append

    add("# Results: software wallet pilot")
    add("")
    add("Generated by `python score.py` from the hands-on logs in `logs/` and the public facts in "
        "`data/public_facts.csv`. Do not edit this file by hand.")
    add("")
    add("- Scoring rules: [MATRIX.md](../MATRIX.md), version %s" % MATRIX_VERSION)
    add("- Test date and access date of all sources: 2026-11-28")
    add("- Three wallets, each on two platforms: the iPhone app and the desktop browser. Every wallet and "
        "platform has its own scorecard. The two are never merged into one number.")
    add("- %s" % REFERENCE_NOTE)
    add("")
    add("**This is not a security rating and not a recommendation.** A higher score means a wallet did better "
        "on these usability, network, fee and support criteria. It does not mean the wallet is safer or better "
        "for everyone.")
    add("")

    add("## 1. Overview: six scorecards")
    add("")
    out.extend(overview_table(cards))
    add("")
    add("How to read the three numbers:")
    add("")
    add("- **Raw score:** points earned out of the points that apply. Anything we could not check earns nothing "
        "here, so this is the lowest the score can be.")
    add("- **Rating out of 10:** the raw score in LIGHT UP's format, points ÷ 10. Where an item is not applicable "
        "and the maximum is 97, it is points ÷ 9.7, as LIGHT UP divides by 8 for its 80-point series. "
        "It is the same information as the raw score, not a new score.")
    add("- **Evidence coverage:** the share of points we could actually check, by observation or public source.")
    add("- **Coverage-adjusted score:** points earned as a share of the points we could check, on a scale of 100. "
        "It answers \"how did the wallet do on what we checked?\". It can flatter a wallet with little evidence, "
        "because unchecked criteria drop out of it. Always read it together with evidence coverage.")
    add("- Category columns show points earned out of the points we could check in that category.")
    add("- Times and interface ratings are comparable inside one platform only: each platform had one tester and "
        "one device for all three wallets.")
    add("")

    add("## 2. Criterion by criterion")
    for slot, slot_name in ((0, "Mobile app"), (1, "Chrome extension")):
        add("")
        add("### %s" % slot_name)
        add("")
        heads = [name if platforms_of(wallet)[slot][1] == slot_name
                 else "%s, %s" % (name, low(platforms_of(wallet)[slot][1])) for wallet, name in WALLETS]
        add("| Criterion | Max. | %s |" % " | ".join(heads))
        add("|---|---:|%s" % ("---|" * len(WALLETS)))
        for criterion, name, maximum in CRITERIA:
            cells = [criterion_cell(cards[(wallet, platforms_of(wallet)[slot][0])], criterion)
                     for wallet, _n in WALLETS]
            add("| %s %s | %s | %s |" % (criterion, name, maximum, " | ".join(cells)))
    add("")

    add("## 3. Coverage of the top 20 assets")
    add("")
    add("Asset list: `data/asset_universe.csv` (CoinGecko, top 20 by market capitalisation, snapshot 2026-11-28). "
        "\"yes\" means the wallet natively supports the asset's network. Sources are listed in each scorecard.")
    add("")
    heads = ["%s, %s" % (name, low(label)) for wallet, name in WALLETS
             for _platform, label in platforms_of(wallet)]
    add("| Asset | Counted on | %s |" % " | ".join(heads))
    add("|---|---|%s" % ("---|" * len(heads)))
    for index, asset in enumerate(assets):
        cells = []
        for wallet, _n in WALLETS:
            for platform, _p in platforms_of(wallet):
                p = by_criterion(cards[(wallet, platform)], "N2")[index]
                cells.append({"covered": "yes", "not covered": "no", "not seen under Receive": "not seen"}.get(
                    p["value"], p["value"]))
        add("| %s (%s) | %s | %s |" % (asset["name"], asset["symbol"],
                                      asset["counted_networks"].replace("|", " or "), " | ".join(cells)))
    add("")

    add("## 4. Each wallet in detail")
    for wallet, wallet_name in WALLETS:
        add("")
        add("### %s" % wallet_name)
        add("")
        add("| | %s |" % " | ".join(label for _platform, label in platforms_of(wallet)))
        add("|---|---|---|")
        both = [totals(cards[(wallet, platform)]) for platform, _p in platforms_of(wallet)]
        add("| Raw score | %s |" % " | ".join("%s of %s" % (fmt(t["earned"]), fmt(t["applicable"])) for t in both))
        add("| Coverage-adjusted score | %s |" % " | ".join(adjusted_text(t) for t in both))
        add("| Evidence coverage | %s |" % " | ".join("%.0f%%" % t["coverage"] for t in both))
        for criterion, name, _maximum in CRITERIA:
            add("| %s %s | %s |" % (criterion, name, " | ".join(
                criterion_cell(cards[(wallet, platform)], criterion) for platform, _p in platforms_of(wallet))))
        add("")

        add("**How the two platforms differ**")
        add("")
        second_key, second_label = platforms_of(wallet)[1]
        mobile, extension = cards[(wallet, "mobile")], cards[(wallet, second_key)]
        differences = []
        for a, b in zip(mobile, extension):
            if (a["points"], a["outcome"], a["value"]) != (b["points"], b["outcome"], b["value"]):
                differences.append(("- %s %s: mobile app %s · " + low(second_label) + " %s") % (
                    a["criterion"], a["label"] if a["label"] != CRITERION_NAME.get(a["criterion"]) else
                    CRITERION_NAME[a["criterion"]], describe(a), describe(b)))
        if differences:
            out.extend(differences)
            add("- The two platforms were tested by different people on different devices. A difference in time "
                "or interface rating can come from the tester as well as from the wallet.")
        else:
            add("- No difference in any scored item.")
        add("")

        info = facts.info(wallet)
        if info:
            add("**Background facts (not scored)**")
            add("")
            add("| Fact | Platform | Value | Status | Source and access date | Note |")
            add("|---|---|---|---|---|---|")
            for row in info:
                source = fact_ref(row) if row["source_url"] else "none"
                add("| %s | %s | %s | %s | %s | %s |" % (cell(words(row["item"])), row["platform"],
                                                       cell(words(row["value"])) or "-", row["status"], source,
                                                       cell(row["notes"]) or "-"))
            add("")

        for platform, platform_name in platforms_of(wallet):
            parts = cards[(wallet, platform)]
            log = logs[(wallet, platform)]
            add("#### %s · %s" % (wallet_name, platform_name))
            add("")
            add(observation_summary(wallet, platform, log))
            add("")
            add("| Criterion | Item | Result | Points | Outcome | Evidence type | Evidence |")
            add("|---|---|---|---:|---|---|---|")
            for p in parts:
                points = "-" if p["points"] is None else "%s / %s" % (fmt(p["points"]), fmt(p["max"]))
                add("| %s | %s | %s | %s | %s | %s | %s |" % (p["criterion"], cell(p["label"]), cell(p["value"]),
                                                            points, p["outcome"], p["evidence"], cell(p["ref"])))
            add("")
            strengths = [p for p in parts if p["outcome"] == SCORED and p["points"] == p["max"]
                         and p["criterion"] != "N2"]
            weak = sorted([p for p in parts if p["outcome"] in (SCORED, ABSENT) and p["points"] < p["max"]],
                          key=lambda p: (-(p["max"] - p["points"]), p["criterion"], p["label"]))
            unverified = [p for p in parts if p["outcome"] == NV]
            add("**Strengths** (full points)")
            add("")
            if strengths:
                for p in strengths:
                    add("- %s %s: %s" % (p["criterion"], p["label"], p["value"]))
            else:
                add("- None verified.")
            n2 = totals(by_criterion(parts, "N2"))
            if n2["verified"]:
                add("- N2: %d of 20 top assets covered (%s of %s points)." % (
                    round(n2["earned"] / 0.5), fmt(n2["earned"]), fmt(n2["applicable"])))
            add("")
            add("**Weaknesses** (points lost on checked criteria)")
            add("")
            shown = [p for p in weak if p["criterion"] != "N2"]
            if shown:
                for p in shown:
                    add("- %s %s: %s. %s of %s points." % (p["criterion"], p["label"], p["value"],
                                                          fmt(p["points"]), fmt(p["max"])))
            missing_assets = [p["label"] for p in weak if p["criterion"] == "N2"]
            if missing_assets:
                add("- N2 top assets not covered: %s." % ", ".join(missing_assets))
            if not shown and not missing_assets:
                add("- No points lost on the criteria we could check. This is not the same as \"no weaknesses\": "
                    "see what could not be verified below.")
            add("")
            add("**Not verified** (earns nothing, is not counted as absent)")
            add("")
            if unverified:
                other = [p for p in unverified if p["criterion"] != "N2"]
                for p in other:
                    add("- %s %s (%s points): %s" % (p["criterion"], p["label"], fmt(p["max"]), p["ref"]))
                unverified_assets = [p["label"] for p in unverified if p["criterion"] == "N2"]
                if unverified_assets:
                    add("- N2 assets without a public source: %s." % ", ".join(unverified_assets))
            else:
                add("- Nothing. Every criterion was checked.")
            add("")

    add("## 5. Where observation and public source disagree")
    add("")
    add("When a tester saw something different from what an official page says, the observation is scored and "
        "the disagreement is listed here.")
    add("")
    listed = False
    for wallet, wallet_name in WALLETS:
        for platform, platform_name in platforms_of(wallet):
            for line in conflicts[(wallet, platform)]:
                add("- %s, %s: %s" % (wallet_name, low(platform_name), line))
                listed = True
    if not listed:
        add("- None found.")
    add("")
    add("Where the tester's Receive list and the official network list say the same:")
    add("")
    listed = False
    for wallet, wallet_name in WALLETS:
        for platform, platform_name in platforms_of(wallet):
            symbols = agreed[(wallet, platform)]
            if symbols:
                add("- %s, %s: observation and official page agree for %s (%d of %d coins the tester looked for)."
                    % (wallet_name, low(platform_name), ", ".join(symbols), len(symbols),
                       len(symbols) + sum(1 for line in conflicts[(wallet, platform)] if line.startswith("N1 "))))
                listed = True
    if not listed:
        add("- No Receive list recorded yet.")
    add("")

    add("## 6. Not scored: where the backup is stored")
    add("")
    add("Some wallets offer an encrypted cloud backup, for example in iCloud with a password, next to or instead "
        "of writing down the recovery words. A cloud backup is easier for a beginner. It also moves the recovery "
        "secret into the cloud, where it depends on the cloud account and the password. Whether that is a good "
        "trade belongs in a security section, which this matrix does not have. It earns and costs no points here.")
    add("")
    add("| Wallet and platform | Wallet created with | Backup options offered | Option the wallet pushed | "
        "Backup method used |")
    add("|---|---|---|---|---|")
    for wallet, wallet_name in WALLETS:
        for platform, platform_name in platforms_of(wallet):
            log = logs[(wallet, platform)]
            noted = {} if log is None else (log.get("noted") or {})
            method = None if log is None else log["scored"].get("onboarding_method")
            cells = [method] + [noted.get(field) for field in NOTED_ALLOWED]
            add("| %s, %s | %s |" % (wallet_name, low(platform_name), " | ".join(
                "not recorded" if value is None else words(value) for value in cells)))
            second = None if log is None else log.get("second_route")
            if isinstance(second, dict):
                cells = [second.get("created_with"), second.get("backup_options_offered"),
                         second.get("backup_option_pushed"), second.get("backup_method_used")]
                add("| %s, %s, second route (not scored) | %s |" % (wallet_name, low(platform_name), " | ".join(
                    "not recorded" if value is None else words(value) for value in cells)))
    add("")

    add("## 7. Out of scope and not scored")
    add("")
    for label, name, reference in references:
        bits = []
        scored = reference.get("scored") or {}
        for field, title in (("ui_clarity", "interface"), ("in_app_help", "help"), ("german_ui", "German")):
            if scored.get(field) is not None:
                bits.append("%s: %s" % (title, words(scored[field])))
        bits.extend(cell(text) for text in reference.get("other_observations") or [])
        bits.extend(cell(text) for text in reference.get("out_of_scope") or [])
        add("- Reference, not scored: %s ([notes](../logs/%s.md)). %s" % (label, name, " · ".join(bits)))
    for wallet, wallet_name in WALLETS:
        for platform, platform_name in platforms_of(wallet):
            log = logs[(wallet, platform)]
            for text in ([] if log is None else log.get("out_of_scope") or []):
                add("- %s, %s: %s" % (wallet_name, low(platform_name), cell(text)))
    add("")

    add("## 8. Missing evidence")
    add("")
    if problems:
        for line in problems:
            add("- %s" % line)
    else:
        add("- None. All six logs are present and complete.")
    add("")

    add("## 9. Sources")
    add("")
    add("Every public fact used above, with the date we opened the page. Full table: `data/public_facts.csv`.")
    add("")
    for wallet, wallet_name in WALLETS:
        urls = sorted({(row["source_url"], row["access_date"]) for row in facts.rows
                       if row["wallet"] == wallet and row["source_url"]})
        add("**%s**" % wallet_name)
        add("")
        if urls:
            for url, date in urls:
                add("- %s (accessed %s)" % (url, date))
        else:
            add("- No public source recorded.")
        add("")
    add("Asset list: %s (snapshot %s)" % (assets[0]["source_url"], assets[0]["snapshot_utc"]))
    add("")

    add("## 10. Limits of this pilot")
    add("")
    add("- Three wallets, one run per wallet and platform. One run is an example, not an average.")
    unscored_times = sum(1 for parts in cards.values() if by_criterion(parts, "U1")[0]["outcome"] == NV)
    add("- No stopwatch reading reached the scoring. The scored setup times are estimates from clock times and "
        "are scored at the slowest time those allow. %d of 6 setup times are not scored at all." % unscored_times)
    add("- The route rule (score the route the wallet offers first) leaves backup results unverified where the "
        "tester ran a different route, and two extension logs do not say which route was offered first.")
    add("- For the Coinbase Wallet Chrome extension the setup time was not measured. Its log arrived after the "
        "other five.")
    add("- One tester per platform. Results inside a platform are comparable; results across platforms are not.")
    add("- Each tester set up three wallets in a row. Later setups can be faster because of practice. "
        "The order is in each log.")
    add("- Wallets were new and empty. No tester could open a fee screen. Fee results come from the "
        "providers' documentation or are marked NOT VERIFIED.")
    add("- Support response time was not tested.")
    add("- Security is not rated here.")
    add("")
    return "\n".join(out)


def overview_table(cards):
    lines = ["| Wallet | Platform | Raw score | Rating out of 10 | Coverage-adjusted score | Evidence coverage | "
             "Usability | Networks and coins | Fees | Support |",
             "|---|---|---:|---:|---:|---:|---|---|---|---|"]
    for wallet, wallet_name in WALLETS:
        for platform, platform_name in platforms_of(wallet):
            parts = cards[(wallet, platform)]
            t = totals(parts)
            cats = []
            for prefix, _name in CATEGORIES:
                ct = totals([p for p in parts if p["criterion"].startswith(prefix)])
                cats.append("%s of %s checked" % (fmt(ct["earned"]), fmt(ct["verified"]))
                            if ct["verified"] else "nothing checked")
            lines.append("| %s | %s | %s of %s | %s | %s | %.0f%% | %s |" % (
                wallet_name, platform_name, fmt(t["earned"]), fmt(t["applicable"]), rating_text(t),
                adjusted_text(t), t["coverage"], " | ".join(cats)))
    return lines


def compact_table(cards, logs):
    """Small table for slides. A scorecard without a hands-on log shows no numbers."""
    lines = ["| Wallet | Platform | Raw score | Rating out of 10 | Adjusted | Evidence coverage |",
             "|---|---|---:|---:|---:|---:|"]
    for wallet, wallet_name in WALLETS:
        for platform, label in platforms_of(wallet):
            if logs[(wallet, platform)] is None:
                lines.append("| %s | %s | hands-on test not in yet | - | - | - |" % (wallet_name, label))
                continue
            t = totals(cards[(wallet, platform)])
            lines.append("| %s | %s | %s of %s | %s | %s | %.0f%% |" % (
                wallet_name, label, fmt(t["earned"]), fmt(t["applicable"]), rating_text(t),
                "-" if t["adjusted"] is None else "%.1f" % t["adjusted"], t["coverage"]))
    return lines


def pitch_lines(cards, logs):
    """Sentences for the deck and the pitch script, always taken from the current results."""
    tested = [(wallet, platform, label) for wallet, _n in WALLETS for platform, label in platforms_of(wallet)
              if logs[(wallet, platform)] is not None]
    blocks = {"topweak": ["- No hands-on test is in yet."], "limits": ["- No hands-on test is in yet."],
              "effort": ["no hands-on time recorded yet"], "times": ["No setup time is scored yet."],
              "say_top": ["No hands-on test is in yet."], "say_coverage": ["No hands-on test is in yet."],
              "say_adjusted": ["No hands-on test is in yet."], "weak_each": ["- No hands-on test is in yet."]}
    if not tested:
        return blocks
    best = max(tested, key=lambda key: totals(cards[(key[0], key[1])])["earned"])
    parts = cards[(best[0], best[1])]
    t = totals(parts)
    lost = []
    for criterion, name, _maximum in CRITERIA:
        ct = totals(by_criterion(parts, criterion))
        if ct["verified"] and ct["earned"] < ct["verified"]:
            lost.append((ct["verified"] - ct["earned"], criterion,
                         "%s (%s of %s)" % (name if name.startswith("German") else name[0].lower() + name[1:],
                                                   fmt(ct["earned"]), fmt(ct["verified"]))))
    lost.sort(key=lambda item: (-item[0], item[1]))
    weak = " and ".join(text for _lost, _criterion, text in lost[:2]) or "nothing we could check"
    blocks["topweak"] = ["- **Highest raw score of the %d tested scorecards: %s, %s, %s of %s.** It still loses "
                         "points on %s." % (len(tested), WALLET_NAME[best[0]], low(best[2]), fmt(t["earned"]),
                                             fmt(t["applicable"]), weak)]
    top_adjusted = max(tested, key=lambda key: totals(cards[(key[0], key[1])])["adjusted"] or 0)
    ta = totals(cards[(top_adjusted[0], top_adjusted[1])])
    blocks["say_adjusted"] = [
        "The adjusted score counts only what we could check. %s, %s, has the highest adjusted score, %.1f, but only "
        "%.0f percent of its points were checked, and its raw score is %s of %s. That is why raw score and "
        "coverage always stand next to the adjusted score." % (
            WALLET_NAME[top_adjusted[0]], low(top_adjusted[2]), ta["adjusted"], ta["coverage"],
            fmt(ta["earned"]), fmt(ta["applicable"]))]
    spoken = {"U1": "setup time", "U2": "backup guidance", "U3": "the backup check", "U4": "interface clarity",
              "U5": "German in the app", "U6": "platforms", "N1": "the number of networks",
              "N2": "coverage of the top 20 assets", "F1": "the sending fee display", "F2": "swap fee transparency",
              "F3": "the adjustable fee", "S1": "support channels", "S2": "support in German",
              "S3": "help articles", "S4": "help inside the app"}
    spoken_weak = " and ".join(spoken[criterion] for _lost, criterion, _text in lost[:2]) or "nothing we could check"
    blocks["say_top"] = ["The highest raw score is %s, %s, with %s of %s. It still loses points on %s." % (
        WALLET_NAME[best[0]], low(best[2]), fmt(t["earned"]), fmt(t["applicable"]), spoken_weak)]
    # the biggest loss of checked points for every wallet, so no wallet is shown without a weak point
    per_wallet = []
    for wallet, wallet_name in WALLETS:
        worst = None
        for platform, label in platforms_of(wallet):
            if logs[(wallet, platform)] is None:
                continue
            for criterion, _name, _maximum in CRITERIA:
                ct = totals(by_criterion(cards[(wallet, platform)], criterion))
                if ct["verified"] and ct["earned"] < ct["verified"]:
                    gap = ct["verified"] - ct["earned"]
                    if worst is None or gap > worst[0]:
                        worst = (gap, criterion, label, ct)
        if worst is not None:
            per_wallet.append("%s: %s, %s (%s of %s)" % (wallet_name, spoken[worst[1]], low(worst[2]),
                                                         fmt(worst[3]["earned"]), fmt(worst[3]["verified"])))
    blocks["weak_each"] = ["- **Every wallet loses points.** %s. Highest raw score: %s, %s, %s of %s." % (
        ". ".join(per_wallet), WALLET_NAME[best[0]], low(best[2]), fmt(t["earned"]), fmt(t["applicable"]))]
    coverage = [(totals(cards[(wallet, platform)])["coverage"], WALLET_NAME[wallet], low(label))
                for wallet, platform, label in tested]
    lowest = min(coverage)
    highest = max(coverage)
    blocks["limits"] = ["- **Hands-on logs received: %d of 6.** Evidence coverage of the tested scorecards runs from "
                        "%.0f%% (%s, %s) to %.0f%% (%s, %s). The rest is not verified." % (
                            len(tested), lowest[0], lowest[1], lowest[2], highest[0], highest[1], highest[2])]
    unscored_times = sum(1 for wallet, platform, _label in tested
                         if by_criterion(cards[(wallet, platform)], "U1")[0]["outcome"] == NV)
    blocks["times"] = ["%d of 6 setup times are scored, all as estimates. %d are not scored at all."
                       % (6 - unscored_times - (6 - len(tested)), unscored_times + (6 - len(tested)))]
    blocks["say_coverage"] = ["Evidence coverage runs from %.0f to %.0f percent." % (lowest[0], highest[0])]
    minutes = [logs[(wallet, platform)].get("total_minutes") for wallet, platform, _label in tested]
    minutes = [value for value in minutes if isinstance(value, (int, float)) and not isinstance(value, bool)]
    if minutes:
        blocks["effort"] = ["about %d minutes on average (recorded for %d of 6 tests)" % (
            int(sum(minutes) / len(minutes) + 0.5), len(minutes))]
    return blocks


def observations_table(cards, logs, facts):
    """The 'Test observations' table of LIGHT UP's submission template."""
    lines = ["| Product and version | Evidence and date | Observation | Result | Limitation |",
             "|---|---|---|---|---|"]
    for wallet, wallet_name in WALLETS:
        for platform, platform_name in platforms_of(wallet):
            parts = cards[(wallet, platform)]
            log = logs[(wallet, platform)]
            t = totals(parts)
            name = "%s-%s" % (wallet, platform)
            unverified = [p for p in parts if p["outcome"] == NV]
            limit = "%d items not verified (%s points). One timed run, one tester." % (
                len(unverified), fmt(sum(p["max"] for p in unverified)))
            result = "Raw %s of %s · adjusted %s · coverage %.0f%%" % (
                fmt(t["earned"]), fmt(t["applicable"]), adjusted_text(t), t["coverage"])
            if log is None:
                lines.append("| %s, %s | No hands-on log | [TODO — HUMAN OBSERVATION REQUIRED] | %s | %s |" % (
                    wallet_name, low(platform_name), result, limit))
                continue
            s = log["scored"]

            def said(field, label):
                value = s.get(field)
                return "%s: %s" % (label, "not recorded" if value is None else words(value))

            seconds = s.get("time_to_address_seconds")
            if seconds is not None:
                timing = mmss(seconds) + " min"
            elif s.get("time_estimate_max_seconds") is not None:
                timing = "%s (estimate)" % (s.get("time_estimate_note") or "clock times")
            else:
                timing = "time not recorded"
            observation = "; ".join([
                "first receiving address after %s" % timing,
                said("backup_guidance", "backup"), said("backup_verification", "backup checked"),
                said("ui_clarity", "interface"), said("send_fee_display", "sending fee"),
                said("swap_fee_display", "swap costs"), said("german_ui", "German"), said("in_app_help", "help")])
            lines.append("| %s, %s, version %s | Hands-on log [logs/%s.md](logs/%s.md), %s | %s | %s | %s |" % (
                wallet_name, low(platform_name), cell(log.get("app_version") or "not recorded"), name, name,
                cell(log.get("date") or "date not recorded"), cell(observation), result, limit))
        rows = [row for row in facts.rows if row["wallet"] == wallet and row["criterion"] != "INFO"]
        usable = [row for row in rows if row["usable"]]
        sources = {row["source_url"] for row in usable}
        counts = []
        for platform, platform_name in platforms_of(wallet):
            parts = cards[(wallet, platform)]
            n2 = totals(by_criterion(parts, "N2"))
            counts.append("%s: %d built-in networks, %d of 20 top assets covered" % (
                low(platform_name), len(facts.networks(wallet, platform)), round(n2["earned"] / 0.5)))
        lines.append("| %s, public facts | %d facts from %d official pages, opened 2026-11-28 "
                     "([data/public_facts.csv](data/public_facts.csv)) | %s | Feeds criteria U5, U6, N1, N2, F1 to "
                     "F3, S1 to S3 | %d facts could not be verified |" % (
                         wallet_name, len(usable), len(sources), "; ".join(counts), len(rows) - len(usable)))
    return lines


def minutes_table(logs):
    """Hands-on minutes per wallet and platform, as the testers recorded them."""
    lines = ["| Wallet | Mobile app: minutes | Chrome extension: minutes |", "|---|---:|---:|"]
    recorded = []
    for wallet, wallet_name in WALLETS:
        cells = []
        for platform, _name in platforms_of(wallet):
            log = logs[(wallet, platform)]
            value = None if log is None else log.get("total_minutes")
            if isinstance(value, (int, float)) and not isinstance(value, bool):
                recorded.append(value)
                cells.append(fmt(value))
            else:
                cells.append("not recorded")
        lines.append("| %s | %s |" % (wallet_name, " | ".join(cells)))
    if recorded:
        lines.append("")
        lines.append("Recorded: %d of 6 tests, %s minutes in total, %s minutes per test on average." % (
            len(recorded), fmt(sum(recorded)), fmt(sum(recorded) / len(recorded))))
    return lines


def findings_lines(logs):
    """Unscored observations from the testers, for the submission write-up."""
    lines = []
    for wallet, wallet_name in WALLETS:
        for platform, platform_name in platforms_of(wallet):
            log = logs[(wallet, platform)]
            if log is None:
                continue
            texts = list(log.get("other_observations") or [])
            second = log.get("second_route")
            if isinstance(second, dict) and second.get("note"):
                texts.insert(0, "Second route, not scored: " + second["note"])
            struggle = (log.get("impression") or {}).get("beginner_struggle")
            if struggle:
                texts.append("What a beginner would struggle with, in the tester's words: " + struggle)
            if texts:
                lines.append("**%s, %s** ([log](logs/%s-%s.md))" % (wallet_name, low(platform_name), wallet, platform))
                lines.append("")
                lines.extend("- %s" % cell(text) for text in texts)
                lines.append("")
    return lines or ["No unscored observations recorded."]


MARKER = "<!-- score.py:%s:%s -->"


def inject(path, blocks):
    """Replace the text between marker comments in a hand-written file with generated tables."""
    if not path.exists():
        return False
    text = original = path.read_text(encoding="utf-8")
    for name, lines in blocks.items():
        start, end = MARKER % (name, "start"), MARKER % (name, "end")
        if start in text and end in text:
            head, rest = text.split(start, 1)
            _old, tail = rest.split(end, 1)
            if "\n" in _old or not _old:
                text = head + start + "\n" + "\n".join(lines) + "\n" + end + tail
            else:
                text = head + start + " " + " ".join(lines) + " " + end + tail
    if text != original:
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    return text != original


def describe(p):
    if p["outcome"] == NV:
        return "not verified"
    if p["outcome"] == NA:
        return "not applicable"
    return "%s (%s of %s points)" % (p["value"], fmt(p["points"]), fmt(p["max"]))


def observation_summary(wallet, platform, log):
    name = "%s-%s" % (wallet, platform)
    if log is None:
        return ("Hands-on log: **missing**. No observation was recorded for this scorecard, so every "
                "observation-only criterion is NOT VERIFIED.")
    s = log["scored"]
    bits = ["Hands-on log: [logs/%s.md](../logs/%s.md)" % (name, name)]

    def show(label, value):
        bits.append("%s: %s" % (label, "not recorded" if value in (None, "") else cell(value)))

    show("tester", log.get("tester"))
    show("device", log.get("device_os"))
    if platform != "mobile":
        show("browser", log.get("browser_version"))
    show("version", log.get("app_version"))
    show("store name", log.get("store_product_name"))
    show("order of testing", log.get("test_order"))
    show("wallet created with", None if s.get("onboarding_method") is None else words(s["onboarding_method"]))
    show("of the setup time, backup took",
         None if s.get("backup_seconds") is None else mmss(s["backup_seconds"]) + " min")
    show("could the backup be skipped", s.get("backup_skip_offered"))
    show("interruptions", s.get("interruptions"))
    receive = s.get("receive_list") or {}
    if any(value in ("yes", "no") for value in receive.values()):
        show("seen under Receive", ", ".join("%s %s" % (symbol, receive[symbol]) for symbol in RECEIVE_SYMBOLS
                                              if receive.get(symbol) in ("yes", "no")))
    lines = [" · ".join(bits)]
    second = log.get("second_route")
    if isinstance(second, dict) and second.get("note"):
        lines.append("- Second route, also tried by the tester (OBSERVATION, not scored; the score follows the "
                     "route the wallet offers first): %s" % cell(second["note"]))
    for text in log.get("other_observations") or []:
        lines.append("- Other observation (not scored): %s" % cell(text))
    impression = log.get("impression") or {}
    for key, label in (("worked_well", "What worked well"), ("beginner_struggle", "What a beginner would struggle with"),
                       ("problems", "Problems"), ("could_not_test", "Could not be tested")):
        if impression.get(key):
            lines.append("- %s: %s" % (label, cell(impression[key])))
    return "\n".join(lines)


def main():
    try:
        assets = read_assets()
        facts = Facts(read_facts({asset["symbol"] for asset in assets}))
        cards, logs, problems, conflicts, agreed = {}, {}, [], {}, {}
        for wallet, _name in WALLETS:
            for platform, _pname in platforms_of(wallet):
                log, issues = read_log(wallet, platform)
                logs[(wallet, platform)] = log
                problems.extend(issues)
                cards[(wallet, platform)], conflicts[(wallet, platform)], agreed[(wallet, platform)] =                     score_card(wallet, platform, log, facts, assets)
    except InputError as error:
        print("Cannot score: %s" % error, file=sys.stderr)
        return 1

    references = []
    for _wallet, key, label in REFERENCE_LOGS:
        name = "%s-%s" % (_wallet, key)
        path = LOG_DIR / (name + ".json")
        if path.exists():
            try:
                references.append((label, name, json.loads(path.read_text(encoding="utf-8"))))
            except ValueError as error:
                print("Cannot score: logs/%s.json is not valid JSON: %s" % (name, error), file=sys.stderr)
                return 1
    report = build_report(cards, logs, problems, facts, assets, conflicts, agreed, references)
    OUT_FILE.parent.mkdir(exist_ok=True)
    with open(OUT_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(report)

    print("Wrote results/results.md")
    blocks = {"overview": overview_table(cards), "compact": compact_table(cards, logs),
              "observations": observations_table(cards, logs, facts), "minutes": minutes_table(logs)}
    blocks.update(pitch_lines(cards, logs))
    blocks["findings"] = findings_lines(logs)
    for target in (ROOT / "SUBMISSION.md", ROOT / "pitch" / "deck.md", ROOT / "pitch" / "PITCH_SCRIPT.md"):
        if inject(target, blocks):
            print("Updated the generated parts of %s" % target.relative_to(ROOT).as_posix())
    for wallet, wallet_name in WALLETS:
        for platform, platform_name in platforms_of(wallet):
            t = totals(cards[(wallet, platform)])
            print("  %-16s %-17s raw %5s of %-5s adjusted %-6s coverage %3.0f%%" % (
                wallet_name, platform_name, fmt(t["earned"]), fmt(t["applicable"]),
                "-" if t["adjusted"] is None else "%.1f" % t["adjusted"], t["coverage"]))
    if problems:
        print("  %d piece(s) of evidence missing; see section 8 of the results." % len(problems))
    return 0


if __name__ == "__main__":
    sys.exit(main())
