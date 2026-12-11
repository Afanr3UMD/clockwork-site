#!/usr/bin/env python3
"""Builds the ClockWork website: home, Support, Privacy Policy and Terms of Service.

Run `python3 build.py` after changing anything below, then commit the
generated HTML. GitHub Pages serves this repository's main branch as is.

The Privacy Policy and Terms are the same text the app shows
(apps/mobile/src/features/legal/content.ts in the app repository). When one
changes, change the other, and update LAST_UPDATED.
"""

from html import escape
from pathlib import Path

APP_NAME = "ClockWork"

# The address people write to for help. None until it exists; the pages then
# say it is coming soon instead of showing a placeholder address.
SUPPORT_EMAIL: str | None = "clockworkpros.app@gmail.com"

# Matches TOS_VERSION in packages/shared/src/config.ts.
LAST_UPDATED = "December 11, 2026"

ROOT = Path(__file__).parent

# Where the site is served from. GitHub Pages puts a project site under
# /<repository name>/; change this to "/" if the site moves to its own domain.
BASE_PATH = "/clockwork-site/"


def email() -> str:
    if SUPPORT_EMAIL:
        return f'<a href="mailto:{escape(SUPPORT_EMAIL)}">{escape(SUPPORT_EMAIL)}</a>'
    return '<span class="pending">our support email (coming soon)</span>'


TERMS = [
    ("What ClockWork is",
     f"{APP_NAME} is a place where people who need work done (customers) can post jobs, and local service "
     f"professionals (pros) can respond and share their work. {APP_NAME} connects people. That is all it does."),
    ("We are not a party to your job",
     f"{APP_NAME} does not employ, vet, license, insure, endorse or guarantee any pro, and does not check customers. "
     "We do not take part in pricing, contracts, scheduling, the work itself or payment. No money for a job passes "
     "through the app. A pro may show a link to their own payment service, such as Venmo, PayPal or Square; paying "
     f"that way is between you, the pro and that service, and {APP_NAME} does not process, hold, refund or guarantee "
     "those payments. Any agreement is strictly between the customer and the pro, and you are responsible for "
     "checking licences, insurance, references and anything else that matters to you before hiring or "
     "accepting work."),
    ("Your account",
     "You must be at least 18. Give accurate information, keep your password private, and use one account per "
     "person or business. You are responsible for what happens under your account."),
    ("Responding is free for pros, for now",
     "Pros can respond to job posts free of charge. If we start charging for responding, we will tell you in the app "
     "before anything is charged, and any subscription would be sold through the Apple App Store or Google Play and "
     "billed by them. Responding does not guarantee replies, leads or work."),
    ("What you post",
     f"You keep ownership of your photos, videos, posts, messages and reviews, and you give us permission to "
     f"show them in the app. Only post things you have the right to share. There is no tolerance on {APP_NAME} "
     f"for objectionable content or abusive users. Do not post anything illegal, hateful, harassing, "
     f"threatening, sexually explicit, deceptive or spammy, and do not post anyone’s private information. Text "
     f"with offensive words is blocked automatically. Reviews must describe a real job honestly."),
    ("Reporting, blocking and removal",
     "You can report any post, comment, job, message, review or account, and you can block any user, which "
     "hides their content from you. We act on reports within 24 hours: we remove content that breaks these "
     "terms and suspend or ban the accounts that posted it. Contact us at {email}."),
    ("Things you may not do",
     "Do not misuse the service: no scraping, no attempts to get around the response limits, no impersonation,"
     " no contacting people for anything other than the job at hand, and no use of the app to break "
     "the law."),
    ("No warranties, limited liability",
     f"The app is provided as it is. To the fullest extent the law allows, {APP_NAME} is not liable for the acts or "
     "omissions of any user, for the quality, safety or legality of any work, or for any loss arising from a job "
     "arranged through the app."),
    ("Ending your account",
     "You can delete your account at any time in Settings, which removes your profile and content. We may suspend "
     "or end accounts that break these terms."),
    ("Changes",
     "If we change these terms we will ask you to accept the new version in the app."),
]

PRIVACY = [
    ("What we collect",
     "Your email address and password (stored as a secure hash), your name or business name, your ZIP code, a pro’s "
     "payment link if they add one, the photos, videos, posts, jobs, messages and reviews you create, and a push "
     "notification token if you turn notifications on."),
    ("Location",
     "We only use your ZIP code. Jobs and profiles are placed at the centre of that ZIP code. We never collect your "
     "street address or your device’s GPS location."),
    ("How we use it",
     "To run the app: showing jobs to nearby pros, showing pros to nearby customers, delivering messages and "
     "notifications, preventing abuse (including automatically checking the text you post for offensive "
     "words), and handling reports."),
    ("What other people can see",
     "Customers: pros can see your name, town, and the jobs you post. Pros: anyone signed in can see your business "
     "profile, posts and reviews. Messages are visible only to the two people in the conversation, and to our "
     "moderators if one of you reports a message. Work updates a pro posts on a job (the status, note and any photo) "
     "are shown only to that job’s customer, and to our moderators."),
    ("Who we share it with",
     "We do not sell your information. We use service providers to run the app: Supabase (database, sign-in "
     "and file storage), Google (sending emails, such as sign-up confirmations, password reset codes and "
     "report alerts to our team), and Expo (push notifications). Each of them may use your data only to "
     "provide that service to us, and must protect it at least as well as this policy does."),
    ("How long we keep it",
     "We keep your information while your account is open. When you delete your account, we delete your "
     "profile and everything you made, including your jobs, posts, photos, videos, reviews, reports and the "
     "conversations you were in, from our database and file storage straight away. Copies in our service "
     "providers’ backups and logs are gone within 30 days. Emails you send us, and alerts about reports, stay "
     "in our support inbox only as long as we need them to deal with your request or the report."),
    ("Your choices",
     "You can edit your profile, delete your posts, block users, turn off notifications, and delete your "
     "account in Settings, which permanently removes your profile and content and withdraws your consent to us"
     " using your data. To ask for a copy of your data, or for anything else, write to {email}."),
    ("Children",
     f"{APP_NAME} is for adults. We do not knowingly collect information from anyone under 18."),
]

# Support answers. Plain HTML is allowed in the body; {email} becomes the support address.
SUPPORT = [
    ("Contact us",
     "Email {email} with your question and the email address you use for ClockWork. We aim to reply within a day."),
    ("Report someone or something",
     "Every post, comment, job, message, review and profile in the app has a Report option, and you can block "
     "anyone. We act on reports within 24 hours and remove content or accounts that break our <a "
     "href=\"{root}terms/\">Terms of Service</a>."),
    ("Delete your account",
     "In the app, open Settings from your Account or Profile tab and tap <strong>Delete account</strong>. This "
     "permanently removes your profile, jobs, posts, messages and photos. If you can’t sign in, email {email} from "
     "the address on your account and we’ll delete it for you."),
    ("Forgot your password",
     "On the sign-in screen, tap <strong>Forgot password?</strong>. We’ll email you a code to set a new one."),
    ("Is it free for pros?",
     "Yes. Pros can respond to jobs free of charge right now, with nothing to buy or cancel. If that changes, we’ll "
     "tell you in the app before anything is charged."),
    ("Paying a pro",
     "ClockWork doesn’t handle payments for jobs. If a pro shared a payment link, the payment is between you, the pro "
     "and that payment service, so contact the service about any problem with it."),
]


CSS = """\
:root {
  --background: #FAF7F2;
  --surface: #FFFFFF;
  --text: #1A1A1A;
  --muted: #6F6A66;
  --accent: #6B4E71;
  --accent-soft: #EFE8F0;
  --border: #E8E2DA;
  --serif: ui-serif, "Iowan Old Style", "Palatino Linotype", Georgia, serif;
  --sans: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
}
* { box-sizing: border-box; }
html { -webkit-text-size-adjust: 100%; }
body {
  margin: 0;
  background: var(--background);
  color: var(--text);
  font: 17px/1.6 var(--sans);
}
a { color: var(--accent); text-underline-offset: 2px; }
a:hover { text-decoration-thickness: 2px; }
.wrap { max-width: 720px; margin: 0 auto; padding: 0 24px; }
header { padding: 28px 0 8px; }
header .wrap { display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; }
.logo img { height: 34px; width: auto; display: block; }
nav { display: flex; gap: 20px; font-size: 15px; }
nav a { color: var(--muted); text-decoration: none; }
nav a:hover, nav a[aria-current="page"] { color: var(--accent); }
main { padding: 32px 0 56px; }
h1 { font: 600 40px/1.15 var(--serif); margin: 0 0 8px; letter-spacing: -0.01em; }
h2 { font: 600 20px/1.3 var(--sans); margin: 36px 0 6px; }
p { margin: 0 0 12px; }
.updated { color: var(--muted); font-size: 15px; margin-bottom: 8px; }
.lede { font-size: 20px; color: var(--muted); max-width: 560px; }
.pending { color: var(--muted); font-style: italic; }
.cards { display: grid; gap: 16px; margin: 32px 0; }
@media (min-width: 640px) { .cards { grid-template-columns: 1fr 1fr; } }
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 20px;
  padding: 22px 24px;
}
.card h2 { margin-top: 0; }
.soon {
  display: inline-block;
  background: var(--accent-soft);
  color: var(--accent);
  border-radius: 999px;
  padding: 6px 14px;
  font-size: 15px;
  font-weight: 600;
  margin-top: 8px;
}
footer { border-top: 1px solid var(--border); padding: 24px 0 40px; color: var(--muted); font-size: 14px; }
footer .wrap { display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap; }
footer a { color: var(--muted); }
"""


def page(*, path: str, title: str, description: str, body: str, current: str | None, absolute: bool = False) -> None:
    # Relative links work wherever the site is hosted. The 404 page can be shown
    # at any address, so it links from the site root instead.
    root = BASE_PATH if absolute else "../" * path.count("/")
    links = [("support/", "Support"), ("privacy/", "Privacy"), ("terms/", "Terms")]
    nav = "".join(
        f'<a href="{root}{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a>'
        for href, label in links
    )
    full_title = APP_NAME if title == APP_NAME else f"{title} · {APP_NAME}"
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(description)}">
<meta name="theme-color" content="#6B4E71">
<link rel="icon" type="image/png" href="{root}assets/favicon.png">
<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{root}styles.css">
</head>
<body>
<header><div class="wrap">
<a class="logo" href="{root or './'}"><img src="{root}assets/logo.png" alt="{APP_NAME}" width="160" height="34"></a>
<nav>{nav}</nav>
</div></header>
<main><div class="wrap">
{body.replace("{root}", root)}
</div></main>
<footer><div class="wrap">
<span>© 2026 {APP_NAME}</span>
<span><a href="{root}support/">Support</a> · <a href="{root}privacy/">Privacy Policy</a> · <a href="{root}terms/">Terms of Service</a></span>
</div></footer>
</body>
</html>
"""
    out = ROOT / path
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def sections(items: list[tuple[str, str]], *, raw_html: bool = False) -> str:
    parts = []
    for heading, text in items:
        body = text if raw_html else escape(text, quote=False)
        parts.append(f"<h2>{escape(heading)}</h2>\n<p>{body.replace('{email}', email())}</p>")
    return "\n".join(parts)


def build() -> None:
    (ROOT / "styles.css").write_text(CSS, encoding="utf-8")

    page(
        path="index.html",
        title=APP_NAME,
        description="ClockWork connects people who need work done with local pros. Post a job, hear from pros nearby, and hire the one you like.",
        current=None,
        body=f"""<h1>Post a job. Hear from local pros.</h1>
<p class="lede">{APP_NAME} connects people who need work done with local service pros nearby, for home repairs, yard work, cars, moving, pets, lessons and much more.</p>
<span class="soon">Coming soon to the App Store</span>
<div class="cards">
<div class="card"><h2>Need something done?</h2><p>Post the job with a few photos and your ZIP code. Pros nearby who do that kind of work respond, you chat in the app, and you hire the one you like.</p></div>
<div class="card"><h2>Do the work?</h2><p>See jobs posted near you, respond to the ones you want, and show your work on your own profile. Keep customers up to date while you’re on the job.</p></div>
</div>
<p>{APP_NAME} only connects people. Pros set their own prices and are paid directly, never through the app. Questions? Visit <a href="{{root}}support/">Support</a>.</p>""",
    )
    page(
        path="support/index.html",
        title="Support",
        description="Get help with ClockWork: contact us, report a problem, delete your account, or reset your password.",
        current="support/",
        body="<h1>Support</h1>\n" + sections(SUPPORT, raw_html=True),
    )
    page(
        path="privacy/index.html",
        title="Privacy Policy",
        description="How ClockWork collects, uses and shares your information.",
        current="privacy/",
        body=f'<h1>Privacy Policy</h1>\n<p class="updated">Last updated {LAST_UPDATED}</p>\n' + sections(PRIVACY),
    )
    page(
        path="terms/index.html",
        title="Terms of Service",
        description="The terms for using ClockWork.",
        current="terms/",
        body=f'<h1>Terms of Service</h1>\n<p class="updated">Last updated {LAST_UPDATED}</p>\n' + sections(TERMS),
    )
    page(
        path="404.html",
        title="Page not found",
        description="This page doesn’t exist.",
        current=None,
        absolute=True,
        body='<h1>Page not found</h1>\n<p>That page doesn’t exist. Try <a href="{root}support/">Support</a>.</p>',
    )


if __name__ == "__main__":
    build()
    print("Built index.html, support/, privacy/, terms/ and 404.html")
