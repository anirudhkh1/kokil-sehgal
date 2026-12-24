"""
Every project on the site: the words, and which files to show.

Edit this file, then run:  python scripts/build_work.py

Paths are relative to extracted/. A "row" is a list of files shown side by side
at the same height, whatever their shapes. A file is either a path, or a dict:
    {"src": path, "tall": True}             long email/page, shown cropped, opens full
    {"src": path, "crop": (l, t, r, b)}     part of the image, as fractions 0..1
    {"src": "x.pdf", "page": 1, ...}        a PDF page
    {"src": path, "alt": "..."}             own description (else the section's is used)
Animated GIFs are turned into small looping videos automatically.
"""

P = "Portfolio/"
B = "Bombae/"
ROLL = P + "Rollplay Campaign/"
HAIR = P + "Hairstyling PRODUCT/"
TRIM = P + "Trimmer Campaign/"
RAZ = P + "Body Razor Campaign/"
SALE = P + "11_11 Manifestation sale/"
PACK = P + "Product Packagings/"
MAIL = B + "Emailer/"
STORE = B + "New brandstore/"
OLD = P + "Portfolio 2022-2023 .pdf"


def old(page, l, t, r, b, alt):
    return {"src": OLD, "page": page, "crop": (l, t, r, b), "alt": alt}


PROJECTS = [
    {
        "slug": "rollplay",
        "group": "bombae",
        "title": "Rollplay",
        "brand": "Bombae",
        "made": "Listings, ads, A+ pages",
        "summary": "Launch creative for a body razor with a roller built in.",
        "intro": "Rollplay is a Bombae body razor with a roller behind the blades. It comes in three versions: Glow, Mini and Pro. Each one needed its own listing, and all of them had to look like one family next to each other in search results.",
        "cover": {"src": ROLL + "Ads/2000x2000-.jpg", "alt": "Rollplay ad: a smiling model holds the razor beside the line Get smooth. Get rolling."},
        "sections": [
            {"title": "Ads", "text": "Launch ads that explain the product in one line, followed by a carousel built from real reviews.",
             "alt": "Rollplay ad",
             "rows": [[ROLL + "Ads/SET 2_/1.jpg", ROLL + "Ads/SET 2_/2.jpg", ROLL + "Ads/1080x1080.gif"],
                      [ROLL + "Ads/carousel/1.jpg", ROLL + "Ads/carousel/2.jpg", ROLL + "Ads/carousel/3.jpg", ROLL + "Ads/carousel/4.jpg"]]},
            {"title": "Marketplace listings", "text": "Pro leads with the metal handle and wall holder, Mini with travel, Glow with everyday value.",
             "alt": "Rollplay marketplace listing image",
             "rows": [[ROLL + "Listing/Pro/2.jpg", ROLL + "Listing/Pro/1.jpg"],
                      [ROLL + "Listing/Pro/7.jpg", ROLL + "Listing/Pro/5.jpg", ROLL + "Listing/Pro/6.jpg"],
                      [ROLL + "Listing/Mini/7.jpg", ROLL + "Listing/Mini/6.jpg", ROLL + "Listing/Mini/1.jpg"],
                      [ROLL + "Listing/Glow/2.jpg", ROLL + "Listing/Glow/1..jpg", ROLL + "Listing/Glow/6.jpg"]]},
            {"title": "A+ pages", "text": "The long product story that sits under the listing on Amazon.",
             "alt": "Rollplay A+ page",
             "rows": [[{"src": ROLL + "A+/mini-A+.jpg", "tall": True}, {"src": ROLL + "A+/Rollplay-glow-A+.jpg", "tall": True}, {"src": ROLL + "A+/rollplay-A+-mobile.jpg", "tall": True}]]},
        ],
    },
    {
        "slug": "hairstyling",
        "group": "bombae",
        "title": "Hairstyling range",
        "brand": "Bombae",
        "made": "Listings, launch email, ads",
        "summary": "Five styling tools with one loud, playful look.",
        "intro": "Bombae moved from hair removal into hairstyling with a dryer, a blowout brush, a cordless curler, a multistyler and a straightening brush. The range got its own visual world: colour gradients, 3D stickers and before-and-after clocks that show how fast each tool works.",
        "cover": {"src": HAIR + "Listing/Hairplay/2-.jpg", "alt": "Hairplay listing image: a laughing model in lime green on a playground, next to the blowout brush."},
        "sections": [
            {"title": "Hairplay blowout brush", "text": "Listing, launch email and performance ads.",
             "alt": "Hairplay blowout brush creative",
             "rows": [[HAIR + "Listing/Hairplay/3-.jpg", HAIR + "Listing/Hairplay/8-.jpg", HAIR + "Listing/Hairplay/5-.jpg"],
                      [{"src": HAIR + "Launch Emailer/Launch-Emailer-Final-.jpg", "tall": True}, HAIR + "Ads/hairplay-Remarketing-.gif", HAIR + "Ads/Before-after-hairplay-.jpg", HAIR + "Ads/Perf-2-1080x1080-.png"]]},
            {"title": "Twister curler", "text": "A cordless curler, sold on speed and portability.",
             "alt": "Twister curler creative",
             "rows": [[{"src": B + "Twister Listing/New/desktop-banner-.jpg", "crop": (0, 0.03, 1, 0.985), "alt": "Born Twisted web banner for the Twister curler"}],
                      [HAIR + "Listing/Curler/2-.jpg", HAIR + "Listing/Curler/3-.jpg", HAIR + "Listing/Curler/4-.jpg"],
                      [HAIR + "Listing/Curler/6-.jpg", HAIR + "Listing/Curler/8-.jpg", HAIR + "Listing/Curler/1-.jpg"]]},
            {"title": "Headstart dryer", "text": "Listing images and the A+ page.",
             "alt": "Headstart hair dryer creative",
             "rows": [[HAIR + "Listing/Headstart/2.jpg", HAIR + "Listing/Headstart/5.jpg", HAIR + "Listing/Headstart/4.jpg"],
                      [HAIR + "Listing/Headstart/3.jpg", HAIR + "Listing/Headstart/6.jpg", {"src": HAIR + "A+/dryer .jpg", "tall": True}]]},
            {"title": "Hairess multistyler", "text": "A refreshed listing for the 3-in-1, then the 5-in-1 Pro.",
             "alt": "Hairess multistyler listing image",
             "rows": [[B + "Hairess new Identity Listing/2 .jpg", B + "Hairess new Identity Listing/7-.jpg", B + "Hairess new Identity Listing/9-.jpg"],
                      [B + "NON BLDC Listings/2-2-.jpg", B + "NON BLDC Listings/3-.jpg", B + "NON BLDC Listings/6-.jpg", B + "NON BLDC Listings/9.jpg"]]},
            {"title": "Straightening brush", "text": "Same system, warmer palette.",
             "alt": "Straightening brush creative",
             "rows": [[B + "Straightening bRush/2-2-.jpg", B + "Straightening bRush/3-.jpg", B + "Straightening bRush/11-.jpg", {"src": B + "Straightening bRush/Straightener-brush-A+-Mobile-version--.jpg", "tall": True}]]},
        ],
    },
    {
        "slug": "packaging",
        "group": "bombae",
        "title": "Packaging",
        "brand": "Bombae",
        "made": "Cartons, labels, print files",
        "summary": "Cartons, labels and pouches, from dieline to shelf.",
        "intro": "One violet, one wing and a holographic band hold the range together. Inside that system each product gets its own ingredient, colour and tone of voice. I took packs through to print-ready dielines, including the small print, barcodes and spot colour.",
        "cover": {"src": PACK + "Lavender Rose .webp.avif", "alt": "Rose lavender bathing bar and its violet carton on foam and dried lavender."},
        "sections": [
            {"title": "Bathing bars", "text": "A set of soap cartons on one shared net.",
             "alt": "Bombae bathing bar carton",
             "rows": [[PACK + "Coconut Soap .webp.avif", PACK + "Kojic Turmeric .webp.avif", PACK + "lemonchillo soap .webp.avif"],
                      [{"src": B + "Coffee cinnamon _NEW KLD/Coffee cinnamon .pdf", "page": 1, "crop": (0.03, 0.08, 1, 0.98), "alt": "Print dieline for the coffee cinnamon bathing bar carton, with fold lines and spot colours"},
                       {"src": B + "wine bathing bar NEW KLD/wine bathing bar NEW KLD .pdf", "page": 1, "crop": (0.12, 0.09, 0.9, 0.95), "alt": "Print dieline for the wine bathing bar carton"}]]},
            {"title": "Skin and body", "text": "",
             "alt": "Bombae skincare packaging",
             "rows": [[PACK + "acne patch .webp.avif", PACK + "eye patch .webp.avif", PACK + "whipped hand cream .webp"],
                      [PACK + "3-in-1 soothing spary .webp.avif", PACK + "heat Protectant .webp", B + "Wax Powder/3.jpg", B + "Wax Powder/Wax-strip-choco-FOP-.jpg"]]},
            {"title": "Tools and devices", "text": "",
             "alt": "Bombae device packaging",
             "rows": [[PACK + "Hairplay .jpg.webp", PACK + "Twister curler .webp", PACK + "6-in-1 Trimmer .webp"],
                      [{"src": TRIM + "Packaging/twofaced.png", "crop": (0, 0.13, 1, 1), "alt": "Unfolded carton artwork for the Twofaced eyebrow and facial trimmer"},
                       {"src": TRIM + "Packaging/facial hair mini trimmer CRANK  .pdf", "page": 1, "crop": (0.13, 0, 0.84, 0.69), "alt": "Print dieline for the facial hair mini trimmer carton"}]]},
        ],
    },
    {
        "slug": "trimmer",
        "group": "bombae",
        "title": "6-in-1 trimmer",
        "brand": "Bombae",
        "made": "Carton, ads, listing",
        "summary": "One product, from the carton to the ads.",
        "intro": "A trimmer with six uses has a lot to explain. The carton lists what it does on a holographic strip, the listing answers practical questions, and the ads have fun with everything else.",
        "cover": {"src": TRIM + "Ads/1080x1920-(2).jpg", "alt": "Girl math 101 ad: a woman floats in a pool beside a giant trimmer."},
        "sections": [
            {"title": "Ads", "text": "Statics and short loops for social.",
             "alt": "6-in-1 trimmer ad",
             "rows": [[TRIM + "Ads/1080-X-1350.png", TRIM + "Ads/1080X1350 copy.gif", TRIM + "Ads/1080-X1350.gif"],
                      [TRIM + "Ads/1080x1920-(2).jpg", TRIM + "Ads/1080x1920-.gif", TRIM + "Ads/1080x1920-.jpg", B + "remarketing-trimmer-2.jpg"]]},
            {"title": "Carton", "text": "The print file, with fold lines and spot colours.",
             "alt": "Print dieline for the 6-in-1 trimmer carton",
             "rows": [[{"src": TRIM + "Packaging/6-IN-1 Trimmer-NEW-v7 .pdf", "page": 1}, PACK + "6-in-1 Trimmer .webp"]]},
            {"title": "Marketplace listing", "text": "",
             "alt": "6-in-1 trimmer listing image",
             "rows": [[TRIM + "Listing/1.jpg", TRIM + "Listing/3.jpg", TRIM + "Listing/7.jpg", TRIM + "Listing/8.jpg"]]},
        ],
    },
    {
        "slug": "eleven-eleven",
        "group": "bombae",
        "title": "11.11 sale",
        "brand": "Bombae",
        "made": "Campaign idea, stories, CRM",
        "summary": "A sale day turned into a manifestation moment.",
        "intro": "11:11 is when you make a wish, so the sale became one. Portals, alarm clocks and velvet curtains replaced the usual price burst. A second, summery version went out through CRM with a free tote.",
        "cover": {"src": SALE + "11-11-.gif", "alt": "11:11 sale alert: a glowing violet alarm clock on a bedside table."},
        "sections": [
            {"title": "Manifestation sale", "text": "",
             "alt": "11.11 sale story",
             "rows": [[SALE + "1080x1920- (1).jpg", SALE + "11-11-.gif", SALE + "1080x1920.jpg", SALE + "11-11-SALE-.gif"]]},
            {"title": "The first 11:11 of 2026", "text": "",
             "alt": "11:11 of 2026 story",
             "rows": [[SALE + "11-11-2026--21-.jpg", SALE + "11-11-2026--3-.jpg", SALE + "11-11-2026-.jpg", SALE + "11-11-2026--4--.gif"]]},
            {"title": "Summer edition", "text": "",
             "alt": "11.11 summer sale creative",
             "rows": [[B + "crm-summer-2-.jpg", B + "crm-summer-1-.jpg", B + "4...jpg", B + "crm-summer-4-.jpg"]]},
        ],
    },
    {
        "slug": "flexi-pro",
        "group": "bombae",
        "title": "Flexi Pro razor",
        "brand": "Bombae",
        "made": "Carton, blister, listing",
        "summary": "Avocado, argan and aloe, made to look as smooth as it shaves.",
        "intro": "Flexi Pro is a body razor with a moisture bar of avocado, argan and aloe. The ingredient became the idea, on the carton, on the blister pack for shops and through the listing.",
        "cover": {"src": RAZ + "Listings/2-.jpg", "alt": "Smooth like butter: the Flexi Pro razor rests on whipped cream in half an avocado."},
        "sections": [
            {"title": "Packaging", "text": "A carton for online orders and a hanging blister pack for shops.",
             "alt": "Flexi Pro packaging",
             "rows": [[RAZ + "Listings/1-.jpg",
                       {"src": RAZ + "Packaging/Export_Dieline_RGB_2025-04-03 (2).pdf", "page": 1, "crop": (0.07, 0.17, 0.645, 0.935), "alt": "Print dieline for the Flexi Pro razor carton"},
                       {"src": B + "Flexi Pro MT blister/Flexi Pro MT blister .pdf", "page": 1, "crop": (0.09, 0.05, 0.86, 0.85), "alt": "Blister card artwork for the Flexi Pro razor"}]]},
            {"title": "Listing and A+ page", "text": "",
             "alt": "Flexi Pro listing image",
             "rows": [[RAZ + "Listings/2-.jpg", RAZ + "Listings/5-.jpg", RAZ + "Listings/6-.jpg", {"src": RAZ + "A+/Premium-disposable-razor-A+-.jpg", "tall": True}]]},
        ],
    },
    {
        "slug": "email",
        "group": "bombae",
        "title": "Email and CRM",
        "brand": "Bombae",
        "made": "Newsletters, journeys, WhatsApp",
        "summary": "Emails with a voice, including the ones nobody designs.",
        "intro": "Order updates and cart reminders are easy to leave plain. These got the same care as the campaigns, alongside two regular newsletters: Bombae Times and Monday Masterclass.",
        "cover": {"src": MAIL + "Hairstyle CRM Journey/Hairess/hairess-Cart-abandonment-.png", "tall": True, "alt": "Cart reminder email: the Hairess multistyler sits in a tiny shopping trolley."},
        "sections": [
            {"title": "Order journey", "text": "Cart reminder, order confirmed and order shipped, set in an old desktop interface.",
             "alt": "Hairess order journey email",
             "rows": [[{"src": MAIL + "Hairstyle CRM Journey/Hairess/hairess-Cart-abandonment-.png", "tall": True}, {"src": MAIL + "Hairstyle CRM Journey/Hairess/Order-confirmed-.png", "tall": True}, {"src": MAIL + "Hairstyle CRM Journey/Hairess/order-shipped-.png", "tall": True}]]},
            {"title": "Newsletters", "text": "",
             "alt": "Bombae newsletter",
             "rows": [[{"src": MAIL + "Bombae times New format/24th June 2025/Preview-.jpg", "tall": True, "alt": "Bombae Times newsletter"}, {"src": MAIL + "Monday master class 30/Monday-masterclass.jpg", "tall": True, "alt": "Monday Masterclass newsletter"}, {"src": MAIL + "Cancell/order-cancelled-.jpg", "tall": True, "alt": "Order cancelled email with a win-back offer"}]]},
            {"title": "Offers and seasons", "text": "",
             "alt": "Bombae offer email",
             "rows": [[MAIL + "Year end sale/Year-end-sale.gif", MAIL + "Christmas/1.gif", MAIL + "B2G2 CHristmas/Buy2Get2.gif", MAIL + "Mini trimmer/emailer.jpg"],
                      [MAIL + "moH mAYA @699/d2c-Mobile-banner-.jpg", MAIL + "Cartridge/Cartridge-whatsapp-.jpg", MAIL + "Freebie-friday-.png"]]},
        ],
    },
    {
        "slug": "brandstore",
        "group": "bombae",
        "title": "Amazon brandstore",
        "brand": "Bombae",
        "made": "Store layout, banners, tiles",
        "summary": "A shopfront inside Amazon that still feels like Bombae.",
        "intro": "The store sorts the full range into six clear doors. Close-up photography does the talking, so shoppers can find the right aisle without reading much.",
        "cover": {"src": STORE + "hairstyling-.jpg", "alt": "Hair appliance tile from the Amazon brandstore."},
        "sections": [
            {"title": "Storefront", "text": "",
             "alt": "Bombae Amazon brandstore",
             "rows": [[{"src": STORE + "preview-.jpg", "tall": True, "crop": (0.02, 0.118, 0.98, 1), "alt": "The full Bombae brandstore on a phone"}, STORE + "face-razors.jpg", STORE + "perfumes.jpg"]]},
            {"title": "Category banners", "text": "",
             "alt": "Brandstore category banner",
             "rows": [[STORE + "Category top banner/hairstyling-top-banner-.jpg"], [STORE + "Category top banner/face-razors-.jpg"], [STORE + "Category top banner/personal-care-.jpg"]]},
        ],
    },
    {
        "slug": "bombay-shaving-company-women",
        "group": "bombae",
        "title": "Before it was Bombae",
        "brand": "Bombay Shaving Company Women",
        "made": "Campaigns, print, retail",
        "summary": "Campaigns, mall branding and a card you can plant, 2022 to 2023.",
        "intro": "The brand was called Bombay Shaving Company Women before it became Bombae. This is a selection from those years: brand campaigns, an IPL partnership with Mumbai Indians, and print work for malls and parcels.",
        "cover": old(28, .1035, .2140, .8985, .5265, "Break the Hairarchy campaign banner with a group of women against violet."),
        "sections": [
            {"title": "Campaigns", "text": "The brand ambassador launch, Break the Hairarchy for Women's Day, and the IPL.",
             "alt": "Campaign banner",
             "rows": [[old(28, .1035, .2140, .8985, .5265, "Break the Hairarchy campaign banner"), old(23, .0985, .0705, .9050, .3900, "Three million views banner from the ambassador launch")],
                      [old(23, .0965, .6580, .9025, .9285, "Launch banner with the full product range"), old(29, .1085, .2265, .8925, .4405, "Banner for the Mumbai Indians grooming partnership")],
                      [old(28, x0, y0, x1, y1, "Break the Hairarchy portrait") for x0, y0, x1, y1 in
                       ((.1035, .536, .3610, .718), (.3710, .536, .6300, .718), (.6400, .536, .8985, .718), (.2375, .726, .4955, .907), (.5055, .726, .7630, .907))]]},
            {"title": "Print and retail", "text": "Standees, escalator branding, and a thank-you card on seed paper that you can plant.",
             "alt": "Print work",
             "rows": [[old(31, .0715, .2640, .9285, .5490, "Three retail standees"), old(31, .0660, .5700, .9360, .9370, "Escalator branding for a mall"),
                       old(32, .19, .59, .80, .915, "Thank-you card printed on seed paper, front and back")]]},
        ],
    },
    {
        "slug": "forest-essentials",
        "group": "other",
        "title": "Forest Essentials",
        "brand": "Forest Essentials",
        "made": "Social ads",
        "summary": "A night cream, told in four frames.",
        "intro": "Four statics for the Soundarya Night Cream. The label already shows a moon in a dark blue sky, so the ads begin there: night, gold, ingredients, result.",
        "cover": {"src": P + "Forest Essential/Static/2.jpg", "alt": "Soundarya Night Cream jar surrounded by gold dust against a night sky."},
        "sections": [
            {"title": "The set", "text": "", "alt": "Soundarya Night Cream ad",
             "rows": [[P + "Forest Essential/Static/1.jpg", P + "Forest Essential/Static/2.jpg"], [P + "Forest Essential/Static/3.jpg", P + "Forest Essential/Static/4.jpg"]]},
        ],
    },
    {
        "slug": "andamen",
        "group": "other",
        "title": "Andamen",
        "brand": "Andamen",
        "made": "Carousel ad, email",
        "summary": "Linen you can almost feel through the screen.",
        "intro": "Rise is Andamen's collection in European linen. The creative keeps words to a minimum and uses a square swatch to bring the weave up close.",
        "cover": {"src": P + "Andamen Clothing Brand/Carousel AD/1.jpg", "alt": "Rise by Andamen: a man in a pink linen shirt against a blue sky."},
        "sections": [
            {"title": "Carousel ad", "text": "", "alt": "Rise by Andamen carousel ad",
             "rows": [[P + "Andamen Clothing Brand/Carousel AD/1.jpg", P + "Andamen Clothing Brand/Carousel AD/2.-2.jpg", P + "Andamen Clothing Brand/Carousel AD/3-.jpg", P + "Andamen Clothing Brand/Carousel AD/4-.jpg"]]},
            {"title": "Email and static", "text": "", "alt": "Rise by Andamen",
             "rows": [[{"src": P + "Andamen Clothing Brand/Emailer/Emailer-.jpg", "tall": True, "alt": "Rise by Andamen launch email"}, P + "Andamen Clothing Brand/Single Static Ad/ad-1-.jpg", P + "Andamen Clothing Brand/Carousel AD/2-.jpg"]]},
        ],
    },
    {
        "slug": "enamor",
        "group": "other",
        "title": "Enamor",
        "brand": "Enamor",
        "made": "Ads, banner, email",
        "summary": "Seasonal ads for an innerwear and athleisure label.",
        "intro": "Season launches and offers for Enamor, built from cut-out photography, fine line patterns and the brand's hot pink.",
        "cover": {"src": P + "Enamor/Ad-set-1.gif", "alt": "Enamor autumn winter ad: a woman in pink joggers and a maroon jacket."},
        "sections": [
            {"title": "Athleisure and email", "text": "", "alt": "Enamor creative",
             "rows": [[P + "Enamor/banner-1.jpg"], [P + "Enamor/Ad-set-1.gif", {"src": P + "Enamor/Mailer.gif", "alt": "Enamor offer email"}]]},
        ],
    },
    {
        "slug": "lenskart",
        "group": "other",
        "title": "Lenskart",
        "brand": "Lenskart",
        "made": "Landing page, banners",
        "summary": "A sunglasses landing page for every generation.",
        "intro": "A mobile landing page that lets people shop sunglasses by person, by shape or by brand, with banners for John Jacobs and Hooper.",
        "cover": {"src": P + "Lenskart/Landing Page.pdf", "page": 1, "tall": True, "alt": "Lenskart sunglasses landing page: a father, daughter and mother peer over their sunglasses."},
        "sections": [
            {"title": "Landing page and banners", "text": "", "alt": "Lenskart creative",
             "rows": [[{"src": P + "Lenskart/Landing Page.pdf", "page": 1, "tall": True, "alt": "Lenskart sunglasses landing page"}, P + "Lenskart/banner-1 copy.jpg", P + "Lenskart/banner-2 copy.gif"]]},
        ],
    },
]

# How the covers are grouped on the home page. Each inner list is one row.
HOME_ROWS = {
    "bombae": [["rollplay", "hairstyling"],
               ["trimmer", "packaging", "eleven-eleven"],
               ["flexi-pro", "email", "brandstore"],
               ["bombay-shaving-company-women"]],
    "other": [["forest-essentials", "andamen", "enamor", "lenskart"]],
}
