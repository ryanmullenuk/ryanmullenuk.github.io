#!/usr/bin/env python3
"""Builds redhead.games from the data below.

Run from the repo root:  python3 _build/build.py
Jekyll skips folders that start with an underscore, so this script is not published.
Edit the APPS data, then rebuild and commit the generated HTML.
"""
import html, math, os, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V = "13"
import os
EXTRA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extras")
def extra(name):
    return open(os.path.join(EXTRA, name), encoding="utf-8").read()  # cache-buster for site.css / site.js
EMAIL = "ryanmullenuk@yahoo.co.uk"
e = html.escape

APP_STORE = "/img/badges/app-store.svg"
MAC_STORE = "/img/badges/mac-app-store.svg"
SHOT = "/img/shots/"

# ---------------------------------------------------------------- data

APPS = [
  dict(
    slug="noir-market", kind="game", path="/games/noir-market/", name="Noir Market",
    icon="/img/noir-icon.jpg", tint="rgba(255,72,81,.5)", card_tint="rgba(255,72,81,.18)",
    tagline="Trade smart. Play dirty. Come out on top.",
    store="https://apps.apple.com/app/id6810855609", badges=["ios"],
    chips=[("hot", "New in 1.3"), ("", "iPhone"), ("", "iPad"), ("hot", "iPhone Duo"), ("", "Free to play")],
    price="Free to play. One optional purchase unlocks the full game. No ads, no subscriptions.",
    desc="A dark, darkly funny trading and strategy game set in a fictional criminal underworld across the UK and Ireland. Buy low, sell high and stay one step ahead of the police, the loan sharks and a rival who never forgets. How much can you be worth when the thirty days are up?",
    points=[
      "<b>Built for iPhone Duo:</b> unfold it for a two-pane market, with prices on one side and the street on the other",
      "Now on iPad, with a two-column layout built for the big screen",
      "A named rival who holds a grudge, and a showdown in a car park",
      "Daily Challenge twists: the same new rule for everyone, every day",
      "City events announced on NOIRNET two nights ahead",
      "Six endings, from retiring to Spain to turning informant",
    ],
    features=[
      ("Read the market", "Every city has its own cheap goods and its own big demand. Prices move every night, and city events are announced two nights ahead, so plan your route and time your moves."),
      ("Trust no one", "The NOIRNET wire brings price shocks, gossip and intel that's true exactly half the time. Your burner rings at all hours, and callers remember whether you paid."),
      ("Survive the streets", "Police stops, airport customs, debt collectors and gangs under the street lamp. Bribe, run, bargain, fight or go quietly. Lose the fight and you're WASTED."),
      ("Make an enemy", "A named rival is carving up the map. Undercut them and they hold a grudge: torched lock-ups, hijacked shipments, and eventually a meeting in a car park."),
      ("Build an empire", "Five lenders, each with their own way of saying “pay me back”. Ship crates overnight, buy a kebab shop to wash your money, and hire a driver, a lookout or some muscle."),
      ("Choose your ending", "Retire to Spain, risk it all on one last score, take over the city, leave the country or turn informant. Then read your case file and the verdict."),
    ],
    news_title="New in 1.3: rivals, reckonings and iPad",
    news=[
      "Now on iPad, with a two-column layout built for the big screen",
      "Built for iPhone Duo: a two-pane market when you unfold it",
      "Daily Challenge twists: every day brings a new rule for everyone",
      "Your rival holds a grudge, and eventually calls a meeting",
      "Callers remember you: the tips that came good, and whether you paid",
      "City events announced on NOIRNET two nights ahead",
      "Three new endings: take over the city, leave the country, or turn informant",
      "Lose a fight and you're WASTED: a proper send-off before the case file",
      "Home Screen and Lock Screen widget, and iCloud sync between your devices",
    ],
    faq=[
      ("Is Noir Market free?", "Yes. London, Manchester and Birmingham, Standard games, the Daily Challenge and the tutorial are free. A single one-off Full Game purchase adds 11 more cities, the Long Game, Sprint and Ironman modes, three backgrounds and four colour palettes. There are no ads and no subscriptions."),
      ("Which devices does it run on?", "iPhone, iPad and iPhone Duo, with a two-column layout on the big screen and a two-pane market when you unfold an iPhone Duo. iCloud keeps your progress in step between devices."),
      ("I bought the full game. How do I get it back on a new device?", "Sign in with the same Apple Account and tap Restore purchases at the bottom of the app."),
      ("Who is it for?", "Noir Market is fiction for adults (17+). It's a trading and strategy game set in a satirical criminal underworld. It references crime but never shows drug use, and it doesn't glorify or give information about any real illegal activity."),
    ],
    support="/noir-market/support.html", privacy="/noir-market/privacy.html",
  ),
  dict(
    slug="aztlan-isle", kind="game", path="/games/aztlan-isle/", name="Aztlan Isle",
    icon="/img/aztlan-icon.jpg", tint="rgba(255,186,73,.5)", card_tint="rgba(255,186,73,.16)",
    tagline="Guide your people. Shape their world.",
    store="https://apps.apple.com/app/id6819087430", badges=["ios", "mac"],
    chips=[("hot", "Out now"), ("", "iPhone"), ("", "iPad"), ("", "iPhone Duo"), ("", "Mac"), ("", "Free to start")],
    price="Free to start. One purchase, the Full Island, opens every stage on all your Apple devices.",
    desc="A calm, hands-on god game on a lush tropical island inspired by the Aztec world. Start with a campfire and a canoe of two settlers, then grow a village of named islanders into a city of stepped pyramids, markets, fountains and gardens.",
    points=[
      "Now on iPhone and iPad, as well as the Mac",
      "Every islander has a name, a home and a job",
      "Rule through love or fear, with consequences",
    ],
    features=[
      ("From campfire to empire", "Clear forest, quarry stone, plant beans, squash and maize, and watch your village grow into a city of stepped pyramids, markets, fountains and gardens."),
      ("A living village", "Islanders farm, fish, carve stone, marry and raise children. They gather round bonfires at night and run for shelter when a jaguar prowls or a storm rolls in."),
      ("Love or fear", "Your people's faith gives you power. Bring healing rain and rainbows, or earthquakes, locusts and the waking volcano. Every choice changes how your islanders see you."),
      ("Honour the ancestors", "When an islander dies, the village gathers to mourn. Build the Ancestor Altar and, on spirit nights, the named ghosts of those you have lost return."),
      ("Read the sky", "Build an Observatory and your priests will warn you of storms and eruptions before they strike, and unlock new buildings as they study the stars."),
      ("An island full of life", "Monkeys in the canopy, turtles, dolphins and whales in the sea, and sharks that hunt the careless swimmer. Raise hills, carve rivers and plant forests."),
    ],
    news_title="New: Aztlan Isle is out on iPhone and iPad",
    news=[
      "Now on iPhone and iPad, as well as the Mac",
      "Made for iPhone Duo, folded or open",
      "Honour your ancestors on spirit nights",
      "Rule by love or fear, and swim in the island's lakes",
      "Buy the Full Island once and it's yours on all your Apple devices",
    ],
    faq=[
      ("Is Aztlan Isle free?", "You can play from your first campfire to a thriving Village for free. One purchase, the Full Island, opens every stage after it: healers and the Ancestor Altar, markets and temples, the Great Pyramid, Tlatoani's Palace and the island's wonders."),
      ("Do I have to buy it again on my Mac?", "No. Buy the Full Island once and it's yours on all your Apple devices signed in with the same Apple Account."),
      ("What are pearls?", "Pearls wash up on the beaches and come home with your fishermen and voyagers. Spend them to rush a build, call a power when Belief runs low, or on rare goods from traders. Pearl packs are optional."),
      ("Are there ads or timers?", "No timers and no ads. Just your island, at your own pace."),
    ],
    support="/aztlan-isle/support.html", privacy="/aztlan-isle/privacy.html",
  ),
  dict(
    slug="vanta-spatial", kind="app", path="/apps/vanta-spatial/", name="VANTA Spatial",
    icon="/img/vanta-icon.png", tint="rgba(139,92,246,.55)", card_tint="rgba(139,92,246,.22)",
    tagline="Spatial wallpaper for your Mac.",
    store=None, badges=[],
    chips=[("soon", "Coming soon"), ("", "Mac"), ("", "Head tracking")],
    price="Coming soon to the Mac App Store. Free for 7 days, then a single one-time purchase. No subscription.",
    desc="The spatial effect from the iPhone Lock Screen, brought to your Mac desktop. Your photos and scenes gain real depth, with the subject lifted away from the background. Then turn on head tracking and your desktop becomes a window: lean left to see around the mountain, lean in and the scene opens up.",
    points=[
      "Turns any photo into a spatial wallpaper, worked out on your Mac",
      "Six spatial scenes and eight colourways, ready the moment you open it",
      "Optional head tracking with the built-in camera: never recorded or uploaded",
    ],
    features=[
      ("Head tracking", "Move your head and the scene moves with you, with true 3D parallax. Works with your Mac's built-in camera or any webcam, and runs entirely on your Mac."),
      ("Spatial scenes", "Galaxy, Orbs, Tunnel, Rings, Grid Room and Pins, in eight colourways including Time of Day, which follows the sun. Add Flow or Breathe for gentle motion."),
      ("Any photo, now spatial", "Drop in a photo and VANTA Spatial works out its depth, lifts the subject away from the background and fills in what's hidden behind. Portrait photos use their own depth."),
      ("A clock between the layers", "An optional Lock Screen-style clock sits between the foreground and the background, just like on iPhone."),
      ("Feels built in", "A different photo on every display, menu bar controls, Shortcuts actions and Focus filters. It pauses on battery or in Low Power Mode."),
      ("Private by design", "Your photos and camera never leave your Mac. No accounts, no tracking, no analytics. Prefer no camera? Follow your pointer or let it drift."),
    ],
    faq=[
      ("When is it out?", "VANTA Spatial is finishing up for the Mac App Store. This page will have the download link the day it's out."),
      ("How much will it cost?", "Every feature, including head tracking, is free for 7 days. The trial doesn't renew or charge you. After that, keep it forever with a single one-time purchase. There's no subscription."),
      ("Does it record me?", "No. Head tracking uses the camera on your Mac only to estimate where your head is. Nothing is recorded, saved or sent anywhere, and you can use your pointer or a gentle drift instead."),
      ("Which photos work best?", "Photos with a clear foreground subject give the strongest 3D effect: landscapes, pets, people and cities. iPhone Portrait photos use their own captured depth for even better results."),
    ],
    support="/support/#vanta-spatial", privacy="/apps/vanta-spatial/privacy/",
  ),
  dict(
    slug="alyve-wall", kind="app", path="/apps/alyve-wall/", name="ALYVE WALL",
    icon="/img/alyve-icon.jpg", tint="rgba(255,72,160,.5)", card_tint="rgba(255,72,160,.18)",
    tagline="Make wallpapers that move.",
    store="https://apps.apple.com/app/id6825091083", badges=["ios", "mac"],
    chips=[("", "iPhone"), ("", "iPad"), ("", "Mac")],
    price="Free to try. Premium is a single one-off purchase, shared across your Mac, iPhone and iPad.",
    desc="Turn your favourite colours into smooth, looping animated wallpapers for your Lock Screen and your Mac desktop.",
    points=[
      "Twelve living styles, from Aurora and Lava Lamp to Fireflies",
      "Add your logo or a photo, and tune speed, size and glow",
      "Export a seamless video, Live Photo or still image",
    ],
    features=[
      ("Twelve living styles", "Gradient, Aurora, Lava Lamp, Bokeh, Starfield, Rain, Snow, Dots, Fireflies, Clouds, Petals and Ripples. Every one is drawn live, so you see exactly what you'll get."),
      ("Your colours", "Mix up to five colours, start from a hand-picked palette, or tap Surprise Me for something new."),
      ("Your logo or a photo", "Drop in a transparent PNG, drag it anywhere and set its size and opacity, or use a photo as the background with the animation playing over it."),
      ("Make it yours", "Fine-tune speed, amount, size and glow, add an LED dot-screen texture, and choose a loop length from 5 to 30 seconds."),
      ("Sized for your display", "Export MP4 video for MacBook Air, MacBook Pro, QHD, 4K and 5K displays, plus iPhone sizes and Live Photos."),
      ("One purchase", "Premium removes the watermark and adds full-resolution Mac and iPhone sizes, 60 fps video and Full HD Live Photos. No subscription."),
    ],
    faq=[
      ("Is ALYVE WALL free?", "Yes, to try. Free exports are 720p with a small watermark. Premium is a single one-off purchase, not a subscription, shared across your Mac, iPhone and iPad."),
      ("How do I use the wallpaper on my Mac?", "Export an MP4 sized for your display, then use it with the wallpaper app of your choice."),
      ("Does it need an account?", "No. ALYVE WALL works entirely on your device. No account, no tracking, no ads."),
    ],
    support="/alyve-wall/support.html", privacy="/alyve-wall/privacy.html",
  ),
  dict(
    slug="meetcost", kind="app", path="/apps/meetcost/", name="MeetCost",
    icon="/img/meetcost-icon.jpg", tint="rgba(215,249,144,.4)", card_tint="rgba(215,249,144,.13)",
    tagline="Make every meeting count.",
    store="https://apps.apple.com/app/id6824489078", badges=["ios"],
    chips=[("hot", "New look"), ("", "iPhone"), ("", "iPad")],
    price="Free to use. MeetCost Pro is £1.99 a month, and you can cancel at any time.",
    desc="See what a meeting really costs before you send the invite, and whether Microsoft Teams or meeting face to face is cheaper.",
    points=[
      "True people cost, including on-costs and preparation time",
      "Every travel and venue expense, in six currencies",
      "Share a summary, image or PDF, never individual salaries",
    ],
    news_title="MeetCost 1.1: a whole new look",
    news=[
      "Restyled from top to bottom, with a calmer home screen that shows the cost both ways the moment you open it",
      "Eight colour palettes, each with a matching app icon",
      "MeetCost 1.1 is with the App Store now",
    ],
    features=[
      ("True people cost", "Add the people, their salaries and working hours, the meeting length and preparation time. Employer on-costs are included."),
      ("Teams or face to face?", "Add any Teams licence cost and the face-to-face extras: travel time, mileage, fares, parking, rooms, venue hire and catering. Get a clear lower-cost answer."),
      ("Consultants too", "Add one-off consultants and day-rate specialists at a fixed fee, in GBP, USD, EUR, AUD, CAD or NZD."),
      ("Share safely", "Copy, email or share a summary, image or PDF. Individual salaries are never included."),
      ("Live cost timer (Pro)", "Watch the cost tick up on screen, on your Lock Screen and in the Dynamic Island."),
      ("Private by design", "Everything you enter stays on your device. No account, no tracking and no advertising."),
    ],
    faq=[
      ("What does Pro add?", "A live cost timer on screen, on your Lock Screen and in the Dynamic Island, unlimited attendees and saved meetings, reusable attendee lists, and iCloud sync across your iPhone and iPad."),
      ("How do I cancel Pro?", "Pro is an auto-renewing subscription of £1.99 a month. Manage or cancel it at any time in your App Store account settings, at least 24 hours before the end of the current period."),
      ("Can anyone see the salaries I enter?", "No. Everything you enter stays on your device, and summaries, images and PDFs never include individual salary figures."),
      ("Is it financial advice?", "No. MeetCost gives estimates from the figures you enter. It isn't financial, tax, employment or legal advice."),
    ],
    support="/support/#meetcost", privacy="/apps/meetcost/privacy/",
  ),
  dict(
    slug="thinksync", kind="app", path="/apps/thinksync/", name="ThinkSync",
    icon="/img/thinksync-icon.jpg", tint="rgba(215,249,144,.42)", card_tint="rgba(215,249,144,.14)",
    tagline="Less to remember.",
    store="https://apps.apple.com/app/id6846448299", badges=["ios"],
    chips=[("hot", "Out now"), ("", "iPhone"), ("", "iPad"), ("hot", "iPhone Duo"), ("soon", "Mac coming soon")],
    price="Free on the App Store for iPhone, iPad and iPhone Duo, with a Mac version on the way. ThinkSync Pro is £1.99 a month, £14.99 a year or £24.99 once.",
    desc="A calm weekly planner. Seven days, stacked like cards. Tap a day to open it, plan it in seconds, and fold it away. Catch every stray thought, sort them in a minute, and keep the private ones behind Face ID. No dashboards. No streaks. No noise.",
    points=[
      "All seven days on one screen, with the weather on every day",
      "Shake or speak to catch a thought, then Tidy them one card at a time",
      "Seven nature themes, Lock Screen widgets, gift lists and private thoughts",
    ],
    news_title="New in ThinkSync 1.3",
    news=[
      "Weather on your week: each day shows its forecast, with a heads-up when plans meet rain, wind or snow. Free for everyone.",
      "Seven nature themes, like Reef, Night Swim and Cinnabar, recolour the app, the widgets and the app icon",
      "Your next three things to do on the Lock Screen, each with a tap to tick it off, and confetti when you finish",
      "Daily Wins, memento mori and two-way sync with your iCloud, Google or Outlook calendars",
      "Made for iPhone Duo: open it and your week stays on the left, with Thoughts, the month or Family beside it",
      "Coming next: ThinkSync for Mac, with the whole week across your screen, a menu bar and a quick panel under the notch",
    ],
    features=[
      ("Your week, at a glance", "All seven days on one screen, today open. Type \u201ccall Sam tomorrow at 3pm\u201d and it lands in the right place. Drag tasks between days, swipe to tick them off or push them to tomorrow."),
      ("Weather on your week", "Switch on weather and every day shows its forecast, with a heads-up when plans meet rain, wind or snow. Celsius, Fahrenheit or automatic. Free for everyone."),
      ("Empty your head", "Thoughts holds everything that doesn't have a day yet. Shake your iPhone, or tap the mic and just speak, to catch one before it's gone. Unfold turns a messy note into tidy tasks."),
      ("Tidy", "Your thoughts are dealt out one card at a time: give it a day, keep it, or let it go. Sorting them takes a minute."),
      ("Start and end well", "A gentle morning planner picks three things that matter today, a finished day folds shut with confetti, and a weekly recap shows how your week came together. Daily Wins adds a small tip or line of wisdom each day."),
      ("Family", "Switch on parent mode for tonight's bag, the school week, routines, holidays and notes for each child. Photograph a school letter and ThinkSync reads the dates out of it."),
      ("Gift lists", "A list for each person with prices, links and a budget. Share a web page straight into someone's list, swipe to mark it bought, and lock the lot with Face ID."),
      ("Private thoughts", "Hold the brain button for two seconds to open a private space, locked with Face ID and a passcode or passphrase. Encrypted on your device, never synced, never in search or widgets."),
      ("Your colours", "Seven themes inspired by nature recolour the app, the widgets and the app icon, plus eight extra accent colours."),
      ("Everywhere you look", "Lock Screen and Home Screen widgets, countdowns, a Live Activity, Siri and Shortcuts, two-way calendar sync and Apple Reminders, all in one calm place."),
    ],
    faq=[
      ("Where can I get it?", "ThinkSync is out now on the App Store for iPhone and iPad, and it is made for iPhone Duo too. A Mac version is on the way."),
      ("What's free and what's Pro?", "The weekly planner, weather, Thoughts, Tidy, search, iCloud sync, backups and one gift list are free. Pro adds private thoughts and memento mori, the month view and two-way calendar sync, more gift lists with a Face ID lock, family extras, unlimited Unfold, templates, repeats, reminders, widgets, focus sessions, and the seven themes with matching icons. Every Pro feature is listed further down this page."),
      ("How much is Pro?", "£1.99 a month, £14.99 a year, or £24.99 once for lifetime access. Subscriptions renew automatically unless cancelled at least 24 hours before the end of the current period."),
      ("Do I need an account?", "No. There are no accounts, ads or tracking. Your plans stay on your device and in your own iCloud."),
    ],
    support="/support/#thinksync", privacy="/apps/thinksync/privacy/",
    extra_css="thinksync-pro.css", extra_html="thinksync-pro.html",
  ),
]
BY = {a["slug"]: a for a in APPS}

# ---------------------------------------------------------------- shared parts

def head(title, desc, path, extra_head="", og_image="https://redhead.games/img/logo.png"):
    return f"""<!doctype html>
<html lang="en-GB">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}" />
  <meta name="theme-color" content="#07060b" />
  <link rel="canonical" href="https://redhead.games{path}" />
  <link rel="icon" type="image/png" href="/img/apple-touch-icon.png" />
  <link rel="apple-touch-icon" href="/img/apple-touch-icon.png" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://redhead.games{path}" />
  <meta property="og:title" content="{e(title)}" />
  <meta property="og:description" content="{e(desc)}" />
  <meta property="og:image" content="{og_image}" />
  <meta name="twitter:card" content="summary" />
  <link rel="preload" href="/fonts/comfortaa-wordmark.woff2" as="font" type="font/woff2" crossorigin />
  <link rel="stylesheet" href="/assets/site.css?v={V}" />
{extra_head}</head>
"""

NOIR_STORE = "https://apps.apple.com/app/id6810855609"

def topbar(current="", side="", home=False):
    """side: "games" or "apps" sets the section label and the button on the right."""
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    if side == "apps":
        ts = BY["thinksync"]
        cta = (f'<a class="pill-btn top" href="{ts["store"]}">Get ThinkSync</a>' if ts["store"]
               else '<a class="pill-btn top" href="/apps/thinksync/">ThinkSync · Coming soon</a>')
        tag = '<a class="side-tag" href="/#apps">Apps</a>'
    else:
        cta = ('<a class="pill-btn top" href="/#top">Our flagships</a>' if home
               else f'<a class="pill-btn top" href="{NOIR_STORE}">Get Noir Market 1.3</a>')
        tag = '<a class="side-tag" href="/#games">Games</a>' if side == "games" else ""
    return f"""    <a class="skip" href="#main">Skip to content</a>
    <header class="topbar">
      <div class="bar">
        <a class="brand" href="/" aria-label="Redhead Games home"><img src="/redhead-logo/images/brain.webp" alt="" width="32" height="32" /><span class="word">redhead</span><span class="games">games</span></a>{tag}
        <nav class="nav" aria-label="Main">
          {nav("/#games", "Games", "games")}
          {nav("/#apps", "Apps", "apps")}
          {nav("/support/", "Support", "support")}
        </nav>
        {cta}
      </div>
    </header>
"""

FOOTER = """    <footer>
      <span>© Redhead Games</span>
      <nav aria-label="Support and legal"><a href="/support/">Support</a><a href="/privacy/">Privacy</a><a href="mailto:%s">Email us</a></nav>
    </footer>
""" % EMAIL

def tail():
    return f"""  <script src="/assets/site.js?v={V}" defer></script>
</body>
</html>
"""

def badge(kind, url, name):
    if kind == "mac":
        return f'<a class="store-badge" href="{url}"><img src="{MAC_STORE}" alt="Download {e(name)} on the Mac App Store" width="156" height="40" /></a>'
    return f'<a class="store-badge" href="{url}"><img src="{APP_STORE}" alt="Download {e(name)} on the App Store" width="120" height="40" /></a>'

def badges(a):
    if not a["store"]:
        return f'<span class="coming">{e(a.get("coming", "Coming soon to the Mac App Store"))}</span>'
    return "".join(badge(k, a["store"], a["name"]) for k in a["badges"])

def chips(a):
    return '<ul class="chips">' + "".join(f'<li class="{c}">{e(t)}</li>' if c else f"<li>{e(t)}</li>" for c, t in a["chips"]) + "</ul>"

def frame(kind, src, alt="", lazy=True, w=None):
    ld = ' loading="lazy" decoding="async"' if lazy else ""
    alt = e(alt)
    if kind == "phone":
        return f'<div class="phone"><img src="{src}" alt="{alt}" width="603" height="1311"{ld} /></div>'
    if kind == "ipad":
        return f'<div class="ipad"><img src="{src}" alt="{alt}" width="1032" height="1376"{ld} /></div>'
    if kind == "mac":
        return f'<div class="mac"><div class="lid"><img src="{src}" alt="{alt}" width="1200" height="750"{ld} /></div><div class="base"></div></div>'
    return f'<img class="shot" src="{src}" alt="{alt}" width="506" height="1100"{ld} />'

# ---------------------------------------------------------------- demos

def ridge(seed, base, rough, peaks, w=1600):
    r = random.Random(seed)
    pts, x = [], -40
    while x <= w + 40:
        y = base - rough * (0.5 + 0.5 * math.sin(x / w * 3.14159 * peaks + seed)) - r.uniform(0, rough * 0.45)
        pts.append(f"{x:.0f},{y:.0f}")
        x += r.uniform(40, 110)
    return "M-40,1100 L" + " L".join(pts) + f" L{w+40},1100 Z"

def vanta_scene():
    r = random.Random(7)
    stars = "".join(f'<circle cx="{r.uniform(0,1600):.0f}" cy="{r.uniform(0,560):.0f}" r="{r.uniform(.6,2.1):.1f}" opacity="{r.uniform(.3,.9):.2f}"/>' for _ in range(90))
    def svg(inner, defs=""):
        return f'<svg viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{defs}{inner}</svg>'
    sky = svg('<rect width="1600" height="1000" fill="url(#vsky)"/><g fill="#fff">' + stars + "</g>",
              '<defs><linearGradient id="vsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0b3d"/><stop offset=".55" stop-color="#6b1f8f"/><stop offset=".8" stop-color="#e0457b"/><stop offset="1" stop-color="#ff9a5a"/></linearGradient></defs>')
    sun = svg('<circle cx="1050" cy="640" r="150" fill="url(#vsun)"/>', '<defs><radialGradient id="vsun"><stop offset="0" stop-color="#ffe2b0"/><stop offset=".6" stop-color="#ffb070" stop-opacity=".9"/><stop offset="1" stop-color="#ff7a59" stop-opacity="0"/></radialGradient></defs>')
    far = svg(f'<path d="{ridge(3, 700, 170, 3)}" fill="#7a2a7f" opacity=".85"/>')
    mid = svg(f'<path d="{ridge(11, 800, 210, 2)}" fill="#3d1453"/>')
    near = svg(f'<path d="{ridge(5, 930, 150, 1.4)}" fill="#14061f"/>')
    return f"""<div class="screen vanta-demo" role="img" aria-label="A layered mountain scene that shifts with your pointer, with a clock between the layers">
            <div class="layer" data-depth="0.15">{sky}</div>
            <div class="layer" data-depth="0.3">{sun}</div>
            <div class="layer" data-depth="0.5">{far}</div>
            <div class="layer" data-depth="0.62"><div class="clock" data-clock><small>Thursday 11 December</small><b>9:41</b></div></div>
            <div class="layer" data-depth="0.85">{mid}</div>
            <div class="layer" data-depth="1.25">{near}</div>
            <span class="hint">Move your pointer to look around</span>
          </div>"""

def vanta_mac():
    return f'<div class="mac"><div class="lid">{vanta_scene()}</div><div class="base"></div></div>'

def alyve_phone(width=None):
    style = f' style="--w:{width}"' if width else ""
    return f"""<div class="phone"{style}><div class="screen alyve-demo" role="img" aria-label="An animated wallpaper of glowing colours drifting behind a Lock Screen clock"><canvas></canvas><div class="lock" data-clock><small>Thursday 11 December</small><b>9:41</b></div></div></div>"""

# ---------------------------------------------------------------- live screens
# The real title and timer screens, brought to life the way they move in the apps.

def lids(fig):
    # One islander: the face box (fractions of the artwork) and each eye (fractions of the head box).
    (x, y, w, h, head), eyes = fig
    out = "".join(f'<i style="left:{(ex - ew * .85) * 100:.2f}%;top:{(ey - eh * .85) * head * 100:.2f}%;width:{ew * 170:.2f}%;height:{eh * 1.7 * head * 100:.2f}%;background:{skin}"></i>' for ex, ey, ew, eh, skin in eyes)
    return f'<span class="az-fig" style="left:{x * 100:.2f}%;top:{y * 100:.2f}%;width:{w * 100:.2f}%;height:{h * 100:.2f}%">{out}</span>'

AZ_FIGS = [
  ((0.44, 0.48, 0.3306, 0.3346, 0.1254 / 0.3346), [(0.4875, 0.6573, 0.032, 0.0517, "#f88411"), (0.6352, 0.6401, 0.0285, 0.0603, "#fb8e1f")]),
  ((0.1659, 0.5135, 0.3106, 0.3049, 0.1259 / 0.3049), [(0.6402, 0.6288, 0.0341, 0.0515, "#fd890c"), (0.7898, 0.6094, 0.0303, 0.0472, "#fc8f0d")]),
]

def live(which, alt=""):
    if which == "noir":
        inner = ('<img src="/img/live/noir-title.jpg" alt="" width="644" height="1400" />'
                 '<canvas class="snow"></canvas><i class="nl nl-noir"></i><i class="nl nl-market"></i><i class="nl nl-e"></i>')
        label = "Noir Market's title screen: the neon sign flickers as powder falls"
    elif which == "aztlan":
        inner = ('<img src="/img/live/aztlan-title.webp" alt="" width="850" height="1850" />'
                 '<span class="az-shine"><b></b></span>' + "".join(lids(f) for f in AZ_FIGS) + '<canvas class="pollen"></canvas>')
        label = "Aztlan Isle's title screen: golden pollen drifts and the two islanders blink"
    elif which == "thinksync":
        cards = "".join(
            f'<i class="tc{" edge" if n in (0, 4) else ""}{" today" if n == 2 else ""}" style="--i:{n};--y0:{y0};--y1:{y1}">'
            + ('<span class="ts-row"><span class="ts-box"><svg viewBox="0 0 19 14" aria-hidden="true"><path d="M0 7.7 6.8 14 19 0" /></svg></span><span class="ts-lines"><i></i><i></i></span></span>' if n == 2 else "")
            + "</i>" for n, (y0, y1) in enumerate([(-80, -111), (-40, -71), (0, 0), (40, 71), (80, 111)]))
        word = "".join(f'<span style="--k:{k}">{ch}</span>' for k, ch in enumerate("thinksync"))
        inner = ('<img src="/img/shots/thinksync/phone-week.jpg" alt="" width="644" height="1400" />'
                 f'<div class="ts-splash">{cards}<div class="ts-word">{word}<b></b></div><p>Less to remember.</p></div>')
        label = "ThinkSync opening: the week stacks up, today opens and a task is ticked, then today becomes the full stop of the name, and the week appears"
    else:  # meetcost
        inner = ('<img src="/img/live/meetcost-timer.jpg" alt="" width="644" height="1400" />'
                 '<b class="mc-el" data-mc="el">00:31:17</b><b class="mc-cost" data-mc="cost">£853.01</b>')
        label = "MeetCost's live timer counting up the cost of a meeting"
    return f'<div class="phone"><div class="screen live {which}-live" role="img" aria-label="{e(alt or label)}">{inner}</div></div>'

def alyve_mac():
    return ('<div class="mac"><div class="lid"><div class="screen alyve-mac" role="img" aria-label="An animated aurora wallpaper filling a Mac desktop">'
            '<canvas></canvas><div class="mbar"><span>&#63743;</span><b>Finder</b><span>File</span><span>Edit</span><span>View</span><em data-clock-short>Mon 9:41</em></div><div class="dock"></div>'
            '</div></div><div class="base"></div></div>')

def device(kind, src, alt="", lazy=True):
    if src.startswith("cycle:"):
        ims = src[6:].split(",")
        lazy_attr = ' loading="lazy"'
        stack = "".join(f'<img src="{SHOT + x}" alt="" width="644" height="1400" style="--c:{i}"{"" if i == 0 else lazy_attr} />' for i, x in enumerate(ims))
        return f'<div class="phone"><div class="screen live cyc" role="img" aria-label="{e(alt)}" style="--n:{len(ims)}">{stack}</div></div>'
    if src.startswith("live:"):
        return live(src[5:])
    if src == "alyve-mac":
        return alyve_mac()
    return frame(kind, src if src.startswith("/") else SHOT + src, alt, lazy)

def card_stage(a):
    s = a["slug"]
    if s == "noir-market":
        return f'<div class="stage trio"><div class="t-l" aria-hidden="true">{frame("phone", "/img/shots/noir-market/05_noirnet.jpg")}</div><div class="t-c">{live("noir")}</div><div class="t-r" aria-hidden="true">{frame("phone", "/img/shots/noir-market/02_market.jpg")}</div></div>'
    if s == "aztlan-isle":
        return f'<div class="stage pair">{frame("mac", "/img/shots/aztlan-isle/mac-03-palace.jpg")}{live("aztlan")}</div>'
    if s == "vanta-spatial":
        return f'<div class="stage solo">{vanta_mac()}</div>'
    if s == "alyve-wall":
        return f'<div class="stage pair">{alyve_mac()}<div class="phone"><div class="screen alyve-demo" role="img" aria-label="An animated wallpaper drifting behind a Lock Screen clock"><canvas></canvas><div class="lock" data-clock><small>Thursday 11 December</small><b>9:41</b></div></div></div></div>'
    if s == "thinksync":
        return f'<div class="stage trio"><div class="t-l" aria-hidden="true">{frame("phone", "/img/shots/thinksync/phone-themes4.jpg")}</div><div class="t-c">{live("thinksync")}</div><div class="t-r" aria-hidden="true">{frame("phone", "/img/shots/thinksync/phone-themes3.jpg")}</div></div>'
    if s == "meetcost":
        return f'<div class="stage trio"><div class="t-l" aria-hidden="true">{frame("phone", "/img/shots/meetcost/home.jpg")}</div><div class="t-c">{live("meetcost")}</div><div class="t-r" aria-hidden="true">{frame("phone", "/img/shots/meetcost/results.jpg")}</div></div>'
    return ""

# ---------------------------------------------------------------- home page

def app_card(a, featured=False):
    pts = "".join(f"<li>{p}</li>" for p in a["points"])
    cls = "app featured reveal" if featured else "app reveal"
    return f"""          <article class="{cls}" id="{a['slug']}" style="--tint: {a['card_tint']}">
            <div class="app-head">
              <img class="app-icon" src="{a['icon']}" alt="" width="84" height="84"{'' if featured else ' loading="lazy"'} />
              <div><h3><a href="{a['path']}">{e(a['name'])}</a></h3><p class="tagline">{e(a['tagline'])}</p></div>
            </div>
            {card_stage(a)}
            {chips(a)}
            <p class="desc">{e(a['desc'])}</p>
            <ul class="points">{pts}</ul>
            <div class="actions">{badges(a)}<a class="textlink" href="{a['path']}">More about {e(a['name'])}</a></div>
          </article>
"""

SPLASH_HEAD = """  <link rel="stylesheet" href="/redhead-logo/redhead-logo.css?v=1" />
  <script>
    /* The logo splash plays once per visit; later page loads go straight in. */
    (function () {
      var seen = false;
      try { seen = sessionStorage.getItem('rh-splash') === '1'; sessionStorage.setItem('rh-splash', '1'); } catch (e) {}
      if (seen || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      document.documentElement.classList.add('splash-pending');
      window.redheadSplashSafety = setTimeout(function () {
        document.documentElement.classList.remove('splash-pending');
        var page = document.querySelector('.page');
        if (page) page.inert = false;
        var splash = document.getElementById('intro-splash');
        if (splash) splash.remove();
      }, 7000);
    })();
  </script>
  <style>
    .intro-splash { display: none; position: fixed; inset: 0; z-index: 100; place-items: center; overflow: hidden; background: #050304; opacity: 1; transition: opacity 650ms ease; }
    .splash-pending .intro-splash { display: grid; }
    .splash-pending { overflow: hidden; }
    .splash-pending .page { opacity: 0; }
    .intro-splash.is-leaving { opacity: 0; pointer-events: none; }
    .splash-pending.splash-revealing .page { opacity: 1; }
    .intro-splash .rh-logo { --rh-width: 360px; width: min(360px, 72vw, 58svh); isolation: isolate; cursor: default; }
    .rh-logo img.rh-games { width: 48.4%; }
    .page { transition: opacity .6s ease; }
    @media (prefers-reduced-motion: reduce) { .intro-splash { display: none !important; } .splash-pending .page { opacity: 1; } }
  </style>
"""

SPLASH_BODY = """<div id="intro-splash" class="intro-splash" aria-hidden="true">
  <div class="rh-logo" role="img" aria-label="Redhead Games">
    <div class="rh-brain-wrap">
      <div class="rh-glow"></div>
      <svg class="rh-shock" viewBox="0 0 100 100" aria-hidden="true">
        <circle class="rh-ring1" cx="50" cy="50" r="48"/>
        <circle class="rh-ring2" cx="50" cy="50" r="48"/>
      </svg>
      <div class="rh-brain">
        <div class="rh-half rh-left"><img src="/redhead-logo/images/brain.webp" alt=""></div>
        <div class="rh-half rh-right"><img src="/redhead-logo/images/brain.webp" alt=""></div>
      </div>
    </div>
    <img class="rh-word" src="/redhead-logo/images/word.webp" alt="">
    <img class="rh-games" src="/redhead-logo/images/games.webp" alt="">
  </div>
</div>
"""

def door(side, lead, rest, eyebrow, title, text, button):
    icons = "".join(f'<a href="{x["path"]}" title="{e(x["name"])}"><img src="{x["icon"]}" alt="{e(x["name"])}" width="44" height="44" loading="lazy" /></a>' for x in rest)
    return f"""          <div class="door {side} reveal" style="--tint: {lead['card_tint']}">
            <p class="door-eyebrow">{eyebrow}</p>
            <h2>{title}</h2>
            <p class="door-text">{text}</p>
            <a class="door-lead" href="#{lead['slug']}"><img src="{lead['icon']}" alt="" width="72" height="72" /><span><small>{'Lead game' if side == 'games' else 'Lead app'}</small><strong>{e(lead['name'])}</strong><em>{e(lead['tagline'])}</em></span></a>
            <div class="door-foot"><span class="door-more">Also {icons}</span><a class="{'pill-btn' if side == 'games' else 'calm-btn'}" href="#{side}">{button}</a></div>
          </div>
"""

def home():
    noir, aztlan = BY["noir-market"], BY["aztlan-isle"]
    ts, rest = BY["thinksync"], [BY["vanta-spatial"], BY["alyve-wall"], BY["meetcost"]]
    out = head("Redhead Games — Games with character, apps that earn their place",
               "Redhead Games makes games and apps for iPhone, iPad and Mac. Games: Noir Market and Aztlan Isle. Apps: ThinkSync, VANTA Spatial, ALYVE WALL and MeetCost.",
               "/", SPLASH_HEAD + extra("home-flagship.css"))
    out += "<body>\n" + SPLASH_BODY + """  <canvas id="waves" aria-hidden="true"></canvas>
  <div class="glow" aria-hidden="true"></div>
  <div class="page">
""" + topbar(home=True) + """
    <main id="main">
""" + extra("home-flagship.html") + """
      <div class="zone zone-games" id="games">
        <section aria-labelledby="games-h">
          <p class="eyebrow">Games</p>
          <h2 id="games-h">Worlds to get lost in.</h2>
          <p class="sub">Build an island civilisation in Aztlan Isle, or peek at what’s in development.</p>
          <div class="apps">
""" + app_card(aztlan) + """            <a class="app play-card reveal" href="/aztlan-isle/" id="play">
              <p class="eyebrow">Play online</p>
              <img src="/img/aztlan-icon.jpg" alt="" width="96" height="96" loading="lazy" />
              <h3>Aztlan Isle in your browser</h3>
              <p class="desc">Early builds and experiments, before they reach the App Store. Password required.</p>
              <span class="textlink">Play now →</span>
            </a>
          </div>
        </section>
      </div>

      <div class="zone zone-apps" id="apps">
        <section aria-labelledby="apps-h">
          <p class="eyebrow">Apps by Redhead Games</p>
          <h2 id="apps-h">Small tools, done properly.</h2>
          <p class="sub">Wallpaper tools and a meeting-cost timer, made by the same independent studio.</p>
          <div class="apps">
          </div>
          <div class="apps three">
""" + "".join(app_card(x) for x in rest) + """          </div>
        </section>
      </div>

      <div class="closing reveal">
        <div class="orb" aria-hidden="true"></div>
        <img src="/redhead-logo/images/brain.webp" alt="" width="74" height="74" />
        <h2>Small studio. <span class="grad">Big ideas.</span></h2>
        <p class="sub">Questions, ideas or a bug to report? Every message gets read.</p>
        <div class="cta"><a class="pill-btn big" href="/support/">Get in touch</a></div>
      </div>
    </main>

""" + FOOTER + """  </div>
  <script src="/redhead-logo/redhead-logo.js?v=1" defer></script>
""" + tail()
    return out

# ---------------------------------------------------------------- screenshots, told as a scroll-down tour
# showcase: the big composition under the hero. tour: (device, image, title, text)
SHOWCASE = {
  "noir-market": ("fan", ["noir-market/08_call.jpg", "live:noir", "noir-market/04_travel.jpg"]),
  "aztlan-isle": ("pair", ["aztlan-isle/mac-03-palace.jpg", "live:aztlan"]),
  "vanta-spatial": ("vanta", []),
  "alyve-wall": ("alyve", ["alyve-mac"]),
  "meetcost": ("fan", ["meetcost/home.jpg", "live:meetcost", "meetcost/results.jpg"]),
  "thinksync": ("fan", ["thinksync/phone-themes2.jpg", "live:thinksync", "thinksync/phone-win.jpg"]),
}
TOUR = {
  "thinksync": [
    ("phone", "thinksync/phone-week.jpg", "Your whole week, on one screen", "Seven days stacked like cards, today open, with the weather on every day. Type \u201ccall Sam tomorrow at 3pm\u201d and it lands in the right place. Finish a day and it folds shut."),
    ("phone", "cycle:thinksync/phone-week.jpg,thinksync/phone-themes2.jpg,thinksync/phone-themes3.jpg,thinksync/phone-themes4.jpg,thinksync/phone-themes5.jpg,thinksync/phone-themes6.jpg,thinksync/phone-themes7.jpg", "Seven themes from nature", "Reef, Night Swim, Cinnabar, Sun Dial and more. Each one recolours the whole app, the widgets and the app icon."),
    ("ipad", "thinksync/ipad-month.jpg", "The month, beside your week", "On iPad and iPhone Duo your week stays on the left, with the month, Thoughts or Family beside it. Two-way sync keeps your iCloud, Google and Outlook calendars in step."),
    ("phone", "thinksync/phone-thoughts.jpg", "Empty your head", "Thoughts holds everything without a day yet. Shake your iPhone or just speak to catch one, and let Unfold turn a messy note into tasks."),
    ("phone", "thinksync/phone-tidy.jpg", "Tidy in a minute", "Your thoughts are dealt out one card at a time. Give it a day, keep it, or let it go."),
    ("phone", "thinksync/phone-plan.jpg", "Start the day well", "A gentle morning planner: three things that matter today, plus anything left over from before."),
    ("phone", "thinksync/phone-win.jpg", "A small win, every day", "Daily Wins brings a tip, a habit or a line of wisdom each day, to keep, share or swipe away."),
    ("ipad", "thinksync/ipad-family.jpg", "Family, sorted", "Parent mode keeps tonight's bag, the school week, routines and holidays for every child in one place."),
    ("phone", "thinksync/phone-gifts.jpg", "A gift list for everyone", "Prices, links and budgets for each person, bought items ticked off, and the whole list locked with Face ID."),
    ("phone", "thinksync/phone-private.jpg", "Thoughts just for you", "Hold the brain button for two seconds to open private thoughts. Encrypted on this iPhone, never synced, never in search."),
    ("phone", "thinksync/phone-memento.jpg", "Memento mori", "A gentle reminder not to take it all too seriously: what's left of today and the year, your life in weeks, and a Stoic thought for the day."),
    ("phone", "thinksync/phone-recap.jpg", "See your week come together", "A weekly recap shows what got done, your busiest day and what's still waiting, with no streaks to keep up."),
    ("mac", "thinksync/mac-week-dark.jpg", "Coming to the Mac", "The whole week across your screen with Thoughts beside it, a menu bar that shows what's next, and a quick panel under the notch. On its way."),
  ],
  "noir-market": [
    ("phone", "noir-market/02_market.jpg", "Read the market", "Every city has its own cheap goods and its own big demand. Prices move every night, and big orders move the market against you."),
    ("phone", "noir-market/05_noirnet.jpg", "Trust no one", "Every morning the NOIRNET wire comes through: price shocks, gossip, and intel that's true exactly half the time."),
    ("phone", "noir-market/07_police.jpg", "Survive the streets", "Police stops, customs, debt collectors and gangs. Every encounter is a choice with visible odds: bribe, run, bargain, fight or go quietly."),
    ("phone", "noir-market/06_meeting.jpg", "Make an enemy", "Undercut your rival and they hold a grudge. Push hard enough and they call a meeting in a car park. Only one of you walks away."),
    ("phone", "noir-market/10_ending.jpg", "Choose your ending", "Retire to Spain, take over the city, leave the country or turn informant. Then read your case file and the verdict."),
  ],
  "aztlan-isle": [
    ("mac", "aztlan-isle/mac-01-island.jpg", "A whole island to shape", "Raise hills, carve rivers, plant forests and flowers, and watch the island change through day and night, the seasons and the weather."),
    ("phone", "aztlan-isle/phone-02-village.jpg", "A living village", "Every islander has a name, a home and a job. They farm, fish, carve stone, marry and raise children, and run for shelter when a storm rolls in."),
    ("phone", "aztlan-isle/phone-03-palace.jpg", "Build something grand", "Grow wood-and-thatch huts into a city of stepped pyramids, markets and fountains, crowned by Tlatoani's Palace."),
    ("phone", "aztlan-isle/phone-04-ancestors.jpg", "Honour the ancestors", "On spirit nights, the named ghosts of those you have lost return to walk among the paper flags and glowing candles."),
  ],
  "vanta-spatial": [
    ("mac", "vanta-spatial/galaxy.jpg", "A window, not a wallpaper", "Open the app and you're looking out into a deep, quiet starfield. Lean and look around, and everything shifts exactly as a real window would."),
    ("mac", "vanta-spatial/orbs.jpg", "Six spatial scenes", "Galaxy, Orbs, Tunnel, Rings, Grid Room and Pins, built for head tracking and ready the moment you open the app."),
    ("mac", "vanta-spatial/picker.jpg", "Eight colourways", "Porcelain, Midnight, Neon, Sunset, Mint, Graphite, your own colours, or Time of Day, which follows the sun."),
    ("mac", "vanta-spatial/library.jpg", "Any photo, now spatial", "Drop in a photo and VANTA Spatial works out its depth on your Mac, lifting the subject away from the background."),
  ],
  "alyve-wall": [
    ("phone", "alyve-wall/phone-1.jpg", "Twelve living styles", "Aurora, Lava Lamp, Bokeh, Starfield, Fireflies and more. Every one is drawn live, so you see exactly what you'll get."),
    ("mac", "alyve-wall/mac-2.jpg", "Sized for every Mac", "Export seamless MP4 loops for MacBook Air and Pro, QHD, 4K and 5K displays."),
    ("phone", "alyve-wall/phone-2.jpg", "Your colours", "Mix up to five colours, start from a hand-picked palette, or tap Surprise Me for something new."),
    ("phone", "alyve-wall/phone-3.jpg", "Your logo or a photo", "Drop in a transparent PNG and place it anywhere, or play the animation over a photo of your own."),
    ("mac", "alyve-wall/mac-4.jpg", "Make it yours", "Fine-tune speed, amount, size and glow, add an LED dot-screen texture, and choose a loop from 5 to 30 seconds."),
  ],
  "meetcost": [
    ("phone", "meetcost/home.jpg", "Know the cost before you book", "Your current meeting, the cost both ways and what you'd save, the moment you open the app."),
    ("phone", "meetcost/people.jpg", "Real salaries, real cost", "Add the people, their salaries and hours, the meeting length and preparation time. Employer on-costs are included."),
    ("phone", "meetcost/results.jpg", "Teams or face to face?", "Add travel, mileage, rooms and catering against any Teams cost, and get a clear lower-cost answer."),
    ("phone", "meetcost/saving.jpg", "See what you'd save", "The cost per attendee and per minute, and exactly how much the cheaper option saves."),
    ("phone", "live:meetcost", "Watch it tick", "With Pro, watch the cost tick up on screen, on your Lock Screen and in the Dynamic Island."),
    ("phone", "meetcost/themes.jpg", "Make it yours", "Eight colour palettes, each with a matching app icon."),
  ],
}

def showcase(a):
    kind, im = SHOWCASE[a["slug"]]
    if kind == "fan":
        inner = (f'<div class="fan-l" aria-hidden="true">{device("phone", im[0], "", lazy=False)}</div>'
                 f'<div class="fan-c">{device("phone", im[1], a["name"], lazy=False)}</div>'
                 f'<div class="fan-r" aria-hidden="true">{device("phone", im[2], "", lazy=False)}</div>')
    elif kind == "pair":
        inner = f'<div class="pair-m">{device("mac", im[0], a["name"] + " on the Mac", lazy=False)}</div><div class="pair-p">{device("phone", im[1], a["name"] + " on iPhone", lazy=False)}</div>'
    elif kind == "alyve":
        inner = f'<div class="pair-m">{alyve_mac()}</div><div class="pair-p">{alyve_phone()}</div>'
    elif kind == "icon":
        # Until screenshots arrive: the icon, large, floating in its own light.
        inner = f'<div class="icon-show"><img src="{a["icon"]}" alt="" width="512" height="512" /></div>'
    else:
        inner = f'<div class="solo-m">{vanta_mac()}</div>'
    return f'<div class="showcase {kind}" data-scroll="show"><div class="show-glow" aria-hidden="true"></div><div class="rig">{inner}</div></div>'

def tour(a):
    out = []
    if not TOUR.get(a["slug"]):
        return ""
    for i, (k, src, title, text) in enumerate(TOUR[a["slug"]]):
        flip = " flip" if i % 2 else ""
        wide = " wide" if k != "phone" else ""
        out.append(f"""        <article class="chapter{wide}{flip}" data-scroll>
          <div class="ch-media"><div class="ch-glow" aria-hidden="true"></div><div class="dev">{device(k, src, title)}</div></div>
          <div class="ch-text"><span class="ch-num">{i + 1:02d}</span><h3>{e(title)}</h3><p>{e(text)}</p></div>
        </article>""")
    return (f'      <section class="tour-sec" aria-label="A tour of {e(a["name"])}">\n<div class="tour">\n' + "\n".join(out)
            + "\n      </div>\n      </section>\n")

# ---------------------------------------------------------------- app pages

def app_page(a):
    kind = "Games" if a["kind"] == "game" else "Apps by Redhead Games"
    anchor = "games" if a["kind"] == "game" else "apps"
    feats = "".join(f'<div class="feature reveal"><span class="k" aria-hidden="true">{i + 1}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>' for i, (t, d) in enumerate(a["features"]))
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(ans)}</p></details>" for q, ans in a["faq"])
    demo = ""
    if a.get("demo") == "vanta":
        demo = f"""      <section aria-labelledby="demo-h">
        <p class="eyebrow">Try it</p>
        <h2 id="demo-h">Lean in. Look around.</h2>
        <p class="sub">Move your pointer over the scene (or drag on a phone) and the layers shift like a real window, with the clock tucked between them. On your Mac, VANTA Spatial does this with your head.</p>
        <div class="demo-wrap reveal">{vanta_mac()}</div>
      </section>
"""
    elif a.get("demo") == "alyve":
        demo = f"""      <section aria-labelledby="demo-h">
        <p class="eyebrow">See it move</p>
        <h2 id="demo-h">A wallpaper that's alive.</h2>
        <p class="sub">A glowing-blobs wallpaper, drawn live in your browser. ALYVE WALL draws twelve styles like this in your colours, then exports a seamless loop.</p>
        <div class="demo-wrap reveal">{alyve_phone()}</div>
      </section>
"""
    news = ""
    if a.get("news"):
        items = "".join(f"<li>{e(n)}</li>" for n in a["news"])
        news = f"""      <section aria-labelledby="news-h">
        <p class="eyebrow">What's new</p>
        <h2 id="news-h">{e(a['news_title'])}</h2>
        <div class="news reveal"><ul class="points">{items}</ul></div>
      </section>
"""
    studio = "Redhead Games" if a["kind"] == "game" else "Apps by Redhead Games"
    pro = extra(a["extra_html"]) + "\n" if a.get("extra_html") else ""
    out = head(f"{a['name']} — {a['tagline']} | {studio}", a["desc"], a["path"], extra(a["extra_css"]) if a.get("extra_css") else "",
               og_image=f"https://redhead.games{a['icon']}")
    out += f"""<body class="mood-{anchor}" style="--glow1: {a['card_tint']}">
  <canvas id="waves" aria-hidden="true"></canvas>
  <div class="glow" aria-hidden="true"></div>
  <div class="page">
{topbar(anchor, anchor)}
    <main id="main">
      <div class="app-hero hero" style="--tint: {a['tint']}">
        <p class="crumbs rise"><a href="/#{anchor}">{kind}</a></p>
        <img class="big-icon rise" src="{a['icon']}" alt="" width="128" height="128" />
        <h1 class="rise">{e(a['name'])}</h1>
        <p class="lede rise">{e(a['desc'])}</p>
        <div class="rise">{chips(a)}</div>
        <div class="cta rise">{badges(a)}</div>
        <p class="price rise">{e(a['price'])}</p>
      </div>

      {showcase(a)}

{tour(a)}
{demo}      <section aria-labelledby="feat-h">
        <p class="eyebrow">Features</p>
        <h2 id="feat-h">{e(a['tagline'])}</h2>
        <p class="sub"></p>
        <div class="features">{feats}</div>
      </section>

{pro}{news}      <section aria-labelledby="faq-h">
        <p class="eyebrow">Questions</p>
        <h2 id="faq-h">Good to know</h2>
        <p class="sub"></p>
        <div class="faq">{faq}</div>
      </section>

      <div class="closing reveal">
        <div class="orb" aria-hidden="true"></div>
        <img class="big-icon" src="{a['icon']}" alt="" width="74" height="74" style="border-radius:22.5%;object-fit:cover" />
        <h2>{e(a['name'])}</h2>
        <p class="sub">Need a hand, or found a bug? Every message gets read.</p>
        <div class="links-row">{badges(a)}<a class="ghost-btn" href="{a['support']}">Support</a><a class="ghost-btn" href="{a['privacy']}">Privacy</a></div>
      </div>
    </main>

{FOOTER}  </div>
{tail()}"""
    return out.replace('<p class="sub"></p>\n', "")

# ---------------------------------------------------------------- support & privacy

def doc_page(title, desc, path, body, current=""):
    out = head(f"{title} | Redhead Games", desc, path)
    out += f"""<body>
  <canvas id="waves" aria-hidden="true"></canvas>
  <div class="glow" aria-hidden="true"></div>
  <div class="page">
{topbar(current)}
    <main id="main">
      <article class="doc">
{body}
      </article>
    </main>

{FOOTER}  </div>
{tail()}"""
    return out

def app_rows(links):
    rows = []
    for a in APPS:
        l = links(a)
        rows.append(f'<li><img src="{a["icon"]}" alt="" width="52" height="52" /><div><strong>{e(a["name"])}</strong><span>{e(a["tagline"])}</span></div><span class="go-links">{l}</span></li>')
    return '<ul class="app-list">' + "".join(rows) + "</ul>"

def support():
    rows = app_rows(lambda a: f'<a href="{a["support"]}">Help</a><a href="{a["privacy"]}">Privacy</a>')
    body = f"""        <p class="eyebrow" style="text-align:left">Support</p>
        <h1>How can we help?</h1>
        <p class="lede">Redhead Games is one person, Ryan Mullen, so you'll hear back from the person who made the app. Every message gets read.</p>
        <div class="contact-card">
          <div><strong>Email support</strong><span>{EMAIL}</span></div>
          <a class="pill-btn" href="mailto:{EMAIL}?subject=Redhead%20Games%20support">Send an email</a>
        </div>
        <p class="meta">Tell us which app, your device and its iOS or macOS version, and what happened. A screenshot helps. Please never send passwords, payment card details or sign-in codes.</p>

        <h2>Help for each app</h2>
        {rows}

        <h2>Purchases and refunds</h2>
        <h3>Restore a purchase on a new device</h3>
        <p>Sign in with the Apple Account you bought it with, open the app and choose Restore Purchases. One-off purchases in Noir Market, Aztlan Isle, ALYVE WALL and VANTA Spatial come back free of charge.</p>
        <h3>Cancel a subscription</h3>
        <p>MeetCost Pro and ThinkSync Pro are subscriptions (ThinkSync Pro also comes as a one-off lifetime purchase). Cancel at any time in Settings, then your name, then Subscriptions, at least 24 hours before it renews.</p>
        <h3>Ask for a refund</h3>
        <p>Apple handles every payment, so refunds go through Apple at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. Redhead Games never sees your payment details.</p>

        <h2 id="meetcost">MeetCost</h2>
        <h3>What does Pro add?</h3>
        <p>A live cost timer on screen, on your Lock Screen and in the Dynamic Island, unlimited attendees and saved meetings, reusable attendee lists, and iCloud sync across your iPhone and iPad.</p>
        <h3>Where is my data?</h3>
        <p>Everything you enter stays on your device. Use Delete all saved data in Account to clear it. Summaries and PDFs never include individual salaries.</p>
        <h3>Something isn't adding up</h3>
        <p>Email us with the figures you entered (leave out real salaries) and what you expected to see. You can also open an issue on <a href="https://github.com/ryanmullenuk/meeting-cost/issues">GitHub</a>, but remember GitHub issues are public.</p>
        <p><a href="/apps/meetcost/privacy/">MeetCost privacy policy</a></p>

        <h2 id="thinksync">ThinkSync</h2>
        <h3>Plan your week</h3>
        <p>Tap a day to add a task. You can type a date and time in plain English, drag a task to another day, or swipe to complete it or move it to tomorrow. Use Calendar for the month view. The morning planner helps you pick three priorities, and the weekly recap shows how the week went. Go to Settings → Help to replay the guided tour.</p>
        <h3>Capture and sort thoughts</h3>
        <p>Put undated items in Thoughts. Tap the microphone or shake your iPhone to capture a thought by voice. Tidy lets you sort thoughts one card at a time; Unfold turns a note or pasted list into dated tasks. From another app, choose Share → ThinkSync to save a link or photo into Thoughts, today, tomorrow or a gift list.</p>
        <h3>Family and school letters</h3>
        <p>Turn on Parent mode in Settings → Family. The Family tab brings together recurring kit days, clubs, lunches, pick-ups and teacher notes. Tonight's Bag shows what to pack for the next school day. Colour-code each child and mark holidays and inset days so they're skipped. With Pro, you can add more children and use the school-letter scanner to read a letter you photograph.</p>
        <h3>Gift lists</h3>
        <p>Turn on Gift lists in Settings → Bottom bar, then open the Gift lists card in Thoughts. Save ideas with prices, links and notes, track bought and wrapped gifts, and set a budget per person. Pasting a shop link can fill in its title. One person's list is free; Pro adds more lists and the Face ID lock.</p>
        <h3>Daily Wins and Memento Mori</h3>
        <p>Settings → Daily Wins lets you choose a card, a pop-up, both or neither. Pro's Memento Mori view is the small skull beside the Thoughts title. It shows time remaining today and this year and can display an optional life-in-weeks grid. Turn it off in Settings → Thoughts.</p>
        <h3>Syncing between iPhone and iPad</h3>
        <p>ThinkSync syncs through your own iCloud. Make sure you're signed in to the same Apple Account on both devices and iCloud is turned on for ThinkSync in Settings.</p>
        <h3>Private thoughts</h3>
        <p>Hold the brain button for two seconds, then let go, to open them. They're encrypted on this device only and never sync, so there is no way to recover them if you forget your passcode and Face ID isn't set up. If your Pro subscription lapses you can still open and read the ones you've saved.</p>
        <h3>ThinkSync Pro and restoring purchases</h3>
        <p>Open Settings → ThinkSync Pro for monthly, yearly or one-off lifetime access. Pro includes private thoughts, the month view and calendar events, additional gift lists and family tools, unlimited Unfold, week templates, flexible repeats, weekly review, timed reminders, auto-rollover, daily notes, Apple Reminders, widgets, Siri and Shortcuts, focus sessions and extra colours and icons. Search, sync and backups are free.</p>
        <p>To restore access, select Restore Purchases in ThinkSync Pro using the Apple Account used to buy it. Manage recurring subscriptions in your device's Apple Account settings. Restoring Pro restores the purchase, not private thoughts or other local data.</p>
        <p><a href="/apps/thinksync/privacy/">ThinkSync privacy policy</a></p>

        <h2 id="vanta-spatial">VANTA Spatial</h2>
        <h3>Getting started</h3>
        <p>Open VANTA Spatial and you're already looking into a spatial scene. To use a photo, drag it in or click Add Photos, wait a moment while it's processed on your Mac, then press Start. Move your pointer, or turn on head tracking, to see the depth.</p>
        <h3>The free trial</h3>
        <p>The 7-day free trial doesn't renew and never charges you. After it, unlock Lifetime Access with a single one-time purchase. Moved to a new Mac? Open the paywall and click Restore Purchases.</p>
        <h3>The wallpaper isn't moving</h3>
        <p>Check VANTA Spatial is running (menu bar or Dock icon) and the wallpaper is started. Low Power Mode or the pause-on-battery setting can pause the animation.</p>
        <h3>I hid both the Dock and menu bar icons</h3>
        <p>Open VANTA Spatial again from Applications or Spotlight to bring back the settings window.</p>
        <h3>A photo looks flat</h3>
        <p>Photos with a clear foreground subject give the strongest 3D effect. iPhone Portrait photos use their own captured depth.</p>
        <p><a href="/apps/vanta-spatial/privacy/">VANTA Spatial privacy policy</a></p>"""
    return doc_page("Support", "Get help with Noir Market, Aztlan Isle, VANTA Spatial, ThinkSync, ALYVE WALL and MeetCost.", "/support/", body, "support")

def privacy_hub():
    rows = app_rows(lambda a: f'<a href="{a["privacy"]}">Privacy policy</a>')
    body = f"""        <p class="eyebrow" style="text-align:left">Privacy</p>
        <h1>Private by design.</h1>
        <p class="lede">None of our apps have ads, analytics, tracking or accounts. What you make in them stays on your device, or in your own iCloud where an app offers sync.</p>
        <h2>Each app's privacy policy</h2>
        {rows}
        <h2>This website</h2>
        <p>redhead.games doesn't use cookies, analytics or advertising, and it doesn't load anything from other companies. It's hosted on GitHub Pages, which, like any web host, may keep standard request logs such as IP addresses for security. See <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub's privacy statement</a>.</p>
        <p>The homepage remembers, for the current browser tab only, that you've already seen the logo animation, so it doesn't play again. Nothing is sent anywhere.</p>
        <h2>Contact</h2>
        <p>Questions about privacy? Email <a href="mailto:{EMAIL}?subject=Privacy">{EMAIL}</a>.</p>"""
    return doc_page("Privacy", "How Redhead Games apps and this website handle your data.", "/privacy/", body)

def meetcost_privacy():
    secs = [
      ("Who we are", "MeetCost is a calculator from Redhead Games that estimates and compares the cost of Microsoft Teams and face-to-face meetings. This notice explains how the iOS app handles information under UK data protection law, including the UK GDPR and the Data Protection Act 2018."),
      ("Calculations happen on your device", "Everything you type into the calculator is processed on your iPhone or iPad. MeetCost does not send your inputs, results or saved data to us or to any server we operate."),
      ("What is stored and where", "Saved meetings, saved attendee lists, the current calculator values and the timer are kept in the app's storage on this device. They remain until you delete them, use Delete all saved data in Account, or delete the app."),
      ("iCloud sync (Pro)", "For Pro subscribers, saved meetings and attendee lists are also stored in your private iCloud account using Apple's iCloud key-value storage, so they appear on your other devices. We cannot access this data. You can turn iCloud off for MeetCost in your device settings."),
      ("Calendar", "If you use Import from calendar, the app asks for calendar access and reads upcoming events on your device to fill in a meeting's name, length, attendee count and frequency. Calendar data is never sent anywhere."),
      ("Widgets and Live Activities", "The Home Screen widget and the Lock Screen timer show figures from your calculator. They are produced on your device and are not sent anywhere."),
      ("Emails and sharing", "Send opens your own mail app with a pre-filled message, or the system share sheet to share text, an image or a PDF. Nothing is sent until you choose to send it. Generated emails and summaries never include individual salary figures."),
      ("Purchases", "Pro subscriptions are processed by Apple. We do not receive your payment details. Apple tells the app only whether a subscription is active."),
      ("No tracking or advertising", "The app contains no advertising, no analytics and no third-party tracking, and it does not use advertising identifiers."),
      ("Your responsibilities", "If you enter information about other people, such as names or salaries, make sure you are allowed to use it for this purpose."),
      ("Your rights and contact", f"Because your data stays on your device, you can view, change or delete it at any time in the app. Questions about this notice can be sent to {EMAIL}. You may also complain to the Information Commissioner's Office (ico.org.uk)."),
    ]
    body = """        <p class="eyebrow" style="text-align:left">MeetCost</p>
        <h1>Privacy policy</h1>
        <p class="meta">Applies to the MeetCost app for iPhone and iPad.</p>
""" + "\n".join(f"        <h2>{e(h)}</h2>\n        <p>{e(t)}</p>" for h, t in secs) + """
        <p><a href="/apps/meetcost/">Back to MeetCost</a></p>"""
    return doc_page("MeetCost privacy policy", "How the MeetCost app handles your information.", "/apps/meetcost/privacy/", body)

def vanta_privacy():
    secs = [
      ("Photos stay on your Mac", "Photos you add are processed entirely on your Mac (depth estimation, layer separation and rendering). They are never uploaded anywhere."),
      ("Camera", "If you turn on head tracking, the camera is used on your Mac only to estimate where your head is. No images or video are recorded, saved or sent anywhere."),
      ("No accounts, analytics or tracking", "The app has no sign-in, no analytics, no advertising and no third-party SDKs."),
      ("Purchases", "The free trial and Lifetime Access are handled by Apple through the App Store. We never see your payment details. Apple's privacy policy applies to those transactions."),
      ("Settings", "Your preferences and processed wallpapers are stored in the app's container on your Mac and are removed when you delete the app."),
    ]
    body = """        <p class="eyebrow" style="text-align:left">VANTA Spatial</p>
        <h1>Privacy policy</h1>
        <p class="meta">Last updated 4 December 2026.</p>
        <p class="lede">VANTA Spatial does not collect, store, sell or share any personal data.</p>
""" + "\n".join(f"        <h2>{e(h)}</h2>\n        <p>{e(t)}</p>" for h, t in secs) + f"""
        <h2>Contact</h2>
        <p>Questions about privacy? Email <a href="mailto:{EMAIL}?subject=VANTA%20Spatial%20privacy">{EMAIL}</a>.</p>
        <p><a href="/apps/vanta-spatial/">Back to VANTA Spatial</a></p>"""
    return doc_page("VANTA Spatial privacy policy", "How VANTA Spatial handles your photos and camera.", "/apps/vanta-spatial/privacy/", body)

def thinksync_privacy():
    secs = [
      ("Your plans stay yours", "Tasks, thoughts, notes and settings are stored on your iPhone or iPad. ThinkSync does not send them to us or to any server we operate."),
      ("iCloud sync", "If iCloud is on, your plans sync between your devices through your own private iCloud account using Apple's CloudKit. We cannot access this data. You can turn iCloud off for ThinkSync in your device settings."),
      ("Private thoughts", "Private thoughts are encrypted on your device with a key kept in your device's Keychain. They never sync, never appear in search and never show in widgets."),
      ("Voice and Siri", "When you speak a thought, Apple's speech recognition turns it into text, on your device where possible. If you use Siri or Shortcuts, Apple handles that request. We never receive your recordings."),
      ("Calendar, Reminders and notifications", "If you allow it, ThinkSync reads your calendar events and Apple Reminders on your device to show them alongside your plans, and schedules reminders as local notifications. None of this leaves your device."),
      ("Shared items", "Text, links and photos you share into ThinkSync from other apps are stored in the app on your device."),
      ("Purchases", "ThinkSync Pro is processed by Apple. We never see your payment details. Apple tells the app only whether Pro is active."),
      ("No tracking or advertising", "No accounts, no advertising, no analytics and no third-party SDKs. ThinkSync does not use advertising identifiers."),
      ("Your rights and contact", f"Your data stays on your device and in your own iCloud, so you can view, change or delete it at any time, or delete the app. Questions about this notice can be sent to {EMAIL}. You may also complain to the Information Commissioner's Office (ico.org.uk)."),
    ]
    body = """        <p class="eyebrow" style="text-align:left">ThinkSync</p>
        <h1>Privacy policy</h1>
        <p class="meta">Applies to the ThinkSync app for iPhone and iPad. Last updated 17 December 2026.</p>
        <p class="lede">Redhead Games does not receive or collect your planner data through ThinkSync. Your device, your private iCloud account and the Apple services you choose to use handle data as described below.</p>
        <h2>Your plans stay yours</h2>
        <p>Tasks, thoughts, notes and settings are stored on your iPhone or iPad. ThinkSync does not send them to us or to any server we operate.</p>
        <h2>iCloud sync</h2>
        <p>If iCloud is on, your plans sync between your devices through your own private iCloud account using Apple&#x27;s CloudKit. We cannot access this data. You can turn iCloud off for ThinkSync in your device settings.</p>
        <h2>Private thoughts</h2>
        <p>Private thoughts are encrypted on your device with a key kept in your device&#x27;s Keychain. They never sync, never appear in search and never show in widgets.</p>
        <h2>Voice and Siri</h2>
        <p>When you speak a thought, Apple&#x27;s speech recognition turns it into text, on your device where possible. If you use Siri or Shortcuts, Apple handles that request. We never receive your recordings.</p>
        <h2>Calendar, Reminders and notifications</h2>
        <p>If you allow it, ThinkSync reads your calendar events and Apple Reminders on your device to show them alongside your plans, and schedules reminders as local notifications. None of this leaves your device.</p>
        <h2>Shared items</h2>
        <p>Text, links and photos you share into ThinkSync from other apps are stored in the app on your device.</p>
        <h2>School-letter scanning and the camera</h2>
        <p>If you choose to photograph a school letter in Family, ThinkSync uses the camera only for that scan. Redhead Games does not receive the letter or its contents.</p>

        <h2>Weather</h2>
        <p>Weather is off until you switch it on. ThinkSync then asks Apple Weather (WeatherKit) for the forecast using your approximate location, or a place you type in. Apple handles that request; Redhead Games does not receive your location. The forecast is cached on your device for up to three hours.</p>

        <h2>Gift-link previews</h2>
        <p>If you paste a shop link into a gift list, ThinkSync can request that page directly from your device to find its title. The shop's website receives the page request; it is not sent through a Redhead Games server.</p>

        <h2>Daily Wins and Memento Mori</h2>
        <p>Daily Wins can recognise progress from your tasks on your device. If you enter a birthday for the optional life-in-weeks view in Memento Mori, it stays on your device. If you choose to share a card or grid, it goes to the destination you choose.</p>

        <h2>Purchases</h2>
        <p>ThinkSync Pro is processed by Apple. We never see your payment details. Apple tells the app only whether Pro is active.</p>
        <h2>No tracking or advertising</h2>
        <p>No accounts, no advertising, no analytics and no third-party SDKs. ThinkSync does not use advertising identifiers.</p>
        <h2>Your rights and contact</h2>
        <p>Your data stays on your device and in your own iCloud, so you can view, change or delete it at any time, or delete the app. Questions about this notice can be sent to ryanmullenuk@yahoo.co.uk. You may also complain to the Information Commissioner&#x27;s Office (ico.org.uk).</p>
        <p><a href="/apps/thinksync/">Back to ThinkSync</a> · <a href="/support/#thinksync">ThinkSync support</a></p>"""
    return doc_page("ThinkSync privacy policy", "How the ThinkSync app handles your information.", "/apps/thinksync/privacy/", body)

def redirect(to):
    return f'<!doctype html><meta charset="utf-8"><title>Redhead Games</title><meta name="robots" content="noindex"><link rel="canonical" href="https://redhead.games{to}"><meta http-equiv="refresh" content="0; url={to}"><a href="{to}">Redhead Games</a>\n'

# ---------------------------------------------------------------- write

def write(rel, text):
    p = os.path.join(ROOT, rel.strip("/"), "index.html") if not rel.endswith(".html") else os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(text)
    print("wrote", os.path.relpath(p, ROOT))

if __name__ == "__main__":
    write("index.html", home())
    for a in APPS:
        write(a["path"], app_page(a))
    write("/support/", support())
    write("/privacy/", privacy_hub())
    write("/apps/meetcost/privacy/", meetcost_privacy())
    write("/apps/vanta-spatial/privacy/", vanta_privacy())
    write("/apps/thinksync/privacy/", thinksync_privacy())
    write("/games/", redirect("/#games"))
    write("/apps/", redirect("/#apps"))
