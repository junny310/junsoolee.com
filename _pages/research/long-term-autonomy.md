---
layout: page
permalink: /research/long-term-autonomy/
title: "Long-Term Autonomy"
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

## Two ways of thinking

Dual Process Theory in cognitive science describes human thought as a fast, reflexive system working alongside a slow, deliberate one. We give an autonomous agent the same split.

- **System 1, in flight**: react at once. Stay safe, and treat a pest when one is found.
- **System 2, at the charging station**: think before the next flight. Weigh exploring neglected areas against returning to known trouble spots.

{% include research_figure.liquid img="mldm-architecture.png" alt="Block diagram of the architecture with System 2 planning at the charging station and System 1 acting in flight." caption="The decision architecture. The battery model informs both systems, and a conflict monitor settles disagreements between exploring and exploiting (AIAA SciTech 2027)." %}

## An aging battery and a changing world

As the battery fades, one charge covers less ground, so the agent divides the field into more and smaller sectors.

{% include research_figure.liquid img="battery-sectors.png" alt="Two maps of the field divided into sectors, with 21 sectors on day 30 and 26 on day 365." caption="The same field on day 30 and day 365. As capacity fades, the partition grows from 21 to 26 sectors. Circles are infestations, and the dotted line is one sweep path (AIAA SciTech 2027)." %}

One lesson from the study is that **forgetting helps**. An agent that regularly discounts old observations keeps up with a changing field, and awareness of battery aging pays off when it is combined with that forgetting.

{% include research_papers.liquid %}
