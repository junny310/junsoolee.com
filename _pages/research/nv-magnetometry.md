---
layout: page
permalink: /research/nv-magnetometry/
title: "NV-Diamond Magnetometry"
description: "A compass made from a flaw in a diamond."
project: nv-magnetometry
papers:
  - key: sharifi2027odmr
    title: "Investigation of microwave field effects on the ODMR response of NV centers in diamond using a coplanar waveguide"
    venue: "AIAA SciTech 2027"
    note: "Examines how the microwave field delivered by a coplanar waveguide affects the measured resonance. Accepted for AIAA SciTech 2027."
  - key: handrick2027nvgrid
    title: "NV ODMR Magnetometer for Geomagnetically Induced Current Estimation Toward Electric Grid Resilience"
    venue: "AIAA SciTech 2027"
    note: "Fits measured spectra, reconstructs the field vector, and connects the result to power-grid monitoring. Accepted for AIAA SciTech 2027."
---

{% include research_style.liquid %}

Replace one carbon atom in a diamond with nitrogen, remove its neighbor, and you get a *nitrogen-vacancy (NV) center*. Shine green light on it and it glows red. The glow dims at particular microwave frequencies, and those frequencies shift with the magnetic field. Reading a magnetic field becomes a matter of reading a color plot, at room temperature.

{% include research_figure.liquid gif="nv-odmr" alt="Animation with four NV axes and a rotating magnetic field on the left, and eight dips moving in a fluorescence spectrum on the right." caption="Left: a magnetic field (black) and the four directions an NV center can take in a diamond crystal. Right: the simulated spectrum. As the field grows, one dip splits into eight, a pair for each direction (matching colors). As the field turns, the pairs move. Simplified linear model." eager=true %}

## Why one diamond gives a full vector

Each NV center senses mainly the part of the field along its own axis. The crystal offers four axes pointing in different directions. Every axis contributes its own pair of dips, and combining the pairs gives the **strength and the direction** of the field from a single small sensor. This technique is called optically detected magnetic resonance (ODMR).

{% include research_figure.liquid img="odmr-setup.png" alt="Schematic of the optical setup with a 543 nm laser, dichroic mirror, objective, diamond sample on a microwave guide, and photomultiplier tube." caption="The instrument: a green laser excites the diamond, a microwave guide drives the spins, and a photomultiplier tube counts the red light that comes back (AIAA SciTech 2027)." width="420px" %}

## From raw signal to field

Measured spectra are noisy, sit on a drifting background, and have dips that overlap. Our processing first removes the background and then fits all dips together, which gives the resonance frequencies needed to reconstruct the field.

{% include research_figure.liquid img="odmr-fit.png" alt="Measured ODMR spectra before and after baseline removal, with fitted curves and marked dip centers." caption="Measured spectra without (left) and with (right) an applied field. Top: raw signal and estimated background. Bottom: normalized signal, fit, and the resonance frequencies found (AIAA SciTech 2027)." %}

This work is a collaboration with the quantum sensing group at the University of South Carolina. One application is [protecting the power grid](/research/grid-resilience/).

{% include research_papers.liquid %}
