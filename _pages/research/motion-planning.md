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

## Key challenges

The first challenge is **incomplete information**. The vision sensor has a limited range and field of view, so an obstacle is revealed piece by piece, and only while the vehicle is looking at it. Planning methods that rely on a complete map do not apply. The vehicle has to act on a partial picture and revise its decision as more of the obstacle comes into view.

The second is that raw sensor data are awkward to use. A single obstacle can produce a large and constantly changing number of detected points, while a learned policy needs an input of fixed and modest size. The description has to be compact enough to learn from, yet safe enough that no part of the obstacle is overlooked.

The third is **the vehicle itself**. A quadrotor cannot change its velocity instantly: it must first tilt, and its motors take time to respond. A policy trained on a simplified point that moves wherever it is told may choose maneuvers that a real vehicle cannot follow, and a small tracking error next to an obstacle can end in a collision.

## Research idea

Our idea is to **divide the work between learning and control**. Learning handles the part that is hard to write down, which is how to move among obstacles of unknown shape and position. Model-based control handles the part we understand well, which is keeping the vehicle stable. The policy does not need to learn how to fly, only where to go.

The system runs as a loop with four steps:

1. **See.** A vision sensor with a limited field of view detects part of an obstacle.
2. **Simplify.** The detected points are enclosed in a sphere, which gives the planner a compact description of any shape.
3. **Decide.** A policy trained with reinforcement learning (proximal policy optimization) turns that description into a velocity command.
4. **Track.** A model-based flight controller, using feedback linearization and linear-quadratic control, follows the command.

The policy learns by trial and error in simulation. It is rewarded for making progress toward the goal and for arriving, and penalized for collisions and for taking too long. Because the simulation includes the sensor, the flight controller, and the response of the motors, the policy learns with the limits of the vehicle built in. We then test it over many randomized flights, including flights with several obstacles, where it performs comparably to a classical geometric method known as the collision cone.

{% include research_papers.liquid %}
