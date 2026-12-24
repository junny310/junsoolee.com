---
layout: page
permalink: /research/tethered-uav/
title: "Tethered Multirotor UAVs"
description: "Flying with a cable that can pull but never push."
project: tethered-uav
papers:
  - key: handrick2025tethered
    title: "Review of Tethered Unmanned Aerial Vehicles: Building Versatile and Robust Tethered Multirotor UAV System"
    venue: "Dynamics, 2025"
    note: "A review of tethered multirotor systems: modeling, control, and the path to versatile and robust designs."
  - key: lee2017slung
    title: "Smooth Trajectory Generation and Control of Multirotor with Slung Payload"
    venue: "APISAT 2017"
    note: "Earlier work on a closely related problem: a multirotor carrying a load on a cable."
---

{% include research_style.liquid %}

A battery-powered multirotor can fly for well under an hour. Connect it to the ground with a cable and it can stay up far longer, with a data link that is hard to interrupt. Hang a load from the cable instead, and it can deliver to places where it cannot land. The price of a **tethered multirotor UAV (TMUAV)** is that the vehicle is now attached to a long, light, flexible object that pulls on it, sways in the wind, and can go slack.

{% include research_figure.liquid gif="tether-slack" alt="Animation of a tether going slack during a fast reel-out and then snapping taut with a spike in tension." caption="A sudden fast reel-out. The tether is slack for about 0.4 s, and when it catches, the tension briefly reaches nearly five times the payload weight. Simulated with the model from RTMUAV-Bench v0.1." eager=true %}

## Key challenges

**A cable can pull, but it cannot push.** While the tether is taut, the vehicle and the load move as one system. If the vehicle drops or the cable pays out too quickly, the tether goes slack and leaves two separate systems. Then it snaps tight, with a sudden force on the vehicle. A controller has to cope with dynamics that switch abruptly, at moments it does not choose. Much of the early work avoided this by modeling the tether as a rigid rod, which removes the very effect that causes trouble.

**The tether is part of the vehicle's dynamics.** Its tension disturbs the attitude and position of the vehicle, its weight and drag take up a limited lifting capacity, and wind acts along its whole length. The vehicle can control the load only indirectly, by moving itself. It has fewer independent inputs than motions to control, so correcting the load always disturbs the vehicle, and the other way around.

**The cable also takes up space.** It can catch on obstacles or tangle with other vehicles, so a path that is safe for the vehicle may not be safe for the tether. This matters most in cluttered places, which is where a tethered vehicle would often be useful.

## Research idea

We treat the tether as **something to model and use**, rather than as a disturbance to be suppressed. Our review of the field organizes existing work by how it represents the tether, how it controls the vehicle, and how it is tested. The comparison shows what each simplification gives up, and which effects a model needs before a controller based on it can be trusted near the switch between slack and taut.

On the control side, we focus on **geometric controllers**. These work directly with the orientation of the vehicle and the direction of the tether, instead of with angles that break down in large maneuvers. Smooth trajectories help as well: a path planned with the hanging load in mind excites less swing in the first place.

The review also points to a direction with much still to be done, which is to let the tether change its length during flight. That is the subject of our work on [retractable tethers](/research/retractable-tether/). A closely related problem on the ground is the [crane](/research/crane/).

<span id="tethered-muav--retractable-tmuav"></span>

{% include research_papers.liquid %}
