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
<div class="research-grid">
{% for p in site.data.research.projects %}{% if p.area == area.id %}
  <a class="research-card" id="{{ p.anchor }}" href="{{ '/research/' | append: p.slug | append: '/' | relative_url }}">
    <img src="{{ '/assets/img/research/' | append: p.image | relative_url }}" alt="" loading="lazy">
    <div class="body"><h3>{{ p.title }}</h3><p>{{ p.summary }}</p></div>
  </a>
{% endif %}{% endfor %}
</div>
{% endfor %}
