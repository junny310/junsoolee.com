---
layout: page
permalink: /research/semistability/
title: "Semistability and Consensus"
description: "Stability when there is more than one place to rest."
project: semistability
papers:
  - key: lee2022semistability
    title: "Asymptotic and finite-time semistability for nonlinear discrete-time systems with application to network consensus"
    venue: "IEEE Transactions on Automatic Control, 2023"
    note: "The core theory: Lyapunov conditions for asymptotic and finite-time semistability of discrete-time systems, applied to network consensus."
  - key: lee2022consensusmed
    title: "Finite and Fixed Time Semistability and Consensus for Nonlinear Discrete-Time Network Systems"
    venue: "MED 2022"
    note: "Adds fixed-time semistability, so agreement is reached by a bound that does not depend on the initial states."
  - key: lee2024geometric
    title: "Geometric semistability for ultimately bounded semistability of discrete-time dynamical systems"
    venue: "Systems & Control Letters, 2024"
    note: "A geometric route to semistability, extended to systems whose trajectories are only ultimately bounded."
  - key: lee2021ccta
    title: "A thermodynamic-based control architecture for semistability and consensus of discrete-time nonlinear network systems"
    venue: "CCTA 2021"
    note: "Designs consensus protocols from thermodynamic principles: agents exchange information the way bodies exchange heat."
  - key: lee2021semimed
    title: "Asymptotic and finite time semistability for nonlinear discrete-time systems"
    venue: "MED 2021"
    note: "The first conference version of the semistability results."
  - key: haddad2023network
    title: "Network information systems: A dynamical systems approach"
    venue: "Book, 2023"
    note: "A book-length treatment of network systems from the dynamical systems viewpoint."
---

{% include research_style.liquid %}

Push a pendulum and it returns to the same place. Now think of a group of robots agreeing on a meeting point, or connected rooms settling to a common temperature. They do settle, but *where* depends on where they started. There is a whole continuum of possible resting points, and none of them attracts everything.

{% include research_figure.liquid gif="semistability" alt="Left: trajectories in a plane move to different points on a line of equilibria. Right: six agents converge to one value for each of two starts." caption="Left: two agents averaging their states. Every point on the black line is an equilibrium, and each start (orange dot) lands on its own. Right: six networked agents reach agreement from two different starts, at two different values." eager=true %}

## Why the usual definition falls short

Asymptotic stability asks for a single equilibrium that attracts all nearby motion. When equilibria form a continuum, every one of them has other equilibria arbitrarily close by that never move toward it, so no equilibrium can be asymptotically stable. **Semistability** is the right replacement: every trajectory converges, and its limit is a stable equilibrium that may depend on the initial condition.

## What we study

- **Lyapunov tests** that certify semistability without knowing in advance where the system will settle.
- **Speed**: conditions under which the system reaches its equilibrium in finite time, or within a fixed time for every start.
- **Consensus protocols** for networks of agents, where semistability is what guarantees agreement.

Noise adds another twist, covered in [stochastic stability](/research/stochastic-stability/). A geometric way to prove the same kind of convergence is covered in [nontangency and arc-length tests](/research/nontangency/).

{% include research_papers.liquid %}
