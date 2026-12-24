---
layout: page
permalink: /research/motion-planning/
title: "Learning-Based Motion Planning"
description: "Learning to fly around obstacles nobody mapped."
project: motion-planning
papers:
  - key: park2025motion
    title: "Motion Planning of Quadrotor UAV via Reinforcement Learning in Unknown Obstacle Environment"
    venue: "International Journal of Control, Automation and Systems, 2025"
    note: "Trains a quadrotor to plan collision-free motion in unknown obstacle fields and compares it with a classical geometric method."
  - key: lee2017slung
    title: "Smooth Trajectory Generation and Control of Multirotor with Slung Payload"
    venue: "APISAT 2017"
    note: "Earlier work on smooth trajectories and control for a multirotor carrying a hanging load."
  - key: lee2017quadrotor
    title: "Modelling and Simulation of a 6-DOF Quadrotor"
    venue: "KSAS 2017"
    note: "Earlier work on six-degree-of-freedom quadrotor modeling and simulation."
  - key: lee2016faulttolerant
    title: "Fault Tolerant Controller of Quadrotor Propeller Failure Using Sliding Mode Control Scheme"
    venue: "KSAS 2016"
    note: "Earlier work on keeping a quadrotor under control after a propeller fails."
---

{% include research_style.liquid %}

A quadrotor flying through an unfamiliar place sees only what is in front of its camera. It cannot plan the whole route in advance, because it does not know what is behind the next obstacle. It has to decide as it goes.

{% include research_figure.liquid gif="motion-planning" alt="Concept animation of a quadrotor with a limited field of view detecting two obstacles, enclosing them in circles, and flying around them to a goal." caption="Concept animation, not a result from the paper. The blue wedge is the field of view. As points on an obstacle are detected (orange), the vehicle encloses them in a simple sphere and steers around it." eager=true %}

## How it works

1. **See.** A vision sensor with a limited field of view detects part of an obstacle.
2. **Simplify.** The detected points are enclosed in a sphere, which gives the planner a compact description of any shape.
3. **Decide.** A policy trained with reinforcement learning (proximal policy optimization) turns that description into a velocity command.
4. **Track.** A model-based flight controller, using feedback linearization and linear-quadratic control, follows the command.

## Why combine learning with control

Learning handles the part that is hard to write down, which is how to move among obstacles of unknown shape and position. Model-based control handles the part we understand well, which is keeping the vehicle stable. The policy does not need to learn how to fly, only where to go.

{% include research_papers.liquid %}
