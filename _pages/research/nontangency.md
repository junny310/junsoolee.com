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

## Key challenges

Systems with a continuum of equilibria appear in [consensus networks](/research/semistability/), chemical reactions, compartmental models, and adaptive control. For these systems, classical Lyapunov methods can be hard to apply. They work best with a function that strictly decreases everywhere except at the equilibria, and such a function is often difficult to find. The functions that come naturally, such as physical energy, tend to stay constant in places where the system is still moving.

A weaker function leaves a gap. It may show that the state approaches a set, but not that it stops anywhere in that set. As the right panel of the animation shows, a trajectory can come arbitrarily close to the line of equilibria and still travel along it without limit. Closing the gap requires information about *how* the state moves, not only about how much energy it has.

Discrete time makes the geometry harder. In continuous time, a trajectory is an unbroken curve, and its velocity gives a clear direction at each point. In discrete time, the state hops. It can jump across the set of equilibria or alternate from one side to the other, so even the question "in which direction is it moving?" needs a careful answer.

## Research idea

Our first tool is **nontangency**. We define a *direction cone* that collects the directions in which the system can move near a given point, in a way that remains meaningful for a state that hops. If none of those directions lines up with the set of equilibria, the system has no way to slide along the set, and it must converge. This condition makes up for what a weak Lyapunov function cannot show, and it leads to tests for convergence, stability, and semistability.

{% include research_figure.liquid img="nontangency.jpg" alt="Sketch of a trajectory approaching a set of equilibria from a nontangent direction." caption="A trajectory that approaches the set of equilibria without becoming tangent to it (SIADS 2025)." width="420px" %}

Our second tool is **arc length**. Add up the sizes of all the steps. If the total is finite, the steps must fade quickly enough that the state settles at one point. Computing trajectories to check this would defeat the purpose, so we give an inequality that compares each step's size with the drop in a Lyapunov function. It can be verified directly from the equations of the system.

The two tools cover different situations. Nontangency handles paths that meet the equilibria at an angle, and arc length handles paths that flatten out but have finite length. Our examples show that neither condition implies the other, so we combine them into one test in which only one of the two has to hold at each point of interest. The combined test covers more systems than either tool alone. It is still not the final word, because some systems converge without satisfying either condition, and a complete characterization remains an open question.

{% include research_papers.liquid %}
