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

## Key challenges

These **geomagnetically induced currents (GICs)** push transformers into saturation. A saturated transformer overheats, distorts the power waveform, and draws extra reactive power, which can pull down the voltage of the wider network. In March 1989, a storm brought down the grid of the province of Québec in about 90 seconds and left it dark for about nine hours. The damage does not stay where the current enters, so the grid has to be studied as a whole.

The threat is also **hard to observe**. Magnetometer stations are often hundreds of kilometers apart, while the effect on a transformer depends on local conditions. Conventional sensors drift and need regular calibration. Adding more measurement points calls for sensors that are compact, stable, and able to report the direction of the field.

Finally, **a magnetic reading is not yet a warning**. The largest currents do not follow the magnetic field itself. They follow how *fast* it changes, how well the ground conducts, and which way the electric field points relative to the lines. The same storm can load one transformer heavily and barely touch its neighbor. Protecting one can also redirect current to another, so a remedy has to be judged by its effect on the entire network.

## Research idea

Our idea is to connect the whole chain in **one pipeline**, from a quantum sensor to a decision about the grid. At the front is a compact [NV-diamond magnetometer](/research/nv-magnetometry/), which measures the strength and direction of the field with a single crystal and draws its calibration from physical constants. At the end is a list of the transformers at risk.

{% include research_figure.liquid img="nv-grid-pipeline.png" alt="Block diagram from space weather through NV magnetometry, field reconstruction, geophysical conversion, and grid simulation to vulnerability assessment." caption="The pipeline: measure the magnetic field, convert it to an electric field using the conductivity of the ground, compute the currents in the network, and flag the transformers at risk (AIAA SciTech 2027)." %}

The steps in between turn one quantity into the next:

- **Sense** the magnetic field and reconstruct its three components.
- **Convert** its changes to an electric field at the surface, using the conductivity of the ground.
- **Solve** the grid as a direct-current circuit to find the current in each transformer.
- **Compare** options, such as blocking devices or capacitors, and see which transformers they protect and which they burden.

{% include research_figure.liquid img="gic-20bus.png" alt="Four panels: the 20-bus test grid, transformer current against field direction, a synthetic storm with its electric field, and the resulting transformer currents over time." caption="The grid step on a standard 20-bus test case. (a) The network. (b) How the current in each transformer depends on the direction of the electric field. (c) A synthetic storm and the electric field it induces. (d) The resulting transformer currents (AIAA SciTech 2027)." %}

Treating the steps together lets us ask questions that no single step can answer, such as how a sensing error carries through to the estimated transformer current. We work with standard test grids, so that the results can be compared with other studies. At this stage the sensing step and the grid step have been tested separately: the sensor with steady fields in the lab, and the grid model with synthetic storms. Joining them on field data is the next step. We are also scaling the grid model up to a [digital twin of the Eastern Interconnection](/research/grid-digital-twin/).

{% include research_papers.liquid %}
