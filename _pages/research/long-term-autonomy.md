---
layout: page
permalink: /research/long-term-autonomy/
title: "Long-Term Mission Planning"
description: "Planning for a mission that outlasts the battery\u2019s youth."
project: long-term-autonomy
papers:
  - key: jadhav2027battery
    title: "Long-Term Autonomous Mission Planning Under Battery Degradation"
    venue: "AIAA SciTech 2027"
    note: "Presents the layered decision architecture and tests it over simulated 365-day missions with battery aging. Accepted for AIAA SciTech 2027."
---

{% include research_style.liquid %}

Imagine a drone that looks after a field for a whole year. It flies, returns to charge, and flies again, day after day. Over that year pests appear in new places, so old knowledge goes stale. Meanwhile the battery slowly loses capacity, so each flight covers a little less ground.

{% include research_figure.liquid gif="battery-mission" alt="Animated simulation of a drone sweeping wedge-shaped sectors of a field and returning to a central charging station." caption="A simulated drone (blue dot) sweeps one sector of the field at a time and returns to the charging station (star). Axes are in meters. This clip comes from an earlier version of the simulation shown in our seminars." width="500px" eager=true %}

## Key challenges

The first challenge is that **the robot itself changes**. A lithium battery loses capacity and gains internal resistance with every charge and discharge, and even while it rests. Over a year of flights, the same charge level delivers less energy, each flight covers less area, and the margin for a safe return shrinks. Many planners treat battery capacity as a fixed number, so their plans grow more optimistic as the battery ages. The plans also affect the battery: flying deeper into the charge today leaves less capacity for every flight that follows.

The second is that **the world changes too**. A map of where trouble was found last month is useful at first and misleading later. An agent that trusts its old observations keeps returning to places that no longer matter and neglects places it has not checked for weeks. One that ignores the past wastes what it has learned.

The third is that decisions must be made on very different **time scales**. Turning back before the battery runs out is a matter of seconds. Choosing which part of the field to visit next is a matter of hours, and keeping the battery and the knowledge of the field useful is a matter of months. A single planning rule rarely serves all three well, and nobody is there to step in when it does not.

## Research idea

We take inspiration from Dual Process Theory in cognitive science, which describes human thought as a fast, reflexive system working alongside a slow, deliberate one. We give the autonomous agent the same split.

- **System 1, in flight**: react at once. Return home while there is still enough charge, and treat a pest when one is found and the battery allows it.
- **System 2, at the charging station**: think before the next flight. Weigh exploring neglected areas against returning to known trouble spots.

{% include research_figure.liquid img="mldm-architecture.png" alt="Block diagram of the architecture with System 2 planning at the charging station and System 1 acting in flight." caption="The decision architecture. The battery model informs both systems, and a conflict monitor settles disagreements between exploring and exploiting (AIAA SciTech 2027)." %}

We then connect this decision architecture to a model of how the battery ages, including the effects of cycling, rest, depth of discharge, and temperature. As the battery fades, one charge covers less ground, so the agent divides the field into more and smaller sectors, each of which it can still cover and return from safely. The mission plan and the condition of the battery are updated together rather than separately.

{% include research_figure.liquid img="battery-sectors.png" alt="Two maps of the field divided into sectors, with 21 sectors on day 30 and 26 on day 365." caption="The same field on day 30 and day 365. As capacity fades, the partition grows from 21 to 26 sectors. Circles are infestations, and the dotted line is one sweep path (AIAA SciTech 2027)." %}

To keep up with a changing field, the agent regularly discounts its old observations. Our simulated year-long missions suggest that this **forgetting** matters most. An agent that forgets goes back to look at places it has not seen for a while, and so it notices when the pattern has moved. Awareness of battery aging also pays off, but only when it is combined with forgetting: a better flight plan is of little use if it is built on an outdated picture of the field.

{% include research_papers.liquid %}
