"""FAQ — Figma 1457:115430 (1200×524)."""
from common import btn_primary

# ── Left column (1457:115437) — 8 items, none expanded ───────────────────────
# (figma node, question, answer|None, text-align)
FAQ_MAIN = [
    # BUG(design): "Sitessites" is a doubled word, and this is the only question in
    # sentence-Title-Case.  Reproduced verbatim.
    ("1457:115438", "What Is Managed Hosting for WordPress Sitessites?", None, "right"),
    ("1457:115443", "Will I have root access?", None, "right"),
    ("1457:115448", "Can I resize my server?", None, "right"),
    # BUG(design): stray space before the question mark.  Reproduced verbatim.
    ("1466:164175", "What&rsquo;s your refund policy ?", None, "right"),
    ("1457:115459", "What makes xCloud secure for WordPress?", None, "left"),
    ("1457:115464", "Can I run WooCommerce on any of your WordPress plans?", None, "left"),
    ("1457:115469", "What kind of support can I expect?", None, "left"),
    ("1457:115474", "Where are the xCloud servers located?", None, "left"),
]

# ── Parked column (1457:115484) — sits at x=1249, clipped out of view ─────────
# Content is byte-identical to build.py's FAQ_B, copied here so this module is
# self-contained.
# BUG(design): this whole column is wrong-product copy — "Are Hermes and OpenClaw
# priced differently?" and a $225 / 120 GB AI-agent-hosting answer, on a WordPress
# Managed Hosting page.  It is also the only expanded item in the subtree.
# Reproduced as authored; it is clipped from view but real content in the DOM.
FAQ_PARKED = [
    ("1457:115485", "Which option is right for me?", None, "right"),
    ("1457:115490", "What is the difference between managed and self-managed?", None, "right"),
    ("1457:115495", "Is there a free plan?", None, "right"),
    ("1457:115500", "Are Hermes and OpenClaw priced differently?",
     "No. Both run on the same fully managed Cloud VPS tiers with identical specs and "
     "pricing, from 6 GB at the entry tier up to 120 GB at $225 per month. Pick whichever "
     "agent you want to deploy.", "right"),
    ("1457:115506", "What is the difference between Standard and Premium managed plans?", None, "left"),
    ("1457:115511", "How does reseller billing work?", None, "left"),
    ("1457:115516", "Can I change plans later?", None, "left"),
]

CSS = """/* ═══ FAQ (1457:115430) ═════════════════════════════════════════════════ */
:root {
  /* untokenized — no Figma variable exists for any of these */
  --u-gap-48: 48px;          /* intro→list column gap; Figma Spacing tops out at xxl = 32px */
  --u-faq-pad-y: 20px;       /* FAQ item vertical padding; no 20px Spacing token exists */
  --u-faq-hover: rgba(255,255,255,.02);  /* authored hover affordance, not in Figma */
}
/* 1457:115430 CLIPS: its 2nd accordion column is parked at x=1249, fully outside
   the 1200 frame.  Verified empirically — get_screenshot on 1457:115430 exports at
   the 1200×524 frame box (1024×448 @ 0.853×), not at the 1866px expanded bbox. */
.faq { display: flex; align-items: flex-start; gap: var(--u-gap-48);
       width: 1200px; height: 524px; overflow: hidden; flex: none;
       border: 1px solid var(--color-border-old-border-tertiary); }
.faq__main { display: flex; align-items: flex-start; gap: var(--u-gap-48);
             width: 1200px; height: 496px; overflow: hidden; flex: none;
             border: 1px solid var(--color-border-old-border-tertiary); }
.faq__intro { display: flex; flex-direction: column; align-items: flex-start; justify-content: center;
              gap: var(--spacing-lg); height: 193px; padding: 48px 0 0 48px; flex: none; }
.faq__intro h2 { font-weight: var(--typography-weight-regular);
                 font-size: var(--typography-size-text-heading-medium); line-height: 1.1;
                 letter-spacing: -1.08px; white-space: pre;
                 color: var(--color-text-color-text-primary-inverse); }
.faq__intro p { width: 486px; color: var(--color-text-color-text-tertiary-inverse); }
.faq__hd { display: flex; flex-direction: column; align-items: flex-start;
           gap: var(--spacing-sm); flex: none; }
.faq__btn { width: 136px; }
.faq__list { display: flex; flex-direction: column; align-items: flex-start; justify-content: center;
             width: 617px; flex: none; }
.faq__list--main   { height: 496px; }   /*  62 + 7×63 − 7 = 496 */
.faq__list--parked { height: 522px; }   /* 6×63 + 150 − 6 = 522 */
/* borders are the last 2px of every item box — heights are pinned so the row never
   collapses if the border rule is ever dropped */
.faq__item { display: flex; flex-direction: column; align-items: flex-start; gap: var(--spacing-lg);
             width: 100%; height: 63px; padding: var(--u-faq-pad-y) var(--spacing-lg);
             margin-bottom: -1px; flex: none;
             border-left: 1px solid var(--color-border-old-border-tertiary);
             border-top: 1px solid var(--color-border-old-border-tertiary);
             border-bottom: 1px solid var(--color-border-old-border-tertiary); }
/* only the LEFT column's first item loses its top border (the parked column keeps it) */
.faq__list--main .faq__item:first-child { border-top: 0; height: 62px; }
.faq__item:last-child { margin-bottom: 0; }
.faq__item[aria-expanded="true"]:has(.faq__a) { height: 150px; }  /* 20+21+24+63+20+2 */
.faq__item:hover { background: var(--u-faq-hover); }
.faq__q { display: flex; align-items: center; justify-content: space-between;
          width: 100%; cursor: pointer; }
.faq__q:focus-visible { outline-offset: -2px; }   /* keep the ring inside the clipped section */
.faq__q p { color: var(--color-text-color-text-primary-inverse); white-space: nowrap; }
.faq__item[aria-expanded="true"] .faq__q p { font-weight: var(--pr-typo-font-weight-font-weight-medium); }
.faq__pm { position: relative; width: 16px; height: 16px; flex: none; }
.faq__pm i { position: absolute; left: 2px; top: 7px; width: 12px; height: 2px; border-radius: 1px;
             background: var(--color-icon-icon-secondary-tertiary); }
.faq__pm i.v { transform: rotate(90deg); }
.faq__item[aria-expanded="true"] .faq__pm i.v { display: none; }   /* expanded → minus */
.faq__a { width: 568px; color: var(--color-text-color-text-tertiary-inverse); }
.faq__item[aria-expanded="false"] .faq__a { display: none; }

/* ── Responsive ─────────────────────────────────────────────────────────────
   Media-query-only; the >=1600 frame above is untouched.

   The parked column (1457:115484) is wrong-product copy that Figma keeps out of
   sight by parking it at x=1249 behind .faq's overflow:hidden.  Two things are
   done to guarantee it never surfaces:
     1. .faq stays a flex ROW at every breakpoint and keeps overflow:hidden, so
        even if rule 2 were dropped the column would still be pushed past the
        right edge and clipped — it must never be allowed to become a column,
        which would stack it *under* the accordion in plain view;
     2. it is taken out of flow outright, because once .faq is height:auto the
        clip is no longer load-bearing and a 522px tall sibling would otherwise
        inflate the section.
   The mobile reference (731:86719) has no accordion of its own, so the layout
   below follows the conventional pattern: intro stacked above, full-bleed rows,
   +/- pinned to the right edge of each row. */
@media (max-width: 1599px) {
  .faq__list--parked { display: none; }

  .faq { width: 100%; height: auto; }
  .faq__main { width: 100%; height: auto; flex-direction: column; align-items: stretch;
               gap: var(--spacing-xxl); border: 0; }   /* .faq already draws the frame */
  .faq__intro { width: 100%; height: auto; padding: 40px 40px 0; }
  .faq__intro h2 { white-space: pre-wrap; }   /* keeps the authored double space, allows wrapping */
  .faq__intro p { width: 100%; }
  .faq__list { width: 100%; }
  .faq__list--main { height: auto; }
  /* rows go full bleed, so their side borders would double up with .faq's frame */
  .faq__item { height: auto; border-left: 0; border-right: 0; }
  /* first row regains its top border — it now reads as the rule under the intro */
  .faq__list--main .faq__item:first-child { height: auto;
      border-top: 1px solid var(--color-border-old-border-tertiary); }
  /* last row's rule is .faq's own bottom border */
  .faq__list--main .faq__item:last-child { border-bottom: 0; }
  .faq__item[aria-expanded="true"]:has(.faq__a) { height: auto; }
  .faq__q { gap: var(--spacing-md); }
  /* the per-item text-align Figma records is an inline style and a no-op next to
     nowrap; once the question can wrap, right-aligned rags would be visible */
  .faq__q p { white-space: normal; text-align: left !important; }
  .faq__a { width: 100%; }
}
@media (max-width: 1024px) {
  .faq__intro { padding: 32px 24px 0; }
}
@media (max-width: 767px) {
  .faq__intro { padding: 24px 16px 0; }
  /* mobile type ramp (731:86719): text-heading-small 32 / 1.2 / -3% */
  .faq__intro h2 { font-size: 32px; line-height: 1.2; letter-spacing: -0.96px; }
  .faq__item { padding: var(--u-faq-pad-y) var(--spacing-md); }
  .faq__q { align-items: flex-start; }
  .faq__pm { margin-top: 2px; }   /* line the +/- up with the first line, not the block */
}
"""

SCRIPT = """  // FAQ accordions (1457:115437 / 1457:115484) — .faq__q is a real <button>, so it
  // is tab-reachable and Enter/Space fire click; :focus-visible paints the ring.
  document.querySelectorAll('.faq__q').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var it = btn.parentElement;
      var next = it.getAttribute('aria-expanded') === 'true' ? 'false' : 'true';
      it.setAttribute('aria-expanded', next);
      btn.setAttribute('aria-expanded', next);
    });
  });"""


def _list(items, node, mod):
    o = ['  <div class="faq__list faq__list--%s" data-node="%s">' % (mod, node)]
    for inode, q, a, align in items:
        exp = "true" if a else "false"
        o.append('    <div class="faq__item" aria-expanded="%s" data-node="%s">' % (exp, inode))
        # text-align is a no-op next to justify-content:space-between + a nowrap <p>,
        # but Figma records it per item so it is carried through for fidelity.
        o.append('      <button class="faq__q" type="button" aria-expanded="%s">'
                 '<p class="text-paragraph-medium" style="text-align:%s">%s</p>'
                 '<span class="faq__pm" aria-hidden="true"><i></i><i class="v"></i></span>'
                 '</button>' % (exp, align, q))
        if a:
            o.append('      <p class="faq__a text-paragraph-medium">%s</p>' % a)
        o.append('    </div>')
    o.append('  </div>')
    return "\n".join(o)


def html():
    P = []
    add = P.append
    add('<section class="faq" data-node="1457:115430">')
    add('  <div class="faq__main" data-node="1457:115431">')
    add('    <div class="faq__intro" data-node="1457:115432">')
    # BUG(design): DOUBLE SPACE between "Asked" and "Questions" — white-space:pre
    # keeps it.  Present on the sibling page too, so at least it is consistent.
    add('      <div class="faq__hd" data-node="1457:115433">'
        '<h2>Frequently Asked  Questions</h2>'
        '<p class="text-paragraph-medium">Feel free to contact us with any questions '
        'or concerns you may have</p></div>')
    add('      %s' % btn_primary("Talk To Us", "faq__btn").replace(
        '<a class="btn', '<a data-node="1457:115436" class="btn', 1))
    add('    </div>')
    add(_list(FAQ_MAIN, "1457:115437", "main"))
    add('  </div>')
    add(_list(FAQ_PARKED, "1457:115484", "parked"))
    add('</section>')
    return P
