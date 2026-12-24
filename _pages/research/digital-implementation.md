---
layout: page
permalink: /research/digital-implementation/
title: "Digital Implementation of Fast Controllers"
description: "Keeping the guarantee when time comes in steps."
project: digital-implementation
papers:
  - key: lee2026predefined
    title: "On the Exact Discretization of Exponential Predefined-Time Controllers"
    venue: "IEEE Control Systems Letters, 2026"
    note: "Derives an exact discretization for exponential predefined-time controllers and shows precisely when the forward Euler version fails."
  - key: lee2026implicit
    title: "Implicit Discretization for Fixed-Time Stabilization of Discrete-Time Nonlinear Systems"
    venue: "MECC 2026"
    note: "Studies implicit discretization: it suppresses chattering and keeps a settling bound that does not depend on the start."
  - key: lee2026consistent
    title: "Consistent Finite-Time Stabilization and Optimal Control for Nonlinear Discrete-Time Systems"
    venue: "MECC 2026"
    note: "Builds a consistent discretization that preserves finite-time convergence, and connects it to optimal control."
  - key: lee2023fixedtime
    title: "Fixed time stability and optimal stabilisation of discrete autonomous systems"
    venue: "International Journal of Control, 2023"
    note: "The discrete-time fixed-time stability theory that these designs build on."
---

{% include research_style.liquid %}

A controller designed on paper acts at every instant. A real one wakes up, reads a sensor, sends a command, and holds it until the next sample. For ordinary controllers this rarely matters. For [finite- and fixed-time controllers](/research/finite-fixed-time/), which react sharply near the target, it can break the very property they were designed for.

{% include research_figure.liquid gif="discretization" alt="Two discretizations of the same controller look alike at large scale, but near zero the forward Euler version keeps oscillating while the exact version stays at zero." caption="One predefined-time controller, two ways of running it with the same sample time. From afar they look the same. Close to zero, forward Euler jumps back and forth forever, while the exact discretization lands on zero and stays there." eager=true %}

## What goes wrong

The simplest recipe, forward Euler, holds the current command for a full step. Near the target that step overshoots, the next command pushes back, and the state **chatters** instead of settling. Far from the target, an aggressive law can overshoot so badly that the state diverges.

## Three remedies

- **Exact discretization** solves the controller's equation over one sample in closed form, so the computed states lie on the true trajectory at every sample.
- **Implicit discretization** chooses each command from where the state *will be*. This removes chattering and keeps a uniform settling bound, although convergence to exactly zero becomes exponentially fast rather than finite.
- **Consistent discretization** first transforms the state, then discretizes, so that finite-time convergence is preserved.

{% include research_papers.liquid %}
