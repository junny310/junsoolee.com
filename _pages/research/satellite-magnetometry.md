---
layout: page
permalink: /research/satellite-magnetometry/
title: "Satellite Magnetometry"
description: "Watching magnetic storms from low Earth orbit."
project: satellite-magnetometry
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

During a magnetic storm, electric currents flow through the upper atmosphere and shake the magnetic field at the ground. Magnetic observatories record this well, but only where they stand, and there are wide gaps between them. Satellites pass over those gaps. Could a group of small satellites with [diamond magnetometers](/research/nv-magnetometry/) fill in the map?

{% include research_figure.liquid img="satellite-concept.png" alt="Diagram of two low-Earth-orbit spacecraft measuring the field of an ionospheric current sheet, which also affects a target on the ground, with the three estimation steps listed on the right." caption="From orbit to the ground. Two spacecraft and a target on the ground are affected by the same current high in the atmosphere. Measurements from orbit constrain that current, which in turn gives an estimate of the field at the target. Figure from our ongoing study." eager=true %}

## Key challenges

**The satellite is not where the answer is needed.** It measures the field hundreds of kilometers above the ground, on the other side of the currents that cause the disturbance. The ground field has to be inferred from those measurements, and many different current patterns could explain the same few readings. An estimate is useful only if it comes with an honest statement of how wrong it could be.

**Coverage is always changing.** A satellite in low Earth orbit crosses a region in minutes and then is gone until a later pass. Whether a given place is well observed depends on how many satellites there are, how their orbits are arranged, and how long one is willing to collect data before giving an answer. Waiting longer gathers more data, but the storm changes in the meantime.

**The sensor has blind directions.** A diamond magnetometer reads the field from the positions of several [resonance dips](/research/nv-magnetometry/). When the field points in certain directions relative to the crystal, dips merge and part of the information is lost. In orbit, the direction of Earth's field changes continuously along the path, so how the crystal is mounted on the satellite affects when the sensor can see.

## Research idea

We study the satellites, the sensors, and the estimate on the ground as **one system**. The central question comes from control theory: is the quantity we want *observable* from the measurements we have? A mathematical object called an information Gramian answers it. It adds up what every usable measurement contributes and reveals the directions about which nothing has been learned.

Measurements from different satellites are tied together by a shared model of the currents in the upper atmosphere. The same model predicts the field at each place on the ground and bounds the error of that prediction. This lets us map where and when an estimate can be trusted, instead of assuming that a satellite overhead means good data.

The analysis then becomes a design tool. We can compare fleet sizes, orbits, and ways of mounting the sensors by what they deliver on the ground, and ask how much sensor noise such a mission could tolerate. One role is clear from the physics: the disturbance reaches the satellites and the ground at practically the same moment, so satellites like these cannot warn of a storm in advance. What they could offer is a better picture of a storm in progress, for uses such as [protecting the power grid](/research/grid-resilience/). This work is in progress, and the papers below describe the sensor it builds on.

{% include research_papers.liquid %}
