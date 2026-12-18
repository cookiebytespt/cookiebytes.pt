---
ref: luxcar-website
layout: post
title: LuxCar is live — a car wash you can book in a minute
description: How we built luxcar.com.pt — a one-page site for a car cleaning service in Vila Praia de Âncora where clients pick services, see the price straight away and book a free slot that lands in the owner's Google Calendar. No app, no admin panel, no build step.
category: tech
emoji: 🚗
read_time: 6 min read
lede: LuxCar cleans cars in Vila Praia de Âncora. Until this week, every booking started with "how much is it?" and "are you free on Saturday?" in a chat. Now it starts at luxcar.com.pt, where the price is on the screen and the free times come straight from the owner's calendar. Here's how it works.
author_emoji: 🍪
author_note: Written while the car outside stayed exactly as dirty as it was. Rocky tried to book a "Premium" for his bed. The calendar said no free slots.
---

<figure>
  <img src="/assets/blog/luxcar/banner.png" alt="LuxCar — website and online booking, by CookieBytes">
</figure>

## The brief

LuxCar is a one-person car cleaning business in Vila Praia de Âncora: interiors, exteriors, a full "Premium" clean and headlight polishing. Before the site, every booking was a conversation. What does an interior cost? And with the outside too? Is Saturday morning free? By the time a time was agreed, the owner had answered the same four questions again.

So the goal was narrow on purpose: **one page where a client can see what everything costs and book a time that is actually free**, without the owner having to learn a new tool. He already lives in Google Calendar on his phone. The site had to fit into that, not replace it.

<div class="divider">🍪 🍪 🍪</div>

## What's on the page

[luxcar.com.pt](https://luxcar.com.pt/) is a single scroll:

- **Services** — Interior (€15), Exterior (€20), Premium (€40: interior, exterior, plastic treatment and tyre shine) and Headlight polishing (€70). Tick one or several.
- **Estimate** — the price updates as you tick, with how long the job takes.
- **When?** — the next free days and start times for *that* combination of services, then a name and an email or mobile number. That's the whole booking.
- **Our work** — before-and-after photos (waiting for the first real ones).
- **Contact** — phone, email, Instagram and the address, which on a phone opens a small "Open with" menu for Google Maps, Apple Maps or Waze.

<figure>
  <img src="/assets/blog/luxcar/booking.jpg" alt="The booking section: Interior and Exterior ticked, a €30 estimate with €5 saved, free days and times, and the contact form">
  <figcaption>Interior + Exterior costs €30 instead of €35. The days and times shown are only the ones where a 2h30 job fits.</figcaption>
</figure>

### Prices that do the maths for you

Some services come cheaper together. Interior and Exterior on their own add up to €35, but together they're €30. Premium with headlight polishing is €100 instead of €110. The estimate shows the old total struck through and a "You save" badge, so the discount is visible before anyone asks for it.

Premium already includes the interior and the exterior, so ticking it unticks those two (and the other way round). Nobody can accidentally book and pay for the same wash twice.

The pricing code is one small file, and **the page and the server run the same file**. When a booking comes in, the server recalculates the price from scratch instead of trusting the number the browser sent. What the client sees is what lands in the calendar.

<div class="divider">🍪 🍪 🍪</div>

## The calendar is the admin panel

This is the part we're happiest with. There is no LuxCar back office, no login, no app to install. The owner runs bookings from the Google Calendar he already had:

- **To open time**, he adds an event called **"Disponível"** — say, Saturday 09:00–13:00. Repeating events work, so "every weekday afternoon" is one event.
- **The site offers start times only inside those events**, only where the whole job fits, at least two hours ahead, up to 30 days out, and with 15 minutes kept free around anything else in the calendar. A doctor's appointment in the middle of a "Disponível" block simply blocks that time.
- **Every booking comes back as a calendar event**, like `Maria: Interior + Exterior (30 €)`, with the client's contact, services, total and notes in the description, plus a one-tap WhatsApp link to confirm with the client.
- **To cancel**, he deletes the event. The time is free again.

Free times are read live from the calendar, and the booking function checks the slot again just before writing, so two people tapping the same Saturday at 10:00 can't both get it. The second one is asked to pick another time.

If there are no free times for what someone picked, the form doesn't appear at all. Instead they get the owner's phone and WhatsApp, so a busy week turns into a conversation rather than a dead end.

### Emails, in the client's language

Once booked, the client gets a confirmation email (with a calendar invite attached) and the owner gets one too, both sent from `reservas@luxcar.com.pt` through Resend. Clients who leave only a phone number can be confirmed over WhatsApp from the link in the calendar event; automatic WhatsApp messages through the Meta Cloud API are built in and switched off until they're worth paying for.

<div class="divider">🍪 🍪 🍪</div>

## Four languages, light and dark

Vila Praia de Âncora is a beach town a few kilometres from the Spanish border, with plenty of visitors, and emigrants home for the summer. The whole site — page, error messages, emails and the WhatsApp text — is in **Portuguese, Spanish, French and English**, with a switcher in the header and `hreflang` links for search engines.

It also follows the phone's light or dark setting. The dark version, black and gold to match the logo, is the one most people will see at night.

<figure style="max-width: 360px;">
  <img src="/assets/blog/luxcar/mobile-dark.jpg" alt="LuxCar on a phone in dark mode: Premium and Headlight polishing ticked, €100 estimate with €10 saved, and a sticky Book bar at the bottom">
  <figcaption>On a phone, a sticky bar keeps the total in view and jumps to the booking.</figcaption>
</figure>

<div class="divider">🍪 🍪 🍪</div>

## What it's built with

| Piece | Choice |
| --- | --- |
| Page | Plain HTML, CSS and JavaScript, no framework and no build step |
| Server | Three small Vercel Functions: prices, free times, booking |
| Settings | Vercel Global Config (formerly Edge Config) |
| Bookings | Google Calendar API, through a service account |
| Email | Resend, from the luxcar.com.pt domain |
| Hosting | Vercel, on luxcar.com.pt |

The page is a single HTML file with one stylesheet and a few small scripts. Three functions do the server work: one hands out the prices, one reads free times from the calendar, and one re-checks everything and makes the booking.

**Prices, durations, bundles and booking rules live in Vercel Global Config**, not in the code. Changing the Interior price, adding a bundle or moving the latest start time is an edit in the Vercel dashboard that takes effect in seconds, with no redeploy. If the config is ever unreachable, the site falls back to sensible defaults instead of breaking.

For development, the site runs locally with a fake calendar, so the whole flow — pick, estimate, book, emails — can be tried without touching the real one. The pricing and slot rules are covered by tests, including the awkward cases: bundles that overlap, Premium swapping out Interior and Exterior, the 15-minute buffer around other events, and summer time in Lisbon.

<div class="divider">🍪 🍪 🍪</div>

## What's next

The site is live and taking bookings. The one thing left is the best part: **real before-and-after photos** to replace the "Photos soon" placeholders in the gallery. That's down to LuxCar and a few very dirty cars.

<div class="divider">🍪 🍪 🍪</div>

## Have a look

Book a wash at [luxcar.com.pt](https://luxcar.com.pt/), or follow [@luxcar.lavagem](https://www.instagram.com/luxcar.lavagem) on Instagram. The project is also in [our portfolio](/portfolio/luxcar/).

Running a business where every booking starts with "how much?" and "when?" [We build sites like this one](/#contact) — prices on the page, bookings in the calendar you already use.
