---
layout: page
permalink: /research/finite-fixed-time/
title: "Finite- and Fixed-Time Stability"
description: "Finishing by a deadline, not just getting closer."
project: finite-fixed-time
papers:
  - key: lee2020finitetime
    title: "Finite-time stability of discrete autonomous systems"
    venue: "Automatica, 2020"
    note: "Establishes finite-time stability theory for discrete-time autonomous systems."
  - key: lee2022finitetimestab
    title: "Finite-time stabilization and optimal feedback control for nonlinear discrete-time systems"
    venue: "IEEE Transactions on Automatic Control, 2023"
    note: "Turns the test into a design tool: controllers that are optimal and stabilize in finite time."
  - key: lee2023fixedtime
    title: "Fixed time stability and optimal stabilisation of discrete autonomous systems"
    venue: "International Journal of Control, 2023"
    note: "Fixed-time stability and optimal stabilization, with a settling-time bound that holds for every start."
  - key: lee2022fixedmed
    title: "Fixed time stability of discrete autonomous systems"
    venue: "MED 2022"
    note: "The first conference version of the fixed-time results."
  - key: lee2021hybrid
    title: "On finite-time stability and stabilization of nonlinear hybrid dynamical systems"
    venue: "AIMS Mathematics, 2021"
    note: "Extends finite-time stability to hybrid systems, which mix continuous motion and sudden jumps."
  - key: lee2024fixedstochastic
    title: "Fixed time stability of discrete-time stochastic dynamical systems"
    venue: "Automatica, 2024"
    note: "Carries fixed-time guarantees over to systems with random disturbances."
  - key: haddad2021cctafinite
    title: "Finite-Time Stabilization and Optimal Feedback Control for Nonlinear Discrete-Time Systems"
    venue: "CCTA 2021"
    note: "Conference version of the optimal finite-time control results."
  - key: haddad2020accfinite
    title: "Finite-Time Stability of Discrete Autonomous Systems"
    venue: "ACC 2020"
    note: "Conference version of the original finite-time stability theory."
  - key: lee2022dissertation
    title: "Finite Time Stability, Semistability, and Optimality of Discrete-Time Nonlinear Deterministic and Stochastic Dynamical Systems with Application to Network Consensus"
    venue: "Ph.D. Thesis 2022"
    note: "The dissertation that brings finite-time stability, semistability, and optimality together."
---

{% include research_style.liquid %}

Most control theory promises that the error goes to zero *eventually*. A drone that must be level before it touches the ground, or a robot that must be in place before the next one arrives, needs a stronger promise.

{% include research_figure.liquid gif="finite-fixed-time" alt="Three panels compare asymptotic, finite-time, and fixed-time convergence from starts of 1, 10, and 100." caption="The same three starts (1, 10, and 100) under three feedback laws, on a scale that is logarithmic down to 0.01 and linear below it. Asymptotic convergence never exactly arrives. Finite-time convergence arrives, but later for a larger start. Fixed-time convergence meets one deadline for every start." eager=true %}

## Key challenges

Ordinary feedback pushes in proportion to the error. As the error shrinks, so does the push, and the last bit of error takes forever to remove. To arrive exactly, the controller must keep pushing relatively hard close to the target. That makes the feedback law nonsmooth there, and many standard tools, including linearization, no longer apply.

Finite-time convergence has a weakness of its own: the arrival time depends on the starting point and can grow without limit as the start moves farther away. If the initial error is unknown, no deadline can be guaranteed. A true deadline needs **fixed-time** convergence, where a single bound holds for every start.

A third difficulty is that digital controllers act in steps, while most of the classical theory was written for continuous time. In discrete time, a system reaches its target by landing on it exactly at some step. The settling time is then a whole number that can jump as the starting point changes, and the continuous-time arguments cannot simply be copied.

## Research idea

We develop the theory directly in discrete time, using **Lyapunov tests** that measure how much an energy-like function drops at each step. If the drop scales as a fractional power of the energy, it stays relatively large near zero, and the energy runs out after finitely many steps. Adding a term with a power greater than one brings distant starts in quickly, which gives a bound that no longer depends on the start. In each case the test yields an explicit bound on the settling time.

We then use these tests for design. In optimal control, the Bellman equation describes the lowest achievable cost from each state. We show conditions under which its solution is also a Lyapunov function for finite- or fixed-time stability. The resulting controller meets its time guarantee *and* minimizes a performance cost, so speed does not have to be bought blindly with control effort.

Finally, we carry the ideas to broader classes of systems. These include hybrid systems, which mix continuous motion with sudden jumps, and [systems with random disturbances](/research/stochastic-stability/), where the guarantee is on the expected settling time. Running such a controller on a computer raises questions of its own, which are the subject of [digital implementation](/research/digital-implementation/).

## Three kinds of convergence

| | Arrives exactly? | Arrival time |
|---|---|---|
| Asymptotic | No | No finite arrival time |
| Finite time | Yes | Finite, but grows with the starting error |
| Fixed time | Yes | Bounded by one number for all starts |

The animation uses $$\dot x=-x$$, $$\dot x=-0.9\,\lvert x\rvert^{1/2}\,\mathrm{sgn}\,x$$, and $$\dot x=-0.9\,(\lvert x\rvert^{1/2}+\lvert x\rvert^2)\,\mathrm{sgn}\,x$$. The square-root term finishes the job near zero, and the squared term brings distant starts in quickly.

{% include research_papers.liquid %}
