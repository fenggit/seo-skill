---
source: "https://developers.google.com/search/docs/appearance/translated-results"
title: "Translated results in Google Search"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Translated results in Google Search

> Source: https://developers.google.com/search/docs/appearance/translated-results
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
    Google Search strives to make information accessible and useful to all users. To help address
    content and perspective gaps when a user searches in their local language, sometimes Google may translate the
    title link and snippet of a search result for results that aren't in the language of the search
    query, when available. Translated results enable people to view results from other languages in
    their language, and can help publishers reach a larger audience.
  </p>

<img alt="How a translated result could look in Google Search" src="https://developers.google.com/static/search/docs/images/translated-result.png"/>

<img alt="How translated news results could look in Google Search" src="https://developers.google.com/static/search/docs/images/translated-news-results.png"/>

<h2 id="availability">Feature availability</h2>

<p>
    Currently, Google may translate results into the following languages: Arabic, Bengali, English,
    French, German, Gujarati, Hindi, Indonesian, Kannada, Korean, Malayalam, Marathi, Persian,
    Portuguese, Spanish, Tamil, Telugu, Thai, Turkish, Urdu, Vietnamese. It's available on mobile and desktop.
  </p>

<h2 id="how-it-works">How translated results work</h2>

<p>
    If the user clicks the translated title link, they're presented with a page that's been machine translated.
    Users also have an option to view the original search result, and access the entire page in the original language.
  </p>

<p>
    Google doesn't host any translated pages. Opening a page through a translated result is no
    different than opening the original search result through <a href="https://support.google.com/translate/answer/2534559">Google Translate</a>
    or using <a href="https://support.google.com/chrome/answer/173424">Chrome in-browser translation</a>.
    This means that Javascript on the page is usually supported, as well as embedded images and other
    page features.
  </p>

<aside>If you run an ad network, you may need to take additional action to ensure
    that your ad network displays correctly after a user clicks a translated result. Learn more
    about <a href="https://developers.google.com/search/docs/appearance/ad-network-and-translation">enabling your ad network to work with
    translation-related Google Search features</a>.</aside>

<h2 id="monitor-performance-in-search-console">
    Monitor performance in Search Console
  </h2>

<p>
    To monitor clicks and impressions for translated results, you can use the
    <a href="https://support.google.com/webmasters/answer/7576553#zippy=%2Csearch-appearance">Search Appearance filter</a>
    in the <a href="https://support.google.com/webmasters/answer/7576553">Performance report</a>.
  </p>

<h2 id="opting-in-or-out-of-translated-results">Opting in or out of translated results</h2>

<p>
    This feature is applicable across all pages and results based on the user's language. You don't
    need to do anything to opt in.
  </p>

<p>
    Translated results are like other translation-related features in Google Search. To opt out of
    all translation features in Google Search, use the
    <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#notranslate"><code>notranslate</code> rule</a>,
    which can be implemented as a <code>meta</code> tag or an HTTP header:
  </p>

<devsite-code><pre>&lt;!-- opt out of translation features on all search engines that support this rule --&gt;
&lt;meta name="robots" content="notranslate"&gt;</pre></devsite-code>

<devsite-code><pre>&lt;!-- opt out of translation features on Google --&gt;
&lt;meta name="googlebot" content="notranslate"&gt;</pre></devsite-code>

<p>Alternatively, you can specify the rule as an HTTP response header:</p>

<devsite-code><pre>HTTP/1.1 200 OK
Date: Tue, 25 May 2010 21:42:43 GMT
(...)
<strong>X-Robots-Tag: notranslate</strong>
(...)</pre></devsite-code>

<devsite-hats-survey></devsite-hats-survey>
