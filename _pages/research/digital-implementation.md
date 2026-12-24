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

## Key challenges

The simplest recipe, forward Euler, computes a command from the current state and holds it for a full step. Near the target, that step overshoots. The next command pushes back, overshoots again, and the state **chatters** around the target instead of settling. In hardware, such rapid switching wears out actuators and wastes effort.

Far from the target, the opposite problem appears. Fixed-time controllers push very hard on large errors, which is how they meet one deadline for every start. Held for a whole sample, that push can throw the state farther away than it began, and the motion diverges. A controller that is provably fast in continuous time can therefore be unstable on a computer, even with a reasonable sample time.

The usual cure for chattering has a cost as well. Implicit methods choose the command from where the state *will be* rather than where it is, which removes the chattering. For controllers whose gain fades to zero at the target, however, each step then only shrinks the remaining error by a fraction. The state never lands exactly, and the property that motivated the design is lost.

## Research idea

Our approach is to treat discretization as part of the control design, and to ask which guarantee each method keeps. For a class of exponential predefined-time controllers, we work out exactly when forward Euler fails: the boundaries between settling, chattering, and diverging follow from the two branches of a classical function, the Lambert W function. This tells a designer which combinations of sample time and starting point are unsafe.

We then study three remedies:

- **Exact discretization** solves the controller's equation over one sample in closed form. For the scalar closed loop we study, the computed states lie on the true trajectory at every sample and reach zero within a number of steps that does not depend on the start.
- **Implicit discretization** removes chattering and spreads the control effort over several steps. Convergence to exactly zero becomes exponentially fast rather than finite, but the settling bound remains the same for every start.
- **Consistent discretization** first transforms the state into coordinates in which the motion is simple, and discretizes there. Finite-time convergence is preserved, and the resulting controller can also be shown to be optimal for a suitable cost.

Real actuators have limits and real systems have disturbances, so we also analyze both. With bounded input, no controller can meet one deadline for every start, because a distant state simply takes longer to bring in. We bound how long it takes instead. Under bounded disturbances, we characterize how close to the target the state remains. Spacecraft examples show what these results mean for a physical system.

{% include research_papers.liquid %}
