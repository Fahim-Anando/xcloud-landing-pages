#!/usr/bin/env python3
"""Generate states.html and STATES.md for xcloud-wordpress-hosting.html.

The gallery is styled by the page's *own* stylesheet, lifted verbatim out of
the built file, so a specimen cannot drift from the thing it documents.  Forced
states are not hand-written either: every rule carrying :hover / :active /
:focus-visible / :focus-within / :disabled is re-emitted with that pseudo-class
rewritten to a [data-force~="..."] attribute, so "what hover looks like" in the
gallery is literally the page's hover rule.  Change a state in build.py or
common.py, re-run, and both the gallery and the spec follow.

    python3 pages/wordpress-hosting/build.py
    python3 pages/wordpress-hosting/states.py

Writes:  states.html  (visual gallery, every state side by side)
         STATES.md    (handoff spec: trigger, value, token, Figma vs inferred)
"""
import re
import os
import sys

# The pages are plain scripts run as `python3 build.py`, with no install step,
# so the shared foundation is put on the path explicitly rather than relying on
# the working directory.  Page-local modules (sections/, responsive.py) import
# `common` too and resolve through this same entry.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "shared"))

from common import dist, svg

PAGE = dist(__file__, "xcloud-wordpress-hosting.html")

# ── Pseudo-class -> forcing token ────────────────────────────────────────────
# Order matters: :focus-within must be rewritten before :focus-visible would
# otherwise partially match, and :not(...) fragments are left untouched.
FORCE = [
    (":focus-within", "focus-within"),
    (":focus-visible", "focus"),
    (":hover", "hover"),
    (":active", "active"),
    (":disabled", "disabled"),
]

A_CHECK = "fc7710fa1d65fb1ace22181c9a92a19002d54594.svg"
A_ARROW = "34af376647211e8270c9150f61ee4b149966e916.svg"
A_CHEV = "371ac118e4b9ba8824cf1709fdbcd6b06b0e8c81.svg"
A_BTN_ICON = "5f5de353fdf34a39bb247e043ef62a2d16385ad2.svg"
A_LOGIN = "6365fca7a52c748e37a57c30bce81f95b99f4270.svg"
A_KNOB = "27f954997207d634bf54d0318b96e98c4e962bd1.svg"
A_ADDON = "2753fbceaebd762bb79d180f5d4ffab789143861.svg"
A_MIGRATE = "5c30cf5c856782afdec744c9598e38881738741c.svg"


def page_style():
    """The built page's <style> block — tokens, fonts and all.

    Width-based media queries are dropped.  The gallery is a spec for the
    1600px desktop frame (Figma 1457:84218), and it has to show those values
    whatever width the reviewer's window happens to be; left in, the page's own
    fluid rules would repaint a 359px plan CTA as a full-width one the moment
    the window fell under 1600 and the spec would quietly be wrong.
    `prefers-reduced-motion` is kept — that one is a state, not a breakpoint.
    """
    html = open(PAGE, encoding="utf-8").read()
    css = html.split("<style>", 1)[1].split("</style>", 1)[0]
    return _drop_width_queries(css)


def _drop_width_queries(css):
    """Strip @media blocks whose condition mentions a width, brace-balanced."""
    out, i = [], 0
    while True:
        m = re.compile(r"@media([^{]*)\{").search(css, i)
        if not m:
            out.append(css[i:])
            break
        out.append(css[i:m.start()])
        depth, j = 1, m.end()
        while depth and j < len(css):
            if css[j] == "{":
                depth += 1
            elif css[j] == "}":
                depth -= 1
            j += 1
        if "width" not in m.group(1):
            out.append(css[m.start():j])       # keep prefers-reduced-motion etc.
        i = j
    return "".join(out)


def forced_rules(css):
    """Re-emit every stateful rule with its pseudo-class as a [data-force] hook.

    Only the selector is rewritten; the declarations are copied byte for byte,
    which is what makes the gallery incapable of showing a colour the page does
    not actually use.
    """
    out = ["/* ═══ Forced states — generated from the rules above, not authored ═══ */"]
    # Rules only; skip @media/@font-face bodies so a mobile override cannot be
    # promoted into an always-on state in the gallery.
    depth_safe = re.sub(r"@(?:media|supports)[^{]*\{(?:[^{}]|\{[^{}]*\})*\}", "", css)
    depth_safe = re.sub(r"@font-face\s*\{[^{}]*\}", "", depth_safe)
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", depth_safe):
        sel, decls = m.group(1).strip(), m.group(2).strip()
        if not decls or sel.startswith("@") or sel.startswith("/*"):
            continue
        parts = []
        for one in sel.split(","):
            one = one.strip()
            if not any(p in one for p in (":hover", ":active", ":focus-visible",
                                          ":focus-within", ":disabled")):
                continue
            rewritten = one
            for pseudo, token in FORCE:
                rewritten = rewritten.replace(pseudo, '[data-force~="%s"]' % token)
            parts.append(rewritten)
        if parts:
            out.append("%s { %s }" % (", ".join(parts), decls))
    return "\n".join(out)


# ─────────────────────────────────────────────────────────────────────────────
# Component registry — the single source for both the gallery and the spec
# ─────────────────────────────────────────────────────────────────────────────
# Each state is (label, force-token, extra attributes, value, source).
#   force-token  goes into data-force, which the generated rules above key off
#   value        is what the spec table prints
#   source       "Figma" if the design file specifies it, "Inferred" otherwise
def _btn(cls, label, attrs=""):
    return ('<a class="btn %s"%s href="#"><span class="btn__label">%s</span>'
            '<span class="btn__icon" aria-hidden="true">%s</span></a>'
            % (cls, attrs, label, svg(A_BTN_ICON)))


def _newsletter(attrs):
    """Build one newsletter specimen whose field, button and caption agree.

    The state marker travels in `data-state`, exactly as the page's own script
    sets it, so the specimen is assembled the same way the live form is.
    """
    state = ""
    for name in ("error", "success", "valid", "busy"):
        if 'data-state="%s"' % name in attrs:
            state = name
            break
    caption, cap_state = "GET THE LATEST UPDATES", ""
    value, disabled, busy = "", " disabled", ""
    if state == "error":
        caption, cap_state, value = "Enter a valid email address.", ' data-state="error"', "nope"
    elif state == "success":
        caption, cap_state = "Thanks &mdash; check your inbox to confirm.", ' data-state="success"'
    elif state == "valid":
        value, disabled = "hello@xcloud.host", ""
    elif state == "busy":
        value, disabled, busy = "hello@xcloud.host", "", ' aria-busy="true"'
    # `valid` and `busy` are gallery-only markers; keep them off the form so the
    # page's real [data-state] rules cannot be triggered by them.
    form_attrs = attrs.replace(' data-state="valid"', "").replace(' data-state="busy"', "")
    return ('<p class="fnews__status text-paragraph-small-emp"%s>%s</p>'
            '<form class="finput"%s novalidate>'
            '<input type="email" placeholder="Your Email Address" aria-label="Email" value="%s"'
            '%s>'
            '<button class="fsub" type="submit"%s%s><span>Subscribe</span></button>'
            '</form>' % (cap_state, caption, form_attrs, value,
                         ' aria-invalid="true"' if state == "error" else "",
                         disabled, busy))


COMPONENTS = [
    dict(
        name="Button / Primary",
        figma="1457:87308 ▸ Button/primary — used for every page CTA",
        element='<a class="btn btn--primary">',
        size="h 48 · px 20 py 16 · radius 8 · 14/500 · icon 18",
        note="The only control with a Figma-specified pressed state: the drop "
             "shadow is dropped and the inner highlight kept, so the button "
             "reads as pushed in.",
        markup=lambda f: _btn("btn--primary", "Get started for free", f),
        states=[
            ("Default", "", "", "bg --u-btn-primary-bg #1570EF · shadow + inner", "Figma"),
            ("Hover", "hover", "", "bg --pr-color-blue-600 #0062E5", "Figma"),
            ("Active", "active", "", "bg #0062E5 · inner shadow only", "Figma"),
            ("Focus", "focus", "", "2px --color-border-border-brand, 2px offset", "Inferred"),
            ("Disabled", "", ' aria-disabled="true"',
             "opacity --u-state-disabled-opacity 0.3 · pointer-events none", "Inferred"),
            ("Loading", "", ' aria-busy="true"', "icon spins 700ms · pointer-events none", "Inferred"),
        ],
    ),
    dict(
        name="Button / Secondary (old)",
        figma="1457:87308 ▸ Button/old — navbar Login, support-band Login",
        element='<a class="btn btn--old">',
        size="h 40 · px 16 py 12 · radius 8 · 14/500",
        markup=lambda f: ('<a class="btn btn--old"%s href="#"><span class="btn__label">Login</span>'
                          '<span class="btn__icon" aria-hidden="true">%s</span></a>' % (f, svg(A_LOGIN))),
        states=[
            ("Default", "", "", "bg --color-surface-old-surface-dark-teriary #1C1E2E", "Figma"),
            ("Hover", "hover", "", "bg --color-surface-tertiary #292E39", "Figma"),
            ("Active", "active", "", "bg --u-state-pressed #23263A · no drop shadow", "Inferred"),
            ("Focus", "focus", "", "2px --color-border-border-brand, 2px offset", "Inferred"),
            ("Disabled", "", ' aria-disabled="true"', "opacity 0.3 · pointer-events none", "Inferred"),
        ],
    ),
    dict(
        name="Navbar / Menu item",
        figma="1457:87308 ▸ MenuItem — active + dim variants",
        element='<a class="menu-item">',
        size="h 28 · px 12 py 6 · radius 4 · 14",
        note="aria-current is set by the scroll spy. It repaints only — a "
             "weight change would re-measure the navbar.",
        markup=lambda f: ('<a class="menu-item menu-item--dim"%s href="#">Providers'
                          '<span class="menu-item__chev" aria-hidden="true">%s</span></a>' % (f, svg(A_CHEV))),
        states=[
            ("Default (dim)", "", "", "text --color-text-color-text-tertiary-inverse #808897", "Figma"),
            ("Default (active)", "", "", "text --color-text-color-text-primary-inverse #F8F9FC · weight 500", "Figma"),
            ("Hover", "hover", "", "bg --color-surface-old-surface-dark-teriary #1C1E2E", "Figma"),
            ("Active", "active", "", "bg --u-state-pressed #23263A", "Inferred"),
            ("Focus", "focus", "", "2px --color-border-border-brand, 2px offset", "Inferred"),
            ("Current section", "", ' aria-current="true"', "text #F8F9FC on #1C1E2E", "Inferred"),
        ],
    ),
    dict(
        name="Plan card / CTA",
        figma="1457:113264 ▸ Plan ▸ Get started",
        element='<a class="plan__cta">',
        size="w 359 h 48 · radius 8 · 14/500 · icon 16",
        markup=lambda f: ('<a class="plan__cta"%s href="#"><span>Get started</span>%s</a>'
                          % (f, svg(A_ARROW))),
        states=[
            ("Default", "", "", "bg --color-surface-old-surface-dark-secondary #151724 · 1px #1E2131", "Figma"),
            ("Hover", "hover", "", "bg --color-surface-old-surface-dark-teriary #1C1E2E", "Figma"),
            ("Active", "active", "", "bg --u-state-pressed #23263A", "Inferred"),
            ("Focus", "focus", "", "2px --color-border-border-brand, 2px offset", "Inferred"),
        ],
    ),
    dict(
        name="Addon card / CTA",
        figma="1466:164450 ▸ Addon card ▸ price button",
        element='<a class="acard__btn">',
        size="w 336 h 48 · radius 8 · 14/500",
        wrap=('<div style="width:336px">', "</div>"),   # .acard__btn is width:100% of its card
        markup=lambda f: ('<a class="acard__btn"%s href="#">'
                          '<span class="text-paragraph-medium-emp">Starts from $10/mo</span>'
                          '<span class="icon" aria-hidden="true">%s</span></a>' % (f, svg(A_ADDON))),
        states=[
            ("Default", "", "", "bg #151724 · 1px #1E2131", "Figma"),
            ("Hover", "hover", "", "bg #1C1E2E", "Figma"),
            ("Active", "active", "", "bg --u-state-pressed #23263A", "Inferred"),
            ("Focus", "focus", "", "2px --color-border-border-brand, 2px offset", "Inferred"),
        ],
    ),
    dict(
        name="Migrate CTA / Text link",
        figma="1457:107441 ▸ Migrate your site now",
        element='<a class="mcta__link">',
        size="14/500 · gap 8 · icon 18",
        markup=lambda f: ('<a class="mcta__link"%s href="#"><span>Migrate your site now</span>'
                          '<span class="icon" aria-hidden="true">%s</span></a>' % (f, svg(A_MIGRATE))),
        states=[
            ("Default", "", "", "text --color-text-color-text-primary-inverse #F8F9FC", "Figma"),
            ("Hover", "hover", "", "text --pr-color-blue-200 #79B3FF", "Figma"),
            ("Active", "active", "", "text --pr-color-blue-500 #1570EF", "Inferred"),
            ("Focus", "focus", "", "2px --color-border-border-brand, 4px offset", "Inferred"),
        ],
    ),
    dict(
        name="Feature tab",
        figma="1457:113952 ▸ Tab — default + selected variants",
        element='<button class="ftab" role="tab">',
        size="w 300.75 h 74 · p 24 · 16 · icon 24",
        note="Roving tabindex: only the selected tab is in the tab order; "
             "ArrowLeft/Right and Home/End move and select. Figma ships one "
             "panel for all four tabs — see Open questions.",
        wrap=('<div class="ftabs" role="tablist" style="width:301px">', "</div>"),
        markup=lambda f: ('<button class="ftab"%s role="tab" aria-selected="false" type="button">'
                          '<span>Server Management</span></button>' % f),
        states=[
            ("Default", "", "", "transparent · 1px --color-border-old-border-tertiary #1E2131", "Figma"),
            ("Hover", "hover", "", "bg --color-surface-old-surface-dark-secondary #151724", "Figma"),
            ("Active", "active", "", "bg --u-state-pressed #23263A", "Inferred"),
            ("Selected", "", ' aria-selected="true" class="ftab ftab--on"',
             "bg --color-surface-old-surface-dark-teriary #1C1E2E · label #F8F9FC", "Figma"),
            ("Focus", "focus", "", "2px --color-border-border-brand, inset 2px", "Inferred"),
        ],
    ),
    dict(
        name="Accordion row (All in One Platform)",
        figma="1457:92876 ▸ 01–06, row 06 expanded",
        element='<button class="acc__btn">',
        size="w 544 · py 24 · title 18/500 · number Menlo 14",
        note="One row open at a time. aria-expanded is mirrored on the row "
             "(which the stylesheet keys off) and on the button (which "
             "assistive tech reads).",
        wrap=('<div class="acc" aria-expanded="false" style="width:588px">', "</div>"),
        markup=lambda f: ('<button class="acc__btn"%s type="button" aria-expanded="false">'
                          '<span class="acc__no">02</span>'
                          '<span class="acc__t">Clone a Git Repository</span>'
                          '<span class="acc__dot" aria-hidden="true"></span></button>' % f),
        states=[
            ("Collapsed", "", "", "title --color-text-color-text-secondary-inverse #969FB1 · dot #1E2131", "Figma"),
            ("Hover", "hover", "", "title #F8F9FC · dot #969FB1", "Figma"),
            ("Active", "active", "", "title #969FB1", "Inferred"),
            ("Focus", "focus", "", "2px --color-border-border-brand, inset 2px", "Inferred"),
            ("Expanded", "", "", "title + number #F8F9FC · dot --pr-color-blue-500 #1570EF · panel shown", "Figma"),
        ],
    ),
    dict(
        name="FAQ row",
        figma="1457:109917 / 1457:109954",
        element='<button class="faq__q">',
        size="row w 617 · p 20/24 · 14 · +/- glyph 16",
        note="Figma writes an answer for one row per column and leaves the "
             "rest empty. Rows with no answer ship aria-disabled and are inert "
             "rather than expanding into an empty box.",
        wrap=('<div class="faq__item" aria-expanded="false" style="width:617px">', "</div>"),
        markup=lambda f: ('<button class="faq__q"%s type="button" aria-expanded="false">'
                          '<p class="text-paragraph-medium">Can I host multiple WordPress websites?</p>'
                          '<span class="faq__pm" aria-hidden="true"><i></i><i class="v"></i></span></button>' % f),
        states=[
            ("Collapsed", "", "", "row transparent · glyph = plus", "Figma"),
            ("Hover", "hover", "", "row bg --u-state-hover-soft rgba(255,255,255,.02) · glyph #F8F9FC", "Figma"),
            ("Active", "active", "", "question text #969FB1", "Inferred"),
            ("Focus", "focus", "", "2px --color-border-border-brand, inset 2px", "Inferred"),
            ("Expanded", "", "", "question weight 500 · glyph = minus · answer shown", "Figma"),
            ("No answer (disabled)", "", ' aria-disabled="true"', "identical paint, click is a no-op", "Inferred"),
        ],
    ),
    dict(
        name="RAM slider",
        figma="1466:163809 — knob pinned at 547px, “16 GB” emphasised",
        element='<div class="slider__knob" role="slider" tabindex="0">',
        size="track w 1152 · bar h 8 radius 8 · knob 20 (glow 30) · ticks 14",
        note="The knob is the ARIA slider. Pointer anywhere on the 1152×88 box "
             "snaps to the nearest step; Arrow/Home/End/PageUp step by keyboard. "
             "Figma's 547px is restored exactly whenever the visitor returns to "
             "step 4, so the first paint is untouched.",
        wrap=('<div style="position:relative;width:1152px;height:88px">', "</div>"),
        markup=lambda f: (
            '<div class="slider" data-step="4" style="position:absolute;left:0;top:0">'
            '<div class="slider__track"><div class="slider__bar"></div>'
            '<div class="slider__ticks">'
            + "".join('<span class="%s">%s</span>' % ("on" if i == 4 else "", s)
                      for i, s in enumerate(["1 GB", "2 GB", "4 GB", "8 GB", "16 GB",
                                             "32 GB", "48 GB", "58 GB", "64 GB"]))
            + '</div></div>'
            '<div class="slider__knob"%s role="slider" tabindex="0" aria-label="Server RAM" '
            'aria-valuemin="0" aria-valuemax="8" aria-valuenow="4" aria-valuetext="16 GB">%s</div>'
            '</div>' % (f, svg(A_KNOB))),
        states=[
            ("Default", "", "", "bar --color-surface-old-surface-dark-teriary #1C1E2E · "
                                "selected tick --color-text-color-text-brand #1570EF, weight 500", "Figma"),
            ("Track hover", "hover", "", "bar --color-surface-tertiary #292E39", "Inferred"),
            ("Knob hover", "", "", "brightness 1.15", "Inferred"),
            ("Dragging", "", ' data-dragging="true"', "brightness 1.3 · cursor grabbing", "Inferred"),
            ("Knob focus", "focus", "", "2px --color-border-border-brand, 4px offset", "Inferred"),
        ],
    ),
    dict(
        name="Newsletter field",
        figma="1457:110740 ▸ footer ▸ subscribe — one state only",
        element='<form class="finput"> + <input type="email"> + <button class="fsub">',
        size="field w 544 h 48 radius 8 · button h 36 radius 4",
        note="Figma draws the Subscribe button at opacity .3 — that is the "
             "design's own disabled look, so the button is genuinely disabled "
             "until the address parses. The caption above the field doubles as "
             "the status line, so a validation message cannot add a row to a "
             "footer whose height is verified against Figma.",
        wrap=('<div class="fnews__r" style="width:544px">', "</div>"),
        markup=_newsletter,
        states=[
            ("Empty (submit disabled)", "", "", "border #1E2131 · button opacity 0.3", "Figma"),
            ("Hover", "hover", "", "border --color-border-secondary #333842", "Inferred"),
            ("Focus", "focus-within", "", "border --color-border-border-brand #1570EF + 2px ring", "Inferred"),
            ("Filled / valid", "", ' data-state="valid"', "button opacity 1, enabled", "Inferred"),
            ("Error", "", ' data-state="error"',
             "border --color-icon-error #E24C3C · caption becomes the message · aria-invalid", "Inferred"),
            ("Success", "", ' data-state="success"',
             "border --color-icon-success #18AD4F · caption becomes the confirmation", "Inferred"),
            ("Submitting", "", ' data-state="busy"',
             "button opacity .6 · aria-busy · pointer-events none", "Inferred"),
        ],
    ),
    dict(
        name="Footer link",
        figma="1457:110740 ▸ FooterItems",
        element='<a> inside <div class="fitem">',
        size="row w 300 h 46 · px 24 · 14",
        wrap=('<div class="fitem" style="width:300px">', "</div>"),
        markup=lambda f: '<a%s href="#"><span class="text-paragraph-medium">Knowledge Base</span></a>' % f,
        states=[
            ("Default", "", "", "text --color-text-color-text-primary-inverse #F8F9FC", "Figma"),
            ("Hover", "hover", "", "text --pr-color-blue-200 #79B3FF", "Figma"),
            ("Active", "active", "", "text --pr-color-blue-500 #1570EF", "Inferred"),
            ("Focus", "focus", "", "2px --color-border-border-brand, 2px offset", "Inferred"),
        ],
    ),
    dict(
        name="Footer social row",
        figma="1457:110740 ▸ social rows",
        element='<a class="fsocial">',
        size="w 300 h 64 · px 24 py 12 · icon 32",
        wrap=('<div style="width:300px">', "</div>"),
        markup=lambda f: ('<a class="fsocial"%s href="#"><span class="ico" aria-hidden="true">'
                          '<span>%s</span></span>'
                          '<span class="lbl text-paragraph-large">Linkedin</span></a>'
                          % (f, svg("89c11e6065fcc6dd056c6cb456b3d26a4515d4a7.svg"))),
        states=[
            ("Default", "", "", "bg --color-surface-old-surface-dark-primary #0F111E", "Figma"),
            ("Hover", "hover", "", "bg --color-surface-old-surface-dark-secondary #151724", "Figma"),
            ("Active", "active", "", "bg --u-state-pressed #23263A", "Inferred"),
            ("Focus", "focus", "", "2px --color-border-border-brand, inset 2px", "Inferred"),
        ],
    ),
]

# ── Everything the design file does not answer ───────────────────────────────
OPEN_QUESTIONS = [
    ("Pressed states", "No Figma variant exists for any pressed control except the primary "
                       "button. Everything else uses `--u-state-pressed: #23263A`, one step past "
                       "surface/dark/tertiary on the same ramp. Confirm or replace the value."),
    ("Focus rings", "No Figma variant. Every ring is 2px `--color-border-border-brand` (#1570EF) at "
                    "2px offset, inset where the parent clips (FAQ, tabs, socials). #1570EF on "
                    "#0F111E measures 3.4:1, over the 3:1 floor for non-text UI."),
    ("Disabled", "No Figma variant. Derived from the one thing the design does draw: the footer "
                 "Subscribe button at opacity .3, reused as `--u-state-disabled-opacity`."),
    ("Loading", "No Figma variant. The primary button spins its existing 18px icon and sets "
                "aria-busy. Confirm whether a dedicated spinner asset is wanted."),
    ("RAM slider ▸ plan grid", "Figma does not say what the slider does. The nine steps match the "
                               "plans' RAM values exactly, so the matching cards are outlined in "
                               "`--color-border-border-brand` once the visitor moves the control. "
                               "Filtering was rejected: the 15 cards are absolutely positioned on "
                               "Figma coordinates and removing one would break the grid. This is "
                               "INFERRED — delete the `data-ram-match` block in the slider script "
                               "and the two `.plan[data-ram-match]` rules to make it decorative."),
    ("Feature tabs ▸ panels", "Figma ships ONE panel for all four tabs, so switching tabs changes "
                              "nothing below. The tablist is fully wired (roving tabindex, arrow "
                              "keys, aria-controls) and every tab points at the same tabpanel. "
                              "Design needs to supply three more panels."),
    ("FAQ copy", "14 of the 16 rows have no answer in Figma. Those rows ship `aria-disabled` and "
                 "do nothing rather than expanding into an empty box. They become live the moment "
                 "copy lands."),
    ("Accordion copy", "5 of the 6 'All in One Platform' rows carry placeholder copy (only 06, "
                       "1457:92936, is real), and all six panels use a placeholder media block."),
    ("Link routes", "68 anchors have no URL yet. They render `href=\"#\" data-link=\"pending\"`, the "
                    "click is swallowed so the page never jumps to the top, and the count is "
                    "printed by the build and logged to the console. Select "
                    "`[data-link=\"pending\"]` for the list."),
    ("Visited links", "No Figma variant, and none is implemented — the default `:visited` styling "
                      "is suppressed by `color: inherit` in the reset. Say the word if footer or "
                      "nav links should mark visited."),
]

GALLERY_CSS = """/* ═══ Gallery chrome — NOT page CSS ══════════════════════════════════════
   Everything below styles the specimen board itself.  The specimens are
   painted entirely by the page stylesheet above. */
body.gallery { padding: 48px 56px 96px; background: var(--color-surface-old-surface-dark-primary); }
.g-head { max-width: 900px; margin-bottom: 56px; }
.g-head h1 { font-size: 36px; line-height: 1.1; letter-spacing: -1.08px; font-weight: 400;
             color: var(--color-text-color-text-primary-inverse); margin-bottom: 16px; }
.g-head p { font-size: 14px; line-height: 1.6; color: var(--color-text-color-text-secondary-inverse);
            margin-bottom: 8px; }
.g-head code { font-family: Menlo, ui-monospace, monospace; font-size: 12px;
               color: var(--color-text-color-text-brand); }
.g-sec { padding: 32px 0 40px; border-top: 1px solid var(--color-border-old-border-tertiary); }
.g-sec h2 { font-size: 18px; font-weight: 500; line-height: 1.2;
            color: var(--color-text-color-text-primary-inverse); margin-bottom: 6px; }
.g-meta { font-size: 12px; line-height: 1.6; color: var(--color-text-color-text-tertiary-inverse);
          font-family: Menlo, ui-monospace, monospace; margin-bottom: 4px; }
.g-note { max-width: 760px; font-size: 13px; line-height: 1.6;
          color: var(--color-text-color-text-secondary-inverse); margin: 12px 0 0; }
/* justify-items:start keeps every specimen at the width it has on the page —
   a grid item would otherwise stretch to the column and misreport the size. */
.g-grid { display: grid; grid-template-columns: max-content max-content; gap: 20px 32px;
          align-items: center; justify-items: start; margin-top: 28px; }
.g-grid > div, .g-live > div { max-width: 1200px; }
.g-label { display: flex; align-items: center; gap: 8px; font-size: 11px; font-weight: 500;
           letter-spacing: .06em; text-transform: uppercase;
           color: var(--color-text-color-text-tertiary-inverse); white-space: nowrap; }
.g-src { font-size: 9px; padding: 2px 6px; border-radius: 999px; letter-spacing: .04em; }
.g-src--figma { color: #79b3ff; background: rgba(21,112,239,.16); }
.g-src--inferred { color: #f5923f; background: rgba(245,146,63,.16); }
.g-live { margin-top: 28px; padding-top: 24px;
          border-top: 1px dashed var(--color-border-old-border-tertiary); }
.g-live .g-label { margin-bottom: 16px; }
"""


def gallery_html():
    css = page_style()
    P = ['<!DOCTYPE html>', '<html lang="en">', '<head>', '<meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1">',
         '<title>xCloud &mdash; WordPress Hosting &middot; component states</title>',
         '<style>', css, forced_rules(css), GALLERY_CSS, '</style>',
         '</head>', '<body class="gallery">']
    add = P.append

    add('<div class="g-head">')
    add('  <h1>Component states</h1>')
    add('  <p>Every interactive component on <code>xcloud-wordpress-hosting.html</code>, '
        'rendered once per state. Specimens are painted by the page&rsquo;s own stylesheet, '
        'and each forced state is generated from the page&rsquo;s real rule &mdash; nothing here '
        'is a hand-written approximation.</p>')
    add('  <p><span class="g-src g-src--figma">Figma</span> the design file specifies this value. '
        '<span class="g-src g-src--inferred">Inferred</span> it does not &mdash; see '
        '<code>STATES.md &rsaquo; Open questions</code>.</p>')
    add('  <p>Specimens are pinned to the <strong>1600px desktop frame</strong> &mdash; the '
        'page&rsquo;s width-based media queries are stripped here so a narrow window cannot '
        'repaint the spec. Generated by <code>states.py</code>; re-run after every '
        '<code>build.py</code>.</p>')
    add('</div>')

    for c in COMPONENTS:
        add('<section class="g-sec">')
        add('  <h2>%s</h2>' % c["name"])
        add('  <p class="g-meta">Figma: %s</p>' % c["figma"])
        add('  <p class="g-meta">%s &middot; %s</p>' % (c["element"].replace("<", "&lt;"), c["size"]))
        if c.get("note"):
            add('  <p class="g-note">%s</p>' % c["note"])
        add('  <div class="g-grid">')
        for label, force, extra, _value, source in c["states"]:
            attrs = (' data-force="%s"' % force if force else "") + extra
            open_, close = c.get("wrap", ("", ""))
            add('    <span class="g-label">%s<span class="g-src g-src--%s">%s</span></span>'
                % (label, source.lower(), source))
            add('    <div>%s%s%s</div>' % (open_, c["markup"](attrs), close))
        add('  </div>')
        # A live, unforced copy so the real interaction can be tested in place.
        open_, close = c.get("wrap", ("", ""))
        add('  <div class="g-live"><span class="g-label">Live &mdash; hover, click and tab into this one</span>')
        add('    <div>%s%s%s</div>' % (open_, c["markup"](""), close))
        add('  </div>')
        add('</section>')

    add('</body>')
    add('</html>')
    return "\n".join(P)


def states_md():
    L = []
    add = L.append
    add("# Component states &mdash; xCloud WordPress Hosting")
    add("")
    add("Handoff spec for `xcloud-wordpress-hosting.html` (Figma node `1457:84218`, "
        "*xCloud Landing Page 26 / WordPress Managed hosting*, 1600 &times; 15281).")
    add("")
    add("Generated by `states.py` from the same registry that builds `states.html`, so the "
        "tables and the gallery cannot disagree. Re-run after every `build.py`.")
    add("")
    add("**Source column** &mdash; `Figma` means the design file specifies the value. "
        "`Inferred` means it does not, and the value was derived from a shared state token "
        "rather than invented per component. Every inferred value is listed again under "
        "[Open questions](#open-questions).")
    add("")
    add("## Ground rules")
    add("")
    add("- **States paint, they never move.** Every rule below changes only background, colour, "
        "border-colour, box-shadow, outline or opacity. The page is verified against Figma "
        "geometry to a 2px tolerance and a hover must not re-measure a box. The single "
        "exception is Figma's own weight change on an expanded FAQ question.")
    add("- **`:focus-visible`, never `:focus`.** Keyboard users get the ring; mouse users do not.")
    add("- **Motion is functional only.** 150ms colour/opacity crossfades on controls, "
        "`animate-spin` on the loading icon, nothing else &mdash; and everything collapses to 1ms "
        "under `prefers-reduced-motion: reduce`.")
    add("- **Nothing is a `<div onclick>`.** Buttons are `<button>`, links are `<a href>`, and "
        "the build fails if that stops being true.")
    add("")

    for c in COMPONENTS:
        add("## %s" % c["name"])
        add("")
        add("**Figma:** %s  " % c["figma"])
        add("**Element:** `%s`  " % c["element"])
        add("**Size:** %s" % c["size"])
        add("")
        if c.get("note"):
            add(c["note"])
            add("")
        add("| State | Trigger | Value | Source |")
        add("|---|---|---|---|")
        for label, force, extra, value, source in c["states"]:
            trigger = {
                "hover": "pointer over",
                "active": "pointer down",
                "focus": "keyboard focus",
                "focus-within": "focus inside",
                "disabled": "`disabled` attribute",
            }.get(force, "")
            if not trigger and extra:
                trigger = "`%s`" % extra.strip().split("=")[0].strip()
            trigger = trigger or "&mdash;"
            flag = "Figma" if source == "Figma" else "⚠️ Inferred"
            add("| %s | %s | %s | %s |" % (label, trigger, value, flag))
        add("")

    add("<a id=\"open-questions\"></a>")
    add("")
    add("## Open questions")
    add("")
    add("Everything the design file does not answer. Each one is a decision for the designer, "
        "not a bug in the build.")
    add("")
    for title, body in OPEN_QUESTIONS:
        add("- **%s** &mdash; %s" % (title, body))
    add("")
    add("## Keyboard model")
    add("")
    add("| Component | Keys |")
    add("|---|---|")
    add("| Feature tabs | `Tab` into the selected tab, `←`/`→`/`↑`/`↓` move **and** select, "
        "`Home`/`End` jump to the ends |")
    add("| RAM slider | `Tab` to the knob, `←`/`→`/`↑`/`↓` step, `PageUp`/`PageDown` step by 2, "
        "`Home`/`End` to 1 GB / 64 GB |")
    add("| Accordion / FAQ | `Tab` between rows, `Enter`/`Space` toggle (native `<button>`) |")
    add("| Mobile nav | `Enter`/`Space` opens, `Escape` closes and returns focus to the burger, "
        "a click outside closes |")
    add("| Newsletter | `Tab` to the field, `Enter` submits; submit is skipped while disabled |")
    add("| Whole page | `Tab` from the top reaches **Skip to main content**, which jumps to "
        "`<main id=\"main\">` |")
    add("")
    return "\n".join(L)


if __name__ == "__main__":
    if not os.path.exists(PAGE):
        raise SystemExit("run build.py first — %s not found" % PAGE)
    g = dist(__file__, "states.html")
    with open(g, "w") as f:
        f.write(gallery_html())
    print("wrote %s (%.0f KB)" % (g, os.path.getsize(g) / 1024))

    m = os.path.join(os.path.dirname(os.path.abspath(__file__)), "STATES.md")
    with open(m, "w") as f:
        f.write(states_md())
    print("wrote %s (%.0f KB)" % (m, os.path.getsize(m) / 1024))

    n_states = sum(len(c["states"]) for c in COMPONENTS)
    n_inf = sum(1 for c in COMPONENTS for s in c["states"] if s[4] != "Figma")
    print("  %d components, %d states (%d from Figma, %d inferred), %d open questions"
          % (len(COMPONENTS), n_states, n_states - n_inf, n_inf, len(OPEN_QUESTIONS)))
