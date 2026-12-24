---
layout: splash
title: "Publications / 研究成果"
permalink: /publications/
author_profile: false
excerpt: ""
header:
  show_overlay_excerpt: false
  overlay_color: "#404040"
---

研究活動の成果・出版物・トーク・動画などをリストしてあります．  
載せられていない研究成果が色々ある不完全なリストですが，暫定的に公開します (2025-11)．  

研究内容についての質問があれば，著者や発表者まで気軽にご連絡ください．  
ラボメンバーの連絡先はこちらを参照ください：[ラボメンバー一覧 (Members)]({{ '/members/' | relative_url }})

<nav class="publications-nav" aria-label="研究成果のセクション">
  <a href="#international-conferences">International Conferences</a>
  <a href="#domestic-conferences">Domestic Conferences</a>
  <a href="#awards">Awards</a>
  <a href="#invited-talks">Invited Talks</a>
  <a href="#books">Books</a>
</nav>

## International Conferences

<div>
  <ol reversed>
    {% for publication in site.internationalConferences reversed %}
      <li>
        {% include pub-international-conf.html  %}
      </li>
    {% endfor %}

  </ol>

</div>




## Domestic Conferences

<div>
  <ol reversed>
    {% for publication in site.domesticConferences reversed %}
    <li>
        {% include pub-domestic-conf.html  %}
      </li>
    {% endfor %}

  </ol>

</div>


## Awards

{% assign award_documents = site.documents | where_exp: "document", "document.awards.size > 0" | sort: "date" | reverse %}
<div>
  <ol reversed>
    {% for document in award_documents %}
      {% include pub-awards.html document=document %}
    {% endfor %}
  </ol>
</div>

## Invited Talks
<div>
  <ol reversed>
    {% for talk in site.invitedTalks reversed %}
    <li>
        {% include pub-talks.html  %}
      </li>
    {% endfor %}

  </ol>

</div>

## Books

<div>
  <ol reversed>
    {% for book in site.books reversed %}
    <li>
        {% include pub-books.html  %}
      </li>
    {% endfor %}

  </ol>
