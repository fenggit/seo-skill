---
source: "https://developers.google.com/search/docs/crawling-indexing/amp"
title: "AMP on Google Search guidelines"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# AMP on Google Search guidelines

> Source: https://developers.google.com/search/docs/crawling-indexing/amp
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>All of our <a href="https://support.google.com/webmasters/answer/40349">guidelines</a>
      for making a site Google-friendly also apply to AMP. This document covers additional
      guidelines that are specific to AMP on Google Search. To learn more about AMP on Google
      Search, read our <a href="https://developers.google.com/search/docs/crawling-indexing/amp/about-amp">developer guide</a>.</p>

<ul>
<li>Your AMP page must follow the <a href="https://www.ampproject.org/docs/reference/spec.html">AMP
        HTML specification</a>. If you're just getting started, learn how to
        <a href="https://www.ampproject.org/docs/get_started/create.html">create
          your first AMP HTML page</a>.</li>
<li>Users must be able to experience the same content and complete the same actions on AMP
        pages as on the corresponding canonical pages, where possible.</li>
<li>Your AMP URL scheme makes sense to the user.
        <aside>For instance, if your canonical page is <code>example.com/giraffes</code>,
          host the AMP somewhere like <code>amp.example.com/giraffes</code> or
          <code>example.com/amp/giraffes</code>, rather than at <code>test.com/giraffes</code>.
          This is because when users click a link to your AMP page from Google Search, the AMP URL
          is visible to the user in the browser (like any web page), and showing a URL that is
          completely unrelated to your main website can be confusing to users.</aside>
</li>
<li>
        Your AMP page must be <a href="https://search.google.com/test/amp">valid</a>
        so that your pages work as expected for users and can be included in AMP-related features.
        Pages with invalid AMP will not be eligible for some Search features.</li>
<li>
        If you add structured data to your page, make sure that you follow our
        <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">structured data policies</a>.</li>
</ul>

<h2 id="additional-amp-topics">Additional AMP topics</h2>

<p>The following topics describe how to work with AMP and how it works in Google Search.</p>

<table>
<tr>
<th>Topics</th>
</tr>
<tr>
<td><a href="https://developers.google.com/search/docs/crawling-indexing/amp/about-amp">Understand how AMP works in search results</a></td>
<td>Learn how AMP appears in Google Search results.</td>
</tr>
<tr>
<td><a href="https://developers.google.com/search/docs/crawling-indexing/amp/enhance-amp">Enhance AMP content for Google Search</a></td>
<td>Learn how to enhance and monitor your AMP pages.</td>
</tr>
<tr>
<td><a href="https://developers.google.com/search/docs/crawling-indexing/amp/validate-amp">Validate AMP content for Google Search</a></td>
<td>This article contains tips and pointers about how to validate AMP pages.</td>
</tr>
<tr>
<td><a href="https://developers.google.com/search/docs/crawling-indexing/amp/remove-amp">Remove your AMP pages from Google Search</a></td>
<td>Learn how to remove your AMP pages from Google Search.</td>
</tr>
</table>

<h2 id="faqs">FAQs</h2>

<h3 id="are-amp-pages-mobile-only">Are AMP pages mobile-only?</h3>

<p>No. Since AMP pages can be viewed on all device types,  build your AMP pages with
      <a href="https://www.ampproject.org/docs/guides/author-develop/responsive_amp">responsive
        design</a>.</p>

<h3 id="how-does-amp-look-on-desktop">How does AMP look on desktop?</h3>

<p>AMP pages display equally well on both mobile and desktop screens. If AMP supports all the
      functionality that you need, you might consider creating your pages as
      <a href="https://www.ampproject.org/docs/guides/deploy/discovery#what-if-i-only-have-one-page">standalone
        AMP pages</a> to support both desktop and mobile visitors for the same page. However, AMP
      on desktop doesn't get search-specific features in Google Search results.</p>

<devsite-hats-survey></devsite-hats-survey>
