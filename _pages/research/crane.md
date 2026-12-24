---
layout: page
permalink: /research/crane/
title: "Crane Sway Control"
description: "Fast moves that end without a swinging load."
project: crane
papers:
  - key: lee2026predefined
    title: "On the Exact Discretization of Exponential Predefined-Time Controllers"
    venue: "IEEE Control Systems Letters, 2026"
    note: "Theory we build on: keeping a settling-time guarantee when a controller runs in discrete steps, with and without input limits."
  - key: lee2022finitetimestab
    title: "Finite-time stabilization and optimal feedback control for nonlinear discrete-time systems"
    venue: "IEEE Transactions on Automatic Control, 2023"
    note: "Theory we build on: optimal controllers that finish in a finite number of steps."
  - key: lee2017slung
    title: "Smooth Trajectory Generation and Control of Multirotor with Slung Payload"
    venue: "APISAT 2017"
    note: "Earlier work on a closely related problem: a multirotor carrying a load on a cable."
---

{% include research_style.liquid %}

A crane carries its load on a rope. Move the trolley and the load lags behind, then swings, and it keeps swinging after the trolley has stopped. Operators often have to wait for the swing to die out before they can set the load down. The mechanics are close to those of a [multirotor with a hanging load](/research/tethered-uav/), with a trolley in place of the vehicle.

{% include research_figure.liquid gif="crane-sway" alt="Animation of two cranes making the same move. With a plain move the load keeps swinging after arrival. With a shaped move the load arrives and hangs still." caption="The same move, two ways. Top: the trolley speeds up and slows down without regard to the load, which keeps swinging after arrival. Bottom: the same command split into two well-timed halves, so that the second cancels the swing caused by the first. Concept simulation using the classical method of input shaping." eager=true %}

## Key challenges

**The load can be moved only through the trolley.** There is one motor for two motions: the travel of the trolley and the swing of the load. The rope adds almost no damping, so a swing that has started takes a long time to fade. Moving faster saves travel time but causes more swing, and the time saved is easily lost again in waiting.

**The motor has limits, and the controller runs in steps.** A real drive can deliver only so much force, and its computer updates the command at fixed intervals. A control law that settles quickly on paper may ask for more force than is available, or start to chatter when it is held between updates. Guarantees about arrival time have to survive both effects.

**The model is never exact.** Shaped commands like the one in the animation work because they are timed to the natural period of the swing. That period depends on the rope length, which changes as the load is hoisted. If the timing is off, part of the swing remains. The method also has no way to react to wind or to a load that was already swinging at the start.

## Research idea

We view the crane as a natural test for [finite-time control](/research/finite-fixed-time/). The goal of a crane move is not to get close eventually, but to have the trolley at the target *and* the load at rest at a definite moment. Finite-time stability expresses exactly this requirement, and it gives a bound on when the move is complete.

We design the controller directly for the sampled system, as in our work on [digital implementation](/research/digital-implementation/). The number of control steps then becomes part of the design, and the force limit is included from the start rather than imposed afterward. Because the command is computed from the measured state at every step, the controller can also correct for disturbances, which a precomputed motion cannot do.

The crane also connects our theory with our work on flying robots. It has the same hanging-load dynamics as a tethered multirotor, but it stays on the ground, moves mainly in one direction, and can be tested repeatedly and safely. What we learn about swing, changing rope length, and input limits carries over to [retractable tethers](/research/retractable-tether/). This project is at an early stage, and the papers below are the results it builds on.

{% include research_papers.liquid %}
