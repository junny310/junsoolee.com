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

## How it works

Small motors spin up a set of flywheels, storing energy gradually. When the aircraft touches them, friction passes that energy on in a fraction of a second. The same principle is used in a baseball pitching machine.

The aircraft leaves almost vertically on launcher power alone. Near the top it pitches over, starts its own motor, and flies away. This saves its battery for the flight itself.

{% include research_figure.liquid img="launcher-profile.png" alt="Illustration of the launch sequence: vertical climb to 75 feet in under four seconds, then a stall and transition to powered flight." caption="The design target is a height of 75 ft (22.9 m) in under four seconds, followed by a transition to powered flight." width="420px" %}

## The key question

Not all of the flywheel energy reaches the aircraft, because some is lost as the wheels slip against it. We model the contact as an inelastic exchange of momentum, which shows the best efficiency one can hope for, and we compare it with measurements on a benchtop testbed.

{% include research_figure.liquid img="launcher-testbed.png" alt="Computer model of the flywheel testbed with a wooden base, guide rails, two flywheel towers, and a box-shaped test body." caption="Computer model of the testbed used to measure how much energy the flywheels transfer." width="520px" %}

## Read more

This is a student-led project. The figures on this page come from the [Discover USC 2026 poster (PDF)](/assets/pdf/spina-discover-usc-2026.pdf) by Andersen Kai Spina and Junsoo Lee. No paper has been published on it yet.

{% include research_papers.liquid %}
