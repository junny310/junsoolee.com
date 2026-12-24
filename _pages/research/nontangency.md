---
layout: page
permalink: /research/nontangency/
title: "Nontangency and Arc-Length Tests"
description: "Proving convergence from the shape of the path."
project: nontangency
papers:
  - key: lee2025nontangency
    title: "Nontangency-Based Lyapunov Tests for Convergence and Stability in Discrete-Time Systems"
    venue: "SIAM Journal on Applied Dynamical Systems, 2025"
    note: "The main theory: nontangency-based Lyapunov tests for both convergence and stability in discrete time."
  - key: lee2026arclength
    title: "Arc-Length-Based Convergence and Semistability Tests for Discrete-Time Systems"
    venue: "CDC 2026"
    note: "Introduces arc-length tests for convergence and semistability, and shows that they are independent of nontangency."
  - key: lee2025accstability
    title: "Nontangency-Based Stability Tests for Discrete-Time Dynamical Systems"
    venue: "ACC 2025"
    note: "Extends the nontangency approach from convergence to stability."
  - key: lee2023accnontangency
    title: "Nontangency-based Lyapunov tests for convergence in discrete-time dynamical systems"
    venue: "ACC 2023"
    note: "The first conference paper on nontangency tests for discrete-time convergence."
---

{% include research_style.liquid %}

Suppose a system is known to approach a whole line of equilibria. Does it come to rest at one of them, or does it keep sliding along the line forever? Showing that the distance to the line goes to zero does not answer the question. The *direction* and the *length* of the path do.

{% include research_figure.liquid gif="nontangency-arclength" alt="Three panels show trajectories approaching a line of equilibria: at an angle, tangentially with finite length, and tangentially with endless length." caption="Three systems, all approaching the same line of equilibria (black). Left: paths meet the line at an angle, so they stop. Middle: paths flatten out, but their total length is finite, so they also stop. Right: the distance still shrinks to zero, yet the path never ends and the state drifts along the line without limit." eager=true %}

## Two geometric tests

- **Nontangency.** If the motion cannot line up with the set of equilibria as it gets close, it has no way to slide along the set, and it must converge.
- **Arc length.** Add up the sizes of all the steps. If the total is finite, the state has nowhere left to go, and it must converge.

Neither test contains the other, so having both covers more systems.

{% include research_figure.liquid img="nontangency.jpg" alt="Sketch of a trajectory approaching a set of equilibria from a nontangent direction." caption="A trajectory that approaches the set of equilibria without becoming tangent to it (SIADS 2025)." width="420px" %}

## Why it is useful

Classical Lyapunov methods want a function that strictly decreases everywhere except at one point. For systems with a continuum of equilibria, such as [consensus networks](/research/semistability/), that function is often hard to find or does not exist. Geometric tests work with weaker functions and use the structure of the motion to close the gap.

{% include research_papers.liquid %}
