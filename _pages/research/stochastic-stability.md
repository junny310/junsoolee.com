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

## Key challenges

With randomness, a guarantee about *the* trajectory no longer makes sense, because there are infinitely many possible ones. An energy-like function that decreases at every step is also too much to demand: an unlucky disturbance can raise the energy for a while even in a well-designed system. The theory has to say what happens on average and with what probability, and still rule out rare runs that go badly wrong.

Networks make this harder. In the animation, every run reaches agreement, yet the agreed value changes from run to run. The limit is itself a random variable, spread over a continuum of possible equilibria. A useful theory must describe both facts at once: convergence that holds with probability one, and a resting place that chance decides.

Time and persistent noise raise two further questions. The moment of arrival is random, so a deadline has to be stated in terms of an expected settling time. And if the disturbance never dies out, the state cannot settle at all. The question then becomes how close to the target it stays, and how soon it gets there.

## Research idea

We extend Lyapunov's method to discrete-time stochastic systems by replacing *the energy decreases at every step* with *the energy decreases on average, given what has happened so far*. This turns the energy into a process known as a supermartingale, whose long-run behavior is well understood in probability theory. From it we obtain verifiable conditions for stability and for **stochastic semistability**, the property that lets a network agree despite random communication noise.

The shape of the average decrease then determines the speed. When the energy drops fast enough even near zero, the system arrives in **finite time**, with a bound on the expected settling time. Adding a strong decrease far from zero gives **fixed-time** results, in which that bound no longer depends on the starting point. We also connect these conditions to the stochastic Bellman equation of optimal control, so that one function certifies both timely arrival and optimal performance.

For noise that never vanishes, we study **ultimate boundedness**. Instead of asking the state to reach a point, we ask it to enter a known region around that point, and we bound the average time this takes. This is often the realistic promise for a physical system, whose sensors and actuators are never perfectly quiet.

{% include research_papers.liquid %}
