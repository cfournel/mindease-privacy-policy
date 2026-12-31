#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit the built site: indexability checks in every language, plus Lighthouse.

    python3 audit.py                 # static checks on the built files
    python3 audit.py --lighthouse    # + Lighthouse on a sample (home + 1 theme per language)
    python3 audit.py --lighthouse --all
    python3 audit.py --live          # audit https://onirahypno.com instead of the build
    python3 audit.py --doi           # + resolve every cited DOI on doi.org (network)

Exit code is 1 if anything failed, so this can gate a deploy.

Two halves, because no single tool covers both:

* **Lighthouse** (Google's own, run headless against the installed Chrome) scores
  performance, accessibility, best practices and SEO per page. Its SEO category is
  deliberately generic — it checks that a page *can* be indexed, not that a
  25-page trilingual site is wired together correctly. It has no idea that
  `/fr/hypnose/sommeil/` and `/hypnosis/sleep/` are the same page in two
  languages.
* **The static checks here** cover exactly that gap, and they are the ones that
  actually break silently: an hreflang set that is not reciprocal, a canonical
  pointing at the wrong language, a page missing from the sitemap, two languages
  sharing a description. None of it is visible in a browser, and all of it costs
  rankings.

Lighthouse needs `npx` and Chrome; the static checks need neither, so the useful
half still runs anywhere.
"""

import argparse
import collections
import glob
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import threading
import xml.etree.ElementTree as ET
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

from content import SITE, THEMES, GUIDES, LANGS
from content_partners import PARTNERS

ROOT = os.path.dirname(os.path.abspath(__file__))
ORIGIN = SITE["origin"]

# Google truncates around these; over is not an error, just wasted space.
TITLE_MAX = 60
DESC_MIN, DESC_MAX = 70, 160
THIN_CONTENT_WORDS = 300

errors, warnings = [], []


def fail(page, msg):
    errors.append((page, msg))


def warn(page, msg):
    warnings.append((page, msg))


# ------------------------------------------------------------- local serve ----

def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def serve(directory):
    """Serve the build so root-absolute paths (/assets/…) resolve like on Pages."""
    port = free_port()
    handler = lambda *a, **kw: QuietHandler(*a, directory=directory, **kw)
    httpd = ThreadingHTTPServer(("127.0.0.1", port), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd, "http://127.0.0.1:%d" % port


# ------------------------------------------------------------ page parsing ----

def page_paths():
    """Every built page, as a site path -> file path map."""
    out = {}
    for f in glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True):
        rel = os.path.relpath(f, ROOT)
        path = "/" if rel == "index.html" else "/" + rel[: -len("index.html")]
        out[path] = f
    return out


def attr(tag, name):
    m = re.search(r'%s="([^"]*)"' % name, tag)
    return m.group(1) if m else None


def parse(markup):
    head = markup.split("</head>", 1)[0]
    links = re.findall(r"<link [^>]*>", head)
    metas = re.findall(r"<meta [^>]*>", head)
    return {
        "lang": attr(re.search(r"<html [^>]*>", markup).group(0), "lang"),
        "title": (re.search(r"<title>(.*?)</title>", head, re.S) or [None, ""])[1],
        "desc": next((attr(m, "content") for m in metas
                      if attr(m, "name") == "description"), None),
        "canonical": next((attr(l, "href") for l in links
                           if attr(l, "rel") == "canonical"), None),
        "alts": {attr(l, "hreflang"): attr(l, "href") for l in links
                 if attr(l, "rel") == "alternate"},
        "og": {attr(m, "property"): attr(m, "content") for m in metas
               if (attr(m, "property") or "").startswith("og:")},
        "h1": re.findall(r"<h1[^>]*>(.*?)</h1>", markup, re.S),
        "jsonld": re.findall(r'<script type="application/ld\+json">(.*?)</script>',
                             markup, re.S),
        "hrefs": re.findall(r'<a [^>]*href="([^"]+)"', markup),
        "imgs": re.findall(r"<img [^>]*>", markup),
        "text": re.sub(r"<[^>]+>", " ", markup.split("<main", 1)[-1]),
    }


def expected_alternates(path):
    """The full alternate set a page must carry, derived from content.py."""
    for lang in LANGS:
        base = "/" if not lang["base"] else "/%s/" % lang["base"]
        if path == base:
            return {l["code"]: ("/" if not l["base"] else "/%s/" % l["base"])
                    for l in LANGS}
    for key in THEMES:
        # A theme is not necessarily published in every language — the alternate
        # set it must carry is exactly the languages that do publish it.
        urls = {}
        for l in LANGS:
            if key not in l["themes"]:
                continue
            prefix = "/%s" % l["base"] if l["base"] else ""
            urls[l["code"]] = "%s/%s/%s/" % (prefix, l["theme_dir"],
                                             l["themes"][key]["slug"])
        if path in urls.values():
            return urls
    for key in GUIDES:
        # Guides follow the theme rule: published per market, so the alternate
        # set is exactly the languages that carry the guide.
        urls = {}
        for l in LANGS:
            if key not in l["guides"]:
                continue
            prefix = "/%s" % l["base"] if l["base"] else ""
            urls[l["code"]] = "%s/%s/%s/" % (prefix, l["guide_dir"],
                                             l["guides"][key]["slug"])
        if path in urls.values():
            return urls
    return None  # privacy and press pages: single-language, no alternate set expected


# ----------------------------------------------------------- static checks ----

def check_pages(pages):
    titles, descs = collections.defaultdict(list), collections.defaultdict(list)

    for path, f in sorted(pages.items()):
        with open(f, encoding="utf-8") as fh:
            p = parse(fh.read())

        if not p["title"]:
            fail(path, "no <title>")
        elif len(p["title"]) > TITLE_MAX:
            warn(path, "title %d chars, truncated in results around %d"
                 % (len(p["title"]), TITLE_MAX))
        if not p["desc"]:
            fail(path, "no meta description")
        elif not DESC_MIN <= len(p["desc"]) <= DESC_MAX:
            warn(path, "meta description %d chars, aim for %d-%d"
                 % (len(p["desc"]), DESC_MIN, DESC_MAX))
        titles[p["title"]].append(path)
        descs[p["desc"]].append(path)

        if len(p["h1"]) != 1:
            fail(path, "%d <h1> elements, expected exactly 1" % len(p["h1"]))

        want = ORIGIN + path
        if p["canonical"] != want:
            fail(path, "canonical is %r, expected %r" % (p["canonical"], want))

        exp = expected_alternates(path)
        if exp is not None:
            for code, target in exp.items():
                got = p["alts"].get(code)
                if got != ORIGIN + target:
                    fail(path, "hreflang %s is %r, expected %r"
                         % (code, got, ORIGIN + target))
            if "x-default" not in p["alts"]:
                fail(path, "no x-default alternate")
            if p["lang"] not in exp:
                fail(path, "html lang=%r is not one of %s" % (p["lang"], sorted(exp)))
            # Reciprocity: Google ignores a one-way alternate set entirely.
            for code, target in exp.items():
                other = pages.get(target)
                if not other:
                    fail(path, "hreflang %s points at %s, which is not built"
                         % (code, target))
                    continue
                with open(other, encoding="utf-8") as fh:
                    back = parse(fh.read())["alts"]
                if back.get(p["lang"]) != ORIGIN + path:
                    fail(path, "%s does not link back with hreflang %s"
                         % (target, p["lang"]))

        for key in ("og:title", "og:description", "og:url"):
            if not p["og"].get(key):
                warn(path, "no %s" % key)

        for block in p["jsonld"]:
            try:
                json.loads(block)
            except ValueError as exc:
                fail(path, "invalid JSON-LD: %s" % exc)

        for img in p["imgs"]:
            if not attr(img, "alt"):
                fail(path, "<img> without alt: %s" % img[:60])

        for href in p["hrefs"]:
            if href.startswith(("http", "mailto:", "#")):
                continue
            # /app/... are Android App Links: they open the app, and without it the 404 page
            # forwards them to the Play listing. No page is built for them on purpose.
            if href.startswith("/app/"):
                if '<a href="%s" rel="nofollow">' % href not in open(f, encoding="utf-8").read():
                    fail(path, "App Link %s without rel=nofollow (Google would report its 404)" % href)
                continue
            if href.endswith("/"):
                if href not in pages:
                    fail(path, "internal link to %s, which is not built" % href)
            elif not os.path.exists(os.path.join(ROOT, href.lstrip("/"))):
                fail(path, "internal link to %s, which does not exist" % href)

        # The policy is a legal page, not a landing page; length is not a virtue there.
        if path not in ("/privacy/", "/fr/presse/"):
            words = len(p["text"].split())
            if words < THIN_CONTENT_WORDS:
                warn(path, "%d words, thin for a page meant to rank" % words)

    for value, paths in titles.items():
        if len(paths) > 1:
            fail(paths[1], "title duplicated with %s" % paths[0])
    for value, paths in descs.items():
        if len(paths) > 1:
            fail(paths[1], "meta description duplicated with %s" % paths[0])


def check_orphans(pages):
    """Built pages the generator would not produce again.

    Every other check reads a file and validates it against itself. A page left
    over from a renamed slug passes all of them — it has a canonical, a title and
    reciprocal alternates — while no longer being linked from anywhere. Only a
    comparison against content.py catches it.
    """
    expected = {"/privacy/", "/fr/presse/"}
    for lang in LANGS:
        expected.add("%s/%s/" % ("/%s" % lang["base"] if lang["base"] else "", PARTNERS[lang["code"]]["slug"]))
        base = "/" if not lang["base"] else "/%s/" % lang["base"]
        prefix = "/%s" % lang["base"] if lang["base"] else ""
        expected.add(base)
        for key in THEMES:
            if key in lang["themes"]:
                expected.add("%s/%s/%s/" % (prefix, lang["theme_dir"],
                                            lang["themes"][key]["slug"]))
        for key in GUIDES:
            if key in lang["guides"]:
                expected.add("%s/%s/%s/" % (prefix, lang["guide_dir"],
                                            lang["guides"][key]["slug"]))
    for path in sorted(set(pages) - expected):
        fail(path, "built page no other page links to — stale slug? rerun build.py")
    for path in sorted(expected - set(pages)):
        fail(path, "declared in content.py but not built — rerun build.py")


def check_guides(pages):
    """Question pages carry two things a theme page does not.

    The direct answer has to come before the first <h2>: a page that buries it
    under the reasoning is not the page the query asked for, and it is the block
    a featured snippet is drawn from. And an Article node is what tells a crawler
    this is editorial rather than another product page.
    """
    for lang in LANGS:
        prefix = "/%s" % lang["base"] if lang["base"] else ""
        for key in GUIDES:
            if key not in lang["guides"]:
                continue
            path = "%s/%s/%s/" % (prefix, lang["guide_dir"],
                                  lang["guides"][key]["slug"])
            f = pages.get(path)
            if not f:
                fail(path, "guide declared in content.py but not built")
                continue
            markup = open(f, encoding="utf-8").read()
            main = markup.split("<main", 1)[-1]
            answer = main.find('class="callout"')
            first_h2 = main.find("<h2")
            if answer == -1:
                fail(path, "no answer block")
            elif first_h2 != -1 and answer > first_h2:
                fail(path, "answer block sits below the first <h2>")
            types = []
            for block in parse(markup)["jsonld"]:
                try:
                    types.append(json.loads(block).get("@type"))
                except ValueError:
                    pass  # check_pages already fails on invalid JSON-LD
            for want in ("Article", "FAQPage", "BreadcrumbList"):
                if want not in types:
                    fail(path, "no %s JSON-LD" % want)
            home = "/" if not lang["base"] else "/%s/" % lang["base"]
            if home not in parse(markup)["hrefs"]:
                fail(path, "does not link back to the %s home page" % lang["code"])


def check_guide_tree(pages):
    """Hub guides (the dreams pages): parent/children wiring and sources.

    * `parent` must name a guide published in every language that publishes the page,
      or its breadcrumb points nowhere (fail).
    * `children` must be GUIDES keys (fail on a typo). A child published in another
      language but not in this one is a missing translation (warn); a child published
      nowhere yet is a planned page and is skipped: the "Go further" cards only show
      published pages.
    * An advanced page cites at least two sources (fail).
    * A source the research dossier has not verified yet (`checked` False, ⚠️ in
      docs/dreams/RESEARCH.md) is a warning on every page citing it: fix the entry
      before the page goes live.
    """
    published = {key for l in LANGS for key in l["guides"]}
    for lang in LANGS:
        prefix = "/%s" % lang["base"] if lang["base"] else ""
        for key in GUIDES:
            g = lang["guides"].get(key)
            if g is None:
                continue
            path = "%s/%s/%s/" % (prefix, lang["guide_dir"], g["slug"])
            parent = g.get("parent")
            if parent and parent not in lang["guides"]:
                fail(path, "parent %r is not published in %s" % (parent, lang["code"]))
            for child in g.get("children") or []:
                if child not in GUIDES:
                    fail(path, "child %r is not a GUIDES key" % child)
                elif child not in lang["guides"] and child in published:
                    warn(path, "child %r exists in another language but not in %s"
                         % (child, lang["code"]))
            sources = g.get("sources") or []
            if g.get("level") == "advanced" and len(sources) < 2:
                fail(path, "advanced page with %d source(s), needs at least 2" % len(sources))
            for src in sources:
                if src.get("checked") is False:
                    warn(path, "source %s not verified yet (RESEARCH.md ⚠️)" % src.get("id"))


def check_dois():
    """HEAD every DOI cited on a published page through doi.org (network; --doi)."""
    import urllib.request
    seen = {}
    for lang in LANGS:
        for g in lang["guides"].values():
            for src in g.get("sources") or []:
                if src.get("doi"):
                    seen.setdefault(src["doi"], src.get("id"))
    print("checking %d DOIs on doi.org" % len(seen))
    for doi, sid in sorted(seen.items()):
        url = "https://doi.org/" + doi
        req = urllib.request.Request(url, method="HEAD",
                                     headers={"User-Agent": "onirahypno-audit"})
        try:
            urllib.request.urlopen(req, timeout=20)
        except urllib.error.HTTPError as exc:
            # Publishers often refuse HEAD or bots once redirected (403/405); only a
            # doi.org 404 means the DOI itself does not exist.
            if exc.code == 404 and "doi.org" in (exc.url or url):
                fail("/sources", "%s: DOI %s does not resolve (404)" % (sid, doi))
            elif exc.code >= 500:
                warn("/sources", "%s: DOI %s answered %d" % (sid, doi, exc.code))
        except OSError as exc:
            warn("/sources", "%s: DOI %s not reachable: %s" % (sid, doi, exc))


def check_sitemap(pages):
    path = os.path.join(ROOT, "sitemap.xml")
    if not os.path.exists(path):
        fail("/sitemap.xml", "missing")
        return
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    locs = {el.text for el in ET.parse(path).getroot().iter("{%s}loc" % ns["s"])}
    for page in pages:
        if ORIGIN + page not in locs:
            fail("/sitemap.xml", "does not list %s" % page)
    for loc in locs:
        if loc.replace(ORIGIN, "") not in pages:
            fail("/sitemap.xml", "lists %s, which is not built" % loc)

    robots = os.path.join(ROOT, "robots.txt")
    if not os.path.exists(robots):
        fail("/robots.txt", "missing")
    else:
        body = open(robots, encoding="utf-8").read()
        if "Sitemap:" not in body:
            fail("/robots.txt", "does not point at the sitemap")
        if re.search(r"^Disallow: /\s*$", body, re.M):
            fail("/robots.txt", "disallows the whole site")


def check_agents(pages):
    """llms.txt and the WebMCP tools: the two surfaces AI agents read instead of
    scraping pages. Both are generated, so a stale one means build.py was skipped."""
    llms = os.path.join(ROOT, "llms.txt")
    if not os.path.exists(llms):
        fail("/llms.txt", "missing")
    else:
        body = open(llms, encoding="utf-8").read()
        if not body.startswith("# "):
            fail("/llms.txt", "does not open with an H1")
        if not re.search(r"^> \S", body, re.M):
            fail("/llms.txt", "no blockquote summary")
        for url in re.findall(r"\]\((%s[^)]*)\)" % re.escape(ORIGIN), body):
            path = url[len(ORIGIN):]
            if path.endswith("/") and path not in pages:
                fail("/llms.txt", "links to %s, which is not built" % path)
        listed = set(re.findall(r"\]\(%s(/[^)]*)\)" % re.escape(ORIGIN), body))
        for path in pages:
            if path not in listed:
                fail("/llms.txt", "does not list %s" % path)

    script = os.path.join(ROOT, "assets", "webmcp.js")
    if not os.path.exists(script):
        fail("/assets/webmcp.js", "missing")
        return
    m = re.search(r"var DATA = (.*);\n", open(script, encoding="utf-8").read())
    try:
        data = json.loads(m.group(1))
    except (AttributeError, ValueError) as exc:
        fail("/assets/webmcp.js", "tool data is not valid JSON: %s" % exc)
        return
    for tool in data["tools"]:
        schema = tool.get("inputSchema", {})
        if not tool.get("name") or not tool.get("description"):
            fail("/assets/webmcp.js", "tool without name or description")
        if schema.get("type") != "object" or "properties" not in schema:
            fail("/assets/webmcp.js", "%s: inputSchema is not an object schema" % tool["name"])
        for req in schema.get("required", []):
            if req not in schema["properties"]:
                fail("/assets/webmcp.js", "%s: requires undeclared %s" % (tool["name"], req))
    if set(data["pages"]) != set(pages):
        fail("/assets/webmcp.js", "page list out of step with the build — rerun build.py")
    for path, f in pages.items():
        if '<script src="/assets/webmcp.js" defer></script>' not in open(f, encoding="utf-8").read():
            fail(path, "does not load /assets/webmcp.js")


# ------------------------------------------------------------- lighthouse ----

CATEGORIES = ["performance", "accessibility", "best-practices", "seo"]


def lighthouse(url, tmpdir):
    out = os.path.join(tmpdir, "lh.json")
    cmd = [
        "npx", "--yes", "lighthouse@12", url,
        "--quiet", "--output=json", "--output-path=" + out,
        "--only-categories=" + ",".join(CATEGORIES),
        "--chrome-flags=--headless --no-sandbox --disable-gpu",
    ]
    try:
        subprocess.run(cmd, check=True, capture_output=True, timeout=180)
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired) as exc:
        detail = getattr(exc, "stderr", b"") or b""
        return None, detail.decode("utf-8", "replace").strip().splitlines()[-1:] or [str(exc)]
    with open(out, encoding="utf-8") as fh:
        report = json.load(fh)
    scores = {c: round((report["categories"][c]["score"] or 0) * 100)
              for c in CATEGORIES}
    audits = report["audits"]
    scores["lcp_s"] = round(audits["largest-contentful-paint"]["numericValue"] / 1000, 2)
    scores["cls"] = round(audits["cumulative-layout-shift"]["numericValue"], 3)
    failed = sorted(
        ref["id"] for ref in report["categories"]["seo"]["auditRefs"]
        if audits[ref["id"]].get("score") not in (None, 1)
    )
    return scores, failed


def run_lighthouse(base_url, paths):
    if not shutil.which("npx"):
        print("\nlighthouse: npx not found, skipping\n")
        return
    tmpdir = os.path.join(ROOT, ".lighthouse")
    os.makedirs(tmpdir, exist_ok=True)
    print("\nLighthouse (mobile emulation, %d pages)\n" % len(paths))
    print("  %-34s %5s %5s %5s %5s %7s %6s" %
          ("page", "perf", "a11y", "best", "seo", "LCP s", "CLS"))
    for path in paths:
        scores, failed = lighthouse(base_url + path, tmpdir)
        if scores is None:
            warn(path, "lighthouse failed: %s" % "; ".join(failed))
            print("  %-34s  failed" % path)
            continue
        print("  %-34s %5d %5d %5d %5d %7s %6s" % (
            path, scores["performance"], scores["accessibility"],
            scores["best-practices"], scores["seo"], scores["lcp_s"], scores["cls"]))
        for audit in failed:
            fail(path, "lighthouse seo audit failed: %s" % audit)
        if scores["performance"] < 90:
            warn(path, "performance %d" % scores["performance"])
        if scores["accessibility"] < 90:
            warn(path, "accessibility %d" % scores["accessibility"])
    shutil.rmtree(tmpdir, ignore_errors=True)


def sample_paths(pages):
    """Home plus the first theme in each language — enough to catch per-language
    regressions without paying for 25 Lighthouse runs."""
    out = []
    for lang in LANGS:
        base = "/" if not lang["base"] else "/%s/" % lang["base"]
        prefix = "/%s" % lang["base"] if lang["base"] else ""
        first = next(k for k in THEMES if k in lang["themes"])
        theme = "%s/%s/%s/" % (prefix, lang["theme_dir"],
                               lang["themes"][first]["slug"])
        guides = [k for k in GUIDES if k in lang["guides"]]
        guide = "%s/%s/%s/" % (prefix, lang["guide_dir"],
                               lang["guides"][guides[0]]["slug"]) if guides else None
        out += [p for p in (base, theme, guide) if p and p in pages]
    return out


# ------------------------------------------------------------------- main ----

def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--lighthouse", action="store_true", help="also run Lighthouse")
    ap.add_argument("--all", action="store_true",
                    help="with --lighthouse, run every page instead of a sample")
    ap.add_argument("--doi", action="store_true",
                    help="also resolve every cited DOI on doi.org (needs network)")
    ap.add_argument("--live", action="store_true",
                    help="point Lighthouse at %s instead of the local build" % ORIGIN)
    args = ap.parse_args()

    pages = page_paths()
    print("%d pages built, %d languages\n" % (len(pages), len(LANGS)))

    check_pages(pages)
    check_orphans(pages)
    check_guides(pages)
    check_guide_tree(pages)
    check_sitemap(pages)
    check_agents(pages)
    if args.doi:
        check_dois()

    if args.lighthouse:
        targets = sorted(pages) if args.all else sample_paths(pages)
        if args.live:
            run_lighthouse(ORIGIN, targets)
        else:
            httpd, base = serve(ROOT)
            try:
                run_lighthouse(base, targets)
            finally:
                httpd.shutdown()

    for label, items in (("FAIL", errors), ("warn", warnings)):
        if items:
            print("\n%s (%d)" % (label, len(items)))
            for page, msg in items:
                print("  %-34s %s" % (page, msg))

    print("\n%d failures, %d warnings" % (len(errors), len(warnings)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
