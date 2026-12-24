---
layout: page
permalink: /research/stochastic-stability/
title: "Stochastic Stability"
description: "Convergence guarantees that hold when chance is part of the dynamics."
project: stochastic-stability
papers:
  - key: lee2022lyapunov
    title: "Lyapunov theorems for stability and semistability of discrete-time stochastic systems"
    venue: "Automatica, 2022"
    note: "The foundation: Lyapunov theorems for stability and semistability of discrete-time stochastic systems."
  - key: lee2021lyapunovmed
    title: "Lyapunov theorems for semistability of discrete-time stochastic systems with application to network consensus with random communication noise"
    venue: "MED 2021"
    note: "Applies stochastic semistability to consensus over a network with random communication noise."
  - key: lee2023stochastic
    title: "Finite time stability and optimal finite time stabilization for discrete-time stochastic dynamical systems"
    venue: "IEEE Transactions on Automatic Control, 2023"
    note: "Finite-time stability in the stochastic setting, together with optimal finite-time controllers."
  - key: lee2025correction
    title: "Correction to Finite Time Stability and Optimal Finite Time Stabilization for Discrete-Time Stochastic Dynamical Systems"
    venue: "IEEE Transactions on Automatic Control, 2025"
    note: "A published correction to the paper above. Please read the two together."
  - key: lee2024fixedstochastic
    title: "Fixed time stability of discrete-time stochastic dynamical systems"
    venue: "Automatica, 2024"
    note: "Fixed-time stability for stochastic systems: a bound on the expected settling time that does not depend on the start."
  - key: lee2023accfixedstochastic
    title: "Fixed Time Stability of Discrete-Time Stochastic Dynamical Systems"
    venue: "ACC 2023"
    note: "The conference version of the fixed-time result."
  - key: lee2023aero
    title: "Lyapunov theorems for finite time and fixed time semistability of discrete-time stochastic systems"
    venue: "IEEE Aerospace 2023"
    note: "Combines the ideas: finite- and fixed-time semistability under noise."
  - key: lee2022accoptimal
    title: "Optimal Finite Time Control for Discrete-Time Stochastic Dynamical Systems"
    venue: "ACC 2022"
    note: "Optimal finite-time control for stochastic systems."
  - key: lee2021cdc
    title: "Finite time stability of discrete-time stochastic dynamical systems"
    venue: "CDC 2021"
    note: "The first conference paper on stochastic finite-time stability."
  - key: lee2025ultimately
    title: "Lyapunov-like Theorems for Ultimately Bounded Discrete-Time Stochastic Systems"
    venue: "IFAC-PapersOnLine, 2025"
    note: "For noise that never dies out: conditions for trajectories to stay ultimately bounded."
  - key: lee2025smartercps
    title: "Lyapunov Analysis for Discrete-Time Stochastic Systems with Application to Network Consensus"
    venue: "Book chapter, 2025"
    note: "A book chapter on Lyapunov analysis of stochastic systems and network consensus."
---

{% include research_style.liquid %}

Sensors are noisy, wireless links drop packets, and wind does not repeat itself. If you run the same system twice from the same start, you get two different trajectories. What can still be promised?

{% include research_figure.liquid gif="stochastic-consensus" alt="Left: three runs of a five-agent network from the same start converge to three different values. Right: histogram of the consensus value over forty runs." caption="Five agents average their states over noisy links whose noise shrinks as the agents agree. All three colors start from the same states. Every run reaches agreement, but the agreed value is itself random; the histogram collects 40 runs." eager=true %}

## What the animation shows

Each run settles, so in that sense the network works. Yet the place where it settles changes from run to run. A useful theory has to describe both facts: convergence that holds with high probability, and a limit that is a random variable rather than a fixed point.

## What we study

- **Lyapunov theorems for stochastic systems**, which replace *the energy decreases at every step* with *the energy decreases on average*.
- **Stochastic semistability**, for networks that reach agreement despite random communication noise.
- **Finite- and fixed-time results**, which bound the expected time to arrive.
- **Ultimate boundedness**, for disturbances that never vanish. The state cannot settle, but it can be kept in a known region.

{% include research_papers.liquid %}
