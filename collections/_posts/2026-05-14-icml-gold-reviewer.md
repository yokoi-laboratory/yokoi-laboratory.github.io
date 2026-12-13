---
layout: splash
title: "ICML 2026 Gold Reviewer に選出"
category: News
excerpt: "本研究室のメンバーが、ICML 2026 の Gold Reviewer に選出されました。"
header:
  show_overlay_excerpt: false
  show_date: true
  overlay_color: "#404040"
---

本研究室のメンバーが、[International Conference on Machine Learning (ICML) 2026](https://icml.cc/Conferences/2026) における査読活動に対して、Gold Reviewer に選出されました。

{% assign icml2026_awards = site.awards
    | where: "slug", "icml-gold-reviewer-yokoi" %}

<div>
  <ul>
    {% for document in icml2026_awards %}
      {% include pub-awards.html document=document %}
    {% endfor %}
  </ul>
</div>

-> [Publications](/publications/#awards)
