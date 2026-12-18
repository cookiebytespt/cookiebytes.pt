---
ref: luxcar               # shared with the Portuguese version
title: LuxCar
client: Car cleaning · Vila Praia de Âncora
kind: Website & online booking
year: 2026
status: live            # live | wip
order: 4
description: A one-page site for a car cleaning service where clients pick their services, see the price straight away and book a free slot that lands in the owner's Google Calendar. Live at luxcar.com.pt.
site_url: https://luxcar.com.pt/
mock: luxcar
highlights:
  - Instant estimate as you tick services, with bundle prices (Interior + Exterior for €30 instead of €35, Premium + headlight polishing for €100 instead of €110) computed by the same code on the page and on the server.
  - Online booking read live from Google Calendar: the owner opens time by adding a "Disponível" event, and every booking comes back as a calendar event with the client's details and a one-tap WhatsApp link.
  - Prices, durations, bundles and booking rules live in Vercel Global Config, so they change without a deploy.
  - Confirmation emails from the luxcar.com.pt domain through Resend, optional WhatsApp through the Meta Cloud API, and the whole site in Portuguese, Spanish, French and English, light or dark to match the phone.
stack:
  - Static HTML · CSS · JS
  - Vercel Functions
  - Vercel Global Config
  - Google Calendar API
  - Resend
  - PT / ES / FR / EN
---

LuxCar cleans cars in Vila Praia de Âncora: interiors, exteriors, a full Premium clean and headlight polishing. Bookings used to happen one message at a time, which meant a lot of "how much is it?" and "are you free on Saturday?" before anything was booked.

## What we built

[luxcar.com.pt](https://luxcar.com.pt/) is a single page with no build step. Clients pick one or more services, see the estimate update as they go, choose a day and time that is actually free, and leave a name and an email or mobile number. That's the whole booking.

Behind it, three small Vercel functions do the work: one serves the prices, one reads free times from Google Calendar, and one re-checks the price and the slot before writing the booking into the calendar and emailing both the client and the owner. The owner never logs in to anything new: opening Saturday morning for bookings means adding a "Disponível" event to the calendar, and cancelling a booking means deleting it. When there are no free times, the form steps aside and shows his phone and WhatsApp instead.

The full write-up is in the [blog post](/blog/luxcar-website-online-booking/).

## Where it stands

Live on luxcar.com.pt since December 2026 and taking bookings. Next up: real before-and-after photos in place of the "Photos soon" placeholders.
