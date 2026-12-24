---
layout: page
permalink: /research/grid-resilience/
title: "Grid Resilience to Geomagnetic Storms"
description: "How a storm on the Sun ends up in a transformer."
project: grid-resilience
papers:
  - key: handrick2027nvgrid
    title: "NV ODMR Magnetometer for Geomagnetically Induced Current Estimation Toward Electric Grid Resilience"
    venue: "AIAA SciTech 2027"
    note: "Presents the full pipeline, from the diamond sensor to transformer currents, on 4-bus and 20-bus grid models. Accepted for AIAA SciTech 2027."
  - key: sharifi2027odmr
    title: "Investigation of microwave field effects on the ODMR response of NV centers in diamond using a coplanar waveguide"
    venue: "AIAA SciTech 2027"
    note: "Improves understanding of the sensor at the front of the pipeline. Accepted for AIAA SciTech 2027."
---

{% include research_style.liquid %}

When a solar storm reaches Earth, the magnetic field at the ground wobbles by about one percent or less. A compass barely notices. But a changing magnetic field creates an electric field in the ground, and a power line hundreds of kilometers long is a very good antenna for it. The result is a slow, nearly direct current that the grid was never designed to carry.

{% include research_figure.liquid gif="grid-gic" alt="Animation of a 20-bus grid during a simulated magnetic storm, with ground currents at each substation growing and changing direction." caption="A synthetic magnetic storm acting on a standard 20-bus test grid. Circle size shows the current between each substation and the ground: blue flows into the ground, orange flows out of it. The green arrow is the electric field. Computed with the grid model from our AIAA SciTech 2027 paper." eager=true %}

## Why it matters

These **geomagnetically induced currents (GICs)** push transformers into saturation. A saturated transformer overheats and draws extra reactive power, which can pull down the voltage of the wider network. In March 1989, a storm blacked out the province of Québec for about nine hours.

Notice in the animation that the largest currents do not follow the magnetic field itself. They follow how *fast* it changes, and which way the electric field points relative to the lines.

## From sensor to decision

{% include research_figure.liquid img="nv-grid-pipeline.png" alt="Block diagram from space weather through NV magnetometry, field reconstruction, geophysical conversion, and grid simulation to vulnerability assessment." caption="The pipeline: measure the magnetic field, convert it to an electric field using the conductivity of the ground, compute the currents in the network, and flag the transformers at risk (AIAA SciTech 2027)." %}

- **Sense** the field with a compact [NV-diamond magnetometer](/research/nv-magnetometry/).
- **Convert** its changes to an electric field at the surface.
- **Solve** the grid as a direct-current circuit to find the current in each transformer.
- **Compare** options, such as blocking devices or capacitors, and see which transformers they protect and which they burden.

At this stage the sensing step and the grid step have been tested separately: the sensor with steady fields in the lab, and the grid model with synthetic storms.

{% include research_papers.liquid %}
