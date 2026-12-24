---
layout: page
permalink: /research/grid-digital-twin/
title: "Digital Twin of the Eastern Interconnection"
description: "Following a magnetic storm through the grid, transformer by transformer."
project: grid-digital-twin
papers:
  - key: handrick2027nvgrid
    title: "NV ODMR Magnetometer for Geomagnetically Induced Current Estimation Toward Electric Grid Resilience"
    venue: "AIAA SciTech 2027"
    note: "Presents the full pipeline, from the diamond sensor to transformer currents, on 4-bus and 20-bus grid models. Accepted for AIAA SciTech 2027."
---

{% include research_style.liquid %}

The Eastern Interconnection is the power grid that serves most of North America east of the Rocky Mountains. A magnetic storm acts on all of it at once, but not evenly. Which transformers would be stressed, when, and for how long? No one can run that experiment on the real grid, so we build a **digital twin**: a computer model that takes in a storm and follows its effects through the network.

{% include research_figure.liquid img="eastern-interconnection.png" alt="Map of a synthetic high-voltage network covering the eastern United States, with substations colored by how strongly the local ground responds and magnetic observatories marked by triangles." caption="The network behind the twin: a synthetic but realistic model of the high-voltage grid, not the actual one. Color shows how strongly the ground at each substation responds to a magnetic disturbance, triangles are magnetic observatories, and dashed lines are geomagnetic latitudes. Figure from our ongoing study." width="640px" eager=true %}

## Key challenges

**The effects span very different scales.** A storm covers a continent, the ground responds differently from one geological region to the next, and the damage happens at a hot spot inside a single transformer. The magnetic field can swing within a minute, while metal heats over many minutes. A useful model has to connect all of these without becoming too slow to run.

**A single number can mislead.** It is natural to rank transformers by the largest current they would see in a standard reference storm. But heating depends on how long a current lasts and on what came before it, and real storms concentrate their effects in places that move over time. The transformers at risk in one storm may not be the ones at risk in another.

**Real data are limited.** Detailed information about the grid is restricted, for good reasons. Measurements of storm currents in transformers are scarce, and extreme storms are rare. The twin therefore has to be built from public and synthetic data, and checked carefully against the measurements that do exist.

## Research idea

We link the physics in a chain, in which each step feeds the next:

- **Storm**: a magnetic disturbance that varies over space and time, taken from observatory records of past storms or from a reference case.
- **Earth**: layered models of the ground in each region, which turn the changing magnetic field into an electric field.
- **Network**: the grid as a direct-current circuit, which gives the current through every transformer.
- **Transformer**: a thermal model, which turns the history of the current into the temperature of its hottest parts.

What makes this practical at the scale of an interconnection is that the early steps are **linear**. A complicated storm can be written as a sum of simple patterns. Each pattern is passed through the ground and the network once, and the results are added together. The full history of every transformer then follows without solving the whole grid again at each moment.

With such a twin we can replay historical storms, move or strengthen them, and see how the pattern of stress changes. We test the model on a small standard grid where the correct answer is known, and compare it with currents measured in recent storms. The longer-term goal is to connect it with live measurements, from [diamond magnetometers](/research/nv-magnetometry/) on the ground and possibly [in orbit](/research/satellite-magnetometry/). This work is in progress, and it extends the smaller-scale pipeline described under [grid resilience](/research/grid-resilience/).

{% include research_papers.liquid %}
