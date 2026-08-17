#!/usr/bin/env python3
"""Generate xcloud-managed-hosting.html — a single standalone file reproducing
Figma node 1457:111977 (xCloud Landing Page 26 / Managed Hosting), 1600 × 12201.

Shared chrome — tokens, reset, type ramp, page shell, buttons, navbar, the
testimonial wall, the support-CTA band and the footer — comes from common.py,
the same module build.py uses for the WordPress page, so the two pages cannot
drift apart.  Each page-specific section is its own module under sections/.

Icons are inlined as real <svg> markup (ids uniquified per use); raster images
are inlined as base64 data URIs.

    python3 pages/managed-hosting/build.py   ->  dist/xcloud-managed-hosting.html
"""
import importlib
import re
import os
import sys

# The pages are plain scripts run as `python3 build.py`, with no install step,
# so the shared foundation is put on the path explicitly rather than relying on
# the working directory.  Page-local modules (sections/, responsive.py) import
# `common` too and resolve through this same entry.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "shared"))

import responsive
from sections import hero
from common import (dist, FONTS_BASE, head_open, css_shell, body_open,
                    CSS_RESET_TYPE, CSS_BUTTONS, CSS_NAVBAR, CSS_TESTIMONIALS,
                    CSS_SECTION_HEAD, CSS_BAND_FOOTER, navbar_html, band_footer_html,
                    testimonials_html, SCRIPT_SHARED, set_anchors, CSS_NAVBAR_MOBILE,
                    check_vars, check_standalone, check_ids, check_clickable)

# ── Frame geometry, straight from get_metadata on 1457:111977 ────────────────
# Figma's frame is 1600 × 12201.  The one approved deviation is the data-centres
# section, trimmed 735 -> 672 to drop the opaque tail of its bottom fade, so the
# page is 63px shorter.  See DEVIATIONS in verify.py.
FRAME_W, FRAME_H = 1600, 12201 - 63
GRID_H = 18028

# Geist Mono is used by the "Global Reach" stat block in the data-centres section.
FONTS = FONTS_BASE + ("Geist Mono",)

# The nine mid-column sections, in Figma stacking order.  "tst" is the shared
# testimonial wall, which lives in common.py because both pages use it verbatim.
MID = ["setupcards",    # 1457:113065  1200 ×  365
       "pricing",       # 1457:113242  1200 × 2312
       "features",      # 1457:113944  1600 × 1111  (full-bleed)
       "datacenters",   # 1466:164174  1200 ×  735
       "integrations",  # 1466:164041  1600 ×  880  (full-bleed)
       "tst",           # 1466:164614  1200 × 1519  (shared)
       "rewards",       # 1466:164181  1200 ×  526
       "faq",           # 1457:115430  1200 ×  524
       "deploy"]        # 1457:115399  1200 ×  380

TESTIMONIALS_NODE = "1466:164614"

# ── Page-level CSS ───────────────────────────────────────────────────────────
PAGE_CSS = """/* ═══ 9. Mid column (1457:113064 — 1600 wide at x=0, 140px gaps) ══════ */
/* The wrapper spans the full frame; its 200px left padding puts the 1200-wide
   sections on the content column, so a full-bleed section only has to pull
   itself back with margin-left:-200px. */
.mid { position: relative; width: 1600px; padding-left: 200px; display: flex;
       flex-direction: column; align-items: flex-start; gap: 140px; }
.mid > .bleed { width: 1600px; margin-left: -200px; flex: none; }
"""


SKIP = set(filter(None, os.environ.get("SKIP_SECTIONS", "").split(",")))


def _load(name):
    """Import a section module.  SKIP_SECTIONS=a,b drops sections during
    incremental verification; a missing or broken module is reported, not fatal,
    so the rest of the page can still be measured."""
    if name in SKIP:
        print("  ~ sections/%s.py skipped (SKIP_SECTIONS)" % name)
        return None
    try:
        return importlib.import_module("sections." + name)
    except ModuleNotFoundError:
        print("  ! sections/%s.py not written yet — skipping" % name)
        return None


def build():
    mods = [(n, None if n == "tst" else _load(n)) for n in MID]

    P = []
    add = P.append

    # ── Head ────────────────────────────────────────────────────────────────
    extra_tok = list(hero.TOKENS) + [g for _, m in mods if m for g in getattr(m, "TOKENS", [])]
    extra_unt = list(hero.UNTOKENIZED) + [u for _, m in mods if m for u in getattr(m, "UNTOKENIZED", [])]
    add(head_open("xCloud &mdash; High Performance Managed Hosting For WordPress", FONTS,
                  extra_tok, extra_unt, viewport="width=device-width, initial-scale=1"))
    add(CSS_RESET_TYPE)
    add(css_shell("1457:111977 — %d × %d" % (FRAME_W, FRAME_H), FRAME_H, GRID_H))
    add(CSS_BUTTONS)
    add(CSS_NAVBAR)
    add(responsive.BASE_CSS)
    add(hero.CSS)
    add(CSS_SECTION_HEAD)
    add(PAGE_CSS)
    for name, m in mods:
        if name == "tst":
            add(CSS_TESTIMONIALS)
        elif m is not None:
            add(m.CSS)
    add(CSS_BAND_FOOTER)
    add(responsive.CSS)
    add(CSS_NAVBAR_MOBILE)     # last word on .navbar__inner — see common.py
    add(body_open("1a1464bbd303453ea1e7ff9f44aa609d3a9a7aab.svg"))

    NAV_HTML, STAGE_HTML = navbar_html(burger=True), []

    # ── Hero (1457:111982) ──────────────────────────────────────────────────
    P.extend(hero.html())

    # ── Mid column (1457:113064) ────────────────────────────────────────────
    add('<div class="mid" data-node="1457:113064">')
    for name, m in mods:
        if name == "tst":
            P.extend("  " + s for s in testimonials_html(TESTIMONIALS_NODE))
        elif m is not None:
            P.extend("  " + s for s in m.html())
    add('</div>')

    # ── Support CTA + footer (1457:115521) ──────────────────────────────────
    P.extend(band_footer_html("1457:115521", "1457:115522", "1457:115592"))
    add('  </div>\n</div>')

    # ── Behaviour ───────────────────────────────────────────────────────────
    js = "\n".join([SCRIPT_SHARED, responsive.SCRIPT] +
                   [m.SCRIPT for _, m in mods if m is not None and getattr(m, "SCRIPT", "")])
    if js:
        add("<script>\n(function () {\n%s\n}());\n</script>" % js)
    add("</body>\n</html>")

    out = "\n".join(P)
    out = out.replace('<div class="page__slot-navbar"></div>', "\n".join(NAV_HTML))
    out = out.replace('<div class="page__slot-stage"></div>', "\n".join(STAGE_HTML))
    check_vars(out)
    check_standalone(out)
    check_ids(out)
    check_clickable(out)
    return out


if __name__ == "__main__":
    out = dist(__file__, "xcloud-managed-hosting.html")
    with open(out, "w") as f:
        f.write(build())
    print("wrote %s (%.2f MB)" % (out, os.path.getsize(out) / 1048576))
