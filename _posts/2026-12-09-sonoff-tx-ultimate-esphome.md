---
ref: sonoff-tx-ultimate-esphome
layout: post
title: "We reflashed 21 wall switches with ESPHome — and taught them a few new tricks"
description: Every wall switch in the house is a Sonoff TX Ultimate. We moved all 21 of them from the stock eWeLink firmware to ESPHome with TX-Ultimate-Easy, and then put the touch panel, the LED ring and the vibration motor to work — night lights, shutter controls and a long press that knows about the alarm.
category: tech
emoji: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="1em" height="1em" style="vertical-align:-0.12em" fill="none" stroke="#8B4F1A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8M8.5 9.5v5M15.5 9.5v5"/></svg>'
read_time: 7 min read
lede: The light switches in this house are Sonoff TX Ultimates — square glass touch panels with an LED ring around the edge and a little vibration motor inside. There are 21 of them, for the lights and for the shutters. They were in Home Assistant from day one, through Sonoff's own firmware. At the start of December we opened them up one by one and put ESPHome on every single one. This is what changed, and what the switches do now that they couldn't before.
author_emoji: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="1em" height="1em" style="vertical-align:-0.12em" fill="none" stroke="#8B4F1A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8M8.5 9.5v5M15.5 9.5v5"/></svg>'
author_note: Rocky has confirmed that the amber night light is bright enough to find the water bowl at 3am. Cookie would like it noted that sitting on the switch also opens the shutters.
---

## Where we started: 21 switches on Sonoff's firmware

The TX Ultimate is a good piece of hardware. Glass front, capacitive touch, up to three relays behind it, an RGB LED ring around the edge, a buzzer and a vibration motor for feedback. In this house there are **21** of them:

- **15 on lights** — kitchen, living room, bedrooms, bathrooms, office, hall, laundry, the outside lights;
- **6 on shutters** — living room, office, closet, guests room and two in the main bedroom.

Out of the box they run Sonoff's firmware and talk to the **eWeLink** app. Home Assistant reached them through a Sonoff integration, and for switching a light on and off that was enough.

The hardware could do much more than that, though. All of it was there — the touch strip that knows where you put your finger, the ring of LEDs, the vibration motor — and we could use almost none of it from Home Assistant. The switches were a relay with a nice glass front.

<div class="divider">🍪 🍪 🍪</div>

## The firmware: ESPHome, with TX-Ultimate-Easy

Underneath, the TX Ultimate is an **ESP32**. That means it can run **[ESPHome](https://esphome.io/)** — and there's already a project that does all the hard work: **[TX-Ultimate-Easy](https://github.com/edwardtfn/TX-Ultimate-Easy)** by edwardtfn. It knows the touch controller, the relays, the LED ring and the vibration motor, and it turns all of them into normal Home Assistant entities.

What each switch gives us now, natively over the ESPHome API:

- **Every touch, as its own event** — per button: press, double press, long press, plus swipes left and right and multi-touch. We only switch on the ones we use.
- **A configurable action per button**, chosen from Home Assistant: toggle a relay, open a shutter, close a shutter, or nothing.
- **The LED ring as a light** — the whole ring or each side, with colour and effects.
- **A Night Mode** with its own colour, that can also mute the vibration, the sound and the relay LEDs.
- **A proper shutter entity** on the shutter switches, with its open and close times stored on the switch.

And because it's ESPHome, all 21 update over the air together with everything else we already run on it — today they're all on TX-Ultimate-Easy 2026.11.3.

### The flash

Getting ESPHome on for the first time means opening the switch. The front comes off, the board comes out, and the ESP32 is flashed over serial: four wires on the board's header — power, ground, TX and RX — to a USB-serial adapter on the desk.

<figure style="max-width: 420px;">
  <img src="/assets/blog/sonoff-tx-ultimate-esphome/flashing.jpg" alt="The Sonoff TX Ultimate board out of its frame on a wooden desk, with four jumper wires connected to its serial header">
  <figcaption>One of the 21, out of the wall and wired up for its first flash.</figcaption>
</figure>

That's done once per switch. From then on every update goes over Wi-Fi.

<div class="divider">🍪 🍪 🍪</div>

## Swapping 21 switches without breaking the house

This was the part we were most careful about. The house has a lot of automations that touch these switches: lights by presence, the sun rules for the shutters, Goodnight, the alarm sweeping the lights off. Swapping the firmware means every switch comes back as a **new device with new entities**.

What saved us was a habit from this autumn: **automations never talk to a relay directly**. Each light circuit has its own light entity, each room has a light group, and each shutter has a cover group with its own friendly names for voice. Automations, dashboards and voice all point at those. So for most of the switches, the swap was just pointing the group at the new entity — and the automations didn't notice.

The few places that did need changing were the ones that used something the old firmware had and ESPHome does differently — mostly the night lights, below.

<div class="divider">🍪 🍪 🍪</div>

## What the switches do now

### Night lights from the switch itself

At night, the house doesn't switch on the ceiling lights when somebody gets up. In the living room and the bathroom, when the house is in *sleeping* mode and presence is detected in the dark, Home Assistant switches on the **Night Mode** of the wall switches instead: the whole LED ring glows a warm amber, at about a quarter brightness.

- In the **bathroom**, it's the bathroom switch.
- Downstairs, the **living room shutter, back wall, kitchen and living room** switches light up together — enough to cross the room and find the stairs.

The colour lives on the switch, so it looks the same every time. And while Night Mode is on, the switch **doesn't vibrate** when you touch it — nobody gets buzzed at 3am. When the house wakes up, the night lights go off and the normal presence rules take over again.

### The shutter switches

Each shutter switch has three touch zones, and we set them up the same way everywhere:

- **Left** — open.
- **Right** — close.
- **Middle, a tap** — stop, right on the switch.

The shutter's travel times (on the living room, 28 seconds to open and 27 to close) are stored on the switch, so it knows roughly where the shutter is even without Home Assistant.

They also still play nicely with the **sun rules**: when you move a shutter by hand from the wall, Home Assistant sees that it was a person, not an automation, and leaves that shutter where you put it until the next morning.

### A long press that knows about the alarm

The middle button on the living room shutter switch has one more job. A **long press** opens the shutter — and, if the alarm is armed, disarms it first.

That one had to be careful:

- It only disarms **night or home** mode, and only while one of us is home. An away or vacation arm is **never** disarmed from a wall switch.
- If the alarm is still armed after that, the shutter stays closed, and the logbook says why.
- Disarming runs the same routine as the alarm panel, so the doors unlock the same way they always do.

A small lesson from the first version: we started by listening to the switch's raw events, and the automation never fired. Switching it to the button's **long-press sensor** — an entity TX-Ultimate-Easy creates for each button, off by default — made it reliable. Use the entity, not the event.

### Still a switch first

All of this is extra. The **relay buttons toggle the relay locally**, on the switch, whether Home Assistant is there or not. The bottom LEDs show whether the relay is on, and the panel gives a short vibration on each press. If the server is down, a light switch is still a light switch.

<div class="divider">🍪 🍪 🍪</div>

## What we took from it

- **The hardware was always capable.** The touch strip, the LEDs and the vibration motor were there from day one. The firmware was what held them back.
- **Stand on good shoulders.** [TX-Ultimate-Easy](https://github.com/edwardtfn/TX-Ultimate-Easy) did the hard part. Thank you, edwardtfn.
- **Put a layer between automations and devices.** Groups and helpers turned 21 device swaps into a small change, instead of rewriting the house.
- **Use the entity, not the event.** Our long press only became reliable once it triggered on a sensor instead of a raw event.
- **Keep it a switch.** Local relay control means none of the clever bits can leave anyone in the dark.

Got wall switches that could be doing more, or a house to wire for them? [We do installs, wiring and integrations](/#contact) — flashing included.
