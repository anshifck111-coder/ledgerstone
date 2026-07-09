"""
Ledgerstone Advisors — marketing website
A Flask application. Run with: python app.py
"""
from datetime import datetime

from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "dev-secret-key-change-in-production"  # needed for flash messages


# ---------------------------------------------------------------------------
# Content data — kept here (not hardcoded in templates) so copy is easy to
# update without touching HTML. In a larger app this would live in a CMS
# or a database; for a marketing site, a plain Python dict is plenty.
# ---------------------------------------------------------------------------

SERVICES = [
    {
        "slug": "bookkeeping",
        "number": "01",
        "name": "Bookkeeping & Data Entry",
        "tagline": "Foundation",
        "price": "Starting from \u20b93,000/mo",
        "who": "Pre-revenue startups, bootstrapped SaaS, family businesses, NRI-owned ventures.",
        "description": "Clean, current books — every transaction categorised, reconciled, and ready "
                       "for the day someone (an investor, a bank, a tax officer) asks to see them.",
        "includes": [
            "Bank & credit card reconciliation",
            "Transaction categorisation",
            "Monthly closing",
            "Founder-friendly summary, not just raw ledgers",
        ],
        "featured": False,
    },
    {
        "slug": "gst-filing",
        "number": "02",
        "name": "GST Return Preparation",
        "tagline": "Direct filing, no middleman",
        "price": "Starting from \u20b95,000/mo",
        "who": "SMEs, e-commerce sellers, multi-state service providers, restaurants and retailers.",
        "description": "GST (Goods & Services Tax) returns prepared and filed on time, every time — "
                        "including representation, since Ledgerstone files directly as a certified "
                        "GST Practitioner rather than routing you through a third party.",
        "includes": [
            "Monthly / quarterly return preparation",
            "Direct GST Practitioner filing",
            "Input tax credit reconciliation",
            "Notice & query support",
        ],
        "featured": False,
    },
    {
        "slug": "mis-reporting",
        "number": "03",
        "name": "MIS & Financial Reporting",
        "tagline": "See the business clearly",
        "price": "Starting from \u20b98,000/mo",
        "price_note": "Custom dashboards from \u20b950,000 one-time",
        "who": "Growth-stage startups and SMEs without an in-house FP&A (financial planning & analysis) team.",
        "description": "MIS (Management Information System) reports turn raw numbers into decisions — "
                        "a monthly view of what's working, what's not, and what to do next.",
        "includes": [
            "Monthly management reports",
            "Custom KPI dashboards",
            "Variance commentary",
            "Board-ready formatting",
        ],
        "featured": False,
    },
    {
        "slug": "budgeting-forecasting",
        "number": "04",
        "name": "Budgeting & Forecasting Support",
        "tagline": "Plan ahead with confidence",
        "price": "Starting from \u20b910,000/mo",
        "price_note": "Annual budget build from \u20b950,000",
        "who": "Series A/B startups, PE-backed SMEs, D2C brands.",
        "description": "A working budget and rolling forecast that actually gets used — built with "
                        "your team, not handed down at the end of a spreadsheet.",
        "includes": [
            "Annual budget construction",
            "Rolling forecast updates",
            "Scenario planning",
            "Budget-vs-actual tracking",
        ],
        "featured": False,
    },
    {
        "slug": "financial-modeling",
        "number": "05",
        "name": "Financial Modeling",
        "tagline": "Project-based",
        "price": "From \u20b915,000",
        "price_note": "Complex M&A / LBO / fundraising models from \u20b950,000",
        "who": "Startups raising funding or evaluating an acquisition.",
        "description": "A model an investor or acquirer will actually trust — built with clear "
                        "assumptions, sensitivities, and no hidden circular references.",
        "includes": [
            "Fundraising / valuation models",
            "M&A and LBO models",
            "Sensitivity & scenario analysis",
            "Investor-ready presentation layer",
        ],
        "featured": False,
    },
    {
        "slug": "cfo-lite",
        "number": "06",
        "name": "Outsourced CFO-Lite Services",
        "tagline": "Flagship offering",
        "price": "From \u20b950,000/mo",
        "who": "Seed–Series B startups and fast-growing SMEs.",
        "description": "CFO-level oversight without a CFO-level salary — a senior finance partner "
                        "watching cash, reporting to your board, and sitting next to you in "
                        "fundraising conversations.",
        "includes": [
            "Weekly cash flow monitoring",
            "Monthly board reporting & KPI dashboards",
            "Quarterly strategic reviews",
            "Fundraising support",
            "Tax planning coordination",
            "Banking relationship support",
        ],
        "featured": True,
        "tag": "Recommended",
    },
    {
        "slug": "payroll",
        "number": "07",
        "name": "Payroll Processing",
        "tagline": "Up to 50 employees",
        "price": "From \u20b95,000/mo",
        "who": "Startups and SMEs with 5–100 employees.",
        "description": "Payroll that runs quietly in the background — accurate, on time, and "
                        "compliant, every cycle.",
        "includes": [
            "Salary processing & payslips",
            "Statutory deductions (PF, ESI, TDS)",
            "Compliance filings",
            "Employee query support",
        ],
        "featured": False,
    },
    {
        "slug": "startup-advisory",
        "number": "08",
        "name": "Startup Finance Advisory",
        "tagline": "Strong upsell path to CFO-Lite",
        "price": "From \u20b920,000/mo",
        "who": "Founders navigating incorporation, fundraising, and cap table decisions.",
        "description": "The finance decisions that are hard to reverse — structured right the "
                        "first time.",
        "includes": [
            "Incorporation support",
            "ESOP design",
            "Cap table management",
            "Funding readiness",
            "Investor reporting",
        ],
        "featured": True,
        "tag": "Popular",
    },
]

PRICING_TIERS = [
    {
        "name": "Starter",
        "for": "Pre-revenue & early founders who need the basics done right.",
        "price": "From \u20b98,000/mo",
        "includes": [
            "Bookkeeping & data entry",
            "Monthly GST return filing",
            "Monthly reconciliation",
        ],
        "cta": "Start with the basics",
        "featured": False,
    },
    {
        "name": "Growth",
        "for": "Series A/B startups and scaling SMEs who need visibility, not just compliance.",
        "price": "From \u20b925,000/mo",
        "includes": [
            "Everything in Starter",
            "MIS & financial reporting",
            "Budgeting & forecasting support",
            "Payroll processing",
        ],
        "cta": "Get financial visibility",
        "featured": True,
    },
    {
        "name": "CFO Partner",
        "for": "Founders who want a finance partner in the room, not just in the books.",
        "price": "From \u20b950,000/mo",
        "includes": [
            "Full CFO-Lite retainer",
            "Startup Finance Advisory",
            "Board & investor reporting",
            "Fundraising support",
        ],
        "cta": "Bring in a CFO partner",
        "featured": False,
    },
]

TESTIMONIALS = [
    {
        "quote": "TESTIMONIAL PLACEHOLDER — replace with a real client quote once available. "
                  "E.g. a founder describing the before/after of getting their books and GST "
                  "filings under control.",
        "name": "Founder Name",
        "role": "Pre-seed SaaS, Bengaluru",
    },
    {
        "quote": "TESTIMONIAL PLACEHOLDER — replace with a real client quote once available. "
                  "E.g. a CEO describing how monthly board reporting changed investor conversations.",
        "name": "Founder Name",
        "role": "Series A D2C brand",
    },
    {
        "quote": "TESTIMONIAL PLACEHOLDER — replace with a real client quote once available. "
                  "E.g. an NRI business owner describing trust in a remote finance partner.",
        "name": "Business Owner",
        "role": "NRI-owned SME",
    },
]

TRUST_MARKERS = [
    "CMA-led (Intermediate)",
    "Certified GST Practitioner — direct filing",
    "Licensed CA/CMA partner network for statutory work",
    "AI-assisted workflows for speed & accuracy",
]

PROCESS_STEPS = [
    {
        "step": "01",
        "title": "Discovery call",
        "duration": "15 minutes, free",
        "description": "We ask about your stage, your current mess (if any), and what you actually "
                        "need — not what we'd like to sell you.",
    },
    {
        "step": "02",
        "title": "Scoped proposal",
        "duration": "Within 48 hours",
        "description": "Clear deliverables, clear pricing, no jargon. You'll know exactly what "
                        "you're getting before you commit to anything.",
    },
    {
        "step": "03",
        "title": "Onboarding",
        "duration": "1–2 weeks",
        "description": "We set up systems, clean up historical books if needed, and get access "
                        "sorted — with minimal back-and-forth on your end.",
    },
    {
        "step": "04",
        "title": "Ongoing delivery",
        "duration": "Weekly / monthly cadence",
        "description": "A named point of contact, a predictable rhythm of reporting, and a finance "
                        "partner who's actually reachable.",
    },
]

VALUES = [
    {
        "title": "Clarity over jargon",
        "description": "If we can't explain it in plain language, we haven't understood it well "
                        "enough ourselves.",
    },
    {
        "title": "Right-sized service",
        "description": "We won't sell a pre-seed founder a CFO retainer, or a Series B company a "
                        "bookkeeping-only plan. You get what your stage needs.",
    },
    {
        "title": "Speed via modern tools",
        "description": "AI-assisted workflows mean faster turnaround and fewer manual errors — "
                        "without cutting corners on review.",
    },
    {
        "title": "Transparent pricing",
        "description": "No hidden scope creep. If something changes the price, you hear about it "
                        "before it happens, not on the invoice.",
    },
]

FAQS = [
    {
        "q": "How is pricing decided?",
        "a": "Every engagement starts with a free 15-minute call to understand your stage, "
             "transaction volume, and reporting needs. From there we give you a scoped "
             "proposal with a clear price — the ranges on this page are a starting point, "
             "not the final word.",
    },
    {
        "q": "What's included in CFO-Lite?",
        "a": "Weekly cash flow monitoring, monthly board reporting and KPI dashboards, "
             "quarterly strategic reviews, fundraising support, tax planning coordination, "
             "and banking relationship support — essentially the oversight of a CFO, "
             "scoped to a fraction of a full-time hire.",
    },
    {
        "q": "Do you handle statutory audits?",
        "a": "Statutory sign-off work — audits and certain ROC/tax filings — is routed to a "
             "licensed CA/CMA (Chartered Accountant / Cost & Management Accountant) partner "
             "firm under a formal arrangement. You get one relationship and full statutory "
             "coverage, backed by a bench of licensed professionals rather than a single "
             "point of failure.",
    },
    {
        "q": "Is GST filing really handled directly?",
        "a": "Yes. Ledgerstone is GST Practitioner-eligible, so GST returns are prepared and "
             "filed directly — most bookkeeping-only providers route this through a third "
             "party, which adds a step and a delay.",
    },
]


@app.context_processor
def inject_globals():
    """Values available to every template automatically."""
    return {"current_year": datetime.now().year}


@app.route("/")
def home():
    return render_template(
        "index.html",
        services=SERVICES,
        testimonials=TESTIMONIALS,
        trust_markers=TRUST_MARKERS,
        active_page="home",
    )


@app.route("/services")
def services():
    return render_template("services.html", services=SERVICES, active_page="services")


@app.route("/pricing")
def pricing():
    return render_template(
        "pricing.html", tiers=PRICING_TIERS, faqs=FAQS, active_page="pricing"
    )


@app.route("/how-we-work")
def how_we_work():
    return render_template(
        "how_we_work.html", steps=PROCESS_STEPS, active_page="how-we-work"
    )


@app.route("/about")
def about():
    return render_template("about.html", values=VALUES, active_page="about")


@app.route("/insights")
def insights():
    return render_template("insights.html", active_page="insights")


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        company = request.form.get("company", "").strip()
        stage = request.form.get("stage", "").strip()
        interests = request.form.getlist("interests")
        message = request.form.get("message", "").strip()
        email = request.form.get("email", "").strip()

        # Basic server-side validation
        if not name or not email:
            flash("Please share at least your name and email so we can reach you.", "error")
            return redirect(url_for("contact"))

        # ------------------------------------------------------------
        # Placeholder for actually sending this somewhere real:
        #   - send an email via smtplib / an email API (SendGrid, SES, etc.)
        #   - or push into a CRM (HubSpot, Zoho, Notion, a database, ...)
        # For now we just log it server-side.
        # ------------------------------------------------------------
        app.logger.info(
            "New enquiry: name=%s company=%s stage=%s interests=%s email=%s message=%s",
            name, company, stage, interests, email, message,
        )

        flash("Thanks — we'll be in touch within one business day.", "success")
        return redirect(url_for("contact"))

    return render_template("contact.html", active_page="contact")


@app.errorhandler(404)
def not_found(_e):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000)
