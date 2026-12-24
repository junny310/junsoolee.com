---
layout: page
permalink: /research/retractable-tether/
title: "Retractable-Tether Multirotor UAVs"
description: "What happens when the cable changes length in flight."
project: retractable-tether
papers:
  - key: lee2026rtmuavbench
    title: "RTMUAV-Bench v0.1: Preliminary Simulation Environment and Envelope Datasets for Retractable-Tether Aerial Autonomy"
    venue: "Dataset and code, Zenodo, 2026"
    note: "Open simulation code and datasets for retractable-tether flight. The animations on this page and the tethered UAV page use its models."
  - key: handrick2025tethered
    title: "Review of Tethered Unmanned Aerial Vehicles: Building Versatile and Robust Tethered Multirotor UAV System"
    venue: "Dynamics, 2025"
    note: "A review of tethered multirotor systems: modeling, control, and the path to versatile and robust designs."
---

{% include research_style.liquid %}

Give a tethered multirotor a reel, and it can change the length of its cable while it flies. A **retractable-tether multirotor UAV (RTMUAV)** can stay high above trees or buildings while it lowers a sensor to the ground, then pull the tether in to pass through a narrow opening. The reel separates where the vehicle flies from where the load goes.

{% include research_figure.liquid gif="tether-reelout" alt="Animation of a multirotor reeling out a payload on a tether in gusty wind, with payload swing growing as the tether lengthens." caption="A hovering multirotor reels a payload from 0.5 m to 6 m in gusty wind. The longer the tether, the more slowly and widely the payload swings. Simulated with the model from RTMUAV-Bench v0.1." eager=true %}

## Key challenges

**Changing the length changes the system.** The load behaves like a pendulum, and a longer pendulum swings more slowly and, in gusty wind, more widely. A controller tuned for one length may perform poorly at another. During the flight the length passes through a whole range of values, so good behavior at a few of them is not enough.

**Reeling creates disturbances of its own.** Pulling the load in makes an existing swing grow, much as a skater spins faster with arms drawn in. Letting the cable out faster than the load can fall makes the tether go slack, and it then snaps tight with a force several times the weight of the load. The reel is a useful extra input, but it has to be coordinated with the motion of the vehicle.

**The planner needs to know what the vehicle can do.** Whether a passage is wide enough depends on how far the load may swing, which depends on the tether length, the wind, and the load. A single worst-case margin is safe but rules out many flights that would have succeeded. Ignoring the swing is not safe at all.

## Research idea

We begin with models that capture tension, drag, elasticity, and the switch between slack and taut, for tethers that are reeled in and out during flight. A simple model in a plane shows the main effects and runs fast enough for thousands of simulated flights. A full three-dimensional model, with the rotation of the vehicle and a geometric controller that uses the measured tension, checks that the conclusions carry over.

To connect control with planning, we describe performance as an **envelope**: how far the load may swing at a given tether length and wind level. The envelope is a compact promise from the controller to the planner. The planner can then treat length as part of the mission, for example by keeping the tether short in a narrow passage and extending it where there is room.

We also want others to be able to test their methods on the same problem. The simulation code and datasets behind these studies are public as **RTMUAV-Bench**, and the animations on this page and on the [tethered UAV page](/research/tethered-uav/) use its models.

{% include research_papers.liquid %}
