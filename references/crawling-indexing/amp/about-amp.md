---
source: "https://developers.google.com/search/docs/crawling-indexing/amp/about-amp"
title: "Understand how AMP works in search results"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Understand how AMP works in search results

> Source: https://developers.google.com/search/docs/crawling-indexing/amp/about-amp
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>Google Search indexes <a href="https://developers.google.com/amp">AMP</a>
      pages to provide a fast, reliable web experience. When an AMP page is available, it can be
      featured on mobile search as part of rich results and carousels. While AMP itself isn't a
      ranking factor,
      <a href="https://developers.google.com/search/blog/2018/01/using-page-speed-in-mobile-search">speed is a ranking factor</a>
      for Google Search. Google Search applies the same standard to all
      pages, regardless of the technology used to build the page. For more information on the
      benefits of using AMP, see the
      <a href="https://amp.dev/success-stories/">AMP Project success stories</a>.</p>

<p>When users select an AMP page, Google Search retrieves the page from the
      <a href="https://developers.google.com/amp/cache">Google AMP Cache</a>, enabling a variety of load optimizations that often
      make these pages appear instantly, such as prerendering. Currently, AMP pages on desktop aren't
      served from the Google AMP Cache/AMP Viewer.
      <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">Canonical</a> AMP Pages behave
      like standard results.</p>

<h2 id="initial-display">Initial display in Search results</h2>

<p>
      AMP pages can appear in Google Search as a <a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery">rich result</a>,
      just like other pages on the web. To help Google better understand your page, you can add
      <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">structured data</a> to your page. It's
      important to note that Google doesn't guarantee that adding
      structured data will enable a rich result in Search results. For more information, refer to the
      <a href="https://developers.google.com/search/docs/guides/sd-policies">Structured Data General Guidelines</a>.</p>

<p>If you have duplicate pages for the same content, place the same structured
      data on all page duplicates, not just on the canonical page. For more information on placement,
      see the <a href="https://developers.google.com/search/docs/guides/sd-policies#location">Structured Data General
      Guidelines</a>.</p>

<p>
      AMP pages can also appear as Web Stories. Learn more about how to
      <a href="https://developers.google.com/search/docs/appearance/enable-web-stories">enable Web Stories on Google Search</a>.
    </p>

<h2 id="after-click">After users click AMP content</h2>

<p>
      When users click your AMP content in Google Search, AMP content may be shown in one of two ways:
    </p>

<ul>
<li><b><a href="https://developers.google.com#about-google-amp-viewer">Google AMP Viewer</a></b>: At the top of the Google AMP
        Viewer, the domain of your content is displayed so that users understand who published
        it.</li>
<li><b><a href="https://developers.google.com#about-signed-exchange">Signed exchange</a></b>: A technology that allows the browser to treat a document
        as belonging to your
        <a href="https://en.wikipedia.org/wiki/Same-origin_policy">Origin</a>.
      </li>
</ul>

<img alt="An illustration that compares how AMP content can be displayed. The first image shows AMP content displayed in the Google AMP Viewer. The callouts point out the Google AMP Viewer URL and the Original AMP Source bar. The second image shows navigation using signed exchange. The callouts point out the website's URL and more space for the website." src="https://developers.google.com/static/search/docs/images/amp07-signed-exchange.png"/>

<h3 id="about-google-amp-viewer">About the Google AMP Viewer</h3>

<p>The Google AMP Viewer is a hybrid environment where you can collect data about the user in
      browsers that support the Google AMP Viewer. The Google AMP Viewer may render when our systems
      determine it can provide a helpful user experience, especially in situations where swiping
      through content is expected. Data collection by Google is governed by Google's
      <a href="https://www.google.com/policies/privacy/">privacy policy</a>. As an AMP page publisher
      whose content is displayed in the Google AMP Viewer, your data collection is governed by your
      privacy policy. Because you choose the behaviors and vendor integrations in your AMP page, you
      are responsible for fulfilling the compliance obligations that result from those choices.</p>

<h3 id="about-signed-exchange">About signed exchange</h3>

<p>
      A signed exchange allows you to use first party cookies to customize content and measure
      analytics. Your page appears under your URL instead of the <code>google.com/amp</code> URL.
      Google Search prioritizes linking to content as signed exchange over using the Google AMP
      Viewer in browsers that support signed exchange. To provide users with results in this format,
      you must publish AMP content as a signed exchange in addition to the regular AMP HTML format.
      Currently, signed exchange is only supported in Google Search for rich results and basic
      results, not carousels. To learn more about setting up signed exchange for AMP pages, visit
      <a href="https://amp.dev/documentation/guides-and-tutorials/optimize-and-measure/signed-exchange">Serve AMP using Signed Exchanges</a>.
    </p>

<devsite-hats-survey></devsite-hats-survey>
