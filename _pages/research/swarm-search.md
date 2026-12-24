---
layout: page
permalink: /research/swarm-search/
title: "Thermodynamic Swarm Search"
description: "A robot team that finds its target by exchanging heat."
project: swarm-search
papers:
  - key: sill2026tpsosearch
    title: "Thermodynamic Particle Swarm Optimization for Multi-Agent Target Search in Unknown Obstacle Environments"
    venue: "IMECE 2026"
    note: "Target search in unknown environments with obstacles, including the entropy analysis and the Monte Carlo study shown on this page."
  - key: bojappa2025tpso
    title: "Thermodynamic Particle Swarm Optimization for Multi-agent System in Unknown Environment"
    venue: "MECC 2025 (IFAC-PapersOnLine)"
    note: "Introduces thermodynamic particle swarm optimization for multi-agent systems in unknown environments."
  - key: bojappa2025pso
    title: "Review on Particle Swarm Optimization: Application Toward Autonomous Dynamical Systems"
    venue: "IEEE/CAA Journal of Automatica Sinica, 2025"
    note: "A review of particle swarm optimization from its origins to autonomous dynamical systems."
  - key: lee2021ccta
    title: "A thermodynamic-based control architecture for semistability and consensus of discrete-time nonlinear network systems"
    venue: "CCTA 2021"
    note: "A related thermodynamic architecture for consensus, in which agents share information the way bodies share heat."
  - key: jeong2017pso
    title: "Precise Ephemeris Generation of the Korean Positioning System Using Particle Swarm Optimization"
    venue: "KSAS 2017"
    note: "An earlier use of particle swarm optimization, for generating precise satellite orbit data."
---

{% include research_style.liquid %}

A group of robots must find something in a place none of them has seen. They know neither where the target is nor where the obstacles are, and each one can talk only to its neighbors. How should the team split its effort between looking around and closing in?

{% include research_figure.liquid gif="tpso-search" alt="Animated simulation of a robot swarm exploring a square area with circular obstacles and then gathering near a star-shaped target." caption="Simulated search. Circles are agents labeled with their temperature, red discs are obstacles, and the star is the target. The green area has been explored. Agents roam while warm, and they cool and gather once the target is found. From the simulation video shown with our IMECE 2026 talk." width="500px" eager=true %}

## Temperature as a shared signal

In **thermodynamic particle swarm optimization (TPSO)**, each agent carries a temperature.

- Close to the target, an agent **cools**. Close to an obstacle, it **heats up**.
- Neighbors exchange heat over the communication network, so news of the target spreads without a leader.
- Agents move toward the cold and away from the hot. Warm agents also take occasional long random jumps, known as Lévy flights, to reach new ground.

Heat flow comes with laws. Because the temperature exchange obeys discrete-time versions of the first and second laws of thermodynamics, entropy measures how the team shifts from exploring to agreeing.

{% include research_figure.liquid img="tpso-trajectory.png" alt="Search trajectories of ten agents with the explored area shaded blue." caption="One search, start to finish. Open circles mark starts, filled circles mark final positions, blue shading marks the explored area, and gray lines are communication links (IMECE 2026)." width="460px" %}

{% include research_figure.liquid img="tpso-success-rate.png" alt="Heat map of success rate against number of agents and maximum number of neighbors." caption="More agents and more links both help. Each cell gives the success rate over 2,500 simulated searches (IMECE 2026)." width="520px" %}

<span id="swarm-system-using-thymio-wireless"></span>

## From simulation to robots

Real robots have limited sensing, communication, and energy. We use a testbed of small wireless Thymio robots to bring swarm algorithms out of simulation.

{% include research_figure.liquid img="thymio-swarm.jpg" alt="A small white wheeled Thymio robot." caption="A wireless Thymio robot from the testbed." width="220px" %}

{% include research_papers.liquid %}
