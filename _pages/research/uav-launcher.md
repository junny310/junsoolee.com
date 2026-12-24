---
layout: page
permalink: /research/uav-launcher/
title: "Human-Mountable UAV Launcher"
description: "Getting a fixed-wing aircraft airborne without a runway."
project: uav-launcher
papers:
---

{% include research_style.liquid %}

Fixed-wing drones fly farther than multirotors on the same energy, but they need speed before their wings work. That usually means a runway, a catapult, or a strong throwing arm. We are designing a launcher that a person can wear, for uses such as surveying and search in places without roads.

{% include research_figure.liquid img="launcher-mechanism.png" alt="Side view schematic of a launch sled with two pairs of flywheels, fixed guide rails, and a servo-driven push flap behind an aircraft." caption="The concept, seen from the side. A servo pushes the aircraft along guide rails into spinning, compliant flywheels, which grip it and throw it forward." eager=true %}

## Key challenges

The first challenge is **delivering energy quickly from something a person can carry**. The aircraft has to reach flying speed over a very short distance, which takes a burst of power that small motors cannot supply directly. Existing launch systems solve this with equipment that sits on the ground or on a vehicle, or takes more than one person to move. A wearable system has to be light, compact, and safe for the person carrying it.

The second is that **the energy transfer is hard to predict**. The aircraft is gripped by spinning wheels for only a fraction of a second. The wheels slip against it, the soft wheel material deforms, and part of the stored energy turns into heat. If the wheels spin too slowly, they do not pass on enough energy. If they grip too hard, they may damage a lightweight airframe that was never designed to be squeezed.

The third is **the handover to flight**. A vertical launch needs no open field, but the aircraft leaves the launcher in an attitude in which its wings do not carry it. It has to climb high enough, turn over, start its motor, and recover before it loses too much height.

## Research idea

Our idea is to **store energy slowly and release it quickly**. Small motors spin up a set of flywheels over time. A servo then pushes the aircraft along guide rails into the wheels, and friction passes the energy on in a fraction of a second. The same principle is used in a baseball pitching machine. The wheels are 3D-printed from a flexible material, so that they grip the aircraft without crushing it.

The aircraft leaves almost vertically on launcher power alone. Near the top it stalls on purpose, pitches over, starts its own motor, and flies away. Because the launcher does the work of the climb, the battery is saved for the flight itself.

{% include research_figure.liquid img="launcher-profile.png" alt="Illustration of the launch sequence: vertical climb to 75 feet in under four seconds, then a stall and transition to powered flight." caption="The design target is a height of 75 ft (22.9 m) in under four seconds, followed by a transition to powered flight." width="420px" %}

Everything depends on **how much of the flywheel energy reaches the aircraft**, so we study that question before building the full system. We model the contact as an inelastic exchange of momentum, which shows the best efficiency one can hope for. We compare it with measurements on a benchtop testbed that isolates the wheels, the guide rails, and a simple test body. The result will guide the choice of wheel speed, wheel material, and number of flywheels for the wearable design.

{% include research_figure.liquid img="launcher-testbed.png" alt="Computer model of the flywheel testbed with a wooden base, guide rails, two flywheel towers, and a box-shaped test body." caption="Computer model of the testbed used to measure how much energy the flywheels transfer." width="520px" %}

## Read more

This is a student-led project. The figures on this page come from the [Discover USC 2026 poster (PDF)](/assets/pdf/spina-discover-usc-2026.pdf) by Andersen Kai Spina and Junsoo Lee. No paper has been published on it yet.

{% include research_papers.liquid %}
