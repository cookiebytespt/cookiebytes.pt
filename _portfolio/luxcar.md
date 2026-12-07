---
ref: luxcar               # shared with the Portuguese version
title: LuxCar
client: Car cleaning · Vila Praia de Âncora
kind: Website & online booking
year: 2026
status: wip             # live | wip
order: 4
description: A one-page site for a car cleaning service where clients pick their services, see the price straight away and book a free slot that lands in the owner's Google Calendar. Built and running on a preview; the luxcar.com.pt domain and the first open slots are next.
progress: 70            # % shown on the "baking progress" bar (wip only)
progress_note: Site and booking built · launch on luxcar.com.pt next
mock: luxcar
highlights:
  - Instant estimate as you tick services, with bundle prices (exterior + interior costs less than the two apart) computed by the same code on the page and on the server.
  - Online booking read live from Google Calendar: the owner opens time by adding a "Disponível" event, and every booking comes back as a calendar event with the client's details.
  - Prices, durations, bundles and booking rules live in Vercel Global Config, so they change without a deploy.
  - Confirmation emails through Resend, optional WhatsApp through the Meta Cloud API, and the whole site in Portuguese, Spanish, French and English, light or dark to match the phone.
stack:
  - Static HTML · CSS · JS
  - Vercel Functions
  - Vercel Global Config
  - Google Calendar API
  - Resend
  - PT / ES / FR / EN
---

LuxCar cleans cars: exterior washes, interiors from a quick vacuum to a deep clean, and underbody washes. Bookings used to happen one message at a time, which meant a lot of "how much is it?" and "are you free on Saturday?" before anything was booked.

## What we built

A single page with no build step. Clients pick one or more services, see the estimate update as they go, choose a day and time that is actually free, and leave a name and an email or mobile number. That's the whole booking.

Behind it, three small Vercel functions do the work: one serves the prices, one reads free times from Google Calendar, and one re-checks the price and the slot before writing the booking into the calendar and emailing both the client and the owner. The owner never logs in to anything new: opening Saturday morning for bookings means adding a "Disponível" event to the calendar, and cancelling a booking means deleting it.

## Where it stands

The site and the booking flow are built, tested and deployed on a preview, with Google Calendar already connected. Before launch: point luxcar.com.pt at it, verify the domain for email, open the first slots, and swap the "photos soon" placeholders for real before-and-after shots.
