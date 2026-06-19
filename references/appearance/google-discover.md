---
source: "https://developers.google.com/search/docs/appearance/google-discover"
title: "Discover and your website"
last_updated: "2026-03-09 UTC"
fetched_at: "2026-06-19"
---

# Discover and your website

> Source: https://developers.google.com/search/docs/appearance/google-discover
> Last updated: 2026-03-09 UTC
> Fetched: 2026-06-19

<p><a href="https://support.google.com/websearch/answer/2819496">Discover</a>
  is a part of Google Search that shows people content related to their interests, based on their
  <a href="https://support.google.com/websearch/answer/54068">Web and App Activity</a>.
  This page explains more about how content may appear in Discover and best practices for site
  owners to consider.</p>

<img alt="How Discover may look on a phone" src="https://developers.google.com/static/search/docs/images/google-discover.png"/>

<h2 id="how-content-appears-in-discover">How content appears in Discover</h2>

<p>Content is automatically eligible to appear in Discover if it is <a href="https://developers.google.com/search/docs/essentials/technical">indexed by Google</a> and meets
  Discover's <a href="https://support.google.com/websearch/answer/9982767">content
  policies</a>. No special tags or structured data are required. Note that being
  eligible to appear in Discover is not a guarantee of appearing.</p>

<p>Content that may appear in Discover includes a wide range of topics that aligns with a
  person's interests. Older content may appear if it's helpful and relevant to individuals based
  on their interests.
</p>

<aside>If your site violates one or more Discover content policies, Discover
  manual actions may appear in your Search Console under Security and Manual actions. Learn
  more about the <a href="https://support.google.com/webmasters/answer/9044175#news_discover&amp;zippy=%2Cnews-and-discover-policy-violations">types of violations and how to fix them</a>.</aside>

<p>
  As part of Google Search, Discover makes use of many of the same signals and
  <a href="https://developers.google.com/search/docs/appearance/ranking-systems-guide">systems</a> used by Search to determine
  what is helpful, people-first content. Given this, those looking for success with Discover
  should review our advice on <a href="https://developers.google.com/search/docs/fundamentals/creating-helpful-content">creating helpful, reliable, people-first content</a>.
</p>

<p>To increase the likelihood of your content appearing in Discover, we recommend the following:</p>

<ul>
<li>Avoid clickbait and similar tactics to artificially inflate engagement by using misleading or exaggerated
    details in preview content (title, snippets, or images) to increase appeal, or by withholding
    crucial information required to understand what the content is about.</li>
<li>Use page titles and headlines that capture the essence of the content.</li>
<li>Avoid sensationalism tactics that manipulate appeal by catering to morbid curiosity, titillation, or
    outrage.</li>
<li>Provide content that's timely for current interests, tells a story well, or provides unique
    insights.</li>
<li>Include compelling, high-quality images in your content that are relevant, especially large images that
    are more likely to generate visits from Discover. We recommend using images that meet the
    following specifications:
    <ul>
<li>At least 1200 px wide</li>
<li>High resolution of more than 300,000 total pixels (for example, a 16:9 image that's 1280x720
        pixels would have 921,600 total pixels and satisfies this specification)</li>
<li>16x9 aspect ratio
        <aside>
          Google tries to automatically crop the image for use in Discover. If you choose to
          crop your images yourself, be sure your images are well-cropped and positioned for
          landscape usage, and avoid automatically applying an aspect ratio. For example, if you
          crop a vertical image into 16x9 aspect ratio, be sure the important details are included
          in the cropped version that you specify in the <code>og:image</code> <code>meta</code> tag).
        </aside>
</li>
<li>Enabled by the <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#max-image-preview"><code>max-image-preview:large</code> setting</a>,
        or by using <a href="https://www.ampproject.org/">AMP</a></li>
</ul>
</li>
<li>Use either <a href="https://developers.google.com/search/docs/appearance/google-images#schema-primary-image-of-page">schema.org markup</a>
    or the <code>og:image</code> <code>meta</code> tag to specify a large image that's
    relevant and representative of the web page, as this can influence which image is chosen as the
    thumbnail in Discover. Learn <a href="https://developers.google.com/search/docs/appearance/google-images#specify-preferred-image">more about how to specify your preferred image</a>.
    <ul>
<li>Avoid using generic images (for example, your site logo) in the schema.org markup or <code>og:image</code> <code>meta</code> tag.</li>
<li>For best results, avoid using text-heavy images in the schema.org markup or <code>og:image</code> <code>meta</code> tag.</li>
</ul>
</li>
<li>Provide an overall great page experience. For more advice, check out our help page on
    <a href="https://developers.google.com/search/docs/appearance/page-experience">Understanding page experience in Google Search results</a>.</li>
</ul>

<p>To deliver a good user experience, Discover seeks to present content that's suitable for
  interest-based feeds, such as articles and videos, as well as filter out content
  that's not wanted or that might confuse readers. For example, Discover might not
  recommend job applications, petitions, forms, code repositories, or satirical
  content without any context. Discover makes use of
  <a href="https://developers.google.com/search/docs/crawling-indexing/safesearch">SafeSearch</a> but beyond that filters
  out content that might be seen as shocking or unexpected.</p>

<h2 id="traffic-changes">Why Discover traffic might change over time</h2>

<p>
  Traffic from Discover is less predictable or dependable when compared to keyword-driven
  search visits. Given its serendipitous nature, you should consider traffic from Discover as
  supplemental to your keyword-driven search traffic. Here are some reasons why Discover traffic
  may fluctuate:
</p>

<ul>
<li>
<b>Changing interests</b>: Discover is designed and always improving to show content
    aligned with what someone is interested in, which in part can be based on their search
    activity. If someone is no longer as interested in a particular topic—perhaps reflected
    by a decline in searching for it—their Discover feed might show other content they're
    more interested in. In turn, this may cause changes in traffic for publishers.
  </li>
<li>
<b>Content types</b>: Discover has and continues to adjust the types of content that might
    appear on the feed to better align with what people are looking for. Discover regularly
    shows content including but not limited to sports, health, entertainment, and lifestyle content
    from across the open web.
  </li>
<li>
<b>Updates to Google Search</b>: Periodically, we also make
    <a href="https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history">updates to Search</a>
    designed to better provide people with links to helpful content. Because Discover is an
    extension of Search, updates can sometimes produce traffic changes. If you notice changes to
    your website's performance after an update, it may be useful to review our documentation on
    <a href="https://developers.google.com/search/docs/appearance/core-updates">Google Search's core updates and your website</a>.
    <aside>
      However, it may be that there's nothing you need to do after an update. Our
      ongoing work to improve Discover's user experience means sites may see changes in their
      traffic that are unrelated to the quality or publishing frequency of their content.
    </aside>
</li>
</ul>

<h2 id="monitor-your-performance-on-discover">Monitor your performance on Discover</h2>

<p>
  If you have content on Discover, you can monitor your performance using the
  <a href="https://support.google.com/webmasters/answer/9216516">Performance
  report for Discover</a>. This report shows impressions, clicks, and CTR for any of your
  content that has appeared on Discover in the last 16 months, as long as your data reaches
  a minimum threshold of impressions. The Discover performance report
  <a href="https://developers.google.com/search/blog/2021/02/search-console-performance-discover-chrome">includes traffic from Chrome</a>,
  and fully tracks a site's Discover traffic across all surfaces where users
  interact with Discover.
</p>

<devsite-hats-survey></devsite-hats-survey>
