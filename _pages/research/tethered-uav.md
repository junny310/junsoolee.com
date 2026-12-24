---
layout: page
permalink: /research/tethered-uav/
title: "Tethered and Retractable-Tether UAVs"
description: "What happens when a drone\u2019s cable changes length in flight."
project: tethered-uav
papers:
  - key: handrick2025tethered
    title: "Review of Tethered Unmanned Aerial Vehicles: Building Versatile and Robust Tethered Multirotor UAV System"
    venue: "Dynamics, 2025"
    note: "A review of tethered multirotor systems: modeling, control, and the path to versatile and robust designs."
  - key: lee2026rtmuavbench
    title: "RTMUAV-Bench v0.1: Preliminary Simulation Environment and Envelope Datasets for Retractable-Tether Aerial Autonomy"
    venue: "Dataset and code, Zenodo, 2026"
    note: "Open simulation code and datasets for retractable-tether flight. The two animations on this page use its models."
  - key: lee2017slung
    title: "Smooth Trajectory Generation and Control of Multirotor with Slung Payload"
    venue: "APISAT 2017"
    note: "Earlier work on a closely related problem: a multirotor carrying a load on a cable."
---

{% include research_style.liquid %}

A battery-powered multirotor can fly for well under an hour. Connect it to the ground with a cable and it can stay up far longer, with a data link that is hard to interrupt. The price is that the vehicle is now attached to a long, light, flexible object that pulls on it, sways in the wind, and can go slack.

{% include research_figure.liquid gif="tether-reelout" alt="Animation of a multirotor reeling out a payload on a tether in gusty wind, with payload swing growing as the tether lengthens." caption="A hovering multirotor reels a payload from 0.5 m to 6 m in gusty wind. The longer the tether, the more slowly and widely the payload swings. Simulated with the model from RTMUAV-Bench v0.1." eager=true %}

## A cable can pull, but it cannot push

Reel out faster than the payload can fall, and the tether goes slack. For a moment the vehicle and payload are two separate systems. Then the cable runs out of slack and snaps tight.

{% include research_figure.liquid gif="tether-slack" alt="Animation of a tether going slack during a fast reel-out and then snapping taut with a spike in tension." caption="A sudden fast reel-out. The tether is slack for about 0.4 s, and when it catches, the tension briefly reaches nearly five times the payload weight. Simulated with the model from RTMUAV-Bench v0.1." %}

## What we study

- **Tether models** that capture sag, tension, elasticity, and the switch between slack and taut, including tethers that are reeled in and out during flight.
- **Geometric controllers** that track a path despite an elastic cable.
- **Performance envelopes**: bounds on swing and tracking error for a given tether length, so that a planner can choose the length as part of the mission.
- **Open benchmarks**: code and data are public, so that others can compare methods on the same problem.

<span id="tethered-muav--retractable-tmuav"></span>

{% include research_papers.liquid %}
