# Ledgerstone Advisors — Website

A full Flask marketing website for Ledgerstone Advisors (outsourced finance & accounting
partner for startups and SMEs).

## Run it

```bash
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

## Structure

```
app.py                  # Routes + all page content (services, pricing, FAQs, etc.)
templates/
  base.html              # Shared layout: header, nav, footer, meta/SEO tags
  index.html             # Home page
  services.html          # Full services list with pricing
  pricing.html           # 3-tier bundled pricing + FAQ
  how_we_work.html       # Process + compliance/licensing explainer
  about.html             # Founder story, team, values (has placeholders — see below)
  insights.html          # Blog/insights scaffolding (empty posts, ready for content)
  contact.html           # Contact form + direct links
  404.html
static/
  css/style.css          # All styling (single stylesheet, CSS variables for theming)
  js/main.js             # Mobile nav toggle + testimonial carousel
  img/og-cover.svg        # Open Graph preview image
```

## Things to fill in before launch

Search the codebase for these placeholders and replace with real content:

- **Testimonials** (`app.py` → `TESTIMONIALS`) — currently placeholder quotes.
- **Founder bio** (`templates/about.html`) — `[Add founder bio here...]`.
- **Team members** (`templates/about.html`) — `[Delivery Partner Name]` placeholders.
- **Insights posts** (`templates/insights.html`) — currently empty scaffolding.
- **Contact details** — WhatsApp number (`wa.me/910000000000`), email address, and
  LinkedIn URL in `templates/base.html` and `templates/contact.html`.
- **Calendly / scheduling embed** — `templates/contact.html`, replace the placeholder
  div with your actual embed code.
- **Contact form backend** — `app.py` → the `contact()` view currently logs
  submissions to the console. Wire it up to an email service (e.g. smtplib, SendGrid,
  AWS SES) or a CRM before going live.

## Design notes

- Palette: deep navy/charcoal (`--navy-950`) + warm copper accent (`--copper`), on a
  warm paper background rather than plain white.
- Type: Fraunces (display serif) + Inter (body) + IBM Plex Mono (prices, labels,
  numbered items — set like tabular ledger figures).
- Signature motif: thin "ledger rule" lines in the hero background, and a double
  rule under pricing totals — mirroring the accounting convention for marking a
  final balance.
- All copy follows the "Do not invent services or pricing" brief — the 8 services
  and 3 pricing tiers match the brief exactly, framed as "starting from" ranges
  rather than fixed launch pricing.
