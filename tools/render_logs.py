#!/usr/bin/env python3
"""Writes the readable log (logs/<wallet>-<platform>.md) from its JSON twin.

Usage:
    python tools/render_logs.py

The JSON file holds what the tester reported. The Markdown file follows
LIGHT UP's hands-on test log template and is generated from the JSON, so the
two can never disagree. Anything the tester did not report is shown as
"[TODO — HUMAN OBSERVATION REQUIRED]" and is never filled with a guess.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOG_DIR = ROOT / "logs"
TODO = "[TODO — HUMAN OBSERVATION REQUIRED]"
WALLET_NAME = {"coinbase-wallet": "Coinbase Wallet", "metamask": "MetaMask", "phantom": "Phantom"}
PLATFORM_NAME = {"mobile": "mobile app", "extension": "Chrome browser extension",
                 "webapp": "web app in the desktop browser (unscored reference; the Chrome extension has its own log)"}

ANSWERS = [
    ("time_to_address_seconds", "Time from install tap to first receiving address"),
    ("backup_seconds", "Of that, time spent on the backup step"),
    ("interruptions", "Interruptions not caused by the wallet (left out of the time)"),
    ("onboarding_method", "How the new wallet was created"),
    ("backup_guidance", "Backup guidance"),
    ("backup_skip_offered", "Was a way to skip or postpone the backup offered?"),
    ("backup_verification", "Did the wallet check the backup?"),
    ("ui_clarity", "User interface"),
    ("send_fee_display", "Sending fee before confirming"),
    ("custom_fee", "Changing the network fee"),
    ("swap_fee_display", "Swap costs before confirming"),
    ("german_ui", "German interface"),
    ("german_how", "How the interface was switched to German"),
    ("in_app_help", "Help or support inside the app"),
    ("help_steps", "Number of taps or clicks to reach help"),
]
RECEIVE_COINS = [("BTC", "Bitcoin (BTC)"), ("ETH", "Ethereum (ETH)"), ("SOL", "Solana (SOL)"), ("XRP", "XRP"),
                 ("XLM", "Stellar (XLM)"), ("DOGE", "Dogecoin (DOGE)"), ("LTC", "Litecoin (LTC)")]
NOTES = [
    ("backup_options_offered", "Backup options the wallet offered"),
    ("backup_option_pushed", "Backup option the wallet pushed"),
    ("backup_method_used", "Backup method used"),
]
READABLE = {
    "manual_words": "manual words",
    "encrypted_cloud": "encrypted cloud backup",
    "blocked_empty_wallet": "blocked: empty wallet",
    "shown_on_confirm": "shown on confirm screen",
    "only_in_details": "only in details",
    "own_value": "own value",
    "presets_only": "presets only",
    "not_possible": "not possible",
    "itemized": "wallet fee listed separately",
    "total_only": "only a total",
    "not_shown": "not shown",
    "no_swap_function": "no swap function",
    "found_3_or_fewer": "found in 3 steps or fewer",
    "found_more_or_website": "found with more steps or only a website",
    "not_found_2min": "not found in 2 minutes",
    "not_applicable": "not applicable (no recovery phrase)",
    "not_clear": "not clear",
    "available_extent_not_specified": "available, extent not specified by the tester (scored as partly)",
    "not_found_by_tester": "not found by the tester (looked, could not find the option)",
    "not_available": "not available",
    "recovery_phrase": "recovery phrase",
    "email_or_social_login": "e-mail or social login",
}


def show(value):
    if value is None or value == "":
        return TODO
    text = READABLE.get(value, str(value)) if isinstance(value, str) else str(value)
    return text.replace("|", "/").replace("\n", " ")


def mmss(seconds):
    return TODO if seconds is None else "%d:%02d" % (seconds // 60, seconds % 60)


def render(log):
    scored = log.get("scored", {})
    impression = log.get("impression", {})
    wallet = WALLET_NAME.get(log.get("wallet"), show(log.get("wallet")))
    platform = PLATFORM_NAME.get(log.get("platform"), show(log.get("platform")))
    out = []
    add = out.append
    add("# Hands-on test log: %s, %s" % (wallet, platform))
    add("")
    add("**Never write seed words, keys, PINs or full addresses here.**")
    add("")
    add("One log per wallet and platform, in the format of LIGHT UP's hands-on test log. It contains only what "
        "the tester saw. This file is generated from its twin `.json` file by `python tools/render_logs.py`.")
    add("")
    add("%s · %s · %s · %s · %s" % (show(log.get("track")), wallet, show(log.get("date")),
                                    show(log.get("device_os")), platform))
    add("")
    add("| Field | Entry |")
    add("|---|---|")
    add("| Tester | %s |" % show(log.get("tester")))
    if log.get("platform") != "mobile":
        add("| Browser and version | %s |" % show(log.get("browser_version")))
    add("| App or extension version | %s |" % show(log.get("app_version")))
    add("| Exact product name in the store | %s |" % show(log.get("store_product_name")))
    add("| Order of testing today (1st, 2nd, 3rd) | %s |" % show(log.get("test_order")))
    add("| Start and end time of the whole test | %s to %s |" % (show(log.get("start_time")),
                                                               show(log.get("end_time"))))
    add("| Total minutes for this wallet | %s |" % show(log.get("total_minutes")))
    if log.get("entry_source"):
        add("")
        add("How this log was entered: %s" % show(log["entry_source"]))
    add("")
    add("## Steps")
    add("")
    add("| Step | Time (minutes) | Observation | Where you got stuck |")
    add("|---|---|---|---|")
    for number, step in enumerate(log.get("steps", []), start=1):
        add("| %d. %s | %s | %s | %s |" % (number, show(step.get("step")), show(step.get("minutes")),
                                          show(step.get("observation")), show(step.get("stuck"))))
    add("")
    add("## Fixed answers (these are scored)")
    add("")
    add("| Question | Answer |")
    add("|---|---|")
    for field, question in ANSWERS:
        value = scored.get(field)
        text = mmss(value) if field in ("time_to_address_seconds", "backup_seconds") else show(value)
        if field == "time_to_address_seconds" and value is None and scored.get("time_estimate_max_seconds") is not None:
            text = "No stopwatch time. ESTIMATE: %s. Scored at the slowest time this allows, %s." % (
                show(scored.get("time_estimate_note")), mmss(scored["time_estimate_max_seconds"]))
        add("| %s | %s |" % (question, text))
    add("")
    add("## Coins offered under \"Receive\"")
    add("")
    add("An observation. It comes before what the provider's website says.")
    add("")
    add("| Coin | Offered under Receive? |")
    add("|---|---|")
    receive = scored.get("receive_list") or {}
    for symbol, coin in RECEIVE_COINS:
        add("| %s | %s |" % (coin, show(receive.get(symbol))))
    add("")
    add("## Extra notes (not scored)")
    add("")
    add("| Question | Answer |")
    add("|---|---|")
    noted = log.get("noted") or {}
    for field, question in NOTES:
        add("| %s | %s |" % (question, show(noted.get(field))))
    second = log.get("second_route")
    if isinstance(second, dict):
        add("")
        add("## Second route (observation, not scored)")
        add("")
        add("The score follows the route the wallet offers first. The tester also tried a second route.")
        add("")
        add("| Question | Answer |")
        add("|---|---|")
        add("| How the second wallet was created | %s |" % show(second.get("created_with")))
        add("| Backup guidance | %s |" % show(second.get("backup_guidance")))
        add("| Backup options the wallet offered | %s |" % show(second.get("backup_options_offered")))
        add("| Backup option the wallet pushed | %s |" % show(second.get("backup_option_pushed")))
        add("| Backup method used | %s |" % show(second.get("backup_method_used")))
        add("| Did the wallet check the backup with a word quiz? | %s |" % show(second.get("backup_verification")))
        add("| Note | %s |" % show(second.get("note")))
    if log.get("out_of_scope"):
        add("")
        add("## Out of scope (not scored)")
        add("")
        for text in log["out_of_scope"]:
            add("- %s" % show(text))
    if log.get("other_observations"):
        add("")
        add("## Other observations (not scored)")
        add("")
        for text in log["other_observations"]:
            add("- %s" % show(text))
    add("")
    add("## Overall impression")
    add("")
    add("- User interface: %s" % show(scored.get("ui_clarity")))
    add("- What worked well: %s" % show(impression.get("worked_well")))
    add("- What a beginner would struggle with: %s" % show(impression.get("beginner_struggle")))
    add("- Problems and interruptions: %s" % show(impression.get("problems")))
    add("- What you could not test, and why: %s" % show(impression.get("could_not_test")))
    add("")
    return "\n".join(out)


def main():
    count = 0
    for path in sorted(LOG_DIR.glob("*.json")):
        if path.name == "LOG_FORM.json":
            continue
        try:
            log = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            print("%s is not valid JSON: %s" % (path.name, error), file=sys.stderr)
            return 1
        target = path.with_suffix(".md")
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(render(log))
        print("Wrote logs/%s" % target.name)
        count += 1
    if count == 0:
        print("No log files found in logs/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
