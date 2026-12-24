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
ラボメンバーの連絡先はこちらを参照ください：[ラボメンバー一覧 (Members)](/members/)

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

{% comment %}
  受賞年月（awards の year_month。Awards 一覧に出す賞（include_in_awards が false でないもの）のうち最も新しいもの）の新しい順に並べる。
  業績ファイルには date が無いことが多い（国内会議など）ので、date は同じ年月の中の並びにだけ使う。
  並べ替えのキー「YYYYMM + date（YYYYMMDD、無ければ 00000000）+ | + path」を作って文字列としてソートする（path に | と ;; を含めないこと）。
  year_month は「2026年8月」形式を想定し、それ以外（「October 2026」など）は date フィルタで解釈する。解釈できない賞は並べ替えでは最古扱い。
  GitHub Pages の gem（Jekyll 3）でも動くよう、配列は push を使わず区切り文字つきの文字列から split で作る。
{% endcomment %}
{% assign build_day = site.time | date: "%Y%m%d" %}
{% assign award_keys_joined = "" %}
{% for document in site.documents %}
  {% assign has_listed_award = false %}
  {% assign latest_month = "000000" %}
  {% for award in document.awards %}
    {% unless award.include_in_awards == false %}
      {% assign has_listed_award = true %}
      {% assign year_month_text = award.year_month | append: "" | strip %}
      {% assign award_key = "000000" %}
      {% if year_month_text contains "年" %}
        {% assign year_month = year_month_text | remove: "月" | split: "年" %}
        {% assign award_year = year_month[0] | strip %}
        {% assign award_month = year_month[1] | strip | prepend: "00" | slice: -2, 2 %}
        {% if award_year.size == 4 and award_month >= "01" and award_month <= "12" %}
          {% assign award_key = award_year | append: award_month %}
        {% endif %}
      {% elsif year_month_text != "" %}
        {% assign award_key = "1 " | append: year_month_text | date: "%Y%m" %}
        {% if award_key.size != 6 %}{% assign award_key = "000000" %}{% endif %}
      {% endif %}
      {% if award_key > latest_month %}{% assign latest_month = award_key %}{% endif %}
    {% endunless %}
  {% endfor %}
  {% if has_listed_award %}
    {% assign document_day = "00000000" %}
    {% if document.date %}
      {% assign document_day = document.date | date: "%Y%m%d" %}
      {% comment %} date の無い文書にビルド時刻が入る Jekyll の版でも、日付なしとして扱う {% endcomment %}
      {% if document_day == build_day %}{% assign document_day = "00000000" %}{% endif %}
    {% endif %}
    {% assign sort_key = latest_month | append: document_day | append: "|" | append: document.path %}
    {% assign award_keys_joined = award_keys_joined | append: sort_key | append: ";;" %}
  {% endif %}
{% endfor %}
{% assign award_keys = award_keys_joined | split: ";;" | sort | reverse %}
<div>
  <ol reversed>
    {% for sort_key in award_keys %}
      {% assign document_path = sort_key | split: "|" | last %}
      {% assign document = site.documents | where: "path", document_path | first %}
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
