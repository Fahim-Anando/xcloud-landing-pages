#!/usr/bin/env python3
"""Generate xcloud-wordpress-hosting.html — a single standalone file reproducing
Figma node 1457:84218 (xCloud Landing Page 26 / WordPress Managed hosting).

Icons are inlined as real <svg> markup (ids uniquified per use); raster images are
inlined as base64 data URIs.

    python3 pages/wordpress-hosting/build.py   ->  dist/xcloud-wordpress-hosting.html
"""
import os
import sys

# The pages are plain scripts run as `python3 build.py`, with no install step,
# so the shared foundation is put on the path explicitly rather than relying on
# the working directory.  Page-local modules (sections/, responsive.py) import
# `common` too and resolve through this same entry.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "..", "shared"))

from common import (dist, E, svg, img, data_uri, NAV, T, TCOL1, TCOL2, TCOL3, FOOT_LINKS,
                    SOCIALS, xcloud_logo, btn_primary, head_open, css_shell,
                    body_open, CSS_RESET_TYPE, CSS_BUTTONS, CSS_NAVBAR,
                    CSS_BAND_FOOTER, CSS_TESTIMONIALS, CSS_SECTION_HEAD, section_head, navbar_html, band_footer_html,
                    testimonials_html, link_attrs, set_anchors, SCRIPT_SHARED, CSS_NAVBAR_MOBILE,
                    check_vars, check_standalone, check_ids, check_clickable)


# ─────────────────────────────────────────────────────────────────────────────
# Link targets
# ─────────────────────────────────────────────────────────────────────────────
# Labels this page can satisfy without a router.  Everything not listed here
# renders as href="#" data-link="pending" and is counted by the build, so the
# integrating developer has one list to work through rather than 80 anchors
# that all look identical.  Keys are the exact link labels used in NAV /
# FOOT_LINKS / the CTA helpers.
ANCHORS = {
    "Pricing":                    "#pricing",
    "Features":                   "#features",
    "WordPress Hosting":          "#pricing",
    "Get started for free":       "#pricing",
    "Get Started for Free":       "#pricing",
    "Explore More":               "#features",
    "Migrate your site now":      "#migrate",
    "Migrate For Free":           "#migrate",
    "Talk To Us":                 "#faq",
    "Our Support":                "#support",
    "Support":                    "#support",
    "Addons":                     "#addons",
    "Customer Reviews":           "#testimonials",
}


# ─────────────────────────────────────────────────────────────────────────────
# Content data
# ─────────────────────────────────────────────────────────────────────────────
HERO_LIST = [("1 click WordPress Installation", 220, 196), ("99.99% Uptime", 130, 106),
             ("24/7 Customer Support", 184, 160), ("Free SSL Certificate", 161, 137)]

SETUP = [
    ("20c5ad11bb6c9f542bfecc13836b0bc9770e2950.png", "Select Site Type &amp; Setup",
     "Select the kind of site you want and pick the environment or server to host it."),
    ("2ac5f52480775eae6aad0623686044b2bed2d5aa.png", "Add Basic Site Details",
     "Enter your site name, domain, and decide whether to go live or use a staging option"),
    ("925000864bfa4f03dbddd5da9654f26ef620ae48.png", "Configure Key Settings",
     "Enable HTTPS, choose performance options, and activate any add-ons or features you need."),
    ("c67d3a09a09b44d7db20611f87e3ad3931652e2a.png", "Launch Your Website",
     "Check all configurations, confirm your choices, and launch your website when everything is ready."),
]

# (number, title, body). Only 06 has real copy in Figma (1457:92936); the rest are
# flagged placeholders — swap the strings when design supplies the final text.
ACCORDION = [
    ("01", "Install a New WordPress Website",
     "Placeholder &mdash; copy for installing a new WordPress website goes here. "
     "Roughly two to three lines, matching the length of the final panel text."),
    ("02", "Clone a Git Repository",
     "Placeholder &mdash; copy for cloning a Git repository goes here. "
     "Roughly two to three lines, matching the length of the final panel text."),
    ("03", "Migrate an Existing WordPress Site",
     "Placeholder &mdash; copy for migrating an existing WordPress site goes here. "
     "Roughly two to three lines, matching the length of the final panel text."),
    ("04", "Manually Upload Your Website",
     "Placeholder &mdash; copy for manually uploading your website goes here. "
     "Roughly two to three lines, matching the length of the final panel text."),
    ("05", "Migrate an Entire Server",
     "Placeholder &mdash; copy for migrating an entire server goes here. "
     "Roughly two to three lines, matching the length of the final panel text."),
    ("06", "Recreate Site from Backup",
     "Use backups from your local or remote storage to quickly restore your WordPress site. "
     "It only takes a few simple steps."),
]

BENTO = [
    [(691, "Go with Fully Managed Or Self Managed",
      "Choose from top cloud providers: AWS, GCP, DigitalOcean, Linode, or Vultr on xCloud for unmatched flexibility, performance, and control in one platform.", 575),
     (509, "One-Click WordPress Site Creation",
      "Every site runs on a modern hosting stack with the latest WordPress Core, strong security, and advanced features.", None)],
    [(509, "Optimized Stack",
      "Our hosting stack comprises NGINX/OLS, MySQL/MariaDB, and PHP-FPM to tackle high volume traffic and server requests, resulting in better performance and faster load times.", None),
     (691, "Automatic Daily Backups",
      "Automatically back up your account daily, keep up to 30 copies, and create instant, on-demand backups with the click of a button.", 575)],
    [(600, "Blazing Fast Speeds &amp; Security",
      "xCloud offers blazing-fast speeds with optimised stack, SSD storage, &amp; Cloudflare, alongside robust security with malware protection and WAF ensuring 99.99% uptime.", None),
     (600, "Staging Environments",
      "Every WordPress install at xCloud comes with its own staging environment that&rsquo;s separate from the live production site. Perfect for testing new versions.", None)],
]

RAM_STEPS = ["1 GB", "2 GB", "4 GB", "8 GB", "16 GB", "32 GB", "48 GB", "58 GB", "64 GB"]

PRICING = [
    ("Newcomer", False, "$5.00", ["1 GB Ram", "25 GB SSD", "1 vCPU", "1 TB Bandwidth", "Unlimited Sites"]),
    ("Lite", True, "$7.5", ["1 GB Ram", "32 GB NVMe SSD", "1 vCPU", "1 TB Bandwidth", "Unlimited Sites"]),
    ("Basic", False, "$12.00", ["2 GB Ram", "55 GB SSD", "1 vCPU", "2 TB Bandwidth", "Unlimited Sites"]),
    ("Personal", True, "$20.00", ["2 GB Ram", "80 GB NVMe SSD", "2 vCPU", "3 TB Bandwidth", "Unlimited Sites"]),
    ("Standard", False, "$24.00", ["4 GB Ram", "80 GB SSD", "2 vCPU", "3 TB Bandwidth", "Unlimited Sites"]),
    ("Growing", True, "$30.00", ["4 GB Ram", "128 GB NVMe SSD", "2 vCPU", "3 TB Bandwidth", "Unlimited Sites"]),
    ("Professional", False, "$45.00", ["8 GB Ram", "160 GB SSD", "4 vCPU", "4 TB Bandwidth", "Unlimited Sites"]),
    ("Elite", True, "$50.00", ["8 GB Ram", "256 GB NvMe SSD", "3 vCPU", "4 TB Bandwidth", "Unlimited Sites"]),
    ("Business", False, "$88.00", ["16", "320 GB SSD", "6vCPU", "5 TB Bandwidth", "Unlimited Sites"]),
    ("Titanium", True, "$100.00", ["16 GB Ram", "384 GB NvMe SSD", "4 vCPU", "5 TB Bandwidth", "Unlimited Sites"]),
    ("Business Plus", False, "$196.00", ["32 GB Ram", "640 GB SSD", "8 vCPU", "Bandwidth: 6 TB", "Unlimited Sites"]),
    ("Ultimate", True, "$200.00", ["32 GB Ram", "512 GB NvMe SSD", "8 vCPU", "7 TB Bandwidth", "Unlimited Sites"]),
    ("Ultimate PLUS", True, "$310.00", ["48 GB Ram", "768 GB NvMe SSD", "12 vCPU", "8 TB Bandwidth", "Unlimited Sites"]),
    ("Quantum", True, "$395.00", ["58 GB Ram", "1024 GB NvMe SSD", "16 vCPU", "9 TB Bandwidth", "Unlimited Sites"]),
    ("Business Max", False, "$399.00", ["64 GB Ram", "1280 GB SSD", "16 vCPU", "10 TB Bandwidth", "Unlimited Sites"]),
]

FEATURE_TABS = [("1baf98d2cf11141929a869a9730fe816e13b0b60.svg", "Performance", False),
                ("d7fda44bb67cb9bcb2db40a260caebe6bf6fad2e.svg", "Server Management", False),
                ("181e62809fa0c611d08060bd5816dd76cdd3a9dc.svg", "Site Management", True),
                (None, "Security", False)]

MEGA = [("NGINX LEMP Stack",
         "xCloud automatically installs a highly efficient LEMP Stack, optimized with PHP-FPM for superior performance."),
        ("OLS Stack",
         "Experience a fully integrated OpenLightSpeed stack, meticulously prepared and ready to host websites seamlessly, ensuring optimal speed and reliability.")]

FEATURE_BENTO = [
    ("NGINX&nbsp; FastCGI Caching",
     "Boost your WordPress site&rsquo;s performance effortlessly. With just one click, activate full-page NGINX FastCGI caching and serve pages at lightning speed, bypassing PHP processing. "),
    ("Object Caching",
     "You can handle more visitors without slowing down and clear the cache directly from xCloud using Redis Object caching."),
    ("1-Click NGINX Configuration",
     "Configure Rocket-NGINX for WP Rocket, Standard WP NGINX for WP Super Cache, W3 Total Cache easily. These plugins can optimize caching &amp; enhance&nbsp; performance."),
]

ADDONS = [
    ("xCloud MailBox",
     "Give your business a reliable, scalable managed email hosting solution. No complexity with Mailbox: Get enterprise-grade email hosting fully integrated into your xCloud environment. ", True),
    ("Vulnerability Shield Pro",
     "Protect your sites with Patchstack&rsquo;s leading security platform. Get automated virtual patching and early threat detection to ensure your website remains protected always from threats.", True),
    ("xCloud SMTP",
     "Ensure reliable email delivery for your site. Our managed SMTP service guarantees that admin notifications, password resets, and more reach their destination without the hassle of third-party configurations.​", False),
]

FAQ_A = [
    ("What is managed hosting for WordPress?", None, "right"),
    ("What is the difference between Managed Hosting and Shared Hosting?", None, "right"),
    ("Does xCloud offer free WordPress migration?", None, "right"),
    ("Can I host multiple WordPress websites on xCloud?",
     " Yes. With our multi-site options, you can host multiple WordPress websites on xCloud seamlessly. It is ideal for agencies, developers, and businesses managing more than one site.", "right"),
    ("What makes xCloud secure for WordPress?", None, "left"),
    ("Which cloud providers can I choose with xCloud?", None, "left"),
    ("What kind of support does xCloud provide?", None, "left"),
    ("How reliable is xCloud hosting for WordPress?", None, "left"),
    ("Can developers use Git with xCloud?", None, "left"),
]
FAQ_B = [
    ("Which option is right for me?", None, "right"),
    ("What is the difference between managed and self-managed?", None, "right"),
    ("Is there a free plan?", None, "right"),
    ("Are Hermes and OpenClaw priced differently?",
     "No. Both run on the same fully managed Cloud VPS tiers with identical specs and pricing, from 6 GB at the entry tier up to 120 GB at $225 per month. Pick whichever agent you want to deploy.", "right"),
    ("What is the difference between Standard and Premium managed plans?", None, "left"),
    ("How does reseller billing work?", None, "left"),
    ("Can I change plans later?", None, "left"),
]


def _with_id(fragment, element_id):
    """Attach an id to the first tag of a shared fragment.

    The testimonial wall and the support/footer band are built in common.py so
    the two pages cannot drift; their anchor ids belong to the page, not to the
    shared builder, so they are stamped on here.
    """
    out = list(fragment)
    for i, line in enumerate(out):
        if line.lstrip().startswith("<"):
            head, sep, tail = line.partition(">")
            out[i] = '%s id="%s"%s%s' % (head, element_id, sep, tail)
            break
    return out


def build():
    P = []
    add = P.append
    set_anchors(ANCHORS)

    # ── Head ────────────────────────────────────────────────────────────────
    add(head_open("xCloud &mdash; High Performance Managed Hosting For WordPress",
                  viewport="width=device-width, initial-scale=1",
                  extra_untokenized=[("--u-glyph-color", "#868FA0",
                                      "Glyph Matrix glyph colour - no Figma variable")]))
    add(CSS_RESET_TYPE)
    add(css_shell("1457:84218 — 1600 × 15185", 15281, 18028))
    add(CSS_BUTTONS)
    add(CSS_NAVBAR)
    add("""/* Figma layer order: Grid is the root frame's first child, i.e. behind every
   section — so the hero backdrop occludes it. (Shared shell ships z-index:4.) */
.page__grid { z-index: 0; }

/* ═══ 7. Hero (1457:87251) ══════════════════════════════════════════════ */
.hero { position: relative; width: 1600px; height: 1280px; flex: none; }
.hero__content { position: absolute; left: 300px; top: 152px; width: 1000px;
                 display: flex; flex-direction: column; align-items: center; gap: var(--spacing-lg); z-index: 2; }
.hero__badge { display: flex; align-items: center; justify-content: center; padding: 6px 8px;
               border-radius: var(--radius-xs); background: var(--color-surface-old-surface-dark-teriary); flex: none; }
.hero__badge span { font-weight: 500; font-size: 12px; line-height: 1.2;
                    color: var(--color-text-color-text-secondary-inverse); white-space: nowrap; }
.hero__headline { display: flex; flex-direction: column; align-items: center; gap: var(--spacing-md); width: 100%; }
.hero__lines { display: flex; flex-direction: column; align-items: center; gap: 2px; width: 876.6px; }
.hero__h1 { width: 802px; text-align: center; font-weight: var(--typography-weight-regular);
            font-size: var(--u-hero-headline-size); line-height: var(--u-hero-headline-leading);
            letter-spacing: var(--u-hero-headline-tracking); color: var(--color-text-color-text-primary-inverse);
            white-space: pre-wrap; }
.hero__l2 { display: flex; align-items: center; gap: var(--spacing-xs); flex: none;
            font-weight: var(--typography-weight-regular); font-size: var(--u-hero-headline-size);
            line-height: var(--u-hero-headline-leading); letter-spacing: var(--u-hero-headline-tracking); }
.hero__l2 .a { color: var(--color-text-color-text-secondary-inverse); white-space: nowrap; }
.hero__l2 .b { color: var(--color-text-color-text-tertiary-inverse); white-space: nowrap; }
.wp-badge { position: relative; width: 51.151px; height: 51.151px; flex: none; }
.wp-badge__glow { position: absolute; left: 3.65px; top: 1.41px; width: 47.344px; height: 52.232px;
                  display: flex; align-items: center; justify-content: center; }
.wp-badge__glow i { display: block; width: 42.484px; height: 47.988px; background: var(--u-wp-badge-glow);
                    border: 1.073px solid var(--u-wp-badge-border); opacity: .5;
                    filter: blur(20.388px); transform: rotate(-6.1deg); }
.wp-badge__tile { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; }
.wp-badge__tile > i { position: relative; display: block; width: 47.215px; height: 47.215px;
                      border: 1.312px solid var(--u-wp-badge-border); border-radius: 8.87px;
                      background: var(--u-wp-badge-fill); overflow: hidden; transform: rotate(-5deg);
                      box-shadow: 0 0 0 2px rgba(206,220,255,.23); }
.wp-badge__tile svg { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%);
                      width: 28px; height: 28px; }
.hero__sub { width: 656px; text-align: center; line-height: 1.6;
             color: var(--color-text-color-text-secondary-inverse); }
.hero__cta { display: flex; gap: 20px; align-items: flex-start; justify-content: center; flex: none; }
.hero__list { display: flex; align-items: flex-start; justify-content: center; width: 1000px; height: 72.297px;
              padding: 32px 0 0 20px; flex: none; }
.hero__list li { display: flex; align-items: flex-start; height: 100%; flex: none; }
.hero__list li:not(:last-child) { padding-right: 20px; }
.hero__list .li { display: flex; align-items: flex-start; flex: none; }
.hero__list .li__ico { position: relative; width: 24px; height: 32.297px; flex: none; }
.hero__list .li__ico svg { position: absolute; left: 2px; top: 2px; width: 20px; height: 20px; }
.hero__list .li__txt { display: flex; flex-direction: column; align-items: flex-start; height: 24px;
                       padding-left: var(--spacing-padding-xxs); flex: none; }
.hero__list .li__txt span { font-weight: var(--typography-weight-regular); font-size: var(--typography-size-text-small);
                            line-height: 23.8px; color: var(--chrome-color-9); white-space: nowrap; }
.hero__stage { position: absolute; left: calc(50% - 50vw); top: 570px; width: 100vw; height: 710px;
               overflow: hidden; z-index: 1; }
/* Figma: x -141.7215 / w 1883.443 against a 1600 frame -> keep the ratio at any width */
.hero__bg { position: absolute; left: -8.85759%; top: -4px; width: 117.71519%; height: 1060px; }
/* Glyph Matrix — ported from magicui.design/docs/components/glyph-matrix.
   Layered over the photographic backdrop, under the dashboard. */
.hero__glyphs { position: absolute; inset: 0; width: 100%; height: 100%; display: block;
                pointer-events: none; }
.hero__dash { position: absolute; left: calc(50% - 600px); top: 72px; width: 1200px; height: 638px; }
.hero__fade1 { position: absolute; left: 0; top: 425px; width: 100%; height: 307px;
               background: linear-gradient(180deg, rgba(15,17,30,0) 0%, var(--color-surface-old-surface-dark-primary) 89.659%); }
.hero__fade2 { position: absolute; left: 0; top: 403px; width: 100%; height: 307px;
               background: linear-gradient(180deg, rgba(15,17,30,0) 0%, var(--color-surface-old-surface-dark-primary) 89.659%); }
""")
    add(CSS_SECTION_HEAD)
    add("""
/* ═══ 9. Mid column (1457:92941 — 1200 wide, 140px gaps) ═══════════════ */
.mid { position: relative; width: 1200px; display: flex; flex-direction: column; gap: 140px; margin-left: 200px; }

/* 9a. SETUP PROCESS (1457:92834) */
.setup { display: flex; flex-direction: column; gap: 48px; align-items: flex-start;
         padding: 0 var(--spacing-padding-lg); width: 1200px; height: 586px; }
.setup__list { position: relative; width: 100%; height: 357px; flex: none; }
.setup__grid { position: absolute; left: -24px; top: 0; height: 357px;
               display: grid; grid-template-columns: repeat(4, 299.75px); grid-template-rows: 356.26px;
               border-left: 1px solid var(--color-border-old-border-tertiary);
               border-top: 1px solid var(--color-border-old-border-tertiary); }
.setup__item { position: relative; display: flex; flex-direction: column; align-items: center; text-align: center;
               gap: var(--spacing-sm); padding: var(--spacing-lg);
               box-shadow: inset -1px 0 0 0 var(--color-border-old-border-tertiary),
                           inset 0 -1px 0 0 var(--color-border-old-border-tertiary); }
.setup__img { width: 252px; height: 186px; border-radius: var(--radius-sm); overflow: hidden; flex: none;
              margin-bottom: var(--spacing-padding-xs); }
.setup__img img { width: 100%; height: 100%; object-fit: cover; border-radius: var(--radius-sm); }
.setup__t { font-weight: var(--typography-weight-medium); font-size: var(--typography-size-text-heading-small);
            line-height: 27px; color: var(--color-text-color-text-primary-inverse); white-space: nowrap; }
.setup__d { width: 252px; font-weight: var(--typography-weight-regular);
            font-size: var(--typography-size-text-paragraph-small); line-height: 21px;
            color: var(--color-text-color-text-secondary-inverse); }
.setup__arrow { position: absolute; top: 64px; width: 140px; height: 60px; }
.setup__arrow img { width: 100%; height: 100%; object-fit: contain; }

/* 9b. All in One Platform (1457:92867) */
.aiop { display: flex; flex-direction: column; align-items: flex-start;
        padding-left: var(--spacing-padding-lg); width: 1200px; height: 1007px; }
.aiop__row { display: flex; align-items: flex-start; justify-content: space-between; width: 100%; }
.aiop__left { display: flex; flex-direction: column; gap: var(--spacing-md); width: 484px; height: 182px; flex: none; }
.aiop__eyebrow { font-weight: var(--typography-weight-medium); font-size: var(--typography-size-text-paragraph-xsmall);
                 line-height: 19.2px; letter-spacing: .96px; text-transform: uppercase;
                 color: var(--color-text-color-text-tertiary-inverse); white-space: nowrap; }
.aiop__title { max-width: 504.688px; width: 100%; font-weight: var(--typography-weight-regular); }
.aiop__title .t-serif { font-size: 40px; line-height: 1.1; }
.aiop__body { max-width: 547.586px; width: 100%; font-weight: var(--typography-weight-regular);
              font-size: var(--typography-size-text-paragraph-small); line-height: 21px;
              color: var(--color-text-color-text-secondary-inverse); }
.aiop__right { display: flex; flex-direction: column; align-items: flex-start; width: 588px; height: 1007px; flex: none; }
.acc { position: relative; display: flex; flex-direction: column; align-items: flex-start; width: 100%;
       border-top: 1px solid var(--color-border-old-border-tertiary); }
.acc__btn { display: flex; align-items: center; gap: var(--spacing-lg); width: 544px; padding: var(--spacing-lg) 0;
            flex: none; text-align: left; cursor: pointer; }
.acc__no { font-family: Menlo, ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
           font-size: var(--typography-size-text-paragraph-small); line-height: 21px;
           color: var(--color-text-color-text-secondary-inverse); white-space: nowrap; }
.acc__t { font-weight: var(--typography-weight-medium); font-size: var(--typography-size-text-heading-small);
          line-height: 27px; color: var(--color-text-color-text-secondary-inverse); white-space: nowrap; }
.acc__dot { margin-left: auto; width: 6px; height: 6px; border-radius: 3px;
            background: var(--color-border-old-border-tertiary); flex: none; }
.acc[aria-expanded="true"] .acc__no, .acc[aria-expanded="true"] .acc__t { color: var(--color-text-color-text-primary-inverse); }
.acc[aria-expanded="true"] .acc__dot { background: var(--pr-color-blue-500); }
.acc__hair { position: absolute; left: 0; bottom: 0; width: 544px; height: 1px;
             background: linear-gradient(90deg, var(--u-hairline) 0.184%, rgba(0,0,0,0) 0.184%); }
.acc__panel { display: flex; flex-direction: column; align-items: center; gap: var(--spacing-lg);
              width: 100%; padding: 0 41px; }
.acc__panel p { width: 371px; max-width: 370.945px; font-weight: var(--typography-weight-regular);
                font-size: var(--typography-size-text-paragraph-small); line-height: 21px;
                color: var(--color-text-color-text-secondary-inverse); }
.acc__panel .pw { display: flex; flex-direction: column; align-items: flex-start; width: 100%; height: 63px; }
.acc__media { width: 100%; height: 469px; background: var(--u-accordion-img-bg); flex: none; }
.acc[aria-expanded="false"] .acc__panel { display: none; }
/* Accordion states.  Figma ships collapsed + expanded (06) and a hover on the
   title; pressed and focus are derived.  The row's own height is content-
   driven, so every state here repaints and nothing resizes. */
.acc__btn:hover .acc__t { color: var(--color-text-color-text-primary-inverse); }
.acc__btn:hover .acc__dot { background: var(--color-text-color-text-secondary-inverse); }
.acc__btn:active .acc__t { color: var(--color-text-color-text-secondary-inverse); }
.acc__btn:focus-visible { outline: 2px solid var(--color-border-border-brand);
                          outline-offset: -2px; border-radius: var(--radius-xxs); }
.acc[aria-expanded="true"] .acc__btn:hover .acc__dot { background: var(--pr-color-blue-500); }
/* placeholder media block — replace with the real asset when design ships it */
.acc__media { display: flex; align-items: center; justify-content: center; }
.acc__media span { font-weight: var(--pr-typo-font-weight-font-weight-medium);
                   font-size: var(--typography-size-text-paragraph-xsmall); line-height: 1.5;
                   letter-spacing: .96px; text-transform: uppercase;
                   color: var(--color-text-color-text-tertiary-inverse); }

/* 9c. Bento (1457:98751) */
.bento-sec { display: flex; flex-direction: column; align-items: center; gap: 48px; width: 1200px; height: 2090px; }
.bento { display: flex; flex-direction: column; align-items: flex-start; width: 100%; height: 1857px;
         overflow: hidden; border: 1px solid var(--color-border-old-border-tertiary); }
.bento__row { display: flex; align-items: center; width: 100%; }
.bcard { position: relative; height: 499px; overflow: hidden; flex: none;
         background: var(--color-surface-old-surface-dark-secondary);
         border-right: 1px solid var(--color-border-old-border-tertiary); }
.bcard__body { position: absolute; left: 0; top: 0; display: flex; flex-direction: column;
               align-items: flex-start; padding: var(--spacing-lg); }
.bcard__inner { display: flex; flex-direction: column; gap: 4px; align-items: flex-start; width: 100%; }
.bcard__t { color: var(--color-text-color-text-primary-inverse); }
.bcard__d { color: var(--color-text-color-text-tertiary-inverse); width: 100%; }
.bcard__slot { position: absolute; top: 155px; height: 344px; overflow: hidden; background: var(--u-bento-slot-bg); }
.bcard__slot .line { position: absolute; left: -31.65px; top: 171.82px; width: 322.66px; height: 0; }
.bcard__slot .line > span { position: absolute; left: 0; top: -257.095px; width: 1.2855px; height: 514.199px; }
.bcard__slot .line svg { width: 100%; height: 100%; }
.bcard__slot .ph { position: absolute; left: calc(50% + 9px); transform: translateX(-50%); top: 31px;
                   width: 357px; height: 337px; }
.bcard--wide { width: 1200px; height: 360px; border: 1px solid var(--color-border-old-border-tertiary); }
.bcard--wide .bcard__body { left: -1px; top: -1px; width: 588.433px; height: 359.597px;
                            justify-content: center; padding: var(--spacing-lg) 32px; }
.bcard--wide .bcard__inner { gap: var(--spacing-md); width: 484px; }
.bcard--wide .bcard__inner > div { display: flex; flex-direction: column; gap: 4px; width: 100%; }
.bcard--wide .bcard__slot { left: 607px; top: -1px; width: 592px; height: 360px; }
.bcard--wide .bcard__slot .ph { left: 150px; transform: none; top: 30px; }
.escl { position: absolute; left: 293px; top: 367px; width: 276px; display: flex; flex-direction: column;
        align-items: flex-start; padding: 11.26px; border-radius: var(--radius-xs); overflow: hidden;
        background: rgba(252,252,254,.7); box-shadow: 0 56px 72px -16px rgba(0,39,80,.03); }
.escl__row { display: flex; gap: var(--spacing-md); align-items: flex-start; justify-content: flex-end; width: 100%; }
.escl__main { display: flex; flex: 1 0 0; min-width: 0; gap: var(--spacing-sm); align-items: flex-start; }
.escl__ico { position: relative; width: 40px; height: 40px; border-radius: var(--4pt-4); overflow: hidden;
             background: var(--color-surface-old-surface-dark-teriary); flex: none; }
.escl__ico svg { position: absolute; inset: 19.99% 20% 20.01% 20%; width: 24px; height: 24px; }
.escl__txt { display: flex; flex-direction: column; gap: var(--4pt-4); flex: 1 0 0; min-width: 0; }
.escl__txt b { font-weight: var(--typography-weight-regular); font-size: var(--typography-size-text-small);
               line-height: 1.2; color: var(--color-text-primary); white-space: nowrap; }
.escl__txt span { font-weight: var(--typography-weight-regular); font-size: var(--typography-size-text-paragraph-xsmall);
                  line-height: 1.5; color: var(--color-text-tertiary); }
.escl__radio { position: relative; width: 20px; height: 20px; flex: none; overflow: hidden; }
.escl__radio i { position: absolute; left: 2px; top: 2px; width: 16px; height: 16px; border-radius: var(--4pt-28);
                 background: var(--color-surface-primary); border: 1.5px solid var(--color-border-primary); }

/* 9d. Pricing (1457:102026) */
.pricing { position: relative; width: 1200px; height: 2312px; }
.pricing__head { position: absolute; left: 24px; top: 0; width: 1152px; }
.slider { position: absolute; left: 24px; top: 229px; width: 1152px; height: 88px; }
.slider__track { position: absolute; left: 0; top: 6px; width: 1152px; display: flex; flex-direction: column; gap: 26px; }
.slider__bar { width: 100%; height: 8px; border-radius: var(--radius-xs);
               background: var(--color-surface-old-surface-dark-teriary); flex: none; }
.slider__ticks { display: flex; align-items: center; justify-content: space-between; width: 100%; padding: 0 24px; }
.slider__ticks span { font-size: var(--typography-size-text-paragraph-medium); line-height: 1.5; white-space: nowrap;
                      font-weight: var(--pr-typo-font-weight-font-weight-regular); color: var(--color-text-color-text-tertiary); }
.slider__ticks .on { font-weight: var(--pr-typo-font-weight-font-weight-medium); color: var(--color-text-color-text-brand); }
/* The knob is the ARIA slider: it takes focus, arrow keys move it, and a
   pointer anywhere on the track drags it.  Figma pins it at 547px for the
   "16 GB" step — that authored value is preserved exactly (see SCRIPT), so
   the default render is unchanged and only interaction moves it. */
.slider__knob { position: absolute; left: 547px; top: 0; width: 20px; height: 20px;
                border-radius: 50%; touch-action: none; }
.slider__knob svg { position: absolute; inset: -25%; width: 30px; height: 30px; pointer-events: none; }
/* The whole 1152x88 box is the pointer target — pressing anywhere on it, the
   bar or a tick label, snaps to the nearest step.  The tick labels stay plain
   <span>s so their line box, and therefore the track's height, is untouched. */
.slider { cursor: pointer; }
.slider:hover .slider__bar { background: var(--color-surface-tertiary); }
.slider__ticks span:hover { color: var(--color-text-color-text-primary-inverse); }
.slider__knob:hover { filter: brightness(1.15); }
.slider__knob:active { filter: brightness(1.3); }
.slider__knob:focus-visible { outline: 2px solid var(--color-border-border-brand); outline-offset: 4px; }
.slider[data-dragging="true"] { cursor: grabbing; }
.slider[data-dragging="true"] .slider__knob { filter: brightness(1.3); }
.plans { position: absolute; left: 0; top: 365px; width: 1200px; height: 1857px; }
.plan { position: absolute; width: 399.336px; height: 371px; display: flex; flex-direction: column;
        align-items: flex-start; background: var(--color-surface-old-surface-dark-primary);
        border-right: 1px solid var(--color-border-old-border-tertiary);
        border-top: 1px solid var(--color-border-old-border-tertiary); }
.plan--first { width: 399.328px; border-left: 1px solid var(--color-border-old-border-tertiary); }
.plan__head { display: flex; align-items: center; justify-content: space-between; width: 100%; height: 48px;
              min-height: 24px; padding: var(--spacing-padding-md) 20px var(--spacing-padding-xs); flex: none; }
.plan__name { font-weight: var(--typography-weight-medium); font-size: var(--typography-size-text-paragraph-xsmall);
              line-height: 12px; color: var(--color-text-color-text-secondary-inverse); white-space: nowrap; }
.plan__badge { padding: 2px var(--spacing-xs); border-radius: 999px; background: var(--color-text-color-text-brand);
               font-weight: var(--pr-typo-font-weight-font-weight-regular); font-size: 12px; line-height: 1.6;
               color: var(--chrome-color-9); white-space: nowrap; flex: none; }
.plan__price { display: flex; align-items: flex-start; gap: 8.07px; width: 100%; height: 57px; flex: none;
               padding-left: 20.05px; border-bottom: 1px solid var(--color-border-old-border-tertiary); }
.plan__amount { font-weight: var(--typography-weight-regular); font-size: var(--u-price-size);
                line-height: 39.68px; letter-spacing: -3px; flex: none;
                color: var(--color-text-color-text-primary-inverse); white-space: nowrap; }
.plan__per { margin-top: 16.16px; font-weight: var(--typography-weight-regular);
             font-size: var(--typography-size-text-paragraph-small); line-height: 21px; flex: none;
             color: var(--color-text-color-text-tertiary-inverse); white-space: nowrap; }
.plan__feats { display: flex; flex-direction: column; gap: var(--spacing-xs); align-items: flex-start;
               flex: 177 0 0; min-height: 0; width: 100%; padding: 20px; }
.plan__feats li { display: flex; gap: var(--spacing-xs); align-items: flex-start; width: 100%; flex: none; }
.plan__feats .ic { display: flex; align-items: flex-start; padding-top: 2px; flex: none; }
.plan__feats .ic svg { width: 18px; height: 18px; }
.plan__feats span { font-weight: var(--typography-weight-regular); font-size: var(--typography-size-text-paragraph-small);
                    line-height: 21px; color: var(--color-text-color-text-secondary-inverse); white-space: nowrap; }
.plan__foot { display: flex; flex-direction: column; align-items: flex-start; width: 100%; padding: 20px; flex: none;
              border-top: 1px solid var(--color-border-old-border-tertiary); }
.plan__cta { display: flex; align-items: center; justify-content: center; gap: var(--spacing-xs);
             width: 359px; height: 48px; border-radius: var(--radius-xs);
             background: var(--color-surface-old-surface-dark-secondary);
             border: 1px solid var(--color-border-old-border-tertiary); flex: none; }
.plan__cta span { font-weight: var(--typography-weight-medium); font-size: var(--typography-size-text-paragraph-small);
                  line-height: 16.8px; color: var(--color-surface-surface-white); white-space: nowrap; }
.plan__cta svg { width: 16px; height: 16px; }
/* Plan card.  The card itself is not a link in Figma — only its CTA is — so
   it gets no hover affordance it does not have in the design.  :focus-within
   is the exception: it tells a keyboard user which of the 15 cards they are
   standing in, which the design has no way to express. */
.plan:focus-within { border-color: var(--color-border-primary); }
.plan__cta:hover { background: var(--color-surface-old-surface-dark-teriary); }
.plan__cta:active { background: var(--u-state-pressed); }
.plan__cta:focus-visible { outline: 2px solid var(--color-border-border-brand);
                           outline-offset: var(--u-state-focus-ring-offset); }
/* Matched to the RAM step the visitor selects, so the slider has a visible
   effect without removing a card (removing one would break the grid's pinned
   Figma coordinates).  See STATES.md — this pairing is INFERRED. */
.plan[data-ram-match="true"] { border-color: var(--color-border-border-brand); }
.plan[data-ram-match="true"] .plan__name { color: var(--color-text-color-text-primary-inverse); }
.pricing__note { position: absolute; left: 273.215px; top: 2270px; width: 653.57px; height: 42px;
                 display: flex; flex-direction: column; align-items: center; }
.pricing__note p { width: 654px; text-align: center; color: var(--color-text-color-text-tertiary-inverse); }

/* 9e. Features (1457:106001) */
.features { display: flex; flex-direction: column; gap: 48px; align-items: center; width: 1200px; height: 1120px; }
.features__body { display: flex; flex-direction: column; align-items: center; gap: 48px; width: 100%; height: 791px; flex: none; }
.ftabs { display: flex; align-items: center; flex: none; }
.ftab { display: flex; align-items: flex-start; justify-content: center; gap: var(--spacing-md);
        width: 300.75px; height: 74px; padding: var(--spacing-lg); overflow: hidden; margin-right: -1px; flex: none;
        border: 1px solid var(--color-border-old-border-tertiary); }
.ftab:last-child { margin-right: 0; }
.ftab--on { background: var(--color-surface-old-surface-dark-teriary); }
.ftab span { font-weight: var(--pr-typo-font-weight-font-weight-regular);
             font-size: var(--typography-size-text-paragraph-large); line-height: 1.6;
             color: var(--color-text-color-text-tertiary-inverse); white-space: nowrap; }
.ftab--on span { color: var(--color-text-color-text-primary-inverse); }
.ftab .icon { width: 24px; height: 24px; }
.ftab:hover:not(.ftab--on) { background: var(--color-surface-old-surface-dark-secondary); }
.ftab:active:not(.ftab--on) { background: var(--u-state-pressed); }
.ftab:focus-visible { outline: 2px solid var(--color-border-border-brand); outline-offset: -2px; }
/* The selected tab is marked by a fill, never by a weight — a weight change
   would re-measure a row of four 300.75px tabs. */
.ftab[aria-selected="true"] { background: var(--color-surface-old-surface-dark-teriary); }
.fgrid { display: flex; flex-direction: column; align-items: flex-start; width: 1200px; }
.fgrid__row { display: flex; align-items: center; width: 100%; height: 181px; }
.mega { display: flex; flex-direction: column; gap: var(--spacing-sm); align-items: flex-start;
        flex: 1 0 0; min-width: 0; height: 181px; padding: var(--spacing-lg); overflow: hidden;
        background: var(--color-surface-old-surface-dark-secondary);
        border-top: 1px solid var(--color-border-old-border-tertiary);
        border-bottom: 1px solid var(--color-border-old-border-tertiary);
        border-right: 1px solid var(--color-border-old-border-tertiary); }
.mega__ico { position: relative; width: 48px; height: 48px; border-radius: var(--radius-xs); overflow: hidden;
             background: var(--color-surface-old-surface-dark-teriary);
             border: 1.2px solid var(--color-border-old-border-tertiary); flex: none; }
.mega__ico svg { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%); width: 19.2px; height: 19.2px; }
.mega__txt { display: flex; flex-direction: column; gap: 4px; align-items: flex-start; width: 100%; }
.mega__txt b { width: 100%; color: var(--color-text-color-text-primary-inverse); }
.mega__txt p { width: 100%; color: var(--color-text-color-text-tertiary); }
.fbento { display: flex; align-items: center; overflow: hidden; width: 1200px; }
.fbcard { position: relative; width: 400px; height: 488px; overflow: hidden; flex: none;
          background: var(--color-surface-old-surface-dark-secondary);
          border-right: 1px solid var(--color-border-old-border-tertiary); }
.fbcard__body { position: absolute; left: 0; top: 0.01px; width: 399.655px; display: flex; flex-direction: column;
                align-items: flex-start; padding: var(--spacing-lg); }
.fbcard__slot { position: absolute; left: 0; top: 176px; width: 400px; height: 344px; overflow: hidden;
                background: var(--u-bento-slot-bg); }
.fbcard__slot .ph { position: absolute; right: 0; top: calc(50% + 30.5px); transform: translateY(-50%);
                    width: 357px; height: 337px; }

/* 9f. Migrate CTA (1457:107441) */
.mcta { position: relative; display: flex; align-items: center; justify-content: space-between;
        width: 1200px; height: 416px; padding: 48px; background: var(--color-surface-old-surface-dark-secondary); }
.mcta__spark { position: absolute; left: 1124px; top: 148px; width: 72.597px; height: 83.104px; }
.mcta__left { display: flex; flex-direction: column; gap: 56px; width: 628px; height: 232px; flex: none; }
.mcta__txt { display: flex; flex-direction: column; gap: var(--spacing-md); width: 542px; flex: none; }
.mcta__h { max-width: 557px; width: 100%; font-weight: var(--typography-weight-medium);
           font-size: var(--u-cta-heading-size); line-height: 1.2; letter-spacing: -0.96px;
           color: var(--color-text-color-text-primary-inverse); white-space: nowrap; }
.mcta__p { width: 542px; max-width: 542px; color: var(--color-text-color-text-secondary-inverse); }
.mcta__link { display: flex; gap: var(--spacing-xs); align-items: center; flex: none; }
.mcta__link span { font-weight: var(--typography-weight-medium); font-size: var(--typography-size-text-paragraph-small);
                   line-height: 21px; color: var(--color-text-color-text-primary-inverse); white-space: nowrap; }
.mcta__link .icon { width: 18px; height: 18px; }
.mcta__link:hover span { color: var(--pr-color-blue-200); }
.mcta__link:active span { color: var(--pr-color-blue-500); }
.mcta__link:focus-visible { outline: 2px solid var(--color-border-border-brand); outline-offset: 4px;
                            border-radius: var(--radius-xxs); }
.mcta__art { width: 439.403px; max-width: 439.403px; height: 320px; flex: none; }
""")
    add(CSS_TESTIMONIALS)
    add("""
/* 9h. Related apps (1457:109405) */
.addons { display: flex; flex-direction: column; align-items: center; gap: 64px; width: 1200px; height: 656px; }
.addons__row { display: flex; gap: var(--spacing-lg); align-items: center; width: 1200px; }
.acard { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: var(--spacing-md);
         width: 384px; height: 416px; padding: 0 var(--spacing-lg) var(--spacing-lg); overflow: hidden; flex: none;
         background: var(--color-surface-old-surface-dark-secondary);
         border: 1px solid var(--color-border-old-border-tertiary); }
.acard__slot { position: relative; width: 384px; height: 160px; margin: 0 -24px; overflow: hidden;
               background: var(--u-addon-slot-bg); flex: none; }
.acard__ph { position: absolute; left: calc(50% + 0.5px); top: calc(50% + 0.5px);
             transform: translate(-50%,-50%); width: 393px; height: 175px; overflow: hidden; filter: blur(2px); }
.acard__slot img { position: absolute; left: -5.56%; top: -169.71%; width: 130.28%; height: 438.86%; }
.acard__slot i { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%);
                 width: 56px; height: 56px; border-radius: var(--radius-xs); background: rgba(255,255,255,.6);
                 border: 1px solid rgba(255,255,255,.49); backdrop-filter: blur(3px);
                 box-shadow: 0 4px 8px 4px rgba(128,133,147,.08); }
.acard__body { display: flex; flex-direction: column; gap: 20px; align-items: center; width: 100%; }
.acard__text { display: flex; flex-direction: column; gap: var(--spacing-sm); align-items: flex-start; width: 100%; }
.acard__t { color: var(--color-text-color-text-primary-inverse); white-space: nowrap; }
.acard__d { width: 100%; color: var(--color-text-color-text-tertiary-inverse); }
.acard__btn { display: flex; align-items: center; justify-content: center; gap: var(--spacing-xs);
              width: 100%; height: 48px; padding: 1px; border-radius: var(--radius-xs); overflow: hidden; flex: none;
              background: var(--color-surface-old-surface-dark-secondary);
              border: 1px solid var(--color-border-old-border-tertiary); }
.acard__btn span { color: var(--color-text-color-text-primary-inverse); white-space: nowrap; }
.acard__btn .icon { width: 18px; height: 18px; }
/* Addon card: the card is a group, its price button is the only control.
   :focus-within tells a keyboard user which of the three they are inside. */
.acard:focus-within { border-color: var(--color-border-primary); }
.acard__btn:hover { background: var(--color-surface-old-surface-dark-teriary); }
.acard__btn:active { background: var(--u-state-pressed); }
.acard__btn:focus-visible { outline: 2px solid var(--color-border-border-brand);
                            outline-offset: var(--u-state-focus-ring-offset); }

/* 9i. Deploy CTA (1457:109793) */
.deploy { position: relative; display: flex; align-items: center; justify-content: center; gap: 48px;
          width: 1200px; height: 380px; overflow: hidden; border-radius: var(--radius-sm);
          background: var(--color-surface-old-surface-dark-teriary); }
.deploy__mask { position: absolute; left: 430px; top: 262px; width: 401px; height: 194.5px; }
.deploy__mask > span { position: absolute; inset: -125.45% -30.67% 0 -46.38%; }
.deploy__mask svg { width: 100%; height: 100%; }
.deploy__c { position: relative; display: flex; flex-direction: column; align-items: center; gap: 32px; flex: none; z-index: 2; }
.deploy__c h2 { font-weight: var(--typography-weight-regular); font-size: var(--typography-size-text-heading-medium);
                line-height: 1.1; letter-spacing: -1.08px; white-space: nowrap;
                color: var(--color-text-color-text-primary-inverse); }
.deploy__c p { width: 436px; text-align: center; color: var(--color-text-color-text-tertiary-inverse); }
.deploy__txt { display: flex; flex-direction: column; align-items: center; gap: var(--spacing-sm); flex: none; }
.tile { position: absolute; width: 50px; height: 50px; border-radius: var(--radius-xs); overflow: hidden;
        background: var(--color-surface-old-surface-dark-secondary); border: 1px solid var(--u-tile-border); }
.tile svg { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%); width: 28px; height: 28px; }
.tile-rot { position: absolute; width: 57.206px; height: 57.206px; display: flex; align-items: center; justify-content: center; }
.deploy__glow { position: absolute; left: 50%; transform: translateX(-50%); bottom: 0; width: 1320px; height: 221.001px; }
.deploy__glow > span { position: absolute; inset: -45.25% -7.58%; }
.deploy__glow svg { width: 100%; height: 100%; }

/* 9j. FAQ (1457:109910) */
/* 1457:109910 clips: its 2nd accordion column sits at x=1249, fully outside the 1200 frame */
.faq { display: flex; gap: 48px; align-items: flex-start; width: 1200px; height: 647px; overflow: hidden;
       border: 1px solid var(--color-border-old-border-tertiary); }
.faq__main { display: flex; gap: 48px; align-items: flex-start; width: 1200px; height: 645px; overflow: hidden;
             flex: none; border: 1px solid var(--color-border-old-border-tertiary); }
.faq__intro { display: flex; flex-direction: column; align-items: flex-start; justify-content: center;
              gap: var(--spacing-lg); padding: 48px 0 0 48px; flex: none; }
.faq__intro h2 { font-weight: var(--typography-weight-regular); font-size: var(--typography-size-text-heading-medium);
                 line-height: 1.1; letter-spacing: -1.08px; white-space: pre; }
.faq__intro p { width: 486px; color: var(--color-text-color-text-tertiary-inverse); }
.faq__hd { display: flex; flex-direction: column; align-items: flex-start; gap: var(--spacing-sm); flex: none; }
.faq__list { display: flex; flex-direction: column; align-items: flex-start; justify-content: center;
             width: 617px; flex: none; }
.faq__item { display: flex; flex-direction: column; align-items: flex-start; gap: var(--spacing-lg); width: 100%;
             padding: 20px var(--spacing-lg); margin-bottom: -1px; flex: none;
             border-left: 1px solid var(--color-border-old-border-tertiary);
             border-bottom: 1px solid var(--color-border-old-border-tertiary);
             border-top: 1px solid var(--color-border-old-border-tertiary); }
.faq__item:first-child { border-top: 0; }
.faq__item:last-child { margin-bottom: 0; }
.faq__q { display: flex; align-items: center; justify-content: space-between; width: 100%; cursor: pointer; }
.faq__q p { color: var(--color-text-color-text-primary-inverse); white-space: nowrap; }
.faq__item[aria-expanded="true"] .faq__q p { font-weight: var(--pr-typo-font-weight-font-weight-medium); }
.faq__pm { position: relative; width: 16px; height: 16px; flex: none; }
.faq__pm i { position: absolute; left: 2px; top: 7px; width: 12px; height: 2px; border-radius: 1px;
             background: var(--color-icon-icon-secondary-tertiary); }
.faq__pm i.v { transform: rotate(90deg); }
.faq__item[aria-expanded="true"] .faq__pm i.v { display: none; }
.faq__a { width: 568px; color: var(--color-text-color-text-tertiary-inverse); }
.faq__item[aria-expanded="false"] .faq__a { display: none; }
.faq__item:hover { background: var(--u-state-hover-soft); }
.faq__item:focus-within { background: var(--u-state-hover-soft); }
.faq__q:active p { color: var(--color-text-color-text-secondary-inverse); }
.faq__q:focus-visible { outline: 2px solid var(--color-border-border-brand); outline-offset: -2px;
                        border-radius: var(--radius-xxs); }   /* inset — .faq clips */
.faq__q:hover .faq__pm i { background: var(--color-icon-primary-inverse); }
""")
    add(CSS_BAND_FOOTER)
    add(""".nav-toggle { display: none; align-items: center; justify-content: center; width: 20px; height: 20px;
              flex: none; color: var(--color-text-color-text-primary-inverse); cursor: pointer; }
.nav-toggle svg { width: 100%; height: 100%; }
.nav-mobile { display: none; flex-direction: column; width: 100%; padding: 8px 16px 16px;
              background: var(--color-surface-old-surface-dark-primary);
              border-top: 1px solid var(--color-border-old-border-tertiary); }
.nav-mobile__item { padding: 12px 0; font-weight: var(--pr-typo-font-weight-font-weight-medium);
                    font-size: var(--typography-size-text-paragraph-medium); line-height: 1.5;
                    color: var(--color-text-color-text-primary-inverse);
                    border-bottom: 1px solid var(--color-border-old-border-tertiary); }
.nav-mobile__item:last-child { border-bottom: 0; }
.nav-mobile__item:hover { color: var(--pr-color-blue-200); }
.nav-mobile__item:active { color: var(--pr-color-blue-500); }
.nav-toggle:hover { color: var(--color-text-color-text-secondary-inverse); }
.nav-toggle:focus-visible { outline: 2px solid var(--color-border-border-brand); outline-offset: 4px; }

/* ═══ 12. Responsive ══════════════════════════════════════════════════════
   Two designed states exist in Figma: the 1600px desktop frame (1457:84218)
   and the 375px mobile frame (731:86719). Rules below 1600px reflow the fixed
   frame; the <768px block applies the mobile frame's layout + type scale:
     page padding 16 · H1 32/1.2/-3% · section heads 28/1.2/-3% · body 14
     buttons 40px tall, 16/12 padding · everything single column
   Widths between the two designed states are interpolated, not designed.     */

/* ── Fluid: unpin the fixed 1600 frame ───────────────────────────────────── */
@media (max-width: 1599px) {
  .page { min-width: 0; height: auto; overflow-x: hidden; }
  .stack { width: 100%; }
  .page__grid, .band__rule { display: none; }        /* rules only align at 1200 */

  .mid { width: 100%; margin-left: 0; padding: 0 40px; gap: 96px; }
  .navbar { padding: 0; }
  .navbar__inner { width: 100%; max-width: 1200px; padding: 0 40px;
                   border-left: 0; border-right: 0; }
  .navbar__menu { flex-wrap: wrap; justify-content: center; }

  /* release the inline-pinned Figma boxes so text can reflow */
  .sec-head, .sec-head__title, .aiop__title { height: auto !important; }
  .sec-head__title, .aiop__title, .sec-head__body, .sec-head__body p,
  .hero__h1, .hero__sub, .hero__lines, .tst__head h2, .tst__head p, .mcta__p,
  .pricing__note p, .acc__panel p, .deploy__c p, .faq__a, .faq__intro p,
  .fnews__l p, .fcard__in > p { width: 100% !important; max-width: 100% !important; }
  .sec-head__title > .ttl { white-space: normal; }
  .aiop__left { height: auto; }
  .bcard__inner, .bcard--wide .bcard__inner { width: 100% !important; }
  /* release nowrap on anything long enough to overflow a narrow column */
  .acc__t, .acard__t, .bcard__t, .mega__txt b, .setup__t, .plan__name,
  .mcta__h, .deploy__c h2, .faq__q p, .faq__intro h2 { white-space: normal; }
  .acc__btn { flex-wrap: wrap; }
  .setup, .aiop, .bento-sec, .pricing, .features, .mcta, .tst, .addons,
  .deploy, .faq { width: 100%; height: auto; }

  /* hero */
  .hero { width: 100%; height: auto; padding-bottom: 0; }
  .hero__content { position: static; width: 100%; max-width: 1000px; margin: 0 auto;
                   padding: 132px 40px 0; }
  .hero__list { width: 100%; flex-wrap: wrap; height: auto; padding-left: 0; row-gap: 12px; }
  .hero__list li { padding-right: 20px; }
  .hero__stage { position: relative; top: auto; left: 50%; transform: translateX(-50%);
                 margin-top: 48px; height: auto; }
  .hero__bg { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
  .hero__dash { position: relative; left: auto; top: auto; width: min(1200px, 100%);
                height: auto; margin: 72px auto 0; }
  .hero__fade1, .hero__fade2 { top: auto; bottom: 0; height: 40%; }

  /* setup: 4-up grid -> auto-fit.
     Two things have to give when this grid collapses:
     1. BORDERS.  The construct is drawn as border-left+top on the grid plus
        inset right+bottom shadows on each cell — a closed rectangle only while
        the grid keeps its left edge.  Dropping border-left (as this rule used
        to) left every stacked cell with a right hairline and no left one, which
        reads as a stray vertical rule down one side of the column.  Keep it;
        the same fix .plan gets three blocks below.
     2. WIDTH.  .setup__img and .setup__d are pinned to Figma's 252px.  With
        24px of cell padding either side that is a 300px min-content floor, so
        at 375 (a 295px grid) the 1fr track could not shrink and every cell
        overhung its own grid by 5px — which is what pushed the right-hand
        hairline outside the column.  Cap them instead of pinning them. */
  .setup__list { height: auto; }
  .setup__grid { position: static; display: grid; width: 100%;
                 grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
                 grid-template-rows: auto; height: auto; }
  .setup__item { height: auto; min-width: 0; }
  .setup__img, .setup__d { width: 100%; max-width: 252px; }
  .setup__arrow { display: none; }

  /* all-in-one: two columns -> stack */
  .aiop { padding-left: 0; }
  .aiop__row { flex-direction: column; gap: 48px; }
  .aiop__left, .aiop__right { width: 100%; height: auto; }
  .acc__btn, .acc__hair { width: 100%; }
  .acc__media { height: 320px; }

  /* bento */
  .bento { height: auto; }
  .bento__row { flex-wrap: wrap; }
  .bcard { width: 100% !important; height: auto; min-height: 420px; }
  .bcard__body { position: static; width: 100% !important; }
  .bcard__slot { position: relative; left: 0 !important; top: auto; width: 100% !important;
                 height: 260px; margin-top: 16px; }
  .bcard--wide { width: 100%; height: auto; }
  .bcard--wide .bcard__body { position: static; width: 100%; height: auto; }
  .bcard--wide .bcard__slot { position: relative; left: 0; top: auto; width: 100%; height: 260px; }
  .bcard--wide .bcard__inner { width: 100%; }
  .escl { display: none; }

  /* pricing: absolute 3x5 -> flow grid */
  .pricing__head, .slider { position: static; width: 100%; }
  .slider { margin-top: 48px; }
  .slider__track { position: static; width: 100%; }
  .slider__knob { display: none; }
  .plans { position: static; width: 100%; height: auto; margin-top: 48px;
           display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); }
  .plan { position: static !important; width: auto !important; height: auto; min-height: 371px;
          border-left: 1px solid var(--color-border-old-border-tertiary); }
  .plan__cta { width: 100%; }
  .pricing__note { position: static; width: 100%; margin-top: 48px; }
  .pricing__note p { width: 100%; }

  /* features */
  .features__body { height: auto; }
  .ftabs { flex-wrap: wrap; justify-content: center; }
  .ftab { width: auto; flex: 1 1 220px; height: auto; }
  .fgrid, .fbento { width: 100%; }
  .fgrid__row { flex-wrap: wrap; height: auto; }
  .mega { flex: 1 1 320px; height: auto; }
  .fbcard { flex: 1 1 320px; width: auto; height: auto; min-height: 420px; }
  .fbcard__body { position: static; width: 100%; }
  .fbcard__slot { position: relative; left: auto; top: auto; width: 100%; height: 220px; margin-top: 16px; }

  /* migrate CTA */
  .mcta { width: 100%; height: auto; flex-wrap: wrap; gap: 32px; }
  .mcta__spark { display: none; }
  .mcta__left { width: 100%; height: auto; gap: 32px; }
  .mcta__txt, .mcta__p { width: 100%; max-width: none; }
  .mcta__h { white-space: normal; }
  .mcta__art { width: 100%; max-width: 439.403px; height: auto; }

  /* testimonials: absolute columns -> masonry-ish flow */
  .tst { height: auto; }
  .tst__head { position: static; width: 100%; }
  .tst__head h2, .tst__head p { width: 100%; height: auto; }
  .tst__wall { position: static; width: 100%; height: 980px; margin-top: 48px; overflow: hidden; }
  .tst__col { position: static; display: none; width: 100%; height: auto; }
  .tst__col:first-child { display: block; column-count: 2; column-gap: 16px; }
  .tcard { position: static !important; width: 100%; height: auto !important;
           break-inside: avoid; margin-bottom: 16px; }
  .tst__fade-t { top: 0; width: 100%; }
  .tst__fade-b { top: auto; bottom: 0; left: 0; width: 100%; }

  /* addons */
  .addons__row { width: 100%; flex-wrap: wrap; justify-content: center; }
  .acard { flex: 1 1 320px; width: auto; height: auto; min-height: 416px; }
  .acard__slot { width: calc(100% + 48px); }

  /* deploy CTA */
  .deploy { width: 100%; height: auto; padding: 64px 24px; }
  .deploy__c h2 { white-space: normal; text-align: center; font-size: 32px; }
  .deploy__c p { width: 100%; max-width: 436px; }
  .tile, .tile-rot, .deploy__mask { display: none; }

  /* FAQ */
  .faq { width: 100%; height: auto; }
  .faq__main { width: 100%; height: auto; flex-wrap: wrap; gap: 32px; }
  .faq__intro { padding: 32px 0 0 32px; }
  .faq__intro h2 { white-space: normal; }
  .faq__intro p { width: 100%; max-width: 486px; }
  .faq__list { width: 100%; flex: 1 1 480px; }
  .faq__q p { white-space: normal; text-align: left !important; }

  /* band + footer */
  .band { width: 100%; height: auto; padding: 96px 40px; }
  .support { position: static; width: 100%; height: auto; padding: 48px 0; }
  .support__art { display: none; }
  .support__copy { position: static; transform: none; width: 100%; }
  .support__copy h2 { font-size: 32px; }
  .footer { position: static; width: 100%; margin-top: 96px; }
  .fcards { flex-wrap: wrap; }
  .fcard { flex: 1 1 260px; width: auto; height: auto; min-height: 139px; }
  .fbody { height: auto; }
  .fnews { width: 100%; height: auto; flex-wrap: wrap; gap: 32px; }
  .fnews__r { width: 100%; }
  .fcols { width: 100%; height: auto; flex-wrap: wrap; }
  .fcol { flex: 1 1 220px; width: auto; height: auto; }
  .fcol__grp, .fitem { width: 100%; }
  .faddr { width: 100%; height: auto; flex-wrap: wrap; }
  .faddr__l, .faddr__r { width: 100%; height: auto; }
  .fsocial { flex: 1 1 200px; width: auto; }
  .fbar { width: 100%; flex-wrap: wrap; }
  .fbar > div { flex: 1 1 320px; width: auto; }
}

/* ── Tablet ──────────────────────────────────────────────────────────────── */
@media (max-width: 1023px) {
  .mid { padding: 0 24px; gap: 80px; }
  .navbar__inner { padding: 0 24px; }
  .navbar__menu { gap: 4px; }
  .menu-item { padding: 6px 8px; }
  .hero__content { padding: 120px 24px 0; }
  .band { padding: 80px 24px; }
  .aiop__row { gap: 32px; }
  .tst__wall { height: 860px; }
}

/* ── Mobile: Figma 731:86719 (375) ───────────────────────────────────────── */
@media (max-width: 767px) {
  /* page padding 16 (navbar inner 343 in a 375 frame) */
  .mid { padding: 0 16px; gap: 64px; }
  .hero__content { padding: 104px 16px 0; gap: var(--spacing-xxl); }
  .band { padding: 64px 16px; }

  /* Headings.  The explicit <br> in every section head were authored at the
     1600 frame's wrap points (web Inter measures ~2px wider than Figma's, so
     the breaks are pinned rather than left to the browser).  Those wrap points
     have no authority in a 343px column: measured at 375 they cost an extra
     line on four heads and stranded a 24px orphan on the Setup head.  Drop
     them here and let the browser wrap, with text-wrap:balance evening out the
     rag — that takes the worst orphan on the page from 24px to 108px and the
     pricing head from six lines to four.  Both are no-ops above 767, so the
     desktop frame is untouched.  (One trade: "Complete Cloud Hosting Solution
     With Powerful Features" gains a line. Logged in STATES.md.) */
  .sec-head__title br, .aiop__title br, .mcta__h br, .faq__intro h2 br,
  .deploy__c h2 br, .tst__head h2 br, .support__copy h2 br { display: none; }
  .sec-head__title, .aiop__title, .mcta__h, .faq__intro h2,
  .deploy__c h2, .tst__head h2, .support__copy h2 { text-wrap: balance; }

  /* type scale */
  .hero__h1, .hero__l2 { font-size: 32px; line-height: 1.2; letter-spacing: -0.96px; }
  .hero__h1 { width: 100%; }
  .hero__lines { width: 100%; }
  .hero__l2 { flex-wrap: wrap; justify-content: center; gap: var(--spacing-xs); }
  /* A transform paints small but still lays out at full size, so the badge kept
     a 51.151px box inside a 38.4px line and pushed the wrapped "WordPress" a
     whole extra row down.  The negative margin reclaims exactly what the scale
     removed — (51.151 - 51.151 x .68) / 2 = 8.184 — and it has to be on BOTH
     axes; only the horizontal pair was here before, which is why the gap showed
     up vertically. */
  .wp-badge { transform: scale(.68); transform-origin: center; margin: -8.184px; }
  .hero__sub { width: 100%; }
  .t-plain, .t-serif { font-size: 28px; line-height: 1.2; letter-spacing: -0.84px; }
  .sec-head__title, .aiop__title { width: 100% !important; height: auto !important; }
  .sec-head__title > .ttl { white-space: normal; }
  .sec-head__body p, .sec-head__body { width: 100% !important; max-width: none; }
  .aiop__title .t-serif { font-size: 28px; line-height: 1.2; }
  .tst__head h2, .tst__head h2 .t-serif { font-size: 28px; line-height: 1.2; letter-spacing: -0.84px; }
  .deploy__c h2, .support__copy h2, .faq__intro h2, .mcta__h { font-size: 28px; line-height: 1.2;
                                                               letter-spacing: -0.84px; }

  /* buttons: 40px tall, 16/12 padding (Figma 731:86758) */
  .btn { height: 40px; padding: 12px 16px; }
  .hero__cta { gap: var(--spacing-md); flex-wrap: wrap; }

  /* Navbar: the bar itself is Figma 731:86722 and lives in common.CSS_NAVBAR
     so both pages share it.  Only this page's disclosure panel is here. */
  .navbar__menu { display: none; }
  .nav-toggle { display: flex; }
  .navbar[data-open="true"] .nav-mobile { display: flex; }

  /* single column everywhere */
  .setup__grid { grid-template-columns: 1fr; }
  .plans { grid-template-columns: 1fr; }
  .addons__row, .fgrid__row, .fbento, .bento__row { flex-direction: column; }
  .acard, .fbcard, .mega { flex: 1 1 auto; width: 100%; }
  .ftab { flex: 1 1 100%; }
  .tst__col:first-child { column-count: 1; }
  .tst__wall { height: 720px; }
  .fcol, .fcard, .fsocial, .fbar > div { flex: 1 1 100%; }
  .faq__intro { padding: 24px 0 0 24px; }
  .mcta { padding: 32px 24px; }
  .deploy { padding: 48px 16px; }
  .slider__ticks { padding: 0; font-size: 12px; }
  .slider__ticks span { font-size: 12px; }

  /* hero media */
  .hero__stage { margin-top: 32px; }
  .hero__dash { margin-top: 32px; }
  .acc__media { height: 220px; }
}
""")
    add(CSS_NAVBAR_MOBILE)     # last word on .navbar__inner — see common.py
    add(body_open("1a1464bbd303453ea1e7ff9f44aa609d3a9a7aab.svg"))

    # ── Hero + navbar ───────────────────────────────────────────────────────
    NAV_HTML, STAGE_HTML = navbar_html(), []
    # Mobile menu affordance (Figma 731:86728). Injected here rather than in
    # common.navbar_html() so the sibling page that shares that helper is untouched.
    _close = NAV_HTML.index('  </div></header>')
    NAV_HTML[_close:_close + 1] = [
        '    <button class="nav-toggle" type="button" aria-label="Open menu"'
        ' aria-expanded="false" aria-controls="nav-mobile">%s</button>'
        % svg("7fc8a5ced7c7b03177c2cb2bcfb74dead9114d06.svg"),
        '  </div>',
        '  <nav class="nav-mobile" id="nav-mobile" hidden>',
    ] + ['    <a class="nav-mobile__item"%s>%s</a>' % (link_attrs(lbl), lbl)
         for lbl, _a, _k in NAV] + [
        '  </nav></header>']
    stg = STAGE_HTML.append

    add('<section class="hero" id="top" data-node="1457:87251">')

    add('  <div class="hero__content" data-node="1457:87252">')
    add('    <div class="hero__badge"><span>Hosting for WordPress</span></div>')
    add('    <div class="hero__headline"><div class="hero__lines">')
    add('      <h1 class="hero__h1">High Performance Managed  </h1>')
    add('      <div class="hero__l2"><span class="a">Hosting For</span>')
    add('        <span class="wp-badge"><span class="wp-badge__glow"><i></i></span>'
        '<span class="wp-badge__tile"><i>%s</i></span></span>' % svg("29da9a5335d26a4526342df57d8021698debad59.svg"))
    add('        <span class="b">WordPress</span></div>')
    add('    </div>')
    add('    <p class="hero__sub text-paragraph-medium">Deploy WordPress, WooCommerce, Laravel, Node.js, n8n, AI tools, '
        'and more from one platform. Launch on your own cloud provider or fully managed xCloud servers in minutes.</p></div>')
    add('    <div class="hero__cta">%s</div>' % btn_primary("Get started for free"))
    add('    <ul class="hero__list">')
    for label, w, tw in HERO_LIST:
        add('      <li><span class="li" style="width:%dpx"><span class="li__ico">%s</span>'
            '<span class="li__txt" style="width:%dpx"><span>%s</span></span></span></li>'
            % (w, svg("d973732393dff68500860918ca56c8f172142dd1.svg"), tw, label))
    add('    </ul>')
    add('  </div>')
    add('  <div class="hero__stage" data-node="1457:87309">')
    add('    <img class="hero__bg cover" src="%s" alt="">' % data_uri("hero-bg.jpg"))
    add('    <canvas class="hero__glyphs" aria-hidden="true"></canvas>')
    add('    <img class="hero__dash" src="%s" alt="xCloud site dashboard" width="1200" height="638">'
        % data_uri("hero-dashboard.jpg"))
    add('    <div class="hero__fade1"></div><div class="hero__fade2"></div>')
    add('  </div>')
    add('</section>')

    # ── Mid column ──────────────────────────────────────────────────────────
    add('<main class="mid" id="main" tabindex="-1">')

    # 1. SETUP PROCESS
    add('<section class="setup" data-node="1457:92834">')
    add(section_head("SETUP PROCESS", "Simple Steps To Deploy Your<br>WordPress Website ", "in Minutes",
                     "Deploy your WordPress website in no time with our fully managed hosting for WordPress "
                     "that simplifies every deployment step.", 548, sec_h=181, title_h=86))
    add('  <div class="setup__list"><ol class="setup__grid">')
    for fn, title, desc in SETUP:
        add('    <li class="setup__item"><span class="setup__img">%s</span>'
            '<h3 class="setup__t">%s</h3><p class="setup__d">%s</p></li>' % (img(fn), title, desc))
    for x in (229.75, 529.5, 829.25):
        f = "9470694f019618bca94fa954a769e63261657b32.png" if x != 529.5 else "f854104d30bd445e3633eec43d90b732aec9bc6b.png"
        add('    <li class="setup__arrow" style="left:%spx" aria-hidden="true">%s</li>' % (x, img(f)))
    add('  </ol></div>')
    add('</section>')

    # 2. All in One Platform
    add('<section class="aiop" data-node="1457:92867"><div class="aiop__row">')
    add('  <div class="aiop__left">')
    add('    <p class="aiop__eyebrow">All in One Platform</p>')
    add('    <h2 class="aiop__title"><span class="t-plain">Smart Hosting Solution</span>'
        '<span class="t-serif" style="font-size:40px;line-height:44px"> </span>'
        '<span class="t-serif">for WordPress</span></h2>')
    add('    <p class="aiop__body">Everything is built to help you launch your website quickly, keep it safe '
        'around the clock, and grow your WordPress site with confidence.</p>')
    add('  </div>')
    add('  <div class="aiop__right">')
    for i, (no, title, body) in enumerate(ACCORDION):
        last = (i == len(ACCORDION) - 1)
        open_ = last                      # 06 is the row Figma shows expanded
        pid = 'acc-panel-%d' % (i + 1)
        add('    <div class="acc%s" aria-expanded="%s">' % (" acc--last" if last else "", "true" if open_ else "false"))
        bid = 'acc-btn-%d' % (i + 1)
        add('      <button class="acc__btn" type="button" id="%s" aria-expanded="%s" aria-controls="%s">'
            '<span class="acc__no">%s</span><span class="acc__t">%s</span>'
            '<span class="acc__dot" aria-hidden="true"></span></button>'
            % (bid, "true" if open_ else "false", pid, no, title))
        add('      <div class="acc__panel" id="%s" role="region" aria-labelledby="%s">'
            '<div class="pw"><p>%s</p></div>'
            '<div class="acc__media"><span>Placeholder</span></div></div>' % (pid, bid, body))
        add('      <span class="acc__hair" aria-hidden="true"></span>')
        add('    </div>')
    add('  </div></div></section>')

    # 3. Bento
    add('<section class="bento-sec" data-node="1457:98751">')
    add(section_head("SETUP PROCESS", "Simplified Hassle Free Hosting<br>", "WordPress Websites",
                     "Deploy your WordPress website in no time with our fully managed hosting for WordPress "
                     "that simplifies every deployment step.", 494, sec_h=185, title_h=90))
    add('  <div class="bento">')
    # svg() uniquifies internal ids per call, so the divider has to be built
    # inside the loop — hoisting it shipped one clipPath id six times and every
    # copy resolved to the first one.
    LINE = "0ff86be4157e802516677c2cba0f9c829fc58446.svg"
    for row in BENTO:
        add('    <div class="bento__row">')
        for w, title, desc, inner_w in row:
            slot_left = 0 if w == 691 or w == 600 else -2
            slot_w = w if w != 509 else 511
            add('      <article class="bcard" style="width:%dpx">' % w)
            add('        <div class="bcard__body" style="width:%.3fpx">'
                '<div class="bcard__inner"%s>'
                '<p class="bcard__t text-heading-xxsmall">%s</p>'
                '<p class="bcard__d text-paragraph-medium">%s</p></div></div>'
                % (w + 0.065 if w == 691 else (w + 0.042 if w == 509 else w),
                   ' style="width:%dpx"' % inner_w if inner_w else "", title, desc))
            add('        <div class="bcard__slot" style="left:%dpx;width:%dpx">'
                '<span class="line"><span>%s</span></span><span class="ph"></span></div>'
                % (slot_left, slot_w, svg(LINE)))
            add('      </article>')
        add('    </div>')
    add('    <article class="bcard bcard--wide"><div class="bcard__body"><div class="bcard__inner"><div>'
        '<p class="bcard__t text-heading-xxsmall">Updates Manager For Effortless WordPress Sites Management</p>'
        '<p class="bcard__d text-paragraph-medium">Easily activate, update, or roll back plugins and themes. '
        'You can also update them in bulk with a single click, simplifying the process and keeping your site '
        'always up to date.</p></div></div></div>')
    add('      <div class="bcard__slot"><span class="ph"></span>'
        '<div class="escl"><div class="escl__row"><div class="escl__main">'
        '<span class="escl__ico">%s</span>'
        '<span class="escl__txt"><b>Docker + Nginx</b><span>Linux, OpenLiteSpeed Web Server, MySQL, PHP Stack</span></span>'
        '</div><span class="escl__radio"><i></i></span></div></div></div>'
        % svg("9139e15141b85db516fad86e85f436e1b7717b7b.svg"))
    add('    </article>')
    add('  </div></section>')

    # 4. Pricing
    add('<section class="pricing" id="pricing" data-node="1457:102026">')
    add('  <div class="pricing__head">%s</div>' % section_head(
        "PRICING", "Better Performance at Affordable Pricing<br>Plans ", "for WordPress Websites",
        "Blog, website, or online store, we&rsquo;ve got a plan that fits perfectly. Flexible, simplified "
        "solutions for your web presence and commerce needs", 494, head_w=676, sec_h=181, title_h=86))
    # Figma paints one state of this control: knob at 547px, "16 GB" emphasised.
    # That is step index 4 of 9, so it is the authored default here too, and
    # SCRIPT restores exactly 547px whenever the visitor returns to it.
    add('  <div class="slider" data-step="4">')
    add('    <div class="slider__track"><div class="slider__bar"></div><div class="slider__ticks">')
    for i, step in enumerate(RAM_STEPS):
        add('      <span class="%s" data-step="%d">%s</span>' % ("on" if i == 4 else "", i, step))
    add('    </div></div>')
    add('    <div class="slider__knob" role="slider" tabindex="0" aria-label="Server RAM"'
        ' aria-valuemin="0" aria-valuemax="%d" aria-valuenow="4" aria-valuetext="%s"'
        ' aria-controls="plans">%s</div>'
        % (len(RAM_STEPS) - 1, RAM_STEPS[4], svg("27f954997207d634bf54d0318b96e98c4e962bd1.svg")))
    add('  </div>')
    add('  <div class="plans" id="plans">')
    check = "fc7710fa1d65fb1ace22181c9a92a19002d54594.svg"
    arrow = "34af376647211e8270c9150f61ee4b149966e916.svg"
    for i, (name, badge, price, feats) in enumerate(PRICING):
        col, row = i % 3, i // 3
        x = [0, 400.328, 800.664][col]
        y = row * 371.68
        add('    <article class="plan%s" style="left:%.3fpx;top:%.2fpx" data-ram="%s">'
            % (" plan--first" if col == 0 else "", x, y, feats[0].split(" GB")[0].strip() or "16"))
        add('      <header class="plan__head"><h3 class="plan__name">%s</h3>%s</header>'
            % (name, '<span class="plan__badge">Premium</span>' if badge else ""))
        add('      <div class="plan__price"><p class="plan__amount">%s</p>'
            '<p class="plan__per">per month</p></div>' % price)
        add('      <ul class="plan__feats">')
        for f in feats:
            add('        <li><span class="ic">%s</span><span>%s</span></li>' % (svg(check), f))
        add('      </ul>')
        add('      <div class="plan__foot"><a class="plan__cta"%s aria-label="Get started with %s">'
            '<span>Get started</span>%s</a></div>'
            % (link_attrs("Get started"), name, svg(arrow)))
        add('    </article>')
    add('  </div>')
    add('  <div class="pricing__note"><p class="text-paragraph-medium">Premium servers are powered by High-Frequency '
        '3GHz+ Intel Xeon CPUs, lightning-fast memory, and NVMe storage, delivering unmatched speed and '
        'performance.</p></div>')
    add('</section>')

    # 5. Features
    add('<section class="features" id="features" data-node="1457:106001">')
    add(section_head("XCLOUD FEATURES", "Complete Cloud Hosting Solution With<br>", "Powerful Features",
                     "Blog, website, or online store, we&rsquo;ve got a plan that fits perfectly. Flexible, simplified "
                     "solutions for your web presence and commerce needs", 494, head_w=676, sec_h=185, title_h=90))
    add('  <div class="features__body">')
    add('    <div class="ftabs" role="tablist" aria-label="Feature categories">')
    for i, (fn, label, on) in enumerate(FEATURE_TABS):
        if fn:
            icon = '<span class="icon">%s</span>' % svg(fn)
        else:
            icon = ('<span class="icon" style="overflow:hidden">'
                    '<span style="position:absolute;left:50%%;transform:translateX(-50%%);top:3.13px;'
                    'width:9.65px;height:11.537px">%s</span>'
                    '<span style="position:absolute;left:calc(50%% - 1.83px);top:14.62px;width:3.655px;height:1.5px">%s</span>'
                    '<span style="position:absolute;left:16.08px;top:14.36px;width:5.011px;height:4.836px;'
                    'transform:scaleY(-1) rotate(180deg)">%s</span>'
                    '<span style="position:absolute;left:2.91px;top:14.36px;width:5.017px;height:4.836px">%s</span>'
                    '<span style="position:absolute;left:10.5px;top:17.89px;width:2.982px;height:2.982px">%s</span>'
                    '</span>') % (svg("e95f64defc0c4536e4a2ad7e007ecd5f414ad73c.svg"),
                                  svg("fbef052479bfaa52c94223009112594f472d2d48.svg"),
                                  svg("853e54f1ba03f92c28b5a099ca27eaac9bb12f2d.svg"),
                                  svg("0cc65741d4753134f4249d602b125855c8afa764.svg"),
                                  svg("2e1459d4c0a934c5f529db2de8846a595caecdb9.svg"))
        # Roving tabindex: only the selected tab is in the tab order, and the
        # arrow keys move between them (SCRIPT).  DESIGN GAP: Figma ships one
        # panel for all four tabs, so every tab points at the same tabpanel and
        # aria-labelledby is retargeted on switch.  See STATES.md.
        add('      <button class="ftab%s" id="ftab-%d" role="tab" type="button"'
            ' aria-selected="%s" tabindex="%s" aria-controls="ftabpanel">%s<span>%s</span></button>'
            % (" ftab--on" if on else "", i, "true" if on else "false",
               "0" if on else "-1", icon, label))
    add('    </div>')
    add('    <div class="fgrid" id="ftabpanel" role="tabpanel" aria-labelledby="ftab-%d" tabindex="0">'
        % next(i for i, (_fn, _l, on) in enumerate(FEATURE_TABS) if on))
    add('      <div class="fgrid__row">')
    for title, desc in MEGA:
        add('      <article class="mega"><span class="mega__ico">%s</span><div class="mega__txt">'
            '<b class="text-heading-xxsmall-emp">%s</b><p class="text-paragraph-medium">%s</p></div></article>'
            % (svg("1266d5c886d6c3915a498b54cf9c2f5779366996.svg"), title, desc))
    add('    </div><div class="fbento">')
    for title, desc in FEATURE_BENTO:
        add('      <article class="fbcard"><div class="fbcard__body"><div class="bcard__inner">'
            '<p class="bcard__t text-heading-xxsmall">%s</p>'
            '<p class="bcard__d text-paragraph-medium">%s</p></div></div>'
            '<div class="fbcard__slot"><span class="ph"></span></div></article>' % (title, desc))
    add('    </div></div>')
    add('  </div>')
    add('  %s' % btn_primary("Explore More", cls="features__cta"))
    add('</section>')

    # 6. Migrate CTA
    add('<section class="mcta" id="migrate" data-node="1457:107441">')
    add('  <span class="mcta__spark">%s</span>' % img("7c924d900bf3e3c4e3c8f91b48bc45d54b6d8da9.png", "cover"))
    add('  <div class="mcta__left"><div class="mcta__txt">')
    add('    <h2 class="mcta__h">Want To Experience<br>Next Gen Hosting With Us?</h2>')
    add('    <p class="mcta__p text-paragraph-medium">Migrate now and let our experts handle your site migration with '
        'zero hassle. Enjoy a smooth, stress-free transition to xCloud high-performance hosting &ndash; so you can '
        'get back to building, not troubleshooting.</p></div>')
    add('    <a class="mcta__link"%s><span>Migrate your site now</span>'
        '<span class="icon" aria-hidden="true">%s</span></a>'
        % (link_attrs("Migrate your site now"), svg("5c30cf5c856782afdec744c9598e38881738741c.svg")))
    add('  </div>')
    add('  <div class="mcta__art">%s</div>' % img("aa10f10ec1b3ae912b054e7f272c0c37633d8d1f.png", "cover"))
    add('</section>')
    P.extend(_with_id(testimonials_html("1457:107728"), "testimonials"))


    # 8. Addons
    add('<section class="addons" id="addons" data-node="1457:109405">')
    add(section_head("HOSTING ADDONS", "Power Up Your Hosting Experience<br>with ", "Premium Addons",
                     "Blog, website, or online store, we&rsquo;ve got a plan that fits perfectly. Flexible, simplified "
                     "solutions for your web presence and commerce needs", 494, head_w=560,
                     sec_h=176, title_h=81, spacer=False, serif_lh="1.1"))
    add('  <div class="addons__row">')
    for title, desc, trail in ADDONS:
        add('    <article class="acard" data-node="1466:164450">')
        add('      <div class="acard__slot"><span class="acard__ph">%s</span><i></i></div>'
            % img("addon-card.jpg"))
        add('      <div class="acard__body">')
        add('        <div class="acard__text">')
        add('          <p class="acard__t text-heading-xsmall-emp">%s</p>' % title)
        add('          <p class="acard__d text-paragraph-medium">%s%s</p>' % (desc, '<br>&#8203;' if trail else ''))
        add('        </div>')
        add('        <a class="acard__btn"%s aria-label="%s &mdash; starts from $10/mo">'
            '<span class="text-paragraph-medium-emp">Starts from $10/mo</span>'
            '<span class="icon" aria-hidden="true">%s</span></a>'
            % (link_attrs(title), title, svg("2753fbceaebd762bb79d180f5d4ffab789143861.svg")))
        add('      </div>')
        add('    </article>')
    add('  </div></section>')

    # 9. Deploy CTA
    add('<section class="deploy" data-node="1457:109793">')
    add('  <span class="deploy__mask" aria-hidden="true"><span>%s</span></span>'
        % svg("cf7a54ed040508e68b9259092d9a38aaa52275fa.svg"))
    add('  <div class="deploy__c"><div class="deploy__txt">'
        '<h2>Ready to Deploy Your AI Assistant?</h2>'
        '<p class="text-paragraph-medium">Join thousands of happy users who trust xCloud for fast, secure, '
        'and reliable hosting for WordPress websites every day.</p></div>')
    add('    %s</div>' % btn_primary("Get Started for Free"))
    add('  <span class="tile" style="left:80.59px;top:64.09px">%s</span>'
        % svg("8f77b45abe87719e315ad5ef5c5d512d96c84a03.svg"))
    add('  <span class="tile" style="left:1073.2px;top:68.1px">%s</span>'
        % svg("2ab7d9607e04e7f0a6d6b95ad6cc2660eaaa31f8.svg"))
    add('  <span class="tile-rot" style="left:132.4px;top:170.9px"><span class="tile" '
        'style="position:relative;left:auto;top:auto;transform:rotate(-9deg)">%s</span></span>'
        % svg("7438ceae9775c1813015db08d89d4c411b2ab42b.svg"))
    add('  <span class="tile-rot" style="left:1017px;top:174.91px"><span class="tile" '
        'style="position:relative;left:auto;top:auto;transform:rotate(9deg)">%s</span></span>'
        % svg("f098bb69ac47f7aaae212e32ee3472904b69030d.svg"))
    add('  <span class="deploy__glow" aria-hidden="true"><span>%s</span></span>'
        % svg("e7435b95388fe0f726b871d324770da27f831661.svg"))
    add('</section>')

    # 10. FAQ
    faq_seq = [0]

    def faq_list(items, node):
        """One FAQ column.

        DESIGN GAP: Figma writes an answer for exactly one row per column and
        leaves the other seven or eight empty.  A row with no answer would be a
        control that expands into nothing, so it ships `aria-disabled` and is
        inert rather than pretending to work — and every one of them is listed
        in STATES.md so the copy can be filled in.
        """
        o = ['<div class="faq__list" data-node="%s">' % node]
        for q, a, align in items:
            faq_seq[0] += 1
            n = faq_seq[0]
            bid, pid = 'faq-q-%d' % n, 'faq-a-%d' % n
            o.append('  <div class="faq__item" aria-expanded="%s">' % ("true" if a else "false"))
            o.append('    <button class="faq__q" type="button" id="%s"%s>'
                     '<p class="text-paragraph-medium" style="text-align:%s">%s</p>'
                     '<span class="faq__pm" aria-hidden="true"><i></i><i class="v"></i></span></button>'
                     % (bid,
                        (' aria-expanded="true" aria-controls="%s"' % pid) if a
                        else ' aria-disabled="true"',
                        align, q))
            if a:
                o.append('    <p class="faq__a text-paragraph-medium" id="%s" role="region" '
                         'aria-labelledby="%s">%s</p>' % (pid, bid, a))
            o.append('  </div>')
        o.append('</div>')
        return "\n".join(o)

    add('<section class="faq" id="faq" data-node="1457:109910">')
    add('  <div class="faq__main"><div class="faq__intro"><div class="faq__hd">'
        '<h2>Frequently Asked  Questions</h2>'
        '<p class="text-paragraph-medium">Feel free to contact us with any questions or concerns you may have</p>'
        '</div>%s</div>' % btn_primary("Talk To Us"))
    add(faq_list(FAQ_A, "1457:109917"))
    add('  </div>')
    add(faq_list(FAQ_B, "1457:109954"))
    add('</section>')

    add('</main>')  # /.mid

    P.extend(_with_id(band_footer_html(), "support"))


    add('  </div>\n</div>')

    # ── Behaviour (accordion + FAQ + tabs) ─────────────────────────────────

    add("""<script>
/* ── Glyph Matrix ────────────────────────────────────────────────────────
   Vanilla port of magicui.design/docs/components/glyph-matrix
   (registry source: magicui.design/r/glyph-matrix.json).
   Logic is 1:1 with the React original — DPR scaling, ResizeObserver,
   0.05+rand*0.35 seed alphas, 0.05+rand*0.45 mutation alphas,
   1-(y/rows)*fadeBottom falloff, and the 1x1 probe canvas used to resolve
   any CSS colour string. Only `color` differs from the library default:
   it reads --u-glyph-color (#868FA0) instead of the hard-coded #6B7280. That
   value has no Figma variable, so it is declared in the untokenized group. */
(function () {
  var canvas = document.querySelector('.hero__glyphs');
  if (!canvas) return;
  var ctx = canvas.getContext('2d');
  if (!ctx) return;

  var glyphs       = "01·•+*/\\<>=";
  var cellSize     = 14;     // = --typography-size-text-paragraph-medium
  var mutationRate = 0.04;
  var interval     = 90;
  var fadeBottom   = 0.6;
  var color = getComputedStyle(document.documentElement)
                .getPropertyValue('--u-glyph-color').trim() || '#6B7280';

  /* Resolve the CSS colour to RGBA exactly as the original does. Seeding with
     the default first means an invalid value falls back rather than going black. */
  var rgba = { r: 107, g: 114, b: 128, a: 1 };
  (function () {
    var probe = document.createElement('canvas');
    probe.width = 1; probe.height = 1;
    var pctx = probe.getContext('2d');
    if (!pctx) return;
    pctx.fillStyle = '#6B7280';
    pctx.fillStyle = color;
    pctx.fillRect(0, 0, 1, 1);
    var d = pctx.getImageData(0, 0, 1, 1).data;
    rgba = { r: d[0], g: d[1], b: d[2], a: d[3] / 255 };
  }());

  var cols = 0, rows = 0, cells = [], alphas = [], raf = 0, last = 0;

  function resize() {
    var dpr = window.devicePixelRatio || 1;
    var w = canvas.clientWidth, h = canvas.clientHeight;
    canvas.width  = w * dpr;
    canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    cols = Math.ceil(w / cellSize);
    rows = Math.ceil(h / cellSize);
    var total = cols * rows, i;
    cells = new Array(total); alphas = new Array(total);
    for (i = 0; i < total; i++) {
      cells[i]  = glyphs[Math.floor(Math.random() * glyphs.length)];
      alphas[i] = 0.05 + Math.random() * 0.35;
    }
  }

  function draw() {
    var w = canvas.clientWidth, h = canvas.clientHeight;
    ctx.clearRect(0, 0, w, h);
    ctx.font = (cellSize - 2) + 'px ui-monospace, SFMono-Regular, Menlo, monospace';
    ctx.textBaseline = 'top';
    for (var y = 0; y < rows; y++) {
      var fade = fadeBottom > 0 ? 1 - (y / rows) * fadeBottom : 1;
      for (var x = 0; x < cols; x++) {
        var i = y * cols + x;
        var a = alphas[i] * fade * rgba.a;
        ctx.fillStyle = 'rgba(' + rgba.r + ', ' + rgba.g + ', ' + rgba.b + ', ' + a + ')';
        ctx.fillText(cells[i], x * cellSize, y * cellSize);
      }
    }
  }

  function tick(t) {
    if (t - last >= interval) {
      last = t;
      var total = cols * rows;
      var mutations = Math.max(1, Math.floor(total * mutationRate));
      for (var n = 0; n < mutations; n++) {
        var i = Math.floor(Math.random() * total);
        cells[i]  = glyphs[Math.floor(Math.random() * glyphs.length)];
        alphas[i] = 0.05 + Math.random() * 0.45;
      }
      draw();
    }
    raf = requestAnimationFrame(tick);
  }

  resize();
  draw();
  /* Added over the original: hold a single static frame when the visitor asks
     for reduced motion. Remove this guard for strictly library-faithful behaviour. */
  if (!window.matchMedia || !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    raf = requestAnimationFrame(tick);
  }

  if (window.ResizeObserver) {
    new ResizeObserver(function () { resize(); draw(); }).observe(canvas);
  }
}());
</script>""")

    # ── Behaviour ───────────────────────────────────────────────────────────
    # Vanilla JS, no libraries.  Only interactions that cannot exist in CSS live
    # here; everything that is purely a paint (hover, active, focus ring) is in
    # the stylesheet.  SCRIPT_SHARED carries the chrome both pages have —
    # pending links, in-page scrolling, scroll spy, Escape-to-close, the
    # newsletter form — and the blocks below are this page's own controls.
    add("""<script>
(function () {
%s

  // ── "All in One Platform" accordion (1457:92876) ─────────────────────────
  // One panel open at a time.  aria-expanded lives on both the row (which the
  // stylesheet keys off) and the button (which assistive tech reads).
  var accs = document.querySelectorAll('.aiop__right .acc');
  accs.forEach(function (acc) {
    var btn = acc.querySelector('.acc__btn');
    btn.addEventListener('click', function () {
      var open = acc.getAttribute('aria-expanded') === 'true';
      accs.forEach(function (a) {
        a.setAttribute('aria-expanded', 'false');
        a.querySelector('.acc__btn').setAttribute('aria-expanded', 'false');
      });
      acc.setAttribute('aria-expanded', open ? 'false' : 'true');
      btn.setAttribute('aria-expanded', open ? 'false' : 'true');
    });
  });

  // ── FAQ (1457:109917 / 1457:109954) ──────────────────────────────────────
  // Rows Figma left without an answer are aria-disabled and inert, rather than
  // expanding into an empty box.  The rest toggle independently.
  document.querySelectorAll('.faq__q').forEach(function (btn) {
    if (btn.getAttribute('aria-disabled') === 'true') {
      btn.addEventListener('click', function (e) { e.preventDefault(); });
      return;
    }
    btn.addEventListener('click', function () {
      var it = btn.parentElement;
      var next = it.getAttribute('aria-expanded') === 'true' ? 'false' : 'true';
      it.setAttribute('aria-expanded', next);
      btn.setAttribute('aria-expanded', next);
    });
  });

  // ── Mobile nav toggle (Figma 731:86728) ──────────────────────────────────
  var navBtn = document.querySelector('.nav-toggle');
  if (navBtn) {
    var bar = navBtn.closest('.navbar'), panel = document.getElementById('nav-mobile');
    navBtn.addEventListener('click', function () {
      var open = bar.getAttribute('data-open') === 'true';
      bar.setAttribute('data-open', open ? 'false' : 'true');
      navBtn.setAttribute('aria-expanded', open ? 'false' : 'true');
      navBtn.setAttribute('aria-label', open ? 'Open menu' : 'Close menu');
      if (open) { panel.setAttribute('hidden', ''); } else { panel.removeAttribute('hidden'); }
    });
    // Choosing a destination closes the panel.
    panel.addEventListener('click', function (e) {
      if (e.target.closest('a') && bar.getAttribute('data-open') === 'true') navBtn.click();
    });
  }

  // ── Feature tabs (1457:105244) ───────────────────────────────────────────
  // Full tablist keyboard model: arrows move and select, Home/End jump to the
  // ends, and a roving tabindex keeps exactly one stop in the tab order.
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.ftab'));
  var tabPanel = document.getElementById('ftabpanel');
  function selectTab(tab, focus) {
    tabs.forEach(function (t) {
      var on = t === tab;
      t.classList.toggle('ftab--on', on);
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      t.setAttribute('tabindex', on ? '0' : '-1');
    });
    if (tabPanel) tabPanel.setAttribute('aria-labelledby', tab.id);
    if (focus) tab.focus();
  }
  tabs.forEach(function (tab, idx) {
    tab.addEventListener('click', function () { selectTab(tab, false); });
    tab.addEventListener('keydown', function (e) {
      var to = null;
      if (e.key === 'ArrowRight' || e.key === 'ArrowDown') to = tabs[(idx + 1) %% tabs.length];
      else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') to = tabs[(idx - 1 + tabs.length) %% tabs.length];
      else if (e.key === 'Home') to = tabs[0];
      else if (e.key === 'End') to = tabs[tabs.length - 1];
      if (!to) return;
      e.preventDefault();
      selectTab(to, true);
    });
  });

  // ── RAM slider (1466:163809) ─────────────────────────────────────────────
  // An ARIA slider whose thumb is the focusable element: a pointer anywhere on
  // the 1152x88 box snaps to the nearest step, arrows/Home/End/PageUp step by
  // keyboard.  Figma pins the knob at 547px for step 4, so that authored value
  // is stored and restored exactly — the default render is identical to the
  // design and only interaction moves the knob.  Every other step is measured
  // from its own tick label and shifted by the same delta, so the spacing stays
  // the one the design produced (the nine labels are not evenly spaced —
  // justify-content: space-between distributes them by label width).
  var slider = document.querySelector('.slider');
  if (slider) {
    var knob  = slider.querySelector('.slider__knob');
    var ticks = Array.prototype.slice.call(slider.querySelectorAll('.slider__ticks span'));
    var plans = Array.prototype.slice.call(document.querySelectorAll('.plan'));
    var FIGMA_LEFT = parseFloat(getComputedStyle(knob).left) || 547;  // 547px, from the stylesheet
    var HOME = 4;                                                     // the step Figma paints
    var offsets = null;

    function measure() {
      var base = slider.getBoundingClientRect();
      var centres = ticks.map(function (t) {
        var r = t.getBoundingClientRect();
        return r.left - base.left + r.width / 2;
      });
      var delta = (FIGMA_LEFT + knob.offsetWidth / 2) - centres[HOME];
      offsets = centres.map(function (c) { return c + delta - knob.offsetWidth / 2; });
    }

    function setStep(i, interactive) {
      i = Math.max(0, Math.min(ticks.length - 1, i));
      slider.setAttribute('data-step', i);
      ticks.forEach(function (t, n) { t.classList.toggle('on', n === i); });
      knob.setAttribute('aria-valuenow', i);
      knob.setAttribute('aria-valuetext', ticks[i].textContent.trim());
      if (!interactive) return;          // load: leave the design's own paint alone
      if (!offsets) measure();
      knob.style.left = (i === HOME ? FIGMA_LEFT : offsets[i]) + 'px';
      // INFERRED — Figma does not say what the slider does to the plan grid.
      // Removing a card would break the grid's pinned Figma coordinates, so the
      // matching plans are marked instead.  This runs only once the visitor
      // touches the control, so the page's first paint is still exactly the
      // design.  Delete this block (and the .plan[data-ram-match] rules) to
      // make the slider purely decorative.
      var want = ticks[i].textContent.trim().replace(' GB', '');
      plans.forEach(function (p) {
        p.setAttribute('data-ram-match', p.getAttribute('data-ram') === want ? 'true' : 'false');
      });
    }

    function stepFromPointer(clientX) {
      if (!offsets) measure();
      var base = slider.getBoundingClientRect();
      var x = clientX - base.left, best = 0, bestD = Infinity;
      offsets.forEach(function (o, n) {
        var d = Math.abs(x - (o + knob.offsetWidth / 2));
        if (d < bestD) { bestD = d; best = n; }
      });
      return best;
    }

    slider.addEventListener('pointerdown', function (e) {
      slider.setAttribute('data-dragging', 'true');
      setStep(stepFromPointer(e.clientX), true);
      knob.focus();
      function move(ev) { setStep(stepFromPointer(ev.clientX), true); }
      function up() {
        slider.removeAttribute('data-dragging');
        window.removeEventListener('pointermove', move);
        window.removeEventListener('pointerup', up);
      }
      window.addEventListener('pointermove', move);
      window.addEventListener('pointerup', up);
    });

    knob.addEventListener('keydown', function (e) {
      var cur = parseInt(slider.getAttribute('data-step'), 10) || 0, to = null;
      if (e.key === 'ArrowRight' || e.key === 'ArrowUp') to = cur + 1;
      else if (e.key === 'ArrowLeft' || e.key === 'ArrowDown') to = cur - 1;
      else if (e.key === 'Home') to = 0;
      else if (e.key === 'End') to = ticks.length - 1;
      else if (e.key === 'PageUp') to = cur + 2;
      else if (e.key === 'PageDown') to = cur - 2;
      if (to === null) return;
      e.preventDefault();
      setStep(to, true);
    });

    // Re-measure when the fluid layout changes the tick spacing.
    window.addEventListener('resize', function () {
      offsets = null;
      setStep(parseInt(slider.getAttribute('data-step'), 10) || HOME, true);
    });

    // Nothing to do on load: the markup already ships Figma's step-4 paint.
    // The first interaction is what starts moving the knob and marking plans.
  }
}());
</script>
</body>
</html>""" % SCRIPT_SHARED)
    out = "\n".join(P)
    out = out.replace('<div class="page__slot-navbar"></div>', "\n".join(NAV_HTML))
    out = out.replace('<div class="page__slot-stage"></div>', "\n".join(STAGE_HTML))
    check_vars(out)
    check_standalone(out)
    check_ids(out)
    check_clickable(out)
    return out


if __name__ == "__main__":
    out = dist(__file__, "xcloud-wordpress-hosting.html")
    with open(out, "w") as f:
        f.write(build())
    print("wrote %s (%.2f MB)" % (out, os.path.getsize(out) / 1048576))
