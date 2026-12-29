"""
Builds the Vichar Manch website into ./site

    python build_site.py

Edit the DATA section below (phones, clients, services, videos, photos) and
re-run. Every page shares one header, footer and contact block, so a change
here updates the whole site.
"""
import html
import json
import os
import urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")

# =============================================================== DATA ======
NAME = "Vichar Manch"
FULL_NAME = "Vichar Manch – The Nukkad Natak Team"
EMAIL = "vicharmanch04@gmail.com"
PHONES = [  # (digits for links, display)
    ("8169184646", "+91 81691 84646"),
    ("8796257902", "+91 87962 57902"),
]
# ---- Social media & WhatsApp: the ONE place to edit (#23) --------------------
# Every social icon on the site (header menu, homepage, contact page, footer),
# the floating WhatsApp button and the search-engine data read from here.
WHATSAPP = "918169184646"  # WhatsApp Business number, country code first, digits only
WHATSAPP_MESSAGE = ("Hello Vichar Manch, I visited your website and would like to know more about "
                    "your Corporate Nukkad Natak and Awareness Campaign services.")
YOUTUBE = "https://www.youtube.com/@Vicharmanchnukkadnatakteam"
INSTAGRAM = "https://www.instagram.com/vicharmanch04/"
LINKEDIN = "https://www.linkedin.com/company/145587917/"  # public page, not the /admin/ dashboard link
YOUTUBE_HANDLE = "@" + YOUTUBE.rsplit("@", 1)[1]
WHATSAPP_URL = f"https://wa.me/{WHATSAPP}?text={urllib.parse.quote(WHATSAPP_MESSAGE)}"
SOCIALS = [  # (icon, label, url) in display order
    ("instagram", "Instagram", INSTAGRAM),
    ("linkedin", "LinkedIn", LINKEDIN),
    ("youtube", "YouTube", YOUTUBE),
    ("whatsapp", "WhatsApp", WHATSAPP_URL),
]
SITE_URL = "https://vicharmanchnukkadnatak.in"  # the live address (custom domain on GitHub Pages)

# ---- Google -----------------------------------------------------------------
GTM_ID = "GTM-5HQBZFD5"  # Google Tag Manager container (#20); set GA4 up inside GTM. "" = off
GOOGLE_VERIFY_FILE = "google7fe1259635d86cc8.html"  # Search Console ownership file (#19)

STATS = [("150+", "Trained artists"), ("150+", "Cities across India"),
         ("20–30 min", "Per performance"), ("Multilingual", "Hindi, English & local languages")]

CLIENTS = [
    ("Tata", "Conglomerate"), ("HPCL", "Oil & gas"), ("BPCL", "Oil & gas"),
    ("Yes Bank", "Banking"), ("Asian Paints", "Manufacturing"), ("NSDL", "Financial services"),
    ("Aditya Birla Group", "Conglomerate"), ("Häfele", "Hardware & fittings"), ("Hero", "Automotive"),
    ("John Cockerill", "Engineering"), ("Seamex", "Services"), ("Hindustan Platinum", "Precious metals"),
    ("Swiss Re", "Reinsurance"), ("Inventia", "Healthcare"),
]

# ---- YouTube videos: the ONE list to edit (#18) -------------------------------
# To add a video, copy one entry and change it:
#   url   - any YouTube link (youtu.be/..., youtube.com/watch?v=..., /shorts/...)
#   title - shown under the thumbnail
#   about - one short line on what the video is about / what it is for
#   tag   - (optional) short label used where videos appear on other pages
#   uploaded, duration - (optional) from YouTube; let Google show the video in search
# The Videos page shows every entry, in this order (newest first).
VIDEO_LIST = [
    {"url": "https://youtu.be/ZhKOpwPU5Lg", "uploaded": "2026-11-04T18:55:21-08:00", "duration": "PT21M10S",
     "title": "Where Values Come Alive",
     "about": "Company values like honesty, respect and teamwork brought to life for the Hindustan Platinum team.",
     "tag": "Hindustan Platinum · values & culture play"},
    {"url": "https://youtu.be/qHWdW-m7j_0", "uploaded": "2026-11-04T06:35:30-08:00", "duration": "PT13M15S",
     "title": "Women Safety Awareness Play",
     "about": "A rehearsal of our women's safety play: why speaking up matters and how everyone can help.",
     "tag": "Rehearsal"},
    {"url": "https://youtu.be/gt7EYAoapiI", "uploaded": "2026-11-04T06:08:12-08:00", "duration": "PT19M35S",
     "title": "POSH Awareness Play",
     "about": "POSH for Aditya Birla Group: recognising harassment, speaking up and building a respectful workplace.",
     "tag": "Aditya Birla Group"},
    {"url": "https://youtu.be/7sW5ql3PZnI", "uploaded": "2026-11-01T06:54:37-08:00", "duration": "PT18M28S",
     "title": "Swachhta Abhiyan Nukkad Natak",
     "about": "A street play on cleanliness: right waste disposal, wet and dry segregation, clean neighbourhoods.",
     "tag": "Cleanliness awareness"},
    {"url": "https://youtu.be/ywnGltRBOvc", "uploaded": "2026-10-26T04:34:52-07:00", "duration": "PT10M21S",
     "title": "Cleanliness Awareness Campaign",
     "about": "A public awareness campaign on cleanliness, performed as a nukkad natak.",
     "tag": "Cleanliness awareness"},
    {"url": "https://youtu.be/T2Czo59FmxE", "uploaded": "2026-10-25T22:30:11-07:00", "duration": "PT13M52S",
     "title": "Corporate Nukkad Natak – POSH",
     "about": "A corporate POSH awareness performance for the John Cockerill team.",
     "tag": "John Cockerill"},
    {"url": "https://youtu.be/_SdzBek0SfM", "uploaded": "2026-10-25T22:21:29-07:00", "duration": "PT13M55S",
     "title": "Vichar Manch Short Film",
     "about": "A short film featuring Vichar Manch artists, bringing a story to life through theatre and cinema.",
     "tag": "Short film"},
    {"url": "https://youtu.be/WOdQNi8D4rE", "uploaded": "2026-10-22T02:17:45-07:00", "duration": "PT8M49S",
     "title": "POSH Awareness Nukkad Natak",
     "about": "POSH awareness for corporate professionals: workplace safety, boundaries and respectful behaviour.",
     "tag": "Hindustan Platinum"},
    {"url": "https://youtu.be/mkxtY8oDsKo", "uploaded": "2026-10-22T02:17:17-07:00", "duration": "PT8M2S",
     "title": "POSH Awareness Nukkad Natak",
     "about": "A POSH awareness performance at Hindustan Platinum for corporate and white-collar teams.",
     "tag": "Hindustan Platinum"},
]


def youtube_id(url):
    """Extract the 11-character video id from any common YouTube URL."""
    import re
    m = re.search(r"(?:youtu\.be/|v=|/shorts/|/embed/|/live/)([A-Za-z0-9_-]{11})", url)
    if not m:
        raise ValueError(f"Not a YouTube video URL: {url}")
    return m.group(1)


# id -> (title, tag) lookup used by the smaller video sections on other pages
VIDEOS = {youtube_id(v["url"]): (v["title"], v.get("tag", "")) for v in VIDEO_LIST}
# videos shown in the Our Work page's video section (unchanged by #18)
GALLERY_VIDEO_IDS = ["ZhKOpwPU5Lg", "gt7EYAoapiI", "mkxtY8oDsKo", "T2Czo59FmxE", "7sW5ql3PZnI", "qHWdW-m7j_0"]

# (file, caption, sub-caption, filter categories)
# The first 6 also appear on the home page (the first one large).
PHOTOS = [
    ("plant-hall-performance-3.jpg", "Live for the plant workforce", "Performance in the plant hall", "performance industrial"),
    ("bpcl-mumbai-refinery.jpg", "BPCL", "Mumbai Refinery", "industrial"),
    ("asian-paints-stage.jpg", "Asian Paints", "On stage at a company event", "performance corporate"),
    ("office-floor-performance-2.jpg", "Right on the office floor", "No stage needed", "performance corporate"),
    ("hafele-warehouse.jpg", "Häfele", "With the warehouse team", "industrial"),
    ("hindustan-platinum.jpg", "Hindustan Platinum", "Corporate campaign", "corporate"),
    ("plant-hall-performance-1.jpg", "Every shift, every worker", "Performance in the plant hall", "performance industrial"),
    ("hafele-lean-corner.jpg", "Häfele", "Session at the Lean Corner", "performance corporate"),
    ("stage-performance-1.jpg", "Big-stage performance", "Company event", "performance corporate"),
    ("plant-hall-performance-2.jpg", "Song, rhythm and story", "Performance in the plant hall", "performance industrial"),
    ("stage-event-audience.jpg", "Facing a full house", "Large audience event", "performance corporate"),
    ("asian-paints-khandala.jpg", "Asian Paints", "Khandala", "corporate team"),
    ("plant-hall-performance-4.jpg", "Audience in the round", "Performance in the plant hall", "performance industrial"),
    ("office-floor-performance-1.jpg", "Office-floor performance", "Employees at their desks", "performance corporate"),
    ("plant-floor-quality-campaign.jpg", "On the plant floor", "Quality & safety campaign", "industrial team"),
    ("john-cockerill.jpg", "John Cockerill", "Site visit & performance", "industrial"),
    ("hafele.jpg", "Häfele", "Corporate campaign", "corporate"),
    ("aditya-birla-seamex.jpg", "Aditya Birla Group | Seamex", "POSH awareness", "corporate"),
    ("team-with-client-staff-2.jpg", "With the client's team", "Campaign day", "industrial team"),
    ("team-with-client-staff.jpg", "With the client's plant team", "Campaign day", "industrial team"),
    ("nsdl-1.jpg", "NSDL", "Corporate campaign", "corporate"),
    ("nsdl-2.jpg", "NSDL", "Corporate campaign", "corporate"),
    ("team-dhol.jpg", "The Vichar Manch team", "Ready to perform", "team"),
    ("office-session-1.jpg", "With the whole team", "After an office session", "team corporate"),
    ("office-session-2.jpg", "Office performance", "A scene in progress", "performance corporate"),
    ("office-session-3.jpg", "Office performance", "Acting out the conflict", "performance corporate"),
    ("office-session-4.jpg", "Office performance", "Close to the audience", "performance corporate"),
    ("office-session-5.jpg", "Office performance", "Making the point", "performance corporate"),
    ("courtyard-performance-1.jpg", "With the audience", "Group photo after the show", "team corporate"),
    ("courtyard-performance-2.jpg", "Courtyard performance", "Audience gathered outdoors", "performance corporate"),
    ("courtyard-performance-3.jpg", "Courtyard performance", "A full courtyard", "performance corporate"),
    ("courtyard-performance-4.jpg", "Courtyard performance", "Watching from all sides", "performance corporate"),
    ("courtyard-performance-5.jpg", "Courtyard performance", "In the round", "performance corporate"),
    ("courtyard-performance-6.jpg", "Courtyard performance", "Opening the play", "performance corporate"),
    ("courtyard-performance-7.jpg", "Courtyard performance", "Artists facing the audience", "performance corporate"),
]

THEMES = ["Workplace Safety", "Road Safety", "POSH & Workplace Behaviour", "Cyber Awareness",
          "Financial Awareness", "Vigilance Awareness", "Health & Hygiene", "Women Safety",
          "Swachhta (Cleanliness)", "Water Conservation", "Environment & CSR", "Other Social Issues"]

SERVICES = [
    {
        "slug": "plant-mine-safety-plays",
        "title": "Plant & Mine Safety Plays",
        "nav": "Plant & Mine Safety",
        "icon": "helmet",
        "img": "john-cockerill.jpg",
        "short": "Working at height, confined space, LOTO, vehicle movement, fire safety, housekeeping and PPE — acted out where the risk actually lives.",
        "seo_title": "Industrial Safety Nukkad Natak – Plant & Mine Safety Plays",
        "seo": "Industrial safety nukkad natak for plants, mines and factories: working at height, confined space, LOTO, fire safety and PPE awareness street plays across India.",
        "intro": [
            "Safety rules are usually known. What fails is the moment someone decides a shortcut is fine “just this once”. Our safety plays put that moment in front of the workforce — the skipped harness, the bypassed lock, the missing permit — and show what follows, in a language and setting every worker recognises.",
            "Performances happen right on site: at the gate, in the canteen, near the shop floor or in an open yard. No stage, no sound rig, no disruption to operations.",
        ],
        "topics": ["Working at height", "Confined space entry", "Lockout-tagout (LOTO)",
                   "Mobile equipment & vehicle movement", "Fire safety & emergency response",
                   "Housekeeping", "PPE discipline", "Permit-to-work"],
        "good_for": ["National Safety Week", "Plant safety drives & audits", "Induction of new workers",
                     "Post-incident awareness", "Shift-wise coverage of the full workforce"],
    },
    {
        "slug": "road-safety-contractor-awareness",
        "title": "Road Safety & Contractor Awareness",
        "nav": "Road Safety & Contractors",
        "icon": "truck",
        "img": "bpcl-mumbai-refinery.jpg",
        "short": "Safe loading and unloading, driving discipline and site rules for contract workers, drivers and transporters.",
        "seo_title": "Road Safety Nukkad Natak & Contractor Safety Awareness",
        "seo": "Road safety nukkad natak and contractor safety awareness for drivers, transporters and contract workers at plants, refineries and logistics sites in India.",
        "intro": [
            "Contract workers and drivers are often the hardest group to reach — they rotate, they work odd hours, and classroom sessions rarely land. A short, loud, funny play at the truck bay or the main gate does.",
            "We build each play around your own site rules — speed limits, reversing, parking, loading bays, seat belts, fatigue and drink-driving — so the message is specific, not generic.",
        ],
        "topics": ["Safe loading & unloading", "Reversing & blind spots", "Speed limits & site traffic rules",
                   "Seat belts & helmets", "Fatigue and drink-driving", "Site entry & gate rules for contractors"],
        "good_for": ["Road Safety Month", "Driver & transporter meets", "Contractor onboarding",
                     "Refineries, depots, plants and warehouses"],
    },
    {
        "slug": "behavioural-safety",
        "title": "Behavioural Safety Plays",
        "nav": "Behavioural Safety",
        "icon": "hand",
        "img": "plant-hall-performance-1.jpg",
        "short": "Stop-work authority, near-miss reporting, speaking up and looking out for co-workers.",
        "seo_title": "Behaviour Based Safety (BBS) Plays – Safety Culture Theatre",
        "seo": "Behaviour based safety (BBS) theatre: stop-work authority, near-miss reporting and speaking-up safety culture plays for industrial and corporate teams.",
        "intro": [
            "Most incidents are preceded by someone who noticed something and stayed quiet. Behavioural safety plays focus on that silence — why people hesitate to stop a job, report a near miss or correct a senior — and make speaking up feel normal.",
            "The audience recognises their own workplace in the characters, laughs at the excuses, and leaves with simple phrases they can actually use on the floor.",
        ],
        "topics": ["Stop-work authority", "Near-miss reporting", "Speaking up & intervention",
                   "Responsibility towards co-workers", "Complacency & shortcuts", "Supervisor–worker communication"],
        "good_for": ["BBS programmes", "Safety culture surveys follow-up", "Leadership & supervisor sessions",
                     "Toolbox talk reinforcement"],
    },
    {
        "slug": "posh-corporate-awareness",
        "title": "POSH & Corporate Awareness",
        "nav": "POSH & Corporate Awareness",
        "icon": "shield",
        "img": "aditya-birla-seamex.jpg",
        "short": "POSH, workplace behaviour, values, cyber, financial and vigilance awareness for offices and plants.",
        "seo_title": "POSH Awareness Nukkad Natak & Corporate Awareness Programs",
        "seo": "POSH awareness nukkad natak and corporate awareness programs on workplace harassment, behaviour, values, cyber safety and vigilance for employees.",
        "intro": [
            "Sensitive topics like POSH are hard to discuss in a training room. Theatre lets employees see a situation from the outside — what crosses a line, how it feels to the person on the receiving end, and what the right response and reporting route look like — without anyone feeling singled out.",
            "We have performed POSH awareness plays for teams at Aditya Birla Group, Hindustan Platinum and John Cockerill, and values-and-culture plays for Hindustan Platinum.",
        ],
        "topics": ["POSH – prevention of sexual harassment", "Respectful workplace behaviour",
                   "Company values & code of conduct", "Cyber awareness & phishing",
                   "Financial awareness & fraud", "Vigilance Awareness Week"],
        "good_for": ["POSH compliance calendars", "Vigilance Awareness Week", "Cyber Security Awareness Month",
                     "Values & culture launches", "Townhalls and employee events"],
        "clients": ["Aditya Birla Group", "Hindustan Platinum", "John Cockerill"],
        "videos": ["gt7EYAoapiI", "mkxtY8oDsKo", "T2Czo59FmxE", "ZhKOpwPU5Lg"],
    },
    {
        "slug": "social-awareness-csr-government",
        "title": "Social Awareness, CSR & Government Campaigns",
        "nav": "Social, CSR & Government",
        "icon": "megaphone",
        "img": "team-dhol.jpg",
        "short": "Swachhta, water conservation, health, women safety and other public campaigns for government, CSR and NGOs.",
        "seo_title": "CSR, Government & Social Awareness Campaigns – Nukkad Natak",
        "seo": "CSR nukkad natak and government awareness campaigns for public, NGO and community programmes: Swachhta, Jal Sanrakshan, health, women safety and environment.",
        "intro": [
            "Nukkad natak was born on the street, and it is still the fastest way to gather a crowd and hold its attention. We perform in markets, bastis, schools, villages and public spaces to carry a campaign message directly to the people it is meant for.",
            "We have performed awareness programmes on Swachhta (cleanliness), Jal Sanrakshan (water conservation) and other social causes, including projects associated with the Delhi Government and the Government of India.",
        ],
        "topics": ["Swachhta (cleanliness)", "Jal Sanrakshan (water conservation)", "Health & hygiene",
                   "Women safety", "Environment & plastic-free drives", "Community CSR programmes"],
        "good_for": ["Government awareness drives", "CSR community programmes", "NGO outreach campaigns",
                     "Multi-city public campaigns"],
        "videos": ["7sW5ql3PZnI", "qHWdW-m7j_0"],
    },
    {
        "slug": "brand-promotions-corporate-theatre",
        "title": "Brand Promotions & Corporate Theatre",
        "nav": "Brand Promotions & Corporate Theatre",
        "icon": "spark",
        "img": "stage-performance-1.jpg",
        "short": "Theatre-led brand activations, role plays, interactive shows and themed performances for events.",
        "seo_title": "Brand Promotion Street Plays & Corporate Theatre",
        "seo": "Brand promotion street plays, BTL theatre activations, corporate role plays and interactive performances for employee engagement activities.",
        "intro": [
            "A live performance stops people in a way a banner or a flyer cannot. We write short, energetic pieces around your product, launch or message and perform them where your audience already is — malls, campuses, dealer meets, townhalls or office floors.",
            "For internal audiences we also create role plays, interactive scenes and themed presentations for townhalls, offsites and engagement days.",
        ],
        "topics": ["Brand activation street plays", "Product & launch storytelling", "Dealer & channel meets",
                   "Role plays & interactive scenes", "Themed performances for events", "Employee engagement days"],
        "good_for": ["Launches & BTL activations", "Annual days & townhalls", "Offsites and engagement weeks",
                     "Campus and mall activations"],
    },
]

STEPS = [
    ("Understand", "We learn your objective, audience, site, language and any incident learnings or SOPs."),
    ("Develop the concept", "We propose a storyline and characters that match your message and workforce."),
    ("Write the script", "A custom script written around your message, site and audience."),
    ("Rehearse & coordinate", "Artists are cast, rehearsed and scheduled for your locations and shifts."),
    ("Perform", "Live on site, followed by audience interaction to reinforce the key points."),
]

FAQ = [
    ("How long is each play?", "Each performance runs about 20 to 30 minutes. We can make it shorter for shift change-overs or add interaction time for a longer session."),
    ("Do you need a stage, sound system or equipment?", "No. Nukkad natak is performed in the open with live voice and traditional instruments. A clear space at the gate, canteen, shop floor or an open yard is enough."),
    ("Which languages do you perform in?", "Hindi, English, or the local language of your site, so the audience connects immediately."),
    ("Can the play be customised to our site?", "Yes. We build scripts around your own SOPs, site rules, incident learnings and terminology so every performance feels like it belongs to your workplace."),
    ("Can you cover all our shifts or multiple locations?", "Yes. We can schedule several performances across shifts in a day, and with 150+ artists across 150+ cities we can run campaigns at multiple locations across India."),
    ("How do we book a performance?", "Call or WhatsApp us, or send the enquiry form with your location, dates, number of shows and topic. We will share our company profile and suggest suitable plays."),
]

# =============================================================== ICONS =====
ICONS = {
    "helmet": '<path d="M3 17h18M5 17v-2a7 7 0 0 1 14 0v2M10 8V5h4v3M12 5v3"/>',
    "truck": '<path d="M2 6h11v9H2zM13 9h4l3 3v3h-7"/><circle cx="6" cy="17" r="2"/><circle cx="17" cy="17" r="2"/>',
    "hand": '<path d="M7 11V6a1.5 1.5 0 0 1 3 0v4M10 10V4.5a1.5 1.5 0 0 1 3 0V10M13 10V5.5a1.5 1.5 0 0 1 3 0V12M16 9.5a1.5 1.5 0 0 1 3 0V14a7 7 0 0 1-7 7h-1a6 6 0 0 1-5-2.7L3.5 14a1.6 1.6 0 0 1 2.6-1.8L7 13.5"/>',
    "shield": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
    "megaphone": '<path d="M3 10v4h3l9 5V5L6 10zM18 9a4 4 0 0 1 0 6M6 14l1.5 5h3L9 15"/>',
    "spark": '<path d="M12 2l2.4 6.6L21 11l-6.6 2.4L12 20l-2.4-6.6L3 11l6.6-2.4z"/>',
    "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    "pin": '<path d="M12 21s7-6.3 7-12a7 7 0 0 0-14 0c0 5.7 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>',
    "play": '<rect x="2" y="5" width="20" height="14" rx="4"/><path d="M10 9l5 3-5 3z"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2 20a7 7 0 0 1 14 0M16 4.5a3.5 3.5 0 0 1 0 7M18 13.5a7 7 0 0 1 4 6.5"/>',
    "map": '<path d="M9 4l6 2 6-2v16l-6 2-6-2-6 2V6zM9 4v16M15 6v16"/>',
    "script": '<path d="M6 3h9l4 4v14H6zM14 3v5h5M9 12h7M9 16h7"/>',
    "lang": '<path d="M4 5h9M8.5 3v2M6 5c0 4 3 7 6 8M11 5c0 4-3 7-7 9M13 21l4-9 4 9M14.5 18h5"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "layers": '<path d="M12 3l9 5-9 5-9-5zM3 13l9 5 9-5"/>',
}


def icon(name, cls=""):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


WA_SVG = ('<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="#fff" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-4-.5-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8.9 3.9.8.6-.1 1.9-.8 2.2-1.6.3-.8.3-1.4.2-1.6-.1-.1-.3-.2-.6-.4z"/></svg>')

# Filled brand marks for the social links (#23). Drawn in currentColor.
BRAND_ICONS = {
    "instagram": '<path d="M12 2.2c3.2 0 3.6 0 4.8.1 1.2.1 1.8.2 2.2.4.6.2 1 .5 1.4.9.4.4.7.8.9 1.4.2.4.4 1 .4 2.2.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 1.2-.2 1.8-.4 2.2-.2.6-.5 1-.9 1.4-.4.4-.8.7-1.4.9-.4.2-1 .4-2.2.4-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-1.2-.1-1.8-.2-2.2-.4-.6-.2-1-.5-1.4-.9-.4-.4-.7-.8-.9-1.4-.2-.4-.4-1-.4-2.2C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8c.1-1.2.2-1.8.4-2.2.2-.6.5-1 .9-1.4.4-.4.8-.7 1.4-.9.4-.2 1-.4 2.2-.4C8.4 2.2 8.8 2.2 12 2.2zm0 2c-3.1 0-3.5 0-4.7.1-1.1.1-1.7.2-2.1.4-.5.2-.9.4-1.2.8-.4.4-.6.7-.8 1.2-.2.4-.3 1-.4 2.1-.1 1.2-.1 1.6-.1 4.7s0 3.5.1 4.7c.1 1.1.2 1.7.4 2.1.2.5.4.9.8 1.2.4.4.7.6 1.2.8.4.2 1 .3 2.1.4 1.2.1 1.6.1 4.7.1s3.5 0 4.7-.1c1.1-.1 1.7-.2 2.1-.4.5-.2.9-.4 1.2-.8.4-.4.6-.7.8-1.2.2-.4.3-1 .4-2.1.1-1.2.1-1.6.1-4.7s0-3.5-.1-4.7c-.1-1.1-.2-1.7-.4-2.1-.2-.5-.4-.9-.8-1.2-.4-.4-.7-.6-1.2-.8-.4-.2-1-.3-2.1-.4-1.2-.1-1.6-.1-4.7-.1zm0 3.1a4.7 4.7 0 1 1 0 9.4 4.7 4.7 0 0 1 0-9.4zm0 7.7a3 3 0 1 0 0-6 3 3 0 0 0 0 6zm6-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0z"/>',
    "linkedin": '<path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.34V9h3.42v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28ZM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13ZM7.12 20.45H3.56V9h3.56v11.45Z"/>',
    "youtube": '<path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8zM9.6 15.6V8.4l6.3 3.6-6.3 3.6z"/>',
    "whatsapp": '<path d="M17.5 14.4c-.3-.1-1.8-.9-2-1-.3-.1-.5-.1-.7.1l-.9 1.2c-.2.2-.3.2-.6.1a8.2 8.2 0 0 1-4.1-3.6c-.3-.5.3-.5.9-1.6.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6a1.1 1.1 0 0 0-.8.4 3.4 3.4 0 0 0-1 2.5 5.9 5.9 0 0 0 1.2 3.1 13.4 13.4 0 0 0 5.2 4.6c1.9.8 2.6.9 3.6.7.6-.1 1.8-.7 2-1.4.3-.7.3-1.3.2-1.4-.1-.2-.3-.2-.6-.4zM12 21.8a9.8 9.8 0 0 1-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4a9.8 9.8 0 1 1 8.3 4.6zM12 0a12 12 0 0 0-10.3 18.1L0 24l6.1-1.6A12 12 0 1 0 12 0z"/>',
}


def brand_icon(name):
    return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">{BRAND_ICONS[name]}</svg>'


def social_links(cls="", labels=False):
    """The four official profiles as icon links. labels=True also shows the platform name."""
    items = "".join(
        f'<li><a class="social-{key}" href="{E(url)}" target="_blank" rel="noopener noreferrer" '
        f'aria-label="{NAME} on {label} (opens in a new tab)">{brand_icon(key)}'
        f'{f"<span>{label}</span>" if labels else ""}</a></li>'
        for key, label, url in SOCIALS)
    return f'<ul class="social {cls}">{items}</ul>'


LOGO_SVG = """<svg viewBox="0 0 200 200" role="img" aria-label="Vichar Manch logo">
<circle cx="100" cy="100" r="98" fill="#2b2b2e"/>
<path d="M78 28c-30 0-54 22-54 50 0 14 6 27 16 36l-10 22 26-12c7 3 14 4 22 4 30 0 54-22 54-50S108 28 78 28z" fill="#fbe6e3"/>
<path d="M78 35c-26 0-47 19-47 43 0 12 5 23 14 31l-6 15 17-8c7 3 14 5 22 5 26 0 47-19 47-43S104 35 78 35z" fill="none" stroke="#2b2b2e" stroke-width="1.6" stroke-dasharray="4 3"/>
<text x="78" y="90" text-anchor="middle" font-family="Verdana,Geneva,sans-serif" font-weight="800" font-size="36" fill="#1d1d1f" transform="rotate(-14 78 80)">विचार</text>
<text x="130" y="162" text-anchor="middle" font-family="Verdana,Geneva,sans-serif" font-weight="800" font-size="23" letter-spacing="0" fill="#f2c4bb">MANCH</text>
</svg>"""

E = html.escape

IMG_DIR = os.path.join(OUT, "assets", "img")


def W(name):
    """Serve a photo as WebP (about a third of the JPEG's size, same picture).
    The .webp is made next to the .jpg the first time, and again if the .jpg changes.
    Link previews (og:image) keep using the .jpg, which every app understands."""
    src = os.path.join(IMG_DIR, name)
    base, ext = os.path.splitext(name)
    if ext.lower() not in (".jpg", ".jpeg", ".png"):
        return name
    dst = os.path.join(IMG_DIR, base + ".webp")
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        try:
            from PIL import Image
        except ImportError:  # Pillow not installed: keep the JPEG
            return name
        with Image.open(src) as im:
            im.convert("RGB").save(dst, "WEBP", quality=80, method=6)
    return base + ".webp"

# =============================================================== LAYOUT ====


def nav_html(p, current):
    sub = "".join(f'<li><a href="{p}services/{s["slug"]}.html">{E(s["nav"])}</a></li>' for s in SERVICES)
    items = [("index.html", "Home"), ("about.html", "About"), ("services.html", "Services"),
             ("clients.html", "Clients"), ("gallery.html", "Our Work"), ("videos.html", "Videos"), ("contact.html", "Contact")]
    lis = []
    for href, label in items:
        cur = ' aria-current="page"' if current == href else ""
        if href == "services.html":
            lis.append(f'<li class="has-sub"><a href="{p}{href}"{cur}>{label}</a><ul class="submenu">{sub}</ul></li>')
        else:
            lis.append(f'<li><a href="{p}{href}"{cur}>{label}</a></li>')
    return "".join(lis)


ORG_ID = f"{SITE_URL}/#organization"
SITE_ID = f"{SITE_URL}/#website"


def org_schema():
    """Who Vichar Manch is, for Google (one copy, referenced from every page)."""
    return {
        "@type": ["Organization", "PerformingGroup"], "@id": ORG_ID,
        "name": FULL_NAME, "alternateName": [NAME, "Vichar Manch Nukkad Natak Team"],
        "url": f"{SITE_URL}/", "logo": f"{SITE_URL}/assets/img/logo.svg",
        "image": f"{SITE_URL}/assets/img/industrial-team-work.jpg",
        "email": EMAIL, "telephone": [f"+91{d}" for d, _ in PHONES],
        "description": "Pan-India nukkad natak (street theatre) company with 150+ artists, performing corporate awareness, "
                       "industrial safety, POSH, road safety, CSR, government and brand campaigns in Hindi, English and local languages.",
        "address": {"@type": "PostalAddress", "addressLocality": "Delhi", "addressRegion": "Delhi", "addressCountry": "IN"},
        "location": [{"@type": "Place", "name": "Head office, Delhi",
                      "address": {"@type": "PostalAddress", "addressLocality": "Delhi", "addressCountry": "IN"}},
                     {"@type": "Place", "name": "Operations, Mumbai",
                      "address": {"@type": "PostalAddress", "addressLocality": "Mumbai", "addressRegion": "Maharashtra", "addressCountry": "IN"}}],
        "areaServed": {"@type": "Country", "name": "India"},
        "knowsAbout": ["Nukkad natak", "Street theatre", "Corporate street plays", "Industrial safety awareness",
                       "Workplace safety", "Behaviour based safety", "POSH awareness", "Road safety awareness",
                       "Fire safety awareness", "CSR awareness campaigns", "Government awareness campaigns", "Brand activation"],
        "contactPoint": [{"@type": "ContactPoint", "telephone": f"+91{d}", "contactType": "customer service",
                          "areaServed": "IN", "availableLanguage": ["Hindi", "English"]} for d, _ in PHONES],
        "sameAs": [YOUTUBE, INSTAGRAM, LINKEDIN],
    }


def page(filename, title, description, body, current=None, depth=0, og_image="bpcl-mumbai-refinery.jpg",
         seo_title=None, crumbs=None, schema=None):
    """seo_title: text for the browser tab / Google result (defaults to the page title).
    crumbs: [(name, filename), ...] after Home, for Google's breadcrumb trail.
    schema: extra schema.org objects describing this page (Service, FAQPage, VideoObject ...)."""
    p = "../" * depth
    if seo_title:
        full_title = f"{seo_title} | {NAME}"
    else:
        full_title = f"{title} | {NAME}" if title != NAME else f"{FULL_NAME} | Nukkad Natak & Corporate Theatre, Pan India"
    url_path = "" if filename == "index.html" else filename
    page_url = f"{SITE_URL}/{url_path}"
    canonical = f'<link rel="canonical" href="{page_url}">' if SITE_URL else ""
    og_img = f"{SITE_URL}/assets/img/{og_image}" if SITE_URL else f"{p}assets/img/{og_image}"
    graph = [org_schema(),
             {"@type": "WebSite", "@id": SITE_ID, "url": f"{SITE_URL}/", "name": NAME, "alternateName": FULL_NAME,
              "publisher": {"@id": ORG_ID}, "inLanguage": "en-IN"}]
    webpage = {"@type": "WebPage", "@id": f"{page_url}#webpage", "url": page_url, "name": full_title,
               "description": description, "isPartOf": {"@id": SITE_ID}, "about": {"@id": ORG_ID},
               "primaryImageOfPage": {"@type": "ImageObject", "url": og_img}, "inLanguage": "en-IN"}
    if crumbs:
        trail = [("Home", "index.html")] + crumbs
        graph.append({"@type": "BreadcrumbList", "@id": f"{page_url}#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n,
             "item": f"{SITE_URL}/{'' if f == 'index.html' else f}"} for i, (n, f) in enumerate(trail)]})
        webpage["breadcrumb"] = {"@id": f"{page_url}#breadcrumb"}
    graph.append(webpage)
    graph += schema or []
    ld_json = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    # start downloading the big hero photo straight away (it is the largest thing on screen)
    import re
    m = re.search(r"(?:hero-bg\" style=\"background-image:url\('|hero-photo\"><img src=\")([^'\"]+)", body)
    preload = f'<link rel="preload" as="image" href="{m.group(1)}" fetchpriority="high">' if m else ""
    gtm_head = ("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
                "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
                "j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);"
                f"}})(window,document,'script','dataLayer','{GTM_ID}');</script>") if GTM_ID else ""
    gtm_body = (f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" '
                'style="display:none;visibility:hidden"></iframe></noscript>') if GTM_ID else ""
    phones_footer = "".join(f'<li><a href="tel:+91{d}">{v}</a></li>' for d, v in PHONES)
    svc_footer = "".join(f'<li><a href="{p}services/{s["slug"]}.html">{E(s["nav"])}</a></li>' for s in SERVICES)
    return f"""<!doctype html>
<html lang="en-IN">
<head>
{gtm_head}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(full_title)}</title>
<meta name="description" content="{E(description)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
{canonical}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{E(FULL_NAME)}">
<meta property="og:locale" content="en_IN">
<meta property="og:url" content="{page_url}">
<meta property="og:title" content="{E(full_title)}">
<meta property="og:description" content="{E(description)}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:alt" content="{E(NAME)} – nukkad natak performance">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#7a1f2b">
<link rel="icon" href="{p}assets/img/logo.svg" type="image/svg+xml">
{preload}
<link rel="stylesheet" href="{p}assets/css/style.css">
<script type="application/ld+json">{ld_json}</script>
</head>
<body>
{gtm_body}
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap nav">
    <a class="brand" href="{p}index.html" aria-label="{NAME} home">{LOGO_SVG}<span><span class="brand-name">Vichar Manch</span><span class="brand-sub">The Nukkad Natak Team</span></span></a>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
    <ul class="menu" id="menu">
      {nav_html(p, current)}
      <li class="menu-social"><span>Follow us</span>{social_links()}</li>
    </ul>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <a class="brand" href="{p}index.html">{LOGO_SVG}<span><span class="brand-name">Vichar Manch</span><span class="brand-sub">The Nukkad Natak Team</span></span></a>
        <p>Theatre-led awareness for corporates, plants, government and NGOs. Head office in Delhi, operations in Mumbai, performing across India.</p>
      </div>
      <div><h4>Services</h4><ul>{svc_footer}</ul></div>
      <div><h4>Explore</h4><ul>
        <li><a href="{p}about.html">About us</a></li><li><a href="{p}clients.html">Clients</a></li>
        <li><a href="{p}gallery.html">Photos & videos</a></li><li><a href="{p}videos.html">Videos</a></li><li><a href="{p}contact.html">Contact</a></li><li><a href="{p}sitemap.html">Sitemap</a></li></ul></div>
      <div><h4>Get in touch</h4><ul>{phones_footer}
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Delhi · Mumbai · Pan India</li></ul></div>
    </div>
    <div class="foot-follow">
      <div>
        <h4>Follow Vichar Manch</h4>
        <p>Connect with us on social media to explore our latest corporate performances, street theatre activities, industrial safety awareness programs, POSH awareness campaigns, and CSR initiatives.</p>
      </div>
      {social_links("social-lg")}
    </div>
    <div class="foot-bottom"><span>© <span id="year">2026</span> {FULL_NAME}</span></div>
  </div>
</footer>
<a class="float-call" href="tel:+91{PHONES[0][0]}" aria-label="Call Vichar Manch">{icon("phone")}</a>
<a class="float-wa" href="{E(WHATSAPP_URL)}" target="_blank" rel="noopener noreferrer" aria-label="Chat with {NAME} on WhatsApp (opens in a new tab)">{WA_SVG}</a>
<script src="{p}assets/js/main.js" defer></script>
</body>
</html>
"""

# =============================================================== BLOCKS ====


def hero(p, img, eyebrow, h1, lead, buttons, tags=None, crumbs=None, small=False, tagline=None, home=False):
    """`lead` may be a string (one paragraph) or a list of paragraphs."""
    tag_html = f'<ul class="hero-tags">{"".join(f"<li>{E(t)}</li>" for t in tags)}</ul>' if tags else ""
    crumb_html = f'<div class="crumbs">{crumbs}</div>' if crumbs else ""
    paras = lead if isinstance(lead, list) else [lead]
    lead_html = "".join(f'<p class="lead">{t}</p>' for t in paras)
    tagline_html = f'<p class="hero-tagline">{E(tagline)}</p>' if tagline else ""
    if home:  # the home photo is shown whole, beside the text (#25)
        media = (f'<div class="hero-photo"><img src="{p}assets/img/{W(img)}" width="1600" height="1200" fetchpriority="high" '
                 'alt="Vichar Manch nukkad natak artists at the John Cockerill office"></div>')
    else:
        media = f'''<div class="hero-bg" style="background-image:url('{p}assets/img/{W(img)}')" aria-hidden="true"></div>'''
    classes = "hero" + (" page-hero" if small else "") + (" home-hero" if home else "")
    return f"""<section class="{classes}">
  {media}
  <div class="wrap">
    {crumb_html}<span class="eyebrow">{eyebrow}</span>
    <h1>{h1}</h1>
    {lead_html}
    {tagline_html}
    {tag_html}
    <div class="btn-row">{buttons}</div>
  </div>
</section>"""


def contact_buttons(p, light=True):
    ghost = "btn-ghost" if light else "btn-ghost-dark"
    return (f'<a class="btn btn-gold" href="tel:+91{PHONES[0][0]}">{icon("phone")}Call {PHONES[0][1]}</a>'
            f'<a class="btn {ghost}" href="{E(WHATSAPP_URL)}" target="_blank" rel="noopener noreferrer">{icon("mail")}WhatsApp us</a>')


def stats_block():
    cells = "".join(f'<div class="stat"><b>{v}</b><span>{l}</span></div>' for v, l in STATS)
    return f'<section class="stats" aria-label="Key facts"><div class="wrap stats-grid">{cells}</div></section>'


def section_head(kicker, title, text="", center=False):
    t = f"<p>{text}</p>" if text else ""
    return f'<div class="section-head{" center" if center else ""} reveal"><span class="kicker">{kicker}</span><h2>{title}</h2>{t}</div>'


def service_cards(p, with_tags=False):
    out = []
    for s in SERVICES:
        tags = f'<div class="tags">{" · ".join(E(t) for t in s["topics"][:3])}</div>' if with_tags else ""
        out.append(f'<a class="card reveal" href="{p}services/{s["slug"]}.html"><span class="icon">{icon(s["icon"])}</span>'
                   f'<h3>{E(s["title"])}</h3><p>{E(s["short"])}</p>{tags}<span class="more">Learn more</span></a>')
    return f'<div class="grid grid-3">{"".join(out)}</div>'


def format_block():
    items = [("20–30 minutes", "Short enough for a shift change, long enough to stick."),
             ("No stage needed", "No equipment, sound system or set-up time."),
             ("Any open space", "Plant, gate, canteen, office floor or yard."),
             ("Hindi or local language", "English too, for corporate audiences."),
             ("Across all shifts", "Multiple shows a day to cover everyone.")]
    cells = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in items)
    return f'<div class="format reveal">{cells}</div>'


LOGO_DIR = os.path.join(OUT, "assets", "img", "clients")


def client_slug(name):
    import re
    return re.sub(r"[^a-z0-9]+", "-", name.lower().replace("ä", "a")).strip("-")


def client_logo(name):
    """Return the logo's site path if an official logo file has been added, else None.
    Drop files named e.g. aditya-birla-group.svg / hafele.png into site/assets/img/clients/."""
    for ext in ("svg", "png", "webp", "jpg"):
        f = f"{client_slug(name)}.{ext}"
        if os.path.exists(os.path.join(LOGO_DIR, f)):
            return f"assets/img/clients/{f}"
    return None


def client_tile(p, name, sector=None, reveal=True, alt=True):
    logo = client_logo(name)
    sub = f"<small>{E(sector)}</small>" if sector else ""
    rv = " reveal" if reveal else ""
    if logo:
        alt_text = f"{E(name)} logo" if alt else ""
        return (f'<div class="client has-logo{rv}"><img src="{p}{logo}" alt="{alt_text}" loading="lazy">'
                f'<span class="client-name">{E(name)}</span>{sub}</div>')
    return f'<div class="client{rv}"><span class="client-name">{E(name)}</span>{sub}</div>'


def clients_marquee(p="", with_sector=True):
    """All client logos in one row moving right-to-left in a seamless loop (#13).
    The set is rendered twice; the track slides by exactly one set width, so the
    second copy lands where the first started and the loop has no visible jump."""
    one = "".join(client_tile(p, n, s if with_sector else None, reveal=False) for n, s in CLIENTS)
    dup = "".join(client_tile(p, n, s if with_sector else None, reveal=False, alt=False) for n, s in CLIENTS)
    # load marquee logos eagerly: lazy-loading can leave blanks as tiles slide in from the right
    one, dup = one.replace(' loading="lazy"', ''), dup.replace(' loading="lazy"', '')
    return (f'<div class="marquee reveal" role="region" aria-label="Our clients">'
            f'<div class="marquee-track"><div class="marquee-set">{one}</div>'
            f'<div class="marquee-set" aria-hidden="true">{dup}</div></div></div>')


def clients_block(with_sector=True, p=""):
    return f"""{clients_marquee(p, with_sector)}
<div class="gov-band reveal"><h3>Government projects</h3>
<p>Awareness programmes and street plays on <b>Swachhta</b> (cleanliness), <b>Jal Sanrakshan</b> (water conservation) and other social causes, including projects associated with the <b>Delhi Government</b> and the <b>Government of India</b>.</p></div>"""


def gallery_block(p, photos, filters=False, captions=True):
    figs = []
    for i, (f, cap, sub, cat) in enumerate(photos):
        cls = "reveal wide" if (not filters and i == 0) else "reveal"
        figs.append(f'<figure class="{cls}" data-cat="{cat}"><img src="{p}assets/img/{W(f)}" alt="Vichar Manch nukkad natak team – {E(cap)}: {E(sub)}" loading="lazy">'
                    + (f'<figcaption>{E(cap)}<small>{E(sub)}</small></figcaption>' if captions else '') + '</figure>')
    filt = ""
    if filters:
        opts = [("all", "All"), ("performance", "Live performances"), ("corporate", "Corporate & events"),
                ("industrial", "Plants & sites"), ("team", "Team")]
        filt = '<div class="filters" role="group" aria-label="Filter photos">' + "".join(
            f'<button type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in opts) + "</div>"
    # the photo viewer itself is created by main.js (one per page)
    return f'{filt}<div class="gallery">{"".join(figs)}</div>'


FEATURED_PROJECT = {
    "img": "industrial-team-work.jpg",
    "title": "Industrial Safety & Workplace Awareness",
    "category": "Corporate Events / Nukkad Natak",
    "text": "An interactive workplace awareness initiative focused on promoting safety, quality, teamwork, and responsible workplace behaviour through engaging performances and activities.",
    "alt": "Vichar Manch artists on a factory floor beside a safety and quality vision-statement banner",
}


def project_card(p):
    f = FEATURED_PROJECT
    return f"""<article class="project-card reveal" tabindex="0" role="button" aria-label="View photo: {E(f['title'])}">
  <div class="project-img"><img src="{p}assets/img/{W(f['img'])}" alt="{E(f['alt'])}" loading="lazy" width="1440" height="1080"></div>
  <div class="project-body">
    <span class="project-cat">{E(f['category'])}</span>
    <h3>{E(f['title'])}</h3>
    <p>{E(f['text'])}</p>
    <span class="more">View photo</span>
  </div>
</article>"""


def videos_block(ids):
    out = []
    for vid in ids:
        t, sub = VIDEOS[vid]
        out.append(f'<div class="video reveal"><div class="video-frame"><button type="button" data-id="{vid}" aria-label="Play video: {E(t)}">'
                   f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy"><span class="play"></span></button></div>'
                   f'<h3>{E(t)}</h3><p>{E(sub)}</p></div>')
    return f'<div class="videos">{"".join(out)}</div>'


def video_gallery():
    """Dedicated Videos gallery (#18): clean thumbnail cards, title and one-line
    'about' text below, click to play. Built from VIDEO_LIST."""
    cards = []
    for v in VIDEO_LIST:
        vid = youtube_id(v["url"])
        cards.append(
            f'<article class="vcard reveal"><div class="video-frame">'
            f'<button type="button" data-id="{vid}" aria-label="Play video: {E(v["title"])}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360">'
            f'<span class="play" aria-hidden="true"></span></button></div>'
            f'<div class="vcard-body"><h3>{E(v["title"])}</h3><p>{E(v["about"])}</p></div></article>')
    return f'<div class="vgallery">{"".join(cards)}</div>'


def steps_block():
    lis = "".join(f'<li class="reveal"><h3>{E(a)}</h3><p>{E(b)}</p></li>' for a, b in STEPS)
    return f'<ol class="steps">{lis}</ol>'


def faq_block(items):
    return '<div class="faq">' + "".join(f'<details class="reveal"><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in items) + "</div>"


def follow_block():
    return f"""<section class="section alt follow"><div class="wrap follow-inner reveal">
  <div>
    <span class="kicker">Follow Vichar Manch</span>
    <h2>See our latest performances</h2>
    <p>New plays, safety weeks, POSH sessions and CSR campaigns from across India, on Instagram, LinkedIn and YouTube. Or message us on WhatsApp.</p>
  </div>
  {social_links("social-lg social-light", labels=True)}
</div></section>"""


def cta_block(p, title="Planning a safety week or awareness campaign?", text=""):
    text_html = f"<p>{text}</p>" if text else ""
    return f"""<section class="cta"><div class="wrap">
  <div><h2>{title}</h2>{text_html}</div>
  <div class="btn-row">{contact_buttons(p)}<a class="btn btn-ghost" href="{p}contact.html">Send an enquiry</a></div>
</div></section>"""

def faq_schema(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def video_schema():
    """VideoObject entries for the Videos page, so Google can list them in video results."""
    out = []
    for v in VIDEO_LIST:
        vid = youtube_id(v["url"])
        if not v.get("uploaded"):
            continue  # Google needs an upload date; skip until one is added
        out.append({"@type": "VideoObject", "@id": f"{SITE_URL}/videos.html#{vid}", "name": v["title"],
                    "description": v["about"], "uploadDate": v["uploaded"], "duration": v.get("duration"),
                    "thumbnailUrl": [f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"],
                    "contentUrl": f"https://www.youtube.com/watch?v={vid}",
                    "embedUrl": f"https://www.youtube.com/embed/{vid}", "publisher": {"@id": ORG_ID}})
    return out


# ---- Extra landing pages (#21). Add an entry and it is built, linked and put in both sitemaps.
# Only add a page when there is something real and specific to say on it.
LANDING = [
    {"file": "corporate-nukkad-natak.html", "name": "Corporate Nukkad Natak", "group": "Corporate Nukkad Natak Services",
     "img": "office-floor-performance-2.jpg",
     "title": "Corporate Nukkad Natak & Corporate Street Theatre",
     "desc": "Corporate nukkad natak and street theatre for offices and plants: custom scripts on safety, POSH, values and compliance, performed across India.",
     "text": ["A corporate nukkad natak is a short live play performed where your people already are: an office floor, a cafeteria, a plant gate or an open yard. It needs no stage or sound system.",
              "We write each script around your message, whether that is a safety rule, a policy launch or a company value, and perform it in Hindi, English or the local language."],
     "points": ["Policy and compliance campaigns", "Values and culture launches", "Townhalls and annual days", "Shift-wise plant performances"],
     "related": ["posh-corporate-awareness", "brand-promotions-corporate-theatre"]},
    {"file": "workplace-safety-training.html", "name": "Workplace Safety Training", "group": "Industrial Safety & EHS Training",
     "img": "plant-floor-quality-campaign.jpg",
     "title": "Workplace Safety Training Through Street Theatre",
     "desc": "Workplace safety awareness through nukkad natak: PPE, housekeeping, permit-to-work and near-miss reporting, shown in situations workers recognise.",
     "text": ["Classroom safety training explains the rule. A play shows the moment someone decides to skip it, and what happens next, so it can reinforce your formal training and toolbox talks.",
              "Plays can be built around your site rules and incident learnings, and repeated across shifts so the whole workforce sees them."],
     "points": ["PPE discipline", "Housekeeping", "Permit-to-work", "Near-miss reporting"],
     "related": ["plant-mine-safety-plays", "behavioural-safety"]},
    {"file": "fire-safety-awareness.html", "name": "Fire Safety Awareness", "group": "Industrial Safety & EHS Training",
     "img": "courtyard-performance-4.jpg",
     "title": "Fire Safety Awareness Nukkad Natak",
     "desc": "Fire safety awareness street plays for plants, offices and Fire Service Week: prevention, raising the alarm and emergency response.",
     "text": ["In a fire people act on habit. Our fire safety plays put everyday habits on view, such as blocked exits, ignored alarms and careless hot work, and show the response you expect instead.",
              "We perform during Fire Service Week and safety drives, using your own emergency procedure and assembly points in the script. A play supports, and does not replace, practical fire drills."],
     "points": ["Keeping exits clear", "Raising the alarm", "Evacuation and assembly points", "Hot work discipline"],
     "related": ["plant-mine-safety-plays", "road-safety-contractor-awareness"]},
    {"file": "employee-awareness-programs.html", "name": "Employee Awareness Programs", "group": "Corporate Nukkad Natak Services",
     "img": "office-session-2.jpg",
     "title": "Employee Awareness Programs Through Theatre",
     "desc": "Employee awareness and engagement programmes using live theatre: cyber safety, financial fraud, vigilance, health and respectful behaviour.",
     "text": ["Theatre works for the topics employees tend to click past. A familiar character falling for a phishing mail or ignoring a colleague's discomfort starts a conversation that a circular does not.",
              "Performances run about 20 to 30 minutes and can include audience interaction."],
     "points": ["Cyber awareness and phishing", "Financial awareness and fraud", "Vigilance Awareness Week", "Health and hygiene"],
     "related": ["posh-corporate-awareness", "brand-promotions-corporate-theatre"]},
    {"file": "environmental-awareness.html", "name": "Environmental Awareness", "group": "CSR & Government Campaigns",
     "img": "stage-event-audience.jpg",
     "title": "Environmental Awareness Nukkad Natak",
     "desc": "Environmental awareness street plays on cleanliness, waste segregation, water conservation and plastic-free drives for CSR and government campaigns.",
     "text": ["Environmental habits change at home and on the street, which is where nukkad natak belongs. Our plays cover cleanliness, segregating wet and dry waste, saving water and reducing plastic.",
              "They suit World Environment Day, Swachhta Pakhwada and CSR community programmes."],
     "points": ["Swachhta and waste segregation", "Jal Sanrakshan (water conservation)", "Plastic-free drives", "Community CSR programmes"],
     "related": ["social-awareness-csr-government"]},
    {"file": "nukkad-natak-company-delhi.html", "name": "Nukkad Natak in Delhi", "group": "Location-Based Services",
     "img": "team-dhol.jpg",
     "title": "Nukkad Natak Company in Delhi",
     "desc": "Vichar Manch is a nukkad natak group with its head office in Delhi, performing corporate, government and social awareness plays.",
     "text": ["Delhi is home to Vichar Manch's head office. We perform for companies, schools, NGOs and public campaigns in the city.",
              "Our awareness work includes programmes on cleanliness and water conservation, including projects associated with the Delhi Government and the Government of India."],
     "points": ["Government awareness drives", "Office and corporate campaigns", "Market and community performances"],
     "related": ["social-awareness-csr-government", "posh-corporate-awareness"]},
    {"file": "nukkad-natak-company-mumbai.html", "name": "Nukkad Natak in Mumbai", "group": "Location-Based Services",
     "img": "bpcl-mumbai-refinery.jpg",
     "title": "Nukkad Natak Company in Mumbai",
     "desc": "Vichar Manch runs operations from Mumbai: corporate and industrial nukkad natak for offices, plants and refineries.",
     "text": ["Vichar Manch's operations are based in Mumbai, serving offices, plants and depots that need safety or workplace awareness plays.",
              "Our work includes a performance at the BPCL Mumbai Refinery. Call us with your site, shift timings and topic."],
     "points": ["Refinery and plant safety", "Contractor and road safety", "POSH and office campaigns"],
     "related": ["road-safety-contractor-awareness", "plant-mine-safety-plays"]},
]


def landing_links(p):
    return '<ul class="pills light">' + "".join(f'<li><a href="{p}{x["file"]}">{E(x["name"])}</a></li>' for x in LANDING) + "</ul>"


def build_landing(x):
    p = ""
    body = hero(p, x["img"], x["group"], E(x["title"]), x["desc"], contact_buttons(p), small=True,
                crumbs=f'<a href="index.html">Home</a> / <a href="services.html">Services</a> / {E(x["name"])}')
    points = "".join(f"<li>{E(t)}</li>" for t in x["points"])
    text = "".join(f"<p>{E(t)}</p>" for t in x["text"])
    body += f"""<section class="section"><div class="wrap split">
  <div class="reveal"><h2>{E(x["name"])}</h2>{text}<ul class="checks">{points}</ul></div>
  <div class="photo-stack reveal"><img src="assets/img/{W(x["img"])}" alt="Vichar Manch nukkad natak: {E(x["name"])}" loading="lazy"></div>
</div></section>"""
    cards = "".join(f'<a class="card reveal" href="services/{sv["slug"]}.html"><h3>{E(sv["title"])}</h3><p>{E(sv["short"])}</p><span class="more">Learn more</span></a>'
                    for sv in SERVICES if sv["slug"] in x["related"])
    body += f"""<section class="section alt"><div class="wrap">
  {section_head("Related", "Related services")}
  <div class="grid grid-2">{cards}</div>
</div></section>"""
    body += cta_block(p)
    return page(x["file"], x["title"], x["desc"], body, current="services.html", og_image=x["img"],
                crumbs=[("Services", "services.html"), (x["name"], x["file"])])


def build_sitemap_page():
    """The readable sitemap (#22), made from the same data as the pages."""
    def links(items):
        return "".join(f'<li><a href="{u}">{E(n)}</a></li>' for u, n in items)
    def landing(group):
        return [(x["file"], x["name"]) for x in LANDING if x["group"] == group]
    def svc(*slugs):
        return [(f"services/{v['slug']}.html", v["title"]) for v in SERVICES if v["slug"] in slugs]
    groups = [
        ("Main pages", [("index.html", "Home"), ("services.html", "Services"), ("clients.html", "Clients")]),
        ("About Vichar Manch", [("about.html", "About us")]),
        ("Corporate Nukkad Natak services", landing("Corporate Nukkad Natak Services") + svc("brand-promotions-corporate-theatre")),
        ("Industrial safety & EHS training", svc("plant-mine-safety-plays", "road-safety-contractor-awareness", "behavioural-safety")
         + landing("Industrial Safety & EHS Training")),
        ("POSH awareness programs", svc("posh-corporate-awareness")),
        ("CSR & government campaigns", svc("social-awareness-csr-government") + landing("CSR & Government Campaigns")),
        ("Location-based services", landing("Location-Based Services")),
        ("Gallery & videos", [("gallery.html", "Photos & videos"), ("videos.html", "Videos")]),
        ("Contact information", [("contact.html", "Contact us")]),
    ]
    cards = "".join(f'<div class="card"><h2 style="font-size:1.3rem">{E(t)}</h2><ul class="checks">{links(i)}</ul></div>' for t, i in groups)
    body = f'<section class="section"><div class="wrap"><h1>Sitemap</h1><div class="grid grid-3">{cards}</div></div></section>'
    return page("sitemap.html", "Sitemap", "All pages on the Vichar Manch website: services, safety and POSH programmes, locations, gallery and contact.",
                body, crumbs=[("Sitemap", "sitemap.html")])


# =============================================================== PAGES =====


def build_home():
    p = ""
    body = hero(p, "team-john-cockerill-lobby.jpg", "Vichar Manch · Where Thoughts Find a Voice",
                "Corporate Nukkad Natak &amp; <em>Street Theatre Company in India</em>",
                ["We are a leading provider of professionally curated Nukkad Natak and Street Play performances across India, creating meaningful experiences that inform, engage, and inspire audiences.",
                 "We collaborate with corporates, NGOs, educational institutions, and government organizations to deliver powerful, customized performances that turn public spaces into platforms for awareness, dialogue, and positive social change.",
                 "With creativity, powerful storytelling, and impactful performances at our core, we are committed to making every message count and every performance create an impact."],
                contact_buttons(p) + f'<a class="btn btn-ghost" href="{p}gallery.html">{icon("play")}Watch our work</a>',
                tags=["Workplace Safety", "Road Safety", "POSH", "CSR & Government", "Brand Promotions"],
                tagline="Bringing Stories to Streets. Creating Awareness. Inspiring Change.", home=True)
    body += stats_block()
    body += f"""<section class="section"><div class="wrap split">
  <div class="reveal">
    <span class="kicker">About Vichar Manch</span>
    <h2>Who We Are</h2>
    <p><b>Vichar Manch – The Nukkad Natak Team</b> is a collective of passionate theatre artists united by one belief: theatre has the power to influence minds, spark conversations, and inspire change.</p>
    <p>Through the power of storytelling and live performances, we bring important social messages closer to people. Our work goes beyond the stage, addressing real-world issues through thought-provoking, engaging, and impactful performances.</p>
    <p>From corporate awareness campaigns and educational programmes to social initiatives and community engagement, we create performances that inform, connect, and leave a lasting impression.</p>
    <p>Rooted in Delhi and performing across India, Vichar Manch transforms everyday spaces into stages where voices are heard, ideas are shared, and meaningful conversations begin.</p>
    <p class="statement">We don't just perform stories; we bring ideas to life, give voices to important issues, and use theatre as a medium to create meaningful change.</p>
    <a class="btn btn-maroon" href="{p}about.html">More about us</a>
  </div>
  <div class="photo-stack reveal"><img src="{p}assets/img/{W("team-inventia.jpg")}" alt="Vichar Manch artists at the Inventia office" width="1440" height="1080" loading="lazy">
    <div class="badge"><b>150+</b>artists, Pan India</div></div>
</div></section>"""
    body += f"""<section class="section alt"><div class="wrap">
  {section_head("What we do", "Plays built for your workplace and your cause", "Every play is written for the audience in front of it — your site, your rules, your language.")}
  {service_cards(p)}
  <h3 style="margin-top:36px">More programmes and locations</h3>
  {landing_links(p)}
</div></section>"""
    body += f"""<section class="section dark"><div class="wrap">
  {section_head("The format", "Made to fit a working plant", "No stage, no equipment, no downtime. We come to your people instead of pulling them into a hall.")}
  {format_block()}
</div></section>"""
    body += f"""<section class="section"><div class="wrap">
  {section_head("Trusted by", "Organisations we have performed for", "From refineries and engineering sites to corporate offices and public campaigns.")}
  {clients_block(with_sector=False)}
</div></section>"""
    body += f"""<section class="section alt"><div class="wrap">
  {section_head("On the ground", "Glimpses from our campaigns")}
  {gallery_block(p, PHOTOS[:6])}
  <p style="margin-top:26px"><a class="btn btn-ghost-dark" href="{p}gallery.html">See all photos & videos</a></p>
</div></section>"""
    body += f"""<section class="section dark"><div class="wrap">
  {section_head("Watch", "See a performance", "Recent plays for our corporate and public campaigns.")}
  {videos_block(["gt7EYAoapiI", "ZhKOpwPU5Lg", "7sW5ql3PZnI"])}
  <p style="margin-top:26px"><a class="btn btn-gold" href="{YOUTUBE}" target="_blank" rel="noopener">{icon("play")}More on our YouTube channel</a></p>
</div></section>"""
    body += f"""<section class="section"><div class="wrap">
  {section_head("How we work", "From your brief to a live performance")}
  {steps_block()}
</div></section>"""
    body += f"""<section class="section alt"><div class="wrap" style="max-width:900px">
  {section_head("FAQ", "Frequently asked questions", center=True)}
  {faq_block(FAQ)}
</div></section>"""
    body += follow_block()
    body += cta_block(p)
    return page("index.html", NAME,
                "Vichar Manch provides Corporate Nukkad Natak, POSH Awareness, Industrial Safety Training, CSR Campaigns and Street Theatre Services across India.",
                body, current="index.html", og_image="industrial-team-work.jpg",
                seo_title="Corporate Nukkad Natak & Safety Awareness Company in India",
                schema=[faq_schema(FAQ)])


def build_about():
    p = ""
    strengths = [
        ("users", "150+ artists network", "A large pool of trained actors, writers and directors, so we can staff projects of any scale."),
        ("map", "150+ cities, Pan India", "Head office in Delhi, operations in Mumbai, and artists across the country for multi-location campaigns."),
        ("script", "Custom scripts", "Every script is written around your objective, your audience and your site."),
        ("lang", "Your audience’s language", "Hindi, English or the local language of the site, so the message lands instantly."),
        ("layers", "Multi-sector experience", "Plants, refineries, engineering sites, corporate offices, government and NGO campaigns."),
        ("clock", "Flexible execution", "Formats adapted to the audience, venue and schedule — including back-to-back shows across shifts."),
    ]
    cards = "".join(f'<div class="card reveal"><span class="icon">{icon(i)}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for i, t, d in strengths)
    body = hero(p, "team-dhol.jpg", "About Vichar Manch", "Theatre that carries a message from the stage to the shop floor",
                "We are a nukkad natak team that helps organisations communicate what matters — safety, respect, responsibility and social change — through short, powerful live performances.",
                contact_buttons(p), small=True)
    body += f"""<section class="section"><div class="wrap split">
  <div class="reveal">
    <span class="kicker">Who we are</span>
    <h2>Vichar Manch – The Nukkad Natak Team</h2>
    <p>Vichar Manch is a theatre-based campaign and communication team specialising in corporate awareness programmes, workplace safety, social impact initiatives, NGO projects and brand promotions.</p>
    <p>With our head office in Delhi and operations in Mumbai, we have a strong Pan-India presence: <b>150+ trained artists across 150+ cities</b>. Our network includes experienced actors, writers and directors who create performances around each client’s specific requirements.</p>
    <p>Our name says what we do — <i>vichar</i> means thought, <i>manch</i> means stage. We put the ideas that matter on a stage where everyone can see them.</p>
  </div>
  <div class="photo-stack reveal"><img src="{p}assets/img/{W("nsdl-1.jpg")}" alt="Vichar Manch team at NSDL" loading="lazy"></div>
</div></section>"""
    body += f"""<section class="section dark"><div class="wrap split reverse">
  <div class="reveal">
    <span class="kicker">Why live theatre</span>
    <h2>A play is remembered.</h2>
    <p>Most workplace communication is one-way: a circular, a slide deck, a banner at the gate. People see it, nod, and forget it.</p>
    <p>A nukkad natak is different. The audience stands in a circle, close to the actors. They laugh, they recognise their colleagues and themselves in the characters, and they see the consequence of a bad decision play out in front of them. That emotional connection is what changes behaviour.</p>
    <ul class="checks"><li>Reaches every level — from senior managers to contract workers</li><li>Works in any language and any literacy level</li><li>Starts conversations that continue after the show</li></ul>
  </div>
  <div class="photo-stack reveal"><img src="{p}assets/img/{W("plant-hall-performance-4.jpg")}" alt="Plant workers standing in a circle around a Vichar Manch performance" loading="lazy"></div>
</div></section>"""
    body += f"""<section class="section"><div class="wrap">
  {section_head("Our strengths", "Why organisations choose Vichar Manch")}
  <div class="grid grid-3">{cards}</div>
</div></section>"""
    body += f"""<section class="section alt"><div class="wrap">
  {section_head("Themes we perform", "From the shop floor to the street")}
  <ul class="pills reveal">{"".join(f"<li>{E(t)}</li>" for t in THEMES)}</ul>
</div></section>"""
    body += f"""<section class="section"><div class="wrap">
  {section_head("Our approach", "Every campaign starts with understanding your objective")}
  {steps_block()}
</div></section>"""
    body += cta_block(p, "Let’s plan your next campaign together")
    return page("about.html", "About Us",
                "About Vichar Manch, a professional nukkad natak group from Delhi and Mumbai with 150+ artists across 150+ cities, creating custom awareness plays for corporates, government and NGOs.",
                body, current="about.html", og_image="team-dhol.jpg",
                seo_title="About Us – Nukkad Natak Group in Delhi & Mumbai", crumbs=[("About Us", "about.html")])


def build_services():
    p = ""
    body = hero(p, "john-cockerill.jpg", "Our services", "Street plays for safety, awareness and engagement",
                "Six ways we work with your teams — each one customised around your own SOPs, incident learnings, policies and local language.",
                contact_buttons(p), small=True)
    body += f"""<section class="section"><div class="wrap">
  {section_head("What we offer", "Choose the programme that fits your goal")}
  {service_cards(p, with_tags=True)}
  <h3 style="margin-top:36px">More programmes and locations</h3>
  {landing_links(p)}
</div></section>"""
    body += f"""<section class="section dark"><div class="wrap">
  {section_head("Play format", "Simple to organise, easy to scale")}
  {format_block()}
</div></section>"""
    body += f"""<section class="section alt"><div class="wrap">
  {section_head("Campaign support", "We plug into your safety and awareness calendar", "Book us for a single show or a full campaign across sites and shifts.")}
  <ul class="pills light reveal"><li>National Safety Week</li><li>Road Safety Month</li><li>Fire Service Week</li><li>Vigilance Awareness Week</li><li>POSH training cycles</li><li>World Environment Day</li><li>Swachhta Pakhwada</li><li>CSR community drives</li><li>Annual days & townhalls</li></ul>
</div></section>"""
    body += f"""<section class="section"><div class="wrap">
  {section_head("Themes", "Topics we regularly perform")}
  <ul class="pills reveal">{"".join(f"<li>{E(t)}</li>" for t in THEMES)}</ul>
</div></section>"""
    body += f"""<section class="section alt"><div class="wrap" style="max-width:900px">
  {section_head("FAQ", "Frequently asked questions", center=True)}
  {faq_block(FAQ)}
</div></section>"""
    body += cta_block(p)
    return page("services.html", "Services",
                "Nukkad natak services across India: industrial safety plays, road safety and contractor awareness, behaviour based safety, POSH awareness, CSR and government campaigns, brand promotions.",
                body, current="services.html", og_image="john-cockerill.jpg",
                seo_title="Nukkad Natak Services – Safety, POSH & CSR Street Plays",
                crumbs=[("Services", "services.html")],
                schema=[faq_schema(FAQ), {"@type": "ItemList", "name": "Vichar Manch services", "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "name": sv["title"], "url": f"{SITE_URL}/services/{sv['slug']}.html"}
                    for i, sv in enumerate(SERVICES)]}])


def build_service(s):
    p = "../"
    crumbs = f'<a href="{p}index.html">Home</a> / <a href="{p}services.html">Services</a> / {E(s["nav"])}'
    intro = "".join(f"<p>{E(t)}</p>" for t in s["intro"])
    topics = "".join(f"<li>{E(t)}</li>" for t in s["topics"])
    good = "".join(f"<li>{E(t)}</li>" for t in s["good_for"])
    others = [o for o in SERVICES if o["slug"] != s["slug"]]
    other_cards = "".join(f'<a class="card reveal" href="{o["slug"]}.html"><span class="icon">{icon(o["icon"])}</span><h3>{E(o["title"])}</h3><span class="more">Explore</span></a>' for o in others)

    body = hero(p, s["img"], "Our service", E(s["title"]), E(s["short"]), contact_buttons(p), crumbs=crumbs, small=True)
    body += f"""<section class="section"><div class="wrap split">
  <div class="reveal"><span class="kicker">Overview</span><h2>Why this works</h2>{intro}</div>
  <div class="photo-stack reveal"><img src="{p}assets/img/{W(s['img'])}" alt="{E(s['title'])} – Vichar Manch nukkad natak" loading="lazy"></div>
</div></section>"""
    body += f"""<section class="section alt"><div class="wrap">
  <div class="grid grid-2">
    <div class="card reveal"><h3>What we cover</h3><ul class="checks">{topics}</ul></div>
    <div class="card reveal"><h3>Ideal for</h3><ul class="checks">{good}</ul>
      <p>Every script is customised around your SOPs, site rules and local language.</p></div>
  </div>
</div></section>"""
    if s.get("clients"):
        cl = "".join(client_tile(p, c) for c in s["clients"])
        body += f"""<section class="section"><div class="wrap">
  {section_head("Track record", "Teams we have performed this for")}
  <div class="clients">{cl}</div>
</div></section>"""
    if s.get("videos"):
        body += f"""<section class="section dark"><div class="wrap">
  {section_head("Watch", "See it in action")}
  {videos_block(s["videos"])}
</div></section>"""
    body += f"""<section class="section dark"><div class="wrap">
  {section_head("Format", "How the performance runs")}
  {format_block()}
</div></section>""" if not s.get("videos") else ""
    body += f"""<section class="section"><div class="wrap">
  {section_head("Process", "From brief to performance")}
  {steps_block()}
</div></section>"""
    body += f"""<section class="section alt"><div class="wrap">
  {section_head("More services", "Explore other programmes")}
  <div class="grid grid-3">{other_cards}</div>
</div></section>"""
    body += cta_block(p, "Ready to plan this for your teams?")
    service_ld = {"@type": "Service", "@id": f"{SITE_URL}/services/{s['slug']}.html#service", "name": s["title"],
                  "serviceType": s.get("seo_title", s["title"]), "description": s["seo"],
                  "provider": {"@id": ORG_ID}, "areaServed": {"@type": "Country", "name": "India"},
                  "availableLanguage": ["Hindi", "English"], "image": f"{SITE_URL}/assets/img/{s['img']}",
                  "keywords": ", ".join(s["topics"])}
    return page(f"services/{s['slug']}.html", s["title"], s["seo"], body, current="services.html", depth=1, og_image=s["img"],
                seo_title=s.get("seo_title"), crumbs=[("Services", "services.html"), (s["nav"], f"services/{s['slug']}.html")],
                schema=[service_ld])


def build_clients():
    p = ""
    site_files = ["asian-paints-stage.jpg", "bpcl-mumbai-refinery.jpg", "hindustan-platinum.jpg", "john-cockerill.jpg",
                  "hafele-warehouse.jpg", "aditya-birla-seamex.jpg", "asian-paints-khandala.jpg", "hafele.jpg", "nsdl-2.jpg"]
    site_photos = [next(ph for ph in PHOTOS if ph[0] == f) for f in site_files]
    body = hero(p, "hafele.jpg", "Clients", "Trusted by leading companies and public campaigns",
                "We have performed for reputed brands, corporates and organisations across India — from refineries and engineering sites to corporate headquarters.",
                contact_buttons(p), small=True)
    body += f"""<section class="section"><div class="wrap">
  {section_head("Corporate clients", "Brands and organisations we have worked with")}
  {clients_block()}
</div></section>"""
    body += f"""<section class="section alt"><div class="wrap">
  {section_head("On site", "Our team at client locations")}
  {gallery_block(p, site_photos)}
</div></section>"""
    body += f"""<section class="section dark"><div class="wrap">
  {section_head("Client work on video", "Performances for our clients")}
  {videos_block(["gt7EYAoapiI", "mkxtY8oDsKo", "T2Czo59FmxE"])}
</div></section>"""
    body += cta_block(p, "Join the organisations that trust Vichar Manch")
    return page("clients.html", "Clients",
                "Vichar Manch clients include Tata, HPCL, BPCL, Yes Bank, Asian Paints, NSDL, Aditya Birla Group, Häfele, Hero, John Cockerill, Seamex, Hindustan Platinum, Swiss Re and Inventia, plus Delhi Government and Government of India campaigns.",
                body, current="clients.html", og_image="hafele.jpg",
                seo_title="Our Clients – Corporate Nukkad Natak Across India", crumbs=[("Clients", "clients.html")])


def build_gallery():
    p = ""
    body = hero(p, "nsdl-1.jpg", "Our work", "Photos and videos from the field",
                "A look at our team at client sites, corporate offices and public campaigns across India.",
                contact_buttons(p), small=True)
    body += f"""<section class="section"><div class="wrap">
  {section_head("Our work", "Featured project")}
  {project_card(p)}
  <div style="height:64px"></div>
  {section_head("Photos", "Campaign gallery")}
  {gallery_block(p, PHOTOS, filters=True, captions=False)}
</div></section>"""
    body += f"""<section class="section dark"><div class="wrap">
  {section_head("Videos", "Watch our performances")}
  {videos_block(GALLERY_VIDEO_IDS)}
  <p style="margin-top:26px"><a class="btn btn-gold" href="{YOUTUBE}" target="_blank" rel="noopener">{icon("play")}Subscribe on YouTube</a></p>
</div></section>"""
    body += cta_block(p)
    return page("gallery.html", "Our Work – Photos & Videos",
                "Photos and videos of Vichar Manch nukkad natak and corporate street theatre for BPCL, Hindustan Platinum, John Cockerill, Häfele, Aditya Birla Group, NSDL and public awareness campaigns.",
                body, current="gallery.html", og_image="nsdl-1.jpg",
                seo_title="Our Work – Nukkad Natak Photos & Videos", crumbs=[("Our Work", "gallery.html")])


def build_videos():
    p = ""
    body = hero(p, "stage-performance-1.jpg", "Videos", "Watch our performances",
                "Nukkad natak and corporate theatre on POSH, workplace values, women's safety, cleanliness and more.",
                contact_buttons(p), small=True)
    body += f"""<section class="section" id="videos"><div class="wrap">
  {section_head("Video gallery", "Videos", "Click any video to play it.")}
  {video_gallery()}
  <p style="margin-top:30px"><a class="btn btn-maroon" href="{YOUTUBE}" target="_blank" rel="noopener">{icon("play")}More on our YouTube channel</a></p>
</div></section>"""
    body += cta_block(p)
    return page("videos.html", "Videos",
                "Watch Vichar Manch nukkad natak videos: POSH awareness plays for Aditya Birla Group, Hindustan Platinum and John Cockerill, women safety, Swachhta cleanliness and more.",
                body, current="videos.html", og_image="stage-performance-1.jpg",
                seo_title="Nukkad Natak Videos – POSH, Safety & Awareness Street Plays", crumbs=[("Videos", "videos.html")],
                schema=video_schema())


def build_contact():
    p = ""
    phone_links = "".join(f'<a href="tel:+91{d}">{v}</a>' for d, v in PHONES)
    svc_opts = "".join(f"<option>{E(s['title'])}</option>" for s in SERVICES)
    body = hero(p, "aditya-birla-seamex.jpg", "Contact", "Let’s plan your next campaign",
                "Share your dates, locations and topic. We’ll send our company profile and suggest suitable plays.",
                contact_buttons(p), small=True)
    body += f"""<section class="section"><div class="wrap contact-grid">
  <div class="reveal">
    <span class="kicker">Get in touch</span>
    <h2>Talk to Vichar Manch</h2>
    <ul class="contact-list">
      <li><span class="ic">{icon("phone")}</span><div class="phones"><b>Call us</b>{phone_links}</div></li>
      <li><span class="ic">{icon("mail")}</span><div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
      <li><span class="ic">{icon("pin")}</span><div><b>Locations</b><span style="font-weight:600;font-size:1.08rem">Head office: Delhi<br>Operations: Mumbai<br>Performing Pan India</span></div></li>
      <li><span class="ic">{brand_icon("whatsapp")}</span><div><b>WhatsApp</b><a href="{E(WHATSAPP_URL)}" target="_blank" rel="noopener noreferrer">Chat with us on WhatsApp</a></div></li>
    </ul>
    <div class="contact-social">
      <b>Follow Vichar Manch</b>
      {social_links("social-lg social-light", labels=True)}
    </div>
  </div>
  <form class="form reveal" id="enquiry" data-wa="{WHATSAPP}" data-email="{EMAIL}" novalidate>
    <h3>Send an enquiry</h3>
    <p class="hint">Fill this in and send it to us on WhatsApp or by email.</p>
    <div class="field-row">
      <div class="field"><label for="f-name">Your name *</label><input id="f-name" name="name" required autocomplete="name"></div>
      <div class="field"><label for="f-org">Organisation</label><input id="f-org" name="org" autocomplete="organization"></div>
    </div>
    <div class="field-row">
      <div class="field"><label for="f-phone">Phone *</label><input id="f-phone" name="phone" type="tel" required autocomplete="tel"></div>
      <div class="field"><label for="f-city">City / site</label><input id="f-city" name="city"></div>
    </div>
    <div class="field"><label for="f-service">What do you need?</label><select id="f-service" name="service"><option>Not sure yet</option>{svc_opts}</select></div>
    <div class="field"><label for="f-msg">Dates, number of shows, language, anything else</label><textarea id="f-msg" name="message" rows="4"></textarea></div>
    <div class="btn-row">
      <button class="btn btn-wa" type="submit" value="wa">Send on WhatsApp</button>
      <button class="btn btn-maroon" type="submit" value="email">Send by email</button>
    </div>
  </form>
</div></section>"""
    body += f"""<section class="section alt"><div class="wrap" style="max-width:900px">
  {section_head("Before you call", "Common questions", center=True)}
  {faq_block(FAQ)}
</div></section>"""
    return page("contact.html", "Contact Us",
                f"Book a nukkad natak or corporate awareness play anywhere in India. Call Vichar Manch on {' or '.join(v for _, v in PHONES)}, or email {EMAIL}.",
                body, current="contact.html", og_image="aditya-birla-seamex.jpg",
                seo_title="Contact Us – Book a Nukkad Natak Anywhere in India", crumbs=[("Contact", "contact.html")],
                schema=[{"@type": "ContactPage", "@id": f"{SITE_URL}/contact.html#contact", "url": f"{SITE_URL}/contact.html",
                         "name": "Contact Vichar Manch", "about": {"@id": ORG_ID}}])


def write(rel, content):
    """Write a file under site/. Returns True if its content changed."""
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    old = None
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            old = f.read()
    if old == content:
        return False
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    print("wrote", rel)
    return True


def old_lastmods():
    """lastmod dates from the previous sitemap, so unchanged pages keep their date."""
    import re
    path = os.path.join(OUT, "sitemap.xml")
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        xml = f.read()
    return dict(re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", xml))


def main():
    import datetime
    import re
    pages = {  # every page that is built goes into the sitemap automatically
        "index.html": build_home(), "about.html": build_about(), "services.html": build_services(),
        **{f"services/{s['slug']}.html": build_service(s) for s in SERVICES},
        "clients.html": build_clients(), "gallery.html": build_gallery(),
        "videos.html": build_videos(), "contact.html": build_contact(),
        **{x["file"]: build_landing(x) for x in LANDING},
        "sitemap.html": build_sitemap_page(),
    }
    changed = {rel: write(rel, html_) for rel, html_ in pages.items()}
    if GOOGLE_VERIFY_FILE:  # Search Console ownership check; not a page, so not in the sitemap
        write(GOOGLE_VERIFY_FILE, f"google-site-verification: {GOOGLE_VERIFY_FILE}")
    if SITE_URL:
        today = datetime.date.today().isoformat()
        prev = old_lastmods()
        urls = []
        for rel, html_ in pages.items():
            loc = f"{SITE_URL}/{'' if rel == 'index.html' else rel}"
            lastmod = today if changed[rel] or loc not in prev else prev[loc]
            # photos on the page, so they can show up in Google Images
            imgs = dict.fromkeys(re.findall(r'assets/img/([\w-]+\.(?:webp|jpg))', html_))
            img_xml = "".join(f"<image:image><image:loc>{SITE_URL}/assets/img/{i}</image:loc></image:image>" for i in imgs)
            urls.append(f"<url><loc>{loc}</loc><lastmod>{lastmod}</lastmod>{img_xml}</url>")
        write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
              'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + "\n".join(urls) + "\n</urlset>\n")
        write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")


if __name__ == "__main__":
    main()
