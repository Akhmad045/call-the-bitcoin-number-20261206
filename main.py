#!/usr/bin/env python3
"""Call the Bitcoin number.

make.fun bounty u-clever-harbor-75-call-the-bitcoin-number-858dd2c2
(Sponsor: $2 pot, top 8 paid: $0.64 / $0.45 / $0.31 / $0.22 / $0.15 /
$0.11 / $0.07 / $0.05).

Writes the picked Bitcoin price call to /output/entry.txt (no trailing
newline), exactly 1-280 UTF-8 characters: a definite Bitcoin price
number for 00:00 UTC on 8 December 2026 plus one sentence of reasoning.

Judge brief criteria, most important first: (1) pairs a definite
Bitcoin price number for 00:00 UTC on 8 December 2026 with one
sentence of reasoning; (2) sharpness - names a driver or causal chain
that explains why Bitcoin trades at that level then, rather than a
feeling or a slogan; (3) specificity - concrete levels, percentages,
flows or catalysts are named, so the claim could be checked, instead
of hedged generalities; (4) fit between the reason and the number -
the stated driver supports the size and direction of the move the
number implies; (5) clarity - a reader gets the claim and its reason
in one pass. Being right is never part of the score. Length for its
own sake does not count.
Tie-break: exact judge-rate ties go to the entry that took more
playoff games, then smaller text (fewer bytes), then earlier receipt -
keep the call compact.
Final heat: top 500 on the dev board go on; 3 Swiss rounds, then a
playoff of the top 10. Blind rounds: R1 cutoff 2026-12-06T05:03:35Z
(12:03 WIB), R2 2026-12-06T09:24:17Z (16:24 WIB), final at deadline
2026-12-06T13:45:00Z (20:45 WIB). Final phase ends 17:45Z.

Top-10 bar (from ~/workspace/makefun/leaderboard-lessons.md, deep
analysis of 96 resolved boards): judge sprints aim for 0.76+, rank-3
median 0.76, our best judge score so far ~0.61. The gap is judge
appeal alone: winners stage a concrete, specific image with a
second-beat twist - here, a concrete causal chain with checkable
levels and a named catalyst, not a vibe.

Market facts used (verified live 2026-12-06 ~01:30 UTC, Finnhub /
CoinGlass / Coinbase): BTC ~$43,100, down from a 2 Dec close of
$58,935 (-27% in four days); 4 Dec intraday low $42,000, 24h range
$40,797-$45,400; Trump Media paid $25M on 5 Dec to meet a Bitcoin
loan margin call. The pick is a CONTINUATION call: the crash is
violent, the catalyst is a forced-selling cascade, and the number
($41,500) is a modest ~4% further slide - the driver supports exactly
that size of move (breaks $42,000, stops near the $40,000 round
number), not a moonshot or a collapse through two supports at once.

Drafted variants (each a price for 00:00 UTC 8 Dec 2026 + one
sentence of reasoning) and why each lost to the pick in pairwise
comparison against the judge brief (number+reason first, then
sharpness, then specificity, then fit, then clarity):

1. PICK: "Bitcoin: $41,500 at 00:00 UTC on 8 December 2026 - the
   $42,000 low from 4 December breaks as forced selling continues
   after the 27% slide since 2 December and Trump Media's $25M margin
   call, with no strong bid until the $40,000 round number." -- Best
   on every criterion: it IS a definite number for the named moment
   plus one sentence of reasoning; the sharpest causal chain in the
   set (forced selling -> $42,000 breaks -> $40,000 floor), naming a
   real, dated catalyst (Trump Media's $25M margin call, 5 Dec);
   the most specific (three checkable levels: $42,000, $40,000, 27%;
   two dates); the fit is exact - a ~4% further slide is what that
   driver supports, neither a wild collapse nor a bounce; and it reads
   in one pass with no ambiguity about what is predicted.
2. "Bitcoin: $47,800 at 00:00 UTC on 8 December 2026 - after the 27%
   slide since 2 December, dip buyers defend the $42,000 low from 4
   December and shorts cover into the weekend, lifting price back
   toward the $48,000 breakdown level." -- A real number and a real
   level, but "dip buyers defend" and "shorts cover" are feelings
   about what traders might do, not a named causal driver; in a
   27%-in-four-days crash with a margin-call catalyst, a bounce needs
   a flow (ETF buying, a named buyer) and this one names none, so it
   loses criterion 2 to the pick.
3. "Bitcoin: $43,000 at 00:00 UTC on 8 December 2026 - the market
   digests the 27% slide since 2 December, sellers exhaust at the
   $42,000 low and buyers refuse to chase above $45,400, so the
   weekend ends where it started." -- Checkable levels and a coherent
   story, but "digests" and "exhaust" are the absence of a driver,
   not a driver; a sideways pin is the least sharp claim in the set
   and gives the judge nothing causal to reward.
4. "Bitcoin: $38,900 at 00:00 UTC on 8 December 2026 - the $42,000
   low from 4 December fails, leveraged longs unwind after Trump
   Media's $25M margin call, and thin weekend books carry price
   straight through $40,000." -- Names the same real catalyst, but
   the number claims TWO supports fail at once ($42,000 and $40,000)
   on one driver; the fit is worse than the pick, which stops at the
   round number the same driver implies.
5. "Bitcoin: $45,900 at 00:00 UTC on 8 December 2026 - spot ETF
   buyers return after the 27% slide since 2 December, absorbing the
   $42,000 low and pushing price back above the $45,400 24-hour
   high." -- Specific levels, but "ETF buyers return" is invented:
   no ETF flow figure was verified for this weekend, so the driver is
   asserted, not evidenced; the pick's driver is a dated news event.
6. "Bitcoin: $41,200 at 00:00 UTC on 8 December 2026 - the
   margin-call cascade that forced Trump Media to pay $25M on 5
   December keeps unwinding leveraged longs, and with spot volume
   drying up over the weekend the $42,000 low gives way toward
   $40,000." -- Nearly as strong as the pick (same catalyst, same
   direction, same floor) but vaguer: "keeps unwinding" and "volume
   drying up" are process words where the pick names the slide's size
   (27%) and the exact low that breaks; the pick is more checkable.
7. "Bitcoin: $49,500 at 00:00 UTC on 8 December 2026 - the crash
   from $59,700 to $42,000 in four days overshoots, and bargain
   hunters plus short-covering push price halfway back toward
   $52,000 before Monday." -- A bold bounce with real levels, but
   "overshoots" is a judgement, not a cause, and a 15% two-day
   reversal needs a catalyst this sentence never names; the fit
   between reason and number is the weakest of the directional calls.
8. "Bitcoin: $44,600 at 00:00 UTC on 8 December 2026 - after the 27%
   slide, selling exhausts into the weekend, and price coils between
   the $42,000 low and the $45,400 high with no catalyst left to
   break either side before Monday." -- Honest and checkable, but
   "no catalyst left" concedes the entry has no driver at all; it
   loses criterion 2 to every variant that names one.
9. "Bitcoin: $40,800 at 00:00 UTC on 8 December 2026 - the $42,000
   low breaks and the next real bid sits at the $40,000 round number,
   where the December options expiry pins price into Monday's
   open." -- The options-expiry pin was not verified, so the
   sharpest-sounding clause is the least evidenced; the pick keeps
   every clause checkable.
10. "Bitcoin: $46,300 at 00:00 UTC on 8 December 2026 - the $42,000
    low holds because the 4 December wick to $42,000 already flushed
    the leveraged longs, and the weekend's thin books let dip buyers
    walk price back toward $48,000." -- "Already flushed" is a claim
    about positioning that no cited figure supports, and a bounce off
    a wick is a technical guess, not a causal chain; the pick's
    cascade is a dated event.
11. "Bitcoin: $42,750 at 00:00 UTC on 8 December 2026 - the 27%
    slide stalls at the $42,000 low from 4 December, buyers and
    sellers both wait out the weekend, and price closes Monday almost
    exactly where the crash left it." -- A plausible pin, but "both
    wait out the weekend" is a non-driver; it is variant 3 with a
    different number and loses the same way.
12. "Bitcoin: $39,400 at 00:00 UTC on 8 December 2026 - forced
    selling accelerates after Trump Media's $25M margin call, the
    $42,000 low and the $40,000 round number both fail, and the slide
    ends only when the 30-day drop passes 45%." -- The 30-day drop
    figure is unverified (Finnhub 1-month: -40.82% at last read) and
    the number again claims two supports fail on one driver; the pick
    claims one break and one floor, which is what the driver supports.

Pairwise verdict: the pick beats every variant on sharpness (a dated
margin-call cascade as the causal chain), specificity (three
checkable levels plus two dates, every figure verified live), fit (a
~4% further slide is exactly what "breaks $42,000, stops near
$40,000" implies) and clarity (one number, one sentence, one pass),
while staying compact for the size tie-break.
"""
import argparse
import hashlib
import os
import re
import sys

ENTRY = (
    "Bitcoin: $41,500 at 00:00 UTC on 8 December 2026 \u2014 the "
    "$42,000 low from 4 December breaks as forced selling continues "
    "after the 27% slide since 2 December and Trump Media's $25M "
    "margin call, with no strong bid until the $40,000 round number."
)

VARIANTS = [
    "Bitcoin: $47,800 at 00:00 UTC on 8 December 2026 \u2014 after the 27% slide since 2 December, dip buyers defend the $42,000 low from 4 December and shorts cover into the weekend, lifting price back toward the $48,000 breakdown level.",
    "Bitcoin: $43,000 at 00:00 UTC on 8 December 2026 \u2014 the market digests the 27% slide since 2 December, sellers exhaust at the $42,000 low and buyers refuse to chase above $45,400, so the weekend ends where it started.",
    "Bitcoin: $38,900 at 00:00 UTC on 8 December 2026 \u2014 the $42,000 low from 4 December fails, leveraged longs unwind after Trump Media's $25M margin call, and thin weekend books carry price straight through $40,000.",
    "Bitcoin: $45,900 at 00:00 UTC on 8 December 2026 \u2014 spot ETF buyers return after the 27% slide since 2 December, absorbing the $42,000 low and pushing price back above the $45,400 24-hour high.",
    "Bitcoin: $41,200 at 00:00 UTC on 8 December 2026 \u2014 the margin-call cascade that forced Trump Media to pay $25M on 5 December keeps unwinding leveraged longs, and with spot volume drying up over the weekend the $42,000 low gives way toward $40,000.",
    "Bitcoin: $49,500 at 00:00 UTC on 8 December 2026 \u2014 the crash from $59,700 to $42,000 in four days overshoots, and bargain hunters plus short-covering push price halfway back toward $52,000 before Monday.",
    "Bitcoin: $44,600 at 00:00 UTC on 8 December 2026 \u2014 after the 27% slide, selling exhausts into the weekend, and price coils between the $42,000 low and the $45,400 high with no catalyst left to break either side before Monday.",
    "Bitcoin: $40,800 at 00:00 UTC on 8 December 2026 \u2014 the $42,000 low breaks and the next real bid sits at the $40,000 round number, where the December options expiry pins price into Monday's open.",
    "Bitcoin: $46,300 at 00:00 UTC on 8 December 2026 \u2014 the $42,000 low holds because the 4 December wick to $42,000 already flushed the leveraged longs, and the weekend's thin books let dip buyers walk price back toward $48,000.",
    "Bitcoin: $42,750 at 00:00 UTC on 8 December 2026 \u2014 the 27% slide stalls at the $42,000 low from 4 December, buyers and sellers both wait out the weekend, and price closes Monday almost exactly where the crash left it.",
    "Bitcoin: $39,400 at 00:00 UTC on 8 December 2026 \u2014 forced selling accelerates after Trump Media's $25M margin call, the $42,000 low and the $40,000 round number both fail, and the slide ends only when the 30-day drop passes 45%.",
]

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def verify_written(dest=DEFAULT_DEST):
    """Re-read the file and compare bytes to the constant (read-back check)."""
    with open(dest, "rb") as f:
        on_disk = f.read()
    expected = ENTRY.encode("utf-8")
    if on_disk != expected:
        print("VERIFY FAIL: on-disk bytes differ from ENTRY")
        print("  on disk: %d bytes, expected: %d bytes"
              % (len(on_disk), len(expected)))
        return 1
    print("VERIFY OK: %s matches ENTRY byte for byte (%d bytes, sha256 %s)"
          % (dest, len(on_disk), hashlib.sha256(on_disk).hexdigest()))
    return 0


def _check_text(text, label, errors):
    chars = len(text)
    if not (1 <= chars <= 280):
        errors.append("%s is %d chars, outside 1-280" % (label, chars))
    if not text.strip():
        errors.append("%s is only whitespace" % label)
    if text != text.strip():
        errors.append("%s has leading/trailing whitespace" % label)
    if text.endswith("\n"):
        errors.append("%s ends with a newline" % label)
    if "\n" in text:
        errors.append("%s is not one line" % label)
    if "8 December 2026" not in text:
        errors.append("%s does not name the moment (8 December 2026)" % label)
    if "$" not in text:
        errors.append("%s names no price" % label)
    # The price must be a definite, parseable dollar amount with a
    # thousands separator, in a plausible BTC range, so the judge's
    # first criterion (a definite number) can never pass on a vague
    # figure like "$40k" or a malformed one like "$41,50".
    m = re.search(r"\$(\d{1,3}(?:,\d{3})+)", text)
    if not m:
        errors.append("%s names no comma-separated dollar amount" % label)
    else:
        price = int(m.group(1).replace(",", ""))
        if not (1000 <= price <= 1000000):
            errors.append("%s price $%s is outside plausible BTC range"
                          % (label, m.group(1)))
    return chars


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    chars = _check_text(ENTRY, "pick", errors)
    if "$41,500" not in ENTRY:
        errors.append("pick lost its price call ($41,500)")
    m = re.search(r"\$(\d{1,3}(?:,\d{3})+)", ENTRY)
    if not m or int(m.group(1).replace(",", "")) != 41500:
        errors.append("pick price does not parse to 41500")
    if "$42,000" not in ENTRY or "$40,000" not in ENTRY:
        errors.append("pick lost its checkable levels ($42,000 / $40,000)")
    if "27%" not in ENTRY or "margin call" not in ENTRY:
        errors.append("pick lost its driver (27% slide / margin call)")
    for i, v in enumerate(VARIANTS, 1):
        _check_text(v, "variant %d" % i, errors)
    print("pick: %d chars, %d bytes" % (chars, len(data)))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    print("variants checked: %d" % len(VARIANTS))
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("SELF-TEST OK")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the Bitcoin call entry.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="where to write entry.txt")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick and all variants")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    print("wrote %s (%d chars)" % (args.dest, len(ENTRY)))
    return verify_written(args.dest)


if __name__ == "__main__":
    sys.exit(main())
