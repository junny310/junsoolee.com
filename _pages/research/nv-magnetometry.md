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

Replace one carbon atom in a diamond with nitrogen, remove its neighbor, and you get a *nitrogen-vacancy (NV) center*. Shine green light on it and it glows red. The glow dims at particular microwave frequencies, and those frequencies shift with the magnetic field. Measuring a magnetic field becomes a matter of finding the dips in a spectrum, at room temperature.

{% include research_figure.liquid gif="nv-odmr" alt="Animation with four NV axes and a rotating magnetic field on the left, and eight dips moving in a fluorescence spectrum on the right." caption="Left: a magnetic field (black) and the four directions an NV center can take in a diamond crystal. Right: the simulated spectrum. As the field grows, one dip splits into eight, a pair for each direction (matching colors). As the field turns, the pairs move. Simplified linear model." eager=true %}

## Key challenges

The first challenge is **measuring direction as well as strength**. Common magnetic sensors, such as Hall probes and fluxgates, measure along one axis at a time. Capturing the full field takes several of them, and any misalignment between them becomes an error. The most sensitive instruments, based on superconductors, need cryogenic cooling, which makes them costly and hard to use outside a laboratory.

The second is **reading the spectrum**. An NV sensor reports the field only indirectly, through the positions of up to eight dips in the fluorescence. Measured spectra are noisy, sit on a drifting background, and often have dips that overlap. The spectrum also leaves out part of the answer: it does not say which pair of dips belongs to which direction in the crystal, nor whether the field points forward or backward along that direction.

The third is **delivering the microwaves**. The spins respond only where the microwave field is strong enough, and that field varies from place to place on the device. The same diamond can therefore give a strong signal at one spot and a weak one a short distance away. To design a good sensor, we need to know how the microwave structure shapes the signal.

## Research idea

We use the diamond crystal itself as the reference frame. NV centers point along four fixed directions, and each senses mainly the part of the field along its own axis. Every axis contributes its own pair of dips, and combining the pairs gives the **strength and the direction** of the field from a single small sensor. No separate sensors have to be aligned, because the crystal sets the angles. The technique is called optically detected magnetic resonance (ODMR).

{% include research_figure.liquid img="odmr-setup.png" alt="Schematic of the optical setup with a 543 nm laser, dichroic mirror, objective, diamond sample on a microwave guide, and photomultiplier tube." caption="The instrument: a green laser excites the diamond, a microwave guide drives the spins, and a photomultiplier tube counts the red light that comes back (AIAA SciTech 2027)." width="420px" %}

To read the spectrum reliably, we fit it in stages. A measurement without an applied field first tells us the background and the natural shape of the dips. We then remove the background, locate the dips, and fit all of them together with a line shape that reflects the physics of the diamond. Finally, we try every way of matching the dip pairs to the crystal directions and signs, and keep the one that best agrees with a single magnetic field. Having four directions for three unknown field components provides the redundancy that makes this check possible.

{% include research_figure.liquid img="odmr-fit.png" alt="Measured ODMR spectra before and after baseline removal, with fitted curves and marked dip centers." caption="Measured spectra without (left) and with (right) an applied field. Top: raw signal and estimated background. Bottom: normalized signal, fit, and the resonance frequencies found (AIAA SciTech 2027)." %}

{% include research_figure.liquid img="odmr-bench.jpg" alt="Photograph of the optical bench with the laser path in green, the fluorescence path in red, and close-up views of the diamond on the waveguide." caption="The instrument on the bench. Green arrows follow the laser to the diamond, and red arrows follow the light that comes back to the detector. The insets show the diamond on the waveguide (AIAA SciTech 2027)." width="620px" %}

To understand the hardware, we scan the laser spot across a **coplanar waveguide**, a flat microwave line under the diamond, and record how the signal changes with position. The dips are deeper near the edges of the gaps in the waveguide, which is where the microwave field is expected to concentrate. Results like this guide where to place the measurement spot and how to shape the next waveguide.

{% include research_figure.liquid img="cpw-contrast.png" alt="Two plots of resonance contrast falling as the laser spot moves away from the top and bottom gaps of the waveguide." caption="Signal strength against distance from the two gaps of the waveguide. The contrast of the dips is highest at the gaps and falls as the laser spot moves away (AIAA SciTech 2027)." width="640px" %}

This work is a collaboration with the quantum sensing group at the University of South Carolina. Applications include [protecting the power grid](/research/grid-resilience/) and [sensing from satellites](/research/satellite-magnetometry/).

{% include research_papers.liquid %}
