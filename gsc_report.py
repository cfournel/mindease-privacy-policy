#!/usr/bin/env python3
"""Search Console report for onirahypno.com: traffic trend, top pages/queries, indexation.

Needs Application Default Credentials with the webmasters.readonly scope:
    gcloud auth application-default login \
        --scopes=https://www.googleapis.com/auth/webmasters.readonly,https://www.googleapis.com/auth/cloud-platform
and a project with the Search Console API enabled (GSC_QUOTA_PROJECT, default below).

Usage: python3 gsc_report.py [--days 28] [--no-inspect] [--email ADDRESS]
--email sends it through Gmail SMTP; credentials in ~/.config/gsc-report.env, see
send_mail(). The report is saved to
~/gsc-reports/YYYY-MM-DD.md either way.
Check monthly: nothing on this site moves in days (see marketing/BACKLINKS.md).
"""
import argparse
import collections
import concurrent.futures
import contextlib
import datetime
import email.message
import io
import json
import os
import re
import smtplib
import subprocess
import time
import urllib.error
import urllib.request

SITE = "sc-domain:onirahypno.com"
QUOTA_PROJECT = os.environ.get("GSC_QUOTA_PROJECT", "arcane-bit-505212-f8")
HERE = os.path.dirname(os.path.abspath(__file__))


_token = {"value": None, "at": 0.0}


def token():
    """One gcloud call per run; refreshed after 45 min (tokens last an hour)."""
    if _token["value"] is None or time.monotonic() - _token["at"] > 45 * 60:
        _token["value"] = subprocess.check_output(
            ["gcloud", "auth", "application-default", "print-access-token"]).decode().strip()
        _token["at"] = time.monotonic()
    return _token["value"]


def call(url, body):
    req = urllib.request.Request(
        url, data=json.dumps(body).encode(),
        headers={"Authorization": "Bearer " + token(),
                 "x-goog-user-project": QUOTA_PROJECT,
                 "Content-Type": "application/json"})
    for attempt in range(4):
        try:
            return json.load(urllib.request.urlopen(req, timeout=60))
        except urllib.error.HTTPError as e:
            if (e.code < 500 and e.code != 429) or attempt == 3:
                raise
        except urllib.error.URLError:
            if attempt == 3:
                raise
        time.sleep(5 * 2 ** attempt)


def query(start, end, dims=None, limit=25):
    body = {"startDate": str(start), "endDate": str(end), "rowLimit": limit}
    if dims:
        body["dimensions"] = dims
    url = "https://www.googleapis.com/webmasters/v3/sites/%s/searchAnalytics/query" % \
        SITE.replace(":", "%3A")
    return call(url, body).get("rows", [])


def totals(start, end):
    rows = query(start, end)
    return rows[0] if rows else {"clicks": 0, "impressions": 0, "ctr": 0, "position": 0}


def indexation():
    urls = sorted(set(re.findall(r"<loc>([^<]+)", open(os.path.join(HERE, "sitemap.xml")).read())))
    states = collections.Counter()
    missing = []
    token()  # fetch it once before the threads start

    def inspect(u):
        return call("https://searchconsole.googleapis.com/v1/urlInspection/index:inspect",
                    {"inspectionUrl": u, "siteUrl": SITE})

    # Each inspection takes ~6-7 s at Google; 32 at a time is ~290/min, under half the 600/min quota.
    with concurrent.futures.ThreadPoolExecutor(max_workers=32) as pool:
        results = list(pool.map(inspect, urls))
    for u, r in zip(urls, results):
        state = r["inspectionResult"]["indexStatusResult"].get("coverageState", "?")
        states[state] += 1
        if not state.startswith("Submitted and indexed"):
            missing.append((u, state))
    return len(urls), states, missing


def send_mail(to, subject, body):
    """Gmail SMTP with an app password: gcloud's OAuth client is blocked for gmail.send.

    Credentials live outside the repo, in ~/.config/gsc-report.env (chmod 600):
        GMAIL_USER=you@gmail.com
        GMAIL_APP_PASSWORD=xxxx xxxx xxxx xxxx
    """
    env = {}
    with open(os.path.expanduser("~/.config/gsc-report.env")) as f:
        for line in f:
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.strip().split("=", 1)
                env[k] = v.strip().strip("\"'")
    msg = email.message.EmailMessage()
    msg["From"], msg["To"], msg["Subject"] = env["GMAIL_USER"], to, subject
    msg.set_content(body)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(env["GMAIL_USER"], env["GMAIL_APP_PASSWORD"].replace(" ", ""))
        smtp.send_message(msg)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--email", help="send the report to this address")
    ap.add_argument("--days", type=int, default=28)
    ap.add_argument("--no-inspect", action="store_true")
    a = ap.parse_args()
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        report(a)
    text = buf.getvalue()
    print(text)
    outdir = os.path.expanduser("~/gsc-reports")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "%s.md" % datetime.date.today()), "w") as f:
        f.write(text)
    if a.email:
        send_mail(a.email, "onirahypno.com Search Console, %s" % datetime.date.today(), text)


OPPORTUNITY = (5, 20)

# Pages whose copy was changed on purpose, by date: the report compares the days since with as many days before.
WATCH = {
    "2026-12-09": ("titles rewritten", [
        "/", "/guides/how-street-hypnosis-works/", "/es/guias/como-funciona-la-hipnosis-callejera/",
        "/fr/hypnose/perte-de-poids/", "/fr/hypnose/micro-sieste/"]),
    "2026-12-26": ("ES/PT content extended", [
        "/es/hipnosis/reprogramar-la-mente/", "/es/guias/mejores-apps-hipnosis-ia/",
        "/es/guias/hipnosis-o-meditacion/", "/es/guias/son-peligrosos-los-suenos-lucidos/",
        "/es/guias/tecnica-ssild/", "/es/guias/tecnica-wbtb-despertar-y-volver-a-dormir/",
        "/pt/guias/melhores-apps-de-hipnose-com-ia/"]),
}
WATCH_DAYS = 28  # longest window on each side


def watch(end):
    """Before/after of WATCH. Few impressions a week per page: a verdict needs about four weeks."""
    print("## Changed pages, before and after\n")
    for day, (what, paths) in sorted(WATCH.items()):
        changed = datetime.date.fromisoformat(day)
        n = min((end - changed).days, WATCH_DAYS)  # the day of the change itself is left out
        if n < 1:
            print("### %s, %s: no data yet\n" % (day, what))
            continue
        d = datetime.timedelta
        spans = [(changed - d(days=n), changed - d(days=1)), (changed + d(days=1), changed + d(days=n))]
        before, after = ({r["keys"][0]: r for r in query(s, e, ["page"], 1000)} for s, e in spans)
        print("### %s, %s (%d days each side%s)\n" % (day, what, n, "" if n >= WATCH_DAYS else ", too early to judge"))
        for p in paths:
            cells = []
            for rows in (before, after):
                r = rows.get("https://onirahypno.com" + p)
                cells.append("%d imp, %d clicks, pos %.1f" % (r["impressions"], r["clicks"], r["position"]) if r else "nothing")
            print("- %s: %s -> %s" % (p, *cells))
        print()


def line(r):
    print("- %s — %d imp, %d clicks, pos %.1f" % (
        r["keys"][0].replace("https://onirahypno.com", ""),
        r["impressions"], r["clicks"], r["position"]))


def report(a):
    # Search Console data lags ~2 days.
    end = datetime.date.today() - datetime.timedelta(days=2)
    start = end - datetime.timedelta(days=a.days - 1)
    p_end = start - datetime.timedelta(days=1)
    p_start = p_end - datetime.timedelta(days=a.days - 1)

    cur, prev = totals(start, end), totals(p_start, p_end)
    print("# onirahypno.com — %s to %s (vs %s to %s)\n" % (start, end, p_start, p_end))
    for k in ("clicks", "impressions"):
        print("- %s: %d (previous %d)" % (k, cur[k], prev[k]))
    print("- avg position: %.1f (previous %.1f)\n" % (cur["position"], prev["position"]))

    # The API orders rows by clicks, and with ~0 clicks a short rowLimit cut the list
    # alphabetically: fetch every row, then rank by impressions.
    rows = {dim: sorted(query(start, end, [dim], 1000),
                        key=lambda r: (-r["impressions"], -r["clicks"], r["position"]))
            for dim in ("page", "query", "country")}

    for dim, title in (("page", "Pages"), ("query", "Queries"), ("country", "Countries")):
        print("## %s (top 15 by impressions, %d in all)\n" % (title, len(rows[dim])))
        for r in rows[dim][:15]:
            line(r)
        print()

    # Already on page 1-2: the cheapest to push into the top results.
    print("## Opportunities: position %d-%d, by impressions\n" % OPPORTUNITY)
    for dim, title in (("page", "Pages"), ("query", "Queries")):
        near = [r for r in rows[dim] if OPPORTUNITY[0] <= r["position"] <= OPPORTUNITY[1]]
        print("### %s (%d)\n" % (title, len(near)))
        for r in near[:15]:
            line(r)
        print()

    watch(end)

    if not a.no_inspect:
        n, states, missing = indexation()
        print("## Indexation (%d sitemap URLs)\n" % n)
        for s, c in states.most_common():
            print("- %s: %d" % (s, c))
        for u, s in missing:
            print("  - %s — %s" % (u.replace("https://onirahypno.com", ""), s))


if __name__ == "__main__":
    main()
