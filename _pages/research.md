---
layout: page
permalink: /research/
title: Research Projects
description: Research in the Dynamics and Control Lab, from stability theory to flying robots and quantum sensors.
nav: true
nav_order: 3
---

{% include research_style.liquid %}

The Dynamics and Control Lab develops the mathematical foundations of dynamical systems and control, and applies them to autonomous, networked, and sensing systems. Choose a project for an animated introduction and the papers behind it.

{% for area in site.data.research.areas %}
<h2 id="{{ area.id }}">{{ area.title }}</h2>
<p>{{ area.text }}</p>
{% if area.groups %}{% for group in area.groups %}
<h3 class="research-group" id="{{ group.id }}">{{ group.title }}</h3>
{% assign cards = site.data.research.projects | where: "area", area.id | where: "group", group.id %}
{% include research_cards.liquid cards=cards tag="h4" %}
{% endfor %}{% else %}
{% assign cards = site.data.research.projects | where: "area", area.id %}
{% include research_cards.liquid cards=cards tag="h3" %}
{% endif %}
{% endfor %}
