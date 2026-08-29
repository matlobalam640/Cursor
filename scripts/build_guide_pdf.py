#!/usr/bin/env python3
"""Build a beginner-friendly PDF guide for the Ahrefs research task."""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "Ahrefs-SEO-Work-Beginner-Guide.pdf"

pdfmetrics.registerFont(TTFont("Inter", "/usr/share/fonts/truetype/macos/Inter-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Inter-Medium", "/usr/share/fonts/truetype/macos/Inter-Medium.ttf"))
pdfmetrics.registerFont(TTFont("Inter-SemiBold", "/usr/share/fonts/truetype/macos/Inter-SemiBold.ttf"))
pdfmetrics.registerFont(TTFont("Inter-Bold", "/usr/share/fonts/truetype/macos/Inter-Bold.ttf"))

NAVY = colors.HexColor("#0F2744")
NAVY_DARK = colors.HexColor("#0B1C31")
ORANGE = colors.HexColor("#E8710A")
CREAM = colors.HexColor("#F7F4EE")
SOFT_BLUE = colors.HexColor("#E8F1F8")
SOFT_AMBER = colors.HexColor("#FFF3E0")
SOFT_GREEN = colors.HexColor("#E7F4EA")
SOFT_RED = colors.HexColor("#F8E8E6")
GRAY = colors.HexColor("#5B6573")
LINE = colors.HexColor("#D7DDE5")
WHITE = colors.white


def styles():
    base = getSampleStyleSheet()
    s = {
        "cover_kicker": ParagraphStyle(
            "cover_kicker",
            fontName="Inter-SemiBold",
            fontSize=10,
            textColor=ORANGE,
            alignment=TA_CENTER,
            letterSpacing=1.2,
            spaceAfter=8,
        ),
        "cover_title": ParagraphStyle(
            "cover_title",
            fontName="Inter-Bold",
            fontSize=28,
            leading=34,
            textColor=NAVY,
            alignment=TA_CENTER,
            spaceAfter=12,
        ),
        "cover_sub": ParagraphStyle(
            "cover_sub",
            fontName="Inter",
            fontSize=12,
            leading=18,
            textColor=GRAY,
            alignment=TA_CENTER,
        ),
        "h1": ParagraphStyle(
            "h1",
            fontName="Inter-Bold",
            fontSize=16,
            leading=22,
            textColor=NAVY,
            spaceBefore=4,
            spaceAfter=10,
        ),
        "h2": ParagraphStyle(
            "h2",
            fontName="Inter-SemiBold",
            fontSize=12.5,
            leading=17,
            textColor=NAVY,
            spaceBefore=8,
            spaceAfter=6,
        ),
        "body": ParagraphStyle(
            "body",
            fontName="Inter",
            fontSize=10.5,
            leading=15.5,
            textColor=NAVY_DARK,
            spaceAfter=8,
        ),
        "small": ParagraphStyle(
            "small",
            fontName="Inter",
            fontSize=9,
            leading=13,
            textColor=NAVY_DARK,
        ),
        "cell": ParagraphStyle(
            "cell",
            fontName="Inter",
            fontSize=8.5,
            leading=12,
            textColor=NAVY_DARK,
        ),
        "cell_head": ParagraphStyle(
            "cell_head",
            fontName="Inter-SemiBold",
            fontSize=8.5,
            leading=12,
            textColor=WHITE,
        ),
        "bullet": ParagraphStyle(
            "bullet",
            fontName="Inter",
            fontSize=10.5,
            leading=15,
            textColor=NAVY_DARK,
            leftIndent=14,
            firstLineIndent=-10,
            spaceAfter=3,
        ),
        "caption": ParagraphStyle(
            "caption",
            fontName="Inter",
            fontSize=8.5,
            leading=12,
            textColor=GRAY,
            spaceAfter=8,
        ),
        "footer": ParagraphStyle(
            "footer",
            fontName="Inter",
            fontSize=8,
            textColor=GRAY,
        ),
        "box_title": ParagraphStyle(
            "box_title",
            fontName="Inter-Bold",
            fontSize=10,
            leading=14,
            textColor=NAVY,
            spaceAfter=4,
        ),
        "box_body": ParagraphStyle(
            "box_body",
            fontName="Inter",
            fontSize=9.5,
            leading=14,
            textColor=NAVY_DARK,
        ),
    }
    return s


S = styles()


def p(text, style="body"):
    return Paragraph(text, S[style])


def bullets(items):
    flow = []
    for item in items:
        flow.append(Paragraph(f'<font color="#E8710A">•</font>  {item}', S["bullet"]))
    flow.append(Spacer(1, 8))
    return flow


def callout(title, body, fill, border):
    inner = [
        p(title, "box_title"),
        p(body, "box_body"),
    ]
    table = Table([[inner]], colWidths=[7.1 * inch])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), fill),
                ("BOX", (0, 0), (-1, -1), 0.8, border),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (-1, -1), 10),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
            ]
        )
    )
    return KeepTogether([table, Spacer(1, 10)])


def simple_table(headers, rows, col_widths):
    head = [Paragraph(h, S["cell_head"]) for h in headers]
    data = [head]
    for row in rows:
        data.append([Paragraph(c, S["cell"]) for c in row])
    table = Table(data, colWidths=col_widths, repeatRows=1)
    style_cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ("GRID", (0, 0), (-1, -1), 0.4, LINE),
        ("FONTNAME", (0, 0), (-1, 0), "Inter-SemiBold"),
    ]
    for i in range(1, len(data)):
        if i % 2 == 0:
            style_cmds.append(("BACKGROUND", (0, i), (-1, i), CREAM))
        else:
            style_cmds.append(("BACKGROUND", (0, i), (-1, i), WHITE))
    table.setStyle(TableStyle(style_cmds))
    return table


def header_footer(canvas, doc):
    canvas.saveState()
    width, height = letter
    canvas.setFillColor(NAVY)
    canvas.rect(0, height - 28, width, 28, fill=1, stroke=0)
    canvas.setFillColor(WHITE)
    canvas.setFont("Inter-Medium", 8)
    canvas.drawString(0.7 * inch, height - 18, "Ahrefs research task  |  Beginner guide")
    canvas.drawRightString(width - 0.7 * inch, height - 18, "Important information only")
    canvas.setFillColor(ORANGE)
    canvas.rect(0, 0, width, 8, fill=1, stroke=0)
    canvas.setFillColor(GRAY)
    canvas.setFont("Inter", 8)
    canvas.drawString(0.7 * inch, 18, "Do not guess missing details. Confirm the job with the person who assigned it.")
    canvas.drawRightString(width - 0.7 * inch, 18, f"Page {doc.page}")
    canvas.restoreState()


def build():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=letter,
        leftMargin=0.7 * inch,
        rightMargin=0.7 * inch,
        topMargin=0.7 * inch,
        bottomMargin=0.55 * inch,
        title="Ahrefs SEO Work Beginner Guide",
        author="Prepared from your screenshots and task questions",
        subject="The important information for the keyword and website research task",
    )

    story = []

    # Cover
    story.append(Spacer(1, 18))
    story.append(p("KEEP THIS GUIDE", "cover_kicker"))
    story.append(p("What this Ahrefs work actually is", "cover_title"))
    story.append(
        p(
            "A simple explanation of the two tools, the Google Sheet, how the work can make money, "
            "and what you must confirm before you start.",
            "cover_sub",
        )
    )
    story.append(Spacer(1, 24))
    story.append(
        callout(
            "Read this first",
            "The screenshots show research tools, not a finished business. The tools help you check "
            "whether a website is strong. They do not tell you who the client is, what to sell, or "
            "whether you should email websites. This PDF keeps facts, likely guesses, and unconfirmed "
            "items clearly separated.",
            SOFT_AMBER,
            ORANGE,
        )
    )
    story.append(
        callout(
            "The one-sentence summary",
            "Someone likely wants you to find websites around a topic, check their Google traffic and "
            "authority, and put the good ones into a Google Sheet so that sheet can later be used for "
            "SEO, guest posts, backlinks, or website promotion.",
            SOFT_BLUE,
            colors.HexColor("#8AB0C8"),
        )
    )

    story.append(PageBreak())
    story.append(p("1. Separate facts from guesses", "h1"))
    story.append(
        p(
            "This is the most important rule. Do not mix these three groups in your head."
        )
    )

    story.append(
        simple_table(
            ["Type", "Meaning", "Examples"],
            [
                [
                    "From the screenshots",
                    "I can see this. Treat it as true.",
                    "The tools are Ahrefs Traffic Checker and almost certainly Authority Checker.",
                ],
                [
                    "Likely, not proven",
                    "This is a common use of these tools. It may be wrong.",
                    "The sheet will be used for guest posts or backlinks.",
                ],
                [
                    "Must confirm",
                    "Ask the person who gave you the task. Do not assume.",
                    "Minimum traffic, niche, whether you also contact websites, pay, and deadline.",
                ],
            ],
            [1.6 * inch, 2.4 * inch, 3.1 * inch],
        )
    )
    story.append(p("The table above is the filter for every later section.", "caption"))

    story.append(p("What the screenshots do show", "h2"))
    story.extend(
        bullets(
            [
                "Both phone shortcuts use the Ahrefs logo. Ahrefs is an SEO software company.",
                "One tool is Website Traffic Checker. The page says it is a free SEO tool for search traffic estimates.",
                "You type a domain or URL, choose a scope (the screenshot shows Subdomains), and tap Check traffic.",
                "The other shortcut is cut off as “Website Aut…”. With the Ahrefs logo, that is almost certainly Website Authority Checker.",
                "The traffic shortcut is circled, so that person is pointing you at traffic checking in particular.",
                "The “Letaido” banner at the top is an advertisement. It is not part of the task.",
            ]
        )
    )

    story.append(p("What the screenshots do not show", "h2"))
    story.extend(
        bullets(
            [
                "No keyword list, sample Google Sheet, prices, or client name.",
                "No proof that the job is guest posting, backlinks, ads, or affiliate marketing.",
                "No instruction to email websites, write articles, or buy links.",
            ]
        )
    )

    story.append(p("2. What are these two tools?", "h1"))
    story.append(
        p(
            "They are checkers. You already need a website address. Then you paste it in and get a score. "
            "They do not automatically find keywords, fill Google Sheets, or send emails."
        )
    )
    story.append(
        simple_table(
            ["Shortcut on the phone", "Full name", "Question it answers"],
            [
                [
                    "Website Tra… (circled)",
                    "Website Traffic Checker",
                    "About how many people find this website from Google?",
                ],
                [
                    "Website Aut…",
                    "Website Authority Checker",
                    "How strong or trusted does this website look? Ahrefs usually shows Domain Rating (DR) from 0 to 100.",
                ],
            ],
            [1.8 * inch, 2.1 * inch, 3.2 * inch],
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        callout(
            "Simple analogy",
            "If a website were a shop, authority is reputation and traffic is how many customers arrive from Google. "
            "Ahrefs numbers are estimates, not the website owner’s exact visitor count.",
            CREAM,
            LINE,
        )
    )

    story.append(p("3. Why collect keywords and website URLs?", "h1"))
    story.append(
        p(
            "A keyword is the topic. A website URL is a real site in that topic. Together they become a usable list. "
            "A keyword with no websites is only an idea. A URL with no keyword is only a random site."
        )
    )
    story.append(
        p(
            "<b>Example.</b> A company sells project management software. They do not want every website on the internet. "
            "They want relevant sites such as software blogs, review sites, or “write for us” pages. Your job is likely "
            "to find those sites, check them, and keep only the decent ones."
        )
    )

    story.append(p("4. What should you collect from the tools?", "h1"))
    story.append(
        simple_table(
            ["Source", "Collect this", "Why it matters"],
            [
                [
                    "Traffic Checker",
                    "Search / organic traffic estimate",
                    "A site with almost no visitors is usually a weak place to promote, guest post, or get a link.",
                ],
                [
                    "Authority Checker",
                    "Authority score, usually Domain Rating (DR)",
                    "A mention or link from a stronger site is usually more valuable than one from a tiny unknown site.",
                ],
                [
                    "The website itself",
                    "The exact URL you checked, plus notes",
                    "Homepage, article, or “write for us” page can all be useful, but you must ask which one they want.",
                ],
            ],
            [1.6 * inch, 2.3 * inch, 3.2 * inch],
        )
    )
    story.append(
        p(
            "Often useful, but not shown in your screenshots: contact email, country, language, niche, and a write-for-us page. "
            "Add those columns only if the person asks.",
            "caption",
        )
    )

    story.append(p("5. Google Sheet columns and one example row", "h1"))
    story.append(
        p(
            "Use this starter structure unless they give you a different one:"
        )
    )
    story.append(p("<b>Keyword | Website URL | Traffic | Authority/SEO Metric | Status | Notes</b>"))
    story.append(Spacer(1, 8))
    story.append(
        simple_table(
            ["Keyword", "Website URL", "Traffic", "Authority", "Status", "Notes"],
            [
                [
                    "project management software",
                    "https://www.example-pm-blog.com/write-for-us",
                    "~18,000/month (Ahrefs estimate)",
                    "DR 54",
                    "Keep",
                    "Software blog; has guest-post page; English; checked 29 Aug 2026",
                ],
                [
                    "project management software",
                    "https://www.weak-site-example.net",
                    "~400/month",
                    "DR 8",
                    "Skip",
                    "Traffic and authority too low",
                ],
                [
                    "remote work tools",
                    "https://www.work-magazine-example.com/contribute",
                    "~42,000/month",
                    "DR 61",
                    "Need contact",
                    "Strong site; no email found yet",
                ],
            ],
            [1.15 * inch, 1.55 * inch, 1.15 * inch, 0.85 * inch, 0.85 * inch, 1.55 * inch],
        )
    )
    story.append(
        p(
            "The URLs and numbers above are samples for learning. Replace them with real sites after you check them. "
            "Status examples: Keep, Skip, Need contact, Wrong niche, Already contacted.",
            "caption",
        )
    )

    story.append(p("6. The practical workflow", "h1"))
    story.append(
        p(
            "The Ahrefs tools do not invent a list of websites. They only check a site you already have. "
            "You still need a keyword and a way to find candidate URLs."
        )
    )
    story.extend(
        bullets(
            [
                "<b>Step 1. Get the keyword or niche.</b> Ask which topics, language, and country to use. Example: project management.",
                "<b>Step 2. Find websites.</b> Ask where to find them. Common methods include Google searches, a list they give you, or competitor blogs. A common guest-post search looks like: “write for us” plus the niche. That method is possible, not proven from your screenshots.",
                "<b>Step 3. Open the site.</b> Confirm it matches the topic. A cooking blog is useless for project-management software.",
                "<b>Step 4. Check traffic.</b> Paste the domain into Website Traffic Checker. Leave Subdomains unless they tell you otherwise. Copy the number into the sheet.",
                "<b>Step 5. Check authority.</b> Paste the same domain into Website Authority Checker. Copy Domain Rating or the score it shows.",
                "<b>Step 6. Keep or skip.</b> You need their minimum numbers. Do not invent cutoffs. A common pattern is “enough traffic + high enough DR + same niche + not spam.” Confirm the actual numbers.",
                "<b>Step 7. Fill one row per useful website.</b> Then stop unless they asked you to contact the sites, write articles, or do more.",
            ]
        )
    )

    story.append(p("7. How this work can make money", "h1"))
    story.append(
        p(
            "Nobody pays for random links in a spreadsheet. They pay because a good list saves time and helps a website grow."
        )
    )
    story.extend(
        bullets(
            [
                "A business wants more Google visitors, more leads, or more sales.",
                "One common method is getting mentioned or linked on other websites.",
                "Someone must find those websites and check they are not junk. That is the spreadsheet work.",
                "Then a marketer, writer, or SEO person uses the list to contact sites, publish articles, or place links.",
            ]
        )
    )
    story.append(
        p(
            "<b>Money example.</b> A company sells a $50/month tool. Twenty extra customers a month is $1,000/month. "
            "They may pay a few hundred dollars for a researched list of 50 good blogs, or much more if someone also "
            "writes and publishes the articles. Your current task looks like the first, cheaper stage: research."
        )
    )

    story.append(p("8. Who pays, and what is being sold?", "h1"))
    story.append(
        p(
            "<b>Who pays you:</b> the person who gave you the task. That person may be an SEO freelancer, an agency, "
            "a website owner, or someone reselling the list."
        )
    )
    story.append(
        p(
            "<b>Who pays them:</b> usually a business that wants more search traffic, more authority, or more leads."
        )
    )
    story.append(
        simple_table(
            ["Possible service", "What the client buys", "How your sheet is used"],
            [
                ["Prospect / website list", "A list of relevant sites with traffic and authority", "The sheet may be the whole product"],
                ["Guest posting", "Articles published on other websites", "Sheet = sites to contact"],
                ["Backlink building", "Links from other sites to the client’s site", "Sheet = sites worth getting a link from"],
                ["Website promotion", "Mentions, articles, listings, or links", "Sheet = promotion targets"],
                ["SEO reporting", "Proof that chosen sites are strong", "Sheet = evidence"],
            ],
            [1.7 * inch, 2.7 * inch, 2.7 * inch],
        )
    )
    story.append(
        p(
            "Most important confirmation: are you selling only the spreadsheet, or also contacting websites and publishing content?",
            "caption",
        )
    )

    story.append(p("9. What kind of work is this?", "h1"))
    story.append(
        p(
            "This is definitely related to SEO, because both tools are Ahrefs SEO checkers. The rest is possible, not proven."
        )
    )
    story.append(
        simple_table(
            ["Type", "Related?", "Why"],
            [
                ["SEO", "Yes", "Traffic and authority are SEO metrics."],
                ["Guest posting", "Possible", "A very common reason to collect niche URLs plus quality scores."],
                ["Backlinks", "Possible", "People check DR and traffic before trying to get a link."],
                ["Website promotion", "Possible", "Promotion here usually means getting the site featured on other sites and in Google, not only posting on social media."],
                ["Lead generation", "Possible, but different", "Only if the “leads” are websites to contact, not customers buying a product."],
                ["Affiliate marketing", "Unlikely as the main job", "Affiliate work is usually “review this product and earn commission,” not checking many sites’ DR and traffic."],
            ],
            [1.6 * inch, 1.7 * inch, 3.8 * inch],
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        callout(
            "Most common combination, still a possibility",
            "SEO research → find websites → check quality → use them for guest posts or backlinks. "
            "That fits these two tools very well, but the screenshots do not prove that this is the assigned job.",
            SOFT_GREEN,
            colors.HexColor("#8FBF9A"),
        )
    )

    story.append(p("What “promoting a website” usually means here", "h2"))
    story.append(
        p(
            "It usually does not mean posting on Facebook all day. It usually means: get the website seen on other "
            "websites and in Google. Example: a blog publishes “Best project management tools” and includes the client’s site, "
            "or the client writes a guest article with a link back. Ahrefs helps you choose which sites are worth using."
        )
    )

    story.append(p("10. The guest-post / backlink possibility", "h1"))
    story.append(
        p(
            "This is likely in this industry, but your screenshots do not prove it. A common job looks like this:"
        )
    )
    story.extend(
        bullets(
            [
                "Search Google for pages such as “write for us” plus a niche (technology, health, finance, and so on).",
                "Copy those website URLs.",
                "Check each one in Traffic Checker and Authority Checker.",
                "Keep only sites with enough traffic and DR.",
                "Put them in a sheet.",
                "Someone later emails: “Can I write an article for your site?”",
                "If published, the article often includes a backlink, which is a link to the client’s website.",
            ]
        )
    )
    story.append(
        p(
            "Why this fits: people use exactly these two checkers to vet sites before outreach. "
            "Why this is still not certain: the person might want competitor research, ad placements, partnership lists, or a report. Ask."
        )
    )

    story.append(p("11. Questions you should ask before you start", "h1"))
    story.append(p("Copy these and send them to the person who gave you the task."))
    story.extend(
        bullets(
            [
                "What is the final goal of this Google Sheet: guest posts, backlinks, competitor research, ads, or only a website list?",
                "After I fill the sheet, do I stop, or do I also contact the websites?",
                "Which keywords, niches, language, and countries should I use?",
                "Where should I find the websites: Google, a list you give me, or somewhere else?",
                "What is the minimum traffic I should accept?",
                "What is the minimum authority / DR I should accept?",
                "Should I save the homepage, a specific article, or a write-for-us / contact page?",
                "Which exact columns do you want?",
                "How many websites do you need (for example 20, 50, 100)?",
                "What should I skip: spam sites, other languages, sites that charge money, anything else?",
                "Are you using this for your own website or for a client?",
                "What is the pay, the deadline, and what counts as “done”?",
            ]
        )
    )
    story.append(
        callout(
            "Do not start a big list until these are answered",
            "You can learn the two tools now. You should not guess the business, the quality rules, or the final service.",
            SOFT_AMBER,
            ORANGE,
        )
    )

    story.append(p("12. Later: selling this skill on Fiverr, Upwork, or to clients", "h1"))
    story.append(
        p(
            "This is a possible future skill, not something the screenshots already set up."
        )
    )
    story.append(
        p(
            "<b>Service you can sell later:</b> “I will find websites in your niche, check their Ahrefs traffic and authority, "
            "and deliver a clean Google Sheet.”"
        )
    )
    story.append(
        KeepTogether(
            [
                simple_table(
                    ["Package idea", "What you deliver", "Notes"],
                    [
                        ["Basic", "20 relevant URLs + traffic + DR", "Research only"],
                        ["Standard", "50 URLs + metrics + write-for-us or contact links", "Prospecting list"],
                        ["Premium", "50–100 URLs, filtered, with notes on why each site is good", "Done-for-you list"],
                    ],
                    [1.5 * inch, 3.6 * inch, 2.0 * inch],
                )
            ]
        )
    )
    story.append(Spacer(1, 8))
    story.append(
        p(
            "Do not sell this yet until you know quality rules. A list of 50 junk sites is worthless. "
            "A list of 20 relevant, decent-traffic sites is useful. A clean way to start: do 10 real rows, "
            "show the sheet, and ask “Is this the format and quality you want?”"
        )
    )

    story.append(p("13. Final recap", "h1"))
    story.extend(
        bullets(
            [
                "The two apps are Ahrefs Website Traffic Checker and almost certainly Ahrefs Website Authority Checker.",
                "They help you judge whether a website is worth using.",
                "Collecting keywords + URLs + traffic + authority is usually SEO research.",
                "The money is in helping a website get visibility, mentions, guest posts, or backlinks.",
                "The screenshots prove the tools, not the exact service.",
                "Ask the questions in section 11 before you assume it is guest posting.",
            ]
        )
    )
    story.append(
        callout(
            "Remember",
            "Facts from the screenshots. Likely guesses. Questions still open. Keep those three groups separate, "
            "and this work stays clear instead of confusing.",
            SOFT_BLUE,
            colors.HexColor("#8AB0C8"),
        )
    )

    doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
    print(f"Wrote {OUTPUT}")


if __name__ == "__main__":
    build()
