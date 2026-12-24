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

## Key challenges

The standard notion of stability does not fit these systems. Asymptotic stability asks for an equilibrium that attracts all nearby motion. When equilibria form a continuum, every one of them has other equilibria arbitrarily close by, and those never move toward it. So no equilibrium in the continuum can be asymptotically stable, however well the system behaves.

Treating the whole set of equilibria as the target does not solve the problem either. A trajectory can get closer and closer to the set while still drifting along it, never settling at any single point. For a robot team, that would mean the members agree with each other at every moment while the agreed meeting point keeps moving. Convergence alone is not enough either: if the agreed state is not stable, a small disturbance can push the team far away from it.

Digital networks add another difficulty. Agents exchange information at discrete instants, so the theory must be built for systems that move in steps. The time needed to settle can jump abruptly as the starting point changes, which limits how smooth a certificate of finite-time convergence can be.

## Research idea

We build the theory on **semistability**: every trajectory converges, and its limit is a stable equilibrium that may depend on the initial condition. For discrete-time systems, we develop Lyapunov theorems that certify this property. They track an energy-like function that decreases along the motion, and relate that decrease to the distance from the set of equilibria. The test therefore works without knowing in advance where the system will settle. We also prove converse results, which show that a semistable system must have such a function.

The same approach can certify speed. Stronger conditions on the decrease guarantee that the system arrives in finite time, or within a time bound that holds for every start. Where exact arrival is too much to ask of a distributed protocol, the rate of convergence tells us when the state enters a chosen neighborhood of the equilibria.

To turn analysis into design, we borrow from **thermodynamics**. Heat flows from hot to cold until temperatures are equal, and nobody has to coordinate it. We design consensus protocols in which agents exchange information in the same way. Agreement then plays the role of thermal equilibrium, entropy is largest when all agents agree, and semistability guarantees that the agreement is both reached and robust to small disturbances.

Noise adds another twist, covered in [stochastic stability](/research/stochastic-stability/). A geometric way to prove the same kind of convergence is covered in [nontangency and arc-length tests](/research/nontangency/).

{% include research_papers.liquid %}
