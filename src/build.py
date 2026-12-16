"""Builds the static preview. Photos: put <slot>.jpg in site/assets/img/ and run: python3 build.py"""
import os, re, shutil, html, json, sys, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from photos import PHOTOS
CRED = os.path.join(HERE, "credits.json")
CREDITS = json.load(open(CRED, encoding="utf-8")) if os.path.exists(CRED) else {}
OUT = os.path.join(HERE, "..", "site")
IMG = os.path.join(OUT, "assets", "img")
os.makedirs(IMG, exist_ok=True)
shutil.copy(os.path.join(HERE, "style.css"), os.path.join(OUT, "assets", "style.css"))
shutil.copy(os.path.join(HERE, "site.js"), os.path.join(OUT, "assets", "site.js"))

NAME = "Al Manasik Tours and Travels"
BN = "আল-মানাসিক ট্যুরস এন্ড ট্রাভেলস"
EMAIL = "al-manasiktours@gmail.com"
FB = "https://www.facebook.com/profile.php?id=61589787016274"
ADDR = "City Park, 2nd Floor, Bypass, Ramu, Cox's Bazar, Bangladesh"
PHONES = [("01815-859705","+8801815859705"),("01859-229201","+8801859229201")]  # from the opening banner
PHONE_HTML = " / ".join(f'<a href="tel:{t}">{d}</a>' for d,t in PHONES)
WA_URL = "https://wa.me/8801612917054"
MD = "Nurul Amin Muhammad Shafi"
MD_BN = "নুরুল আমিন মুহাম্মদ শফি"

P = dict(
 kaaba='<path d="M4 8l8-4 8 4v10l-8 3-8-3zM4 8l8 3 8-3M12 11v10M4 11.5l8 3 8-3"/>',
 dome='<path d="M4 21v-8h16v8M3 21h18M6 13c0-4 3-5 6-8 3 3 6 4 6 8M12 5V2M10 21v-3a2 2 0 014 0v3"/>',
 passport='<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="10" r="3.5"/><path d="M8.5 10h7M12 6.5v7M9 17h6"/>',
 map='<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2zM9 4v14M15 6v14"/>',
 globe='<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
 plane='<path d="M10.5 13.5L3 11l1.5-1.5 7 .5 5-5.500c1.500-1.500 4-1.500 3 .5l-5.500 6 .5 7L13 19.500 10.500 14 8 16.500V19l-1.500 1-1-3-3-1 1-1.500H6z"/>',
 bus='<rect x="4" y="4" width="16" height="13" rx="2"/><path d="M4 11h16M7 17v3M17 17v3M8 14h.01M16 14h.01"/>',
 train='<rect x="6" y="3" width="12" height="14" rx="3"/><path d="M6 10h12M9 14h.01M15 14h.01M9 17l-3 4M15 17l3 4"/>',
 ship='<path d="M3 17c2 2 4 2 6 0 2 2 4 2 6 0 2 2 4 2 6 0M5 15l-1-4 8-3 8 3-1 4M7 10V6h10v4M12 6V3"/>',
 hotel='<path d="M4 21V4h11v17M15 9h5v12M2 21h20M8 8h3M8 12h3M8 16h3"/>',
 event='<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M9 15l2 2 4-4"/>',
 guide='<circle cx="9" cy="7" r="3.500"/><path d="M3 21v-2c0-3 2.500-5 6-5s6 2 6 5v2M18 3v11M18 3l4 2-4 2"/>',
 van='<path d="M3 17V7h11l4 4 3 1v5h-3M8 17h6M3 11h15"/><circle cx="6" cy="17" r="2"/><circle cx="16" cy="17" r="2"/>',
 car='<path d="M5 17H3v-5l2-5h14l2 5v5h-2M9 17h6M3 12h18"/><circle cx="7" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
 chat='<path d="M4 5h16v11H9l-5 4zM8 9h8M8 12h5"/>',
 phone='<path d="M5 3h4l2 5-2.500 1.500a11 11 0 006 6L16 13l5 2v4a2 2 0 01-2 2A16 16 0 013 5a2 2 0 012-2z"/>',
 mail='<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 7 9-7"/>',
 pin='<path d="M12 21s7-6.500 7-12a7 7 0 00-14 0c0 5.500 7 12 7 12z"/><circle cx="12" cy="9" r="2.500"/>',
 fb='<path d="M14 21v-8h3l.5-3.500H14V7.500c0-1 .5-1.700 2-1.700h1.700V2.800A20 20 0 0015.300 2.600C13 2.600 11 4 11 7v2.500H8V13h3v8"/>',
 support='<path d="M4 14v-2a8 8 0 0116 0v2M4 14h3v5H5a1 1 0 01-1-1zM20 14h-3v5h2a1 1 0 001-1zM17 19c0 1.500-2 2-5 2"/>',
 grid='<path d="M4 4h6v6H4zM14 4h6v6h-6zM4 14h6v6H4zM14 14h6v6h-6z"/>',
 user='<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.500-6 8-6s8 2 8 6"/>',
 check='<circle cx="12" cy="12" r="9"/><path d="M8 12l3 3 5-6"/>',
 arrow='<path d="M5 12h14M13 6l6 6-6 6"/>',
 menu='<path d="M4 6h16M4 12h16M4 18h16"/>',
)
def icon(n): return f'<svg class="ico" viewBox="0 0 24 24" aria-hidden="true">{P[n]}</svg>'
def tbc(t): return f'<span class="tbc">{t}</span>'
def find(slot):
    for e in ("webp", "jpg", "jpeg", "png"):
        if os.path.exists(os.path.join(IMG, f"{slot}.{e}")): return f"assets/img/{slot}.{e}"
def remote(name, w=960):
    return "https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(name.replace(" ", "_")) + f"?width={w}"
def photo(slot, alt, cls=""):
    src = find(slot)
    if src: return f'<div class="photo {cls}"><img src="{src}" alt="{html.escape(alt)}" loading="lazy"></div>'
    web = ""
    if slot in PHOTOS:
        urls = [remote(n) for n in PHOTOS[slot]]
        web = f'<img class="web" src="{urls[0]}" data-next="{"|".join(urls[1:])}" alt="{html.escape(alt)}" loading="lazy">'
    return f'<div class="photo empty {cls}"><span>Photo: {alt}</span>{web}</div>'
def head(title, text="", center=False):
    return f'<div class="head {"center" if center else ""}"><h2 class="rule">{title}</h2>{f"<p>{text}</p>" if text else ""}</div>'
def sec(body, cls="", id=""):
    return f'<section class="sec {cls}"{f" id={chr(34)}{id}{chr(34)}" if id else ""}><div class="wrap">{body}</div></section>'
def btn(label, href, cls=""): return f'<a class="btn {cls}" href="{href}">{label}</a>'
def wa(cls="gold", label="WhatsApp inquiry"):
    return f'<a class="btn {cls}" href="{WA_URL}" target="_blank" rel="noopener" data-wa>{icon("chat")}{label}</a>'

# ---------- navigation ----------
NAV = [
 ("Home","index.html",[]),
 ("About Us","about-us.html",[("Mission","#mission"),("Vision","#vision"),("History","#history"),("Background","#background")]),
 ("Leadership","leadership.html",[("Managing Director","#managing-director"),("Administrative Staff","#administration"),("Finance Division","#finance"),("Operations Team","#operations")]),
 ("Visa Services","visa-services.html",[("Hajj","#hajj"),("Umrah","#umrah"),("Visa Processing","#visa-processing")]),
 ("Tour Packages","tour-packages.html",[("Domestic Tours","#domestic"),("International Tours","#international")]),
 ("Tickets","tickets.html",[("International Air Tickets","#international-air"),("Domestic Air Tickets","#domestic-air"),("Bus Tickets","#bus"),("Rail Tickets","#rail"),("Ship Tickets","#ship")]),
 ("Booking","booking.html",[("Air Ticket Booking","#air"),("Bus Ticket Booking","#bus"),("Rail Ticket Booking","#rail"),("Hotel Booking","#hotel")]),
 ("Other Services","other-services.html",[("Hotel Management","#hotel-management"),("Event Management","#event-management"),("Tourist Guide","#tourist-guide"),("Transport","#transport"),("Rent-a-Car","#rent-a-car")]),
 ("Gallery","gallery.html",[]),
 ("Contact","contact.html",[]),
]
def header(cur):
    items = ""
    for label, url, subs in NAV:
        s = "".join(f'<li><a href="{url}{a}">{l}</a></li>' for l, a in subs)
        c = ' aria-current="page"' if url == cur else ""
        items += f'<li class="{"has" if subs else ""}"><a href="{url}"{c}>{label}</a>{f"<ul class=sub>{s}</ul>" if subs else ""}</li>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span>{ADDR}</span><span>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></span></div></div>
<header class="brandrow"><div class="wrap">
<a class="brand" href="index.html"><img src="assets/logo-small.png" alt="{NAME} logo" width="76" height="76"><div><b>{NAME}</b><span lang="bn">{BN}</span></div></a>
<div class="btns"><a class="btn line" href="{FB}" target="_blank" rel="noopener">{icon("fb")}Facebook</a>{wa("", "WhatsApp inquiry")}</div>
<button class="btn menu-btn" type="button" aria-expanded="false" aria-controls="nav">{icon("menu")}<em>Menu</em></button>
</div></header>
<nav class="nav" id="nav" aria-label="Main"><div class="wrap"><ul>{items}</ul></div></nav>'''

def footer():
    li = lambda xs: "".join(f'<li><a href="{u}">{l}</a></li>' for l, u in xs)
    return f'''<footer><div class="wrap cols">
<div><img src="assets/logo-small.png" alt="{NAME} logo" width="116" height="116" loading="lazy"><p>{NAME} – Your Travel Partner for Hajj, Umrah and Beyond.</p></div>
<div><h3>Quick links</h3><ul>{li([("About Us","about-us.html"),("Leadership","leadership.html"),("Booking","booking.html"),("Gallery","gallery.html"),("Contact","contact.html")])}</ul></div>
<div><h3>Our services</h3><ul>{li([("Hajj","visa-services.html#hajj"),("Umrah","visa-services.html#umrah"),("Visa Processing","visa-services.html#visa-processing"),("Tour Packages","tour-packages.html"),("Tickets","tickets.html"),("Other Services","other-services.html")])}</ul></div>
<div><h3>Contact</h3><ul><li>{ADDR}</li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Phone: {PHONE_HTML}</li><li><a href="{FB}" target="_blank" rel="noopener">Facebook page</a></li></ul></div>
</div><div class="copy"><div class="wrap">© 2026 {NAME}. All rights reserved. · <a href="photo-credits.html">Photo credits</a></div></div></footer>
<nav class="dock" aria-label="Quick contact">
<a href="tel:{PHONES[0][1]}">{icon("phone")}Call</a>
<a href="{WA_URL}" target="_blank" rel="noopener" data-wa>{icon("chat")}<span data-wa-label>WhatsApp</span></a>
<a href="booking.html">{icon("plane")}Book inquiry</a></nav>'''

# ---------- forms ----------
def field(label, kind="text", req=False, opts=None, full=False, auto=""):
    r = " required" if req else ""
    i = "f" + re.sub(r"\W+", "-", label.lower())
    star = " *" if req else ""
    a = f' autocomplete="{auto}"' if auto else ""
    if opts: ctl = f'<select name="{label}"{r}><option value="">Choose one</option>' + "".join(f"<option>{o}</option>" for o in opts) + "</select>"
    elif kind == "area": ctl = f'<textarea name="{label}" rows="4"{r}></textarea>'
    else:
        m = ' min="1" inputmode="numeric"' if kind == "number" else ""
        ctl = f'<input type="{kind}" name="{label}"{r}{m}{a}>'
    return f'<label class="{"full" if full else ""}">{label}{star}{ctl}</label>'
def form(title, extra, fid):
    base = field("Full name", req=True, auto="name") + field("Mobile number", "tel", True, auto="tel") + field("Email", "email", auto="email")
    body = base + extra + field("Details", "area", full=True)
    body = re.sub(r'(<(?:input|select|textarea))', lambda m, c=iter(range(99)): f'{m.group(1)} id="{fid}-{next(c)}"', body)
    return f'''<form data-inquiry="{title}" id="{fid}"><h3>{title}</h3><div class="fields">{body}</div>
<button class="btn" type="submit">Prepare my inquiry</button>
<div class="result" hidden aria-live="polite"><p><b>Your message is ready but has not been sent.</b> Copy it and send it to {EMAIL} or through our Facebook page.</p>
<textarea rows="7" readonly aria-label="Your inquiry message"></textarea><div class="btns"><button class="btn" type="button" data-copy>Copy message</button><a class="btn line" data-mail href="mailto:{EMAIL}">Open email app</a><a class="btn line" data-send-wa target="_blank" rel="noopener" hidden>Send on WhatsApp</a><a class="btn line" href="{FB}" target="_blank" rel="noopener">Facebook page</a></div></div></form>'''
SERVICES = ["Hajj","Umrah","Visa processing","Domestic tour","International tour","Air ticket","Bus, rail or ship ticket","Hotel reservation","Other service"]
def contact_form(fid="contact-form"): return form("Travel inquiry", field("Service needed", req=True, opts=SERVICES), fid)
def location_sec():
    q = "https://www.google.com/maps/search/?api=1&query=City+Park+Ramu+Cox%27s+Bazar"
    emb = "https://maps.google.com/maps?q=City+Park,+Ramu,+Cox%27s+Bazar,+Bangladesh&t=m&z=15&output=embed&iwloc=near"
    rows = [("pin","Our Address",ADDR),
            ("phone","Contact Us",f'{PHONE_HTML}<br><a href="mailto:{EMAIL}">{EMAIL}</a>'),
            ("fb","Online &amp; Social",f'<a href="{FB}" target="_blank" rel="noopener">{NAME} on Facebook</a><br><a href="{WA_URL}" target="_blank" rel="noopener" data-wa><span data-wa-label>WhatsApp</span></a>')]
    items = '<ul class="loc-list">' + "".join(f'<li><span class="loc-ico">{icon(i)}</span><div><b>{k}</b><span>{v}</span></div></li>' for i,k,v in rows) + "</ul>"
    left = f'<div><span class="loc-pill">Visit us</span><h2 class="loc-title">Our Office Location</h2><p class="loc-sub">Visit our office in Ramu for Hajj, Umrah, visa and travel guidance, or get in touch with our team.</p>{items}<a class="btn loc-btn" href="{q}" target="_blank" rel="noopener">Get Directions on Google Maps{icon("arrow")}</a></div>'
    right = f'<div class="loc-map"><iframe title="Map of City Park, Ramu, Cox\'s Bazar" src="{emb}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>'
    return sec(f'<div class="loc-grid">{left}{right}</div>', "", "location")
def inquiry_sec():
    info = head("Send a Travel Inquiry","Tell us your destination, dates and number of travellers. Our team replies with available options.") + f'<div class="btns">{wa()}<a class="btn line" href="{FB}" target="_blank" rel="noopener">{icon("fb")}Facebook page</a></div><p class="note" style="margin-top:24px">Prefer to speak directly? Call us at {PHONE_HTML} or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'
    return sec(f'<div class="split"><div>{info}</div><div>{contact_form()}</div></div>', "cream", "inquiry")
def cta(t="Planning a journey?", s="Tell us where you want to go and when. Our team will reply with the available options."):
    return f'<section class="cta"><div class="wrap"><div><h2>{t}</h2><p>{s}</p></div><div class="btns">{btn("Send an inquiry","contact.html#inquiry","gold")}{wa("light")}</div></div></section>'
def page_hero(title, text):
    return f'<div class="page-hero"><div class="wrap"><p class="crumb"><a href="index.html">Home</a> / {title}</p><h1>{title}</h1><p>{text}</p></div></div>'
def jumps(url):
    subs = next(s for _, u, s in NAV if u == url)
    return '<div class="cream"><nav class="wrap jump" aria-label="On this page">' + "".join(f'<a href="{a}">{l}</a>' for l, a in subs) + "</nav></div>"

PAGES = {}
def page(file, title, desc, body): PAGES[file] = (title, desc, body)

# ---------- shared blocks ----------
def piccard(slot, name, text, label="View details", sample=True, href="contact.html#inquiry"):
    s = '<span class="sample">Sample destination</span>' if sample else ""
    return f'<article class="card pic">{photo(slot, name)}<div class="body">{s}<h3>{name}</h3><p>{text}</p><a class="more" href="{href}">{label}</a></div></article>'
DOM = [("dest-coxsbazar","Cox's Bazar","Sea beach, Marine Drive and the hills around Ramu."),
       ("dest-saintmartin","Saint Martin's Island","A coral island trip, subject to the travel season and government rules."),
       ("dest-sajek","Sajek Valley","Hill views and cloudy mornings in Rangamati."),
       ("dest-sylhet","Sylhet","Tea gardens, haors and clear rivers.")]
INT = [("dest-malaysia","Malaysia","City sights in Kuala Lumpur and island breaks."),
       ("dest-thailand","Thailand","Bangkok city tours and beach holidays."),
       ("dest-turkiye","Türkiye","Historic mosques and landmarks of Istanbul."),
       ("dest-dubai","Dubai, UAE","Modern skyline, desert trips and family attractions.")]
def cards(lst): return '<div class="grid" style="--c:4">' + "".join(piccard(*d) for d in lst) + "</div>"
OTHER = [("hotel","Hotel Management","hotel-management","Help with hotel arrangements and stay management for guests and groups."),
         ("event","Event Management","event-management","Planning support for gatherings, tours and occasions."),
         ("guide","Tourist Guide","tourist-guide","Guidance for travellers who want local help during a trip."),
         ("van","Transport Services","transport","Vehicle arrangements for airport transfers, tours and groups."),
         ("car","Rent-a-Car","rent-a-car","Car hire inquiries for personal, family and business travel.")]
def boxes(): return '<div class="boxes">' + "".join(f'<a href="other-services.html#{a}">{icon(i)}{t}</a>' for i,t,a,_ in OTHER) + "</div>"
def pilgrim(slot, alt, name, text, href):
    return f'<article class="pilgrim">{photo(slot, alt, "arch")}<div><h3>{name}</h3><p>{text}</p><p>Package price, dates, airline and hotel: {tbc("to be announced")}</p><div class="btns">{btn("Ask for package details","contact.html#inquiry")}<a class="btn line" href="{href}">About {name}</a></div></div></article>'

# ---------- home ----------
UPDATES = [
 dict(slot="update-victory-day-16dec", title="Victory Day — 16 December", expires="", badge="16 December · Notice",
      alt="Poster from Al Manasik Tours and Travels marking 16 December Victory Day (Bijoy Dibosh) with tribute to the martyrs and freedom fighters of the 1971 Liberation War.",
      lines=["Warm greetings on 16 December Victory Day (১৬ ডিসেম্বর বিজয় দিবস).","Heartfelt tribute to the martyrs and valiant freedom fighters of 1971.","Al Manasik Tours and Travels — City Park, 2nd Floor, Bypass, Ramu."],
      btn_label="Contact our office", q=""),
 dict(slot="offer-jeep", title="Tourist Jeep Service", expires="", badge="Service",
      alt="Flyer: Tourist Jeep Service with jeep rental, tour package, group and family trips. Contact 01619-553610 or 01870-092122.",
      lines=["Jeep rental for tours","Tour packages","Group and family trips"],
      btn_label="Ask about this service", q="Tourist Jeep Service"),
 dict(slot="offer-tour-27nov", title="One-day tour: Ramu – Bandarban – Ramu", expires="2026-11-27", badge="Tour date: 27 November",
      alt="Flyer: exclusive one-day tour Ramu to Bandarban and back on 27 November. Package price 1,299 taka, booking money 650 taka, booking closes 26 November.",
      lines=["Visits: Dhatu Jadi, Rajbihar, waterfall, Meghla, Nilachal","Package price: 1,299 taka. Booking money: 650 taka","Includes microbus transport, lunch and a tour guide","Booking closes 26 November"],
      btn_label="Ask about this tour", q="One-day tour Ramu-Bandarban-Ramu, 27 November"),
 dict(slot="offer-tour-20nov", title="One-day tour: Ramu – Bandarban – Ramu", expires="2026-11-20", badge="Tour date: 20 November 2026",
      alt="Flyer: one-day tour package Ramu to Bandarban and back on 20 November 2026, 7:30 am from City Park Ramu Bypass. Package price 1,299 taka, booking money 650 taka.",
      lines=["Departs 7:30 am from City Park, Ramu Bypass","Package price: 1,299 taka. Booking money: 650 taka","Includes microbus transport, lunch and a tour guide","Booking closed 18 November 2026"],
      btn_label="Ask about this tour", q="One-day tour Ramu-Bandarban-Ramu, 20 November"),
]
def updates():
    n = len(UPDATES); sl = ""
    for i, u in enumerate(UPDATES):
        src = find(u["slot"])
        exp = f' data-expires="{u["expires"]}"' if u["expires"] else ""
        badge = f'<p class="sample" style="align-self:flex-start">{u["badge"]}</p>' if u.get("badge") else ""
        href = f'contact.html?update={urllib.parse.quote_plus(u["q"])}#inquiry' if u.get("q") else "contact.html#inquiry"
        lbl = u.get("btn_label", "Send an inquiry")
        sl += f'''<article class="slide" role="group" aria-roledescription="slide" aria-label="Update {i+1} of {n}"{exp}>
<div class="shot"><div class="blur" style="background-image:url({src})"></div><img src="{src}" alt="{html.escape(u["alt"])}" {"" if i == 0 else 'loading="lazy"'}></div>
<div class="info"><h3>{u["title"]}</h3>{badge}<ul class="checks">{"".join(f"<li>{l}</li>" for l in u["lines"])}</ul>
<div class="btns"><a class="btn" href="{href}">{lbl}</a>{wa("line")}</div></div></article>'''
    ctl = f'''<div class="car-nav"><button class="car-btn prev" type="button" aria-label="Previous update">&#8249;</button><div class="dots" role="group" aria-label="Choose update">{"".join(f'<button type="button" aria-label="Show update {i+1}"></button>' for i in range(n))}</div><button class="car-btn next" type="button" aria-label="Next update">&#8250;</button></div>'''
    return sec(head("Latest Updates","Notices, announcements, offers and updates from our office.",True) +
        f'<div class="carousel" data-carousel aria-roledescription="carousel" aria-label="Latest updates"><div class="track" tabindex="0">{sl}</div>{ctl}</div>', "cream", "updates")

def home():
    bg = find("hero")
    layers = [bg] if bg else [remote(n, 1920) for n in PHOTOS["hero"]]
    style = ' style="background-image:' + ",".join(f"url('{u}')" for u in layers) + '"'
    hero = f'''<div class="hero"><div class="bg"{style}></div><div class="wrap"><div>
<h1>Your Trusted Partner for Hajj, Umrah &amp; Global Travel</h1>
<p>Making your journeys meaningful, comfortable, and memorable. Explore our travel services and let us help you plan your next journey.</p>
<div class="btns">{btn("Explore Our Services","#services","gold")}{btn("Contact Us","contact.html","light")}</div></div>
<div class="hero-emblem"><div><img src="assets/logo.png" alt="{NAME} emblem with mosque, Kaaba, globe and aircraft" width="640" height="637"></div></div></div></div>
<div class="quick"><div class="wrap">''' + "".join(f'<a href="{u}">{icon(i)}{t}</a>' for i,t,u in [("kaaba","Hajj","visa-services.html#hajj"),("dome","Umrah","visa-services.html#umrah"),("passport","Visa","visa-services.html#visa-processing"),("plane","Air tickets","booking.html#air"),("hotel","Hotels","booking.html#hotel")]) + "</div></div>"
    S = [("kaaba","Hajj Packages","Guidance and arrangements for your Hajj journey.","visa-services.html#hajj"),
         ("dome","Umrah Packages","Plan Umrah individually, with family or in a group.","visa-services.html#umrah"),
         ("passport","Visa Processing","Help with preparing and submitting visa applications.","visa-services.html#visa-processing"),
         ("map","Domestic Tour Packages","Trips to destinations across Bangladesh.","tour-packages.html#domestic"),
         ("globe","International Tour Packages","Holiday and group travel abroad.","tour-packages.html#international"),
         ("plane","Air Ticket Booking","Send your route and dates for domestic or international flights.","booking.html#air"),
         ("bus","Bus, Train & Ship Tickets","Ticket assistance for road, rail and water travel.","tickets.html#bus"),
         ("hotel","Hotel Reservations","Tell us your city, dates and room needs.","booking.html#hotel")]
    services = sec(head("Our Services","Complete travel solutions designed to make your journey easier.",True) + '<div class="grid" style="--c:4">' + "".join(
        f'<article class="card"><div class="badge">{icon(i)}</div><h3>{t}</h3><p>{d}</p><a class="more" href="{u}" aria-label="Learn more about {t}">Learn More</a></article>' for i,t,d,u in S) + "</div>", "", "services")
    hu = sec(head("Hajj &amp; Umrah","Prepare for your sacred journey with a team you can sit down and talk to in Ramu.") + '<div class="feature">' +
        pilgrim("hajj-kaaba","the Kaaba at Masjid al-Haram","Hajj","Talk to us early about registration, documents and the steps before departure.","visa-services.html#hajj") +
        pilgrim("umrah-nabawi","Masjid an-Nabawi in Madinah","Umrah","Share your preferred month, group size and stay requirements to receive options.","visa-services.html#umrah") + "</div>", "dark")
    tours = sec(head("Tour Packages","The destinations below are samples. Ask us about the places you want to visit.") +
        "<h3>Explore Bangladesh</h3>" + cards(DOM) + '<h3 style="margin-top:42px">Explore the World</h3>' + cards(INT) +
        f'<p style="margin-top:30px">{btn("See all tour packages","tour-packages.html")}</p>', "cream")
    W = [("support","Dedicated Customer Support","Speak with our team before you book and while you prepare."),
         ("grid","Complete Travel Solutions","Pilgrimage, visas, tickets, hotels and transport through one office."),
         ("user","Personalized Travel Assistance","Options based on your dates, budget and the people travelling."),
         ("check","Professional Travel Management","Your requirements and documents followed up in an organised way."),
         ("chat","Convenient Booking Support","Send an inquiry online, by email, on Facebook or at our office.")]
    why = sec('<div class="split"><div>' + head("Why Travel With Al Manasik?","We start by listening to what you need, then explain your choices clearly.") + photo("office","Inside the Al Manasik office in Ramu on opening day") + '</div><div class="why" style="grid-template-columns:1fr">' +
        "".join(f"<div>{icon(i)}<div><h3>{t}</h3><p>{d}</p></div></div>" for i,t,d in W) + "</div></div>")
    steps = sec(head("How Our Booking Process Works","",True) + '<ol class="steps">' + "".join(f"<li><h3>{t}</h3><p>{d}</p></li>" for t,d in [
        ("Contact Our Team","Visit the office or send us a message."),("Share Your Travel Requirements","Destination, dates, travellers and budget."),
        ("Receive Available Options","We reply with choices and what each includes."),("Confirm Your Booking","Check the terms, then confirm with our team.")]) + "</ol>", "cream")
    other = sec(head("Other Services","Support for the rest of your trip.",True) + boxes())
    partners = sec(head("Partner Agencies","",True) + '<ul class="partners">' + "".join(f"<li>{p}</li>" for p in ["Al-Ahli Business Association","Al-Gani","Jonony International","Diganta Travel Agency","Bin Shams","Akash Bari Holidays",'<span lang="ar" dir="rtl">وكالة مكة</span>']) + "</ul>", "cream")
    return hero + updates() + services + hu + tours + why + steps + other + partners + location_sec() + inquiry_sec()

page("index.html", f"{NAME} | Hajj, Umrah & Travel Agency in Ramu, Cox's Bazar",
     "Hajj, Umrah, visa processing, air, bus, rail and ship tickets, tour packages and hotel inquiries from Al Manasik Tours and Travels, Ramu, Cox's Bazar.", home())

# ---------- about ----------
page("about-us.html", f"About Us | {NAME}", "Background, mission, vision, history and objectives of Al Manasik Tours and Travels in Ramu, Cox's Bazar.",
 page_hero("About Us","A travel agency in Ramu, Cox's Bazar, serving pilgrims, tourists and business travellers.") + jumps("about-us.html") +
 sec(f'<div class="split"><div>{head("Company introduction")}<p>{NAME} (<span lang="bn">{BN}</span>) is a tours and travels agency. We help customers with Hajj and Umrah, visa processing, tour packages, tickets, hotel reservations and related travel services.</p><p>The agency was established on 22 May 2026 by {MD}, who also serves as Managing Director.</p></div>{photo("office-front","Entrance of the Al Manasik Tours and Travels office at City Park, Ramu")}</div>') +
 sec(f'<div class="split"><div>{head("Background")}<p>Travellers often have to visit several places to arrange a visa, a ticket, a hotel and transport. Al Manasik brings these inquiries together in one local office.</p><p>The name refers to <i>manasik</i>, the rites of Hajj and Umrah.</p></div><div id="history">{head("Company history")}<p><b>22 May 2026</b><br>Al Manasik Tours and Travels is established in Ramu, Cox\'s Bazar.</p><p>{tbc("Add later milestones as they happen")}</p>{photo("opening-banner","Grand opening banner of Al Manasik Tours and Travels, 22 May 2026","wide")}</div></div>',"cream","background") +
 sec('<div class="grid" style="--c:2"><article class="card" id="mission"><h2>Mission</h2><p>To help every customer travel with clear information, careful preparation and respectful service, with special care for those performing Hajj and Umrah.</p></article><article class="card" id="vision"><h2>Vision</h2><p>To be a travel agency that families in Cox\'s Bazar and beyond trust for pilgrimage and everyday travel.</p></article></div>') +
 sec(head("Business objectives") + '<ul class="checks"><li>Explain costs, inclusions and conditions before a customer confirms.</li><li>Support pilgrims with preparation and documents.</li><li>Offer visa, ticketing, hotel and tour services through one point of contact.</li><li>Promote travel to destinations within Bangladesh.</li><li>Build long-term relationships through dependable follow-up.</li></ul>',"cream") + cta())

# ---------- leadership ----------
def profile(slot, name, role, bio):
    return f'<article class="card pic">{photo(slot, role)}<div class="body"><h3>{name}</h3><p>{bio}</p></div></article>'
def team(title, id, slug, roles, cls=""):
    return sec(head(title) + '<div class="grid">' + "".join(profile(f"team-{slug}-{n+1}", tbc("Name to be added"), r, r) for n, r in enumerate(roles)) + "</div>", cls, id)
page("leadership.html", f"Leadership & Team | {NAME}", "Meet the Managing Director and teams of Al Manasik Tours and Travels.",
 page_hero("Leadership","The people responsible for your travel arrangements.") + jumps("leadership.html") +
 sec(f'<div class="split"><div style="max-width:400px">{photo("managing-director", "Portrait of " + MD + ", Managing Director", "arch")}</div><div>{head("Managing Director")}<h3>{MD}</h3><p lang="bn">{MD_BN}</p><p>Founder and Managing Director of {NAME}, established on 22 May 2026.</p><p>{tbc("Biography and message to be supplied")}</p>{btn("Contact the office","contact.html")}</div></div>',"","managing-director") +
 team("Administrative Staff","administration","admin",["Office administrator","Customer service officer","Documentation officer"],"cream") +
 team("Finance Division","finance","finance",["Finance in-charge","Accounts officer"]) +
 team("Operations Team","operations","ops",["Hajj and Umrah coordinator","Ticketing officer","Tour coordinator"],"cream") + cta("Need to speak with someone?","Send a message and the right person will follow up."))

# ---------- visa ----------
def visa_block(id, title, paras, docs, slot, alt, cls):
    return sec(f'<div class="split"><div>{head(title)}{paras}{btn("Send " + title + " inquiry","contact.html#inquiry")}</div><div>{photo(slot, alt) if slot else ""}<h3 style="margin-top:24px">Required documents</h3><ul class="checks">' + "".join(f"<li>{d}</li>" for d in docs) + '</ul><p class="note">This list is a general guide. Please confirm current requirements with our office before submitting anything.</p></div></div>', cls, id)
page("visa-services.html", f"Hajj, Umrah & Visa Services | {NAME}", "Hajj and Umrah information, visa processing support and a guide to commonly required documents.",
 page_hero("Visa Services","Hajj, Umrah and visa processing support.") + jumps("visa-services.html") +
 visa_block("hajj","Hajj",f'<p>Hajj is performed in the month of Dhul Hijjah and requires registration well in advance under the rules of the Bangladesh and Saudi authorities.</p><p>Contact us to learn about the current registration timeline and what to prepare.</p><p>Packages: {tbc("price, dates, airline and hotel to be announced")}</p>',["Valid passport","National ID card or birth registration certificate","Recent passport-size photographs","Health and vaccination certificates as required","Hajj registration details"],"hajj-kaaba","pilgrims around the Kaaba","") +
 visa_block("umrah","Umrah",f'<p>Umrah can be performed during most of the year. Entry dates are set by Saudi authorities and may pause around the Hajj season.</p><p>Tell us your preferred travel month, number of travellers and room preference.</p><p>Packages: {tbc("price, dates, airline and hotel to be announced")}</p>',["Passport, usually with at least six months of validity","Recent photograph to the required specification","National ID card or birth registration certificate","Vaccination certificate as required","Relationship documents for family members, if asked"],"umrah-nabawi","Masjid an-Nabawi","cream") +
 visa_block("visa-processing","Visa Processing",f'<p>Tell us the country, the purpose of travel and your planned dates. We will explain the documents and steps for your application.</p><p>Visa approval and processing time are decided by the embassy or immigration authority and cannot be guaranteed.</p><p>Countries handled: {tbc("list to be supplied")}</p>',["Valid passport","Photographs in the embassy format","Completed application form","Bank statement or proof of funds, where required","Profession documents and invitation letter, where required"],"visa-passport","passport and travel documents","") + cta("Not sure which documents you need?","Ask before you prepare them."))

# ---------- tours ----------
def tourgrid(lst):
    return '<div class="grid" style="--c:2">' + "".join(f'<article class="card pic">{photo(s,n)}<div class="body"><span class="sample">Sample destination</span><h3>{n}</h3><p>{d}</p><p>Duration: {tbc("to be set")}<br>Price: {tbc("on inquiry")}<br>Includes: {tbc("to be set")}</p><a class="btn" href="contact.html#inquiry">Inquire about this trip</a></div></article>' for s,n,d in lst) + "</div>"
page("tour-packages.html", f"Domestic & International Tour Packages | {NAME}", "Ask about tours within Bangladesh and abroad. Sample destinations; packages arranged on inquiry.",
 page_hero("Tour Packages","Choose a destination or tell us your own plan.") + jumps("tour-packages.html") +
 sec(head("Domestic Tours","Explore Bangladesh. These are sample destinations, not confirmed packages.") + tourgrid(DOM),"","domestic") +
 sec(head("International Tours","Explore the world. Visa rules apply to each destination.") + tourgrid(INT),"cream","international") + cta("Want a different destination?","We can discuss a plan for your family or group."))

# ---------- tickets ----------
T = [("international-air","International Air Tickets","plane","ticket-intl","an international passenger aircraft","Flights from Bangladesh to destinations abroad. Send your route, dates, passenger count and preferred class.","air"),
     ("domestic-air","Domestic Air Tickets","plane","ticket-domestic","a domestic flight at Cox's Bazar airport","Flights within Bangladesh, including routes to and from Cox's Bazar.","air"),
     ("bus","Bus Tickets","bus","ticket-bus","an intercity coach in Bangladesh","Intercity bus ticket requests. Tell us your route, date and seat preference.","bus"),
     ("rail","Rail Tickets","train","ticket-rail","a Bangladesh Railway train","Train ticket assistance, subject to railway rules and seat availability.","rail"),
     ("ship","Ship Tickets","ship","ticket-ship","a passenger ship in the Bay of Bengal","Passenger ship and launch ticket requests, subject to season and operator schedules.","")]
page("tickets.html", f"Air, Bus, Rail & Ship Tickets | {NAME}", "Request international and domestic air tickets, bus, rail and ship tickets in Ramu, Cox's Bazar.",
 page_hero("Tickets","Send your route and date. We reply with available options and fares.") + jumps("tickets.html") +
 "".join(sec(f'<div class="split"><div><div class="badge">{icon(i)}</div><h2>{t}</h2><p>{d}</p>' + btn("Request " + t.replace(" Tickets"," ticket").lower().replace("international","International").replace("domestic","Domestic"), f"booking.html#{b}" if b else "contact.html#inquiry") + f'</div>{photo(s,a)}</div>', "cream" if n%2 else "", id) for n,(id,t,i,s,a,d,b) in enumerate(T)) + cta("Travelling soon?","Fares and seats change quickly, so contact us early."))

# ---------- booking ----------
def route(extra): return field("From", req=True) + field("To", req=True) + field("Travel date","date",True) + extra + field("Passengers","number",True)
B = [("air","Air Ticket Booking","plane", route(field("Return date","date") + field("Class",opts=["Economy","Premium economy","Business"]))),
     ("bus","Bus Ticket Booking","bus", route(field("Seat type",opts=["Non-AC","AC","Sleeper"]))),
     ("rail","Rail Ticket Booking","train", route(field("Seat type",opts=["Shovan","Snigdha","AC seat","AC berth"]))),
     ("hotel","Hotel Booking","hotel", field("City or area",req=True)+field("Check-in","date",True)+field("Check-out","date",True)+field("Rooms","number",True)+field("Guests","number",True))]
page("booking.html", f"Ticket & Hotel Booking Inquiry | {NAME}", "Send an air, bus, rail ticket or hotel booking inquiry to Al Manasik Tours and Travels.",
 page_hero("Booking","These are inquiry forms. A booking is confirmed only after our team replies and you agree to the details.") + jumps("booking.html") +
 "".join(sec(f'<div class="split" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))"><div><div class="badge">{icon(i)}</div><h2>{t}</h2><p>Fill in your requirements. Fields marked * are needed to check availability.</p></div>{form(t.replace("Booking","inquiry"), ex, id+"-form")}</div>', "cream" if n%2==0 else "", id) for n,(id,t,i,ex) in enumerate(B)))

# ---------- other ----------
OS = ["other-hotel","other-event","other-guide","other-transport","other-car"]
ALT = ["a hotel reception","an organised event","a tour guide with travellers","a passenger van","a rental car"]
page("other-services.html", f"Hotel, Event, Guide & Transport Services | {NAME}", "Hotel management, event management, tourist guide, transport and rent-a-car services.",
 page_hero("Other Services","Hotel, event, guide and transport support.") + jumps("other-services.html") +
 "".join(sec(f'<div class="split"><div><div class="badge">{icon(i)}</div><h2>{t}</h2><p>{d}</p><p>Service area and rates: {tbc("to be supplied")}</p>{btn("Ask about " + t,"contact.html#inquiry")}</div>{photo(OS[n],ALT[n])}</div>', "cream" if n%2 else "", a) for n,(i,t,a,d) in enumerate(OTHER)) + cta())

# ---------- gallery ----------
def gal(items): return '<div class="grid">' + "".join(photo(s,a) for s,a in items) + "</div>"
page("gallery.html", f"Photo Gallery | {NAME}", "Photos of travel destinations, Hajj and Umrah, agency activities and events.",
 page_hero("Gallery","Destinations, pilgrimage and moments from our work.") +
 sec(head("Hajj and Umrah") + gal([("hajj-kaaba","the Kaaba"),("umrah-nabawi","Masjid an-Nabawi"),("gallery-hajj-3","pilgrim group travel")])) +
 sec(head("Travel destinations") + gal([(s,n) for s,n,_ in (DOM+INT)[:6]]),"cream") +
 sec(head("Agency activities") + gal([("gallery-activity-1","Four team members in Al Manasik caps and ID cards"),("gallery-activity-2","Team and guests gathered in front of the opening banner"),("gallery-activity-3","Three guests seated in the office beneath the opening banner")])) +
 sec(head("Events and travel experiences") + gal([("gallery-event-1","Opening day prayer inside the office"),("gallery-event-2","Cake cutting at the opening ceremony"),("gallery-event-3","Opening banner with balloons on the office wall")]),"cream") + cta())

# ---------- contact ----------
page("contact.html", f"Contact Us | {NAME}", "Contact Al Manasik Tours and Travels at City Park, Ramu, Cox's Bazar by email, Facebook or inquiry form.",
 page_hero("Contact","Visit, write or send your travel requirements.") + location_sec() + inquiry_sec())

# ---------- photo credits ----------
def credit(slot, names):
    c = CREDITS.get(slot)
    if c: return f'<li><a href="{c["page"]}">{html.escape(c["file"])}</a>, {html.escape(c["author"] or "author on file page")}, {html.escape(c["license"] or "licence on file page")}</li>'
    if find(slot): return ""
    n = names[0]
    return f'<li><a href="https://commons.wikimedia.org/wiki/File:{urllib.parse.quote(n.replace(" ", "_"))}">{html.escape(n)}</a></li>'
page("photo-credits.html", f"Photo Credits | {NAME}", "Sources and licences of photographs used on this website.",
 page_hero("Photo Credits","General photographs come from Wikimedia Commons. Each link opens the photo page with its author and licence.") +
 sec('<ul class="checks">' + "".join(credit(k, v) for k, v in PHOTOS.items()) + "</ul>"))

# ---------- write ----------
FONTS = "https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700&family=Philosopher:wght@400;700&family=Hind+Siliguri:wght@400;500;600;700&family=Mulish:wght@400;500;600;700&display=swap"
for f, (title, desc, body) in PAGES.items():
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="assets/logo-small.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
{header(f)}
<main id="main">
{body}
</main>
{footer()}
<script src="assets/site.js"></script>
</body>
</html>
'''
    open(os.path.join(OUT, f), "w", encoding="utf-8").write(doc)
print("built", len(PAGES), "pages")
