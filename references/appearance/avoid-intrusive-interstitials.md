---
source: "https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials"
title: "Avoid intrusive interstitials and dialogs"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Avoid intrusive interstitials and dialogs

> Source: https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<img alt="Example of an intrusive interstitial" src="https://developers.google.com/static/search/docs/images/interstitials.png"/>

<p>
  Intrusive
  <a href="https://en.wikipedia.org/wiki/Interstitial_webpage">interstitials</a>
  and dialogs are page elements that obstruct users' view of the content, usually for
  promotional purposes. Interstitials are overlays on the whole page and dialogs are overlays
  only on a part of the page, sometimes also obfuscating the underlying content.
</p>

<p>
  Websites often need to show dialogs for various reasons; however, interrupting users with
  intrusive interstitials may frustrate them and erode their trust in your website.
</p>

<p>
  Intrusive dialogs and interstitials make it hard for Google and other search engines to
  understand your content, which may lead to poor search performance. Equally, if users find
  your site hard to use, they are unlikely to want to visit those websites again, including
  through search engines.
</p>

<h2 id="create-unintrusive-dialogs">Create unintrusive dialogs</h2>

<p>
  Creating unintrusive dialogs means that users can access your content without being
  interrupted by a dialog. This applies to all kinds of promotional dialogs, including app
  install prompts. Following these best practices will help your users have a good experience on
  your site, in addition to helping Google Search understand the content and structure of your
  site.
</p>

<h3 id="use-banners-instead-of-interstitials">Use banners instead of interstitials</h3>

<img alt="Examples of banners that provide a better user experience" src="https://developers.google.com/static/search/docs/images/banners-examples.png"/>

<p>
  Instead of full page interstitials, use banners that take up only a small fraction of the
  screen to grab your users' attention. Banners ensure that users and search
  engines can get to the content as soon as they land on the page.
</p>

<p>
  These can be implemented in various ways. For example, for app install banners, you can use a
  browser-supported banner, such as
  <a href="https://developer.apple.com/library/ios/#documentation/AppleApplications/Reference/SafariWebContent/PromotingAppswithAppBanners/PromotingAppswithAppBanners.html">Smart App Banners</a>
  for Safari or
  <a href="https://developers.google.com/web/fundamentals/app-install-banners/native">in-app install experience</a>
  for Chrome. Another option is to create an HTML banner, similar to a typical small advertisement,
  that links to the correct app store for download. You can reuse these small containers for other
  kinds of notifications, such as newsletter sign-up prompts.
</p>

<h3 id="use-common-libraries">Use common libraries</h3>

<p>
  Many CMSes have plugins that create standard dialogs and interstitials for the most common use
  cases, such as newsletter sign-up prompts. For example, if you are using WordPress, search for
  "newsletter signup wordpress". Using such plugins can be helpful for Google, other search
  engines, and the internet in general, as the plugin developers can deploy improvements at
  scale.
</p>

<h3 id="avoid-common-mistakes">Avoid common mistakes</h3>

<p>
  Unless they're legally mandatory, avoid the following common mistakes when designing a dialog
  or interstitial to help Google Search crawl and understand your content:
</p>

<ul>
<li>Don't obscure the entire page with interstitials.</li>
<li>Don't redirect the user to a separate page for their consent or input.</li>
</ul>

<h2 id="mandatory-interstitials">Mandatory interstitials</h2>

<p>
  Certain sites are required to show an interstitial due to the kind of content they are
  publishing. For example, a casino site may need to show an age gate, which is a type of
  interstitial where the user must provide their age before accessing the content.
</p>

<p>
  Mandatory interstitials are exempted from the guidelines discussed in this document; however,
  if possible, we recommend that sites follow these best practices:
</p>

<ul>
<li>
    Ensure that the content is overlaid with the interstitial. This will ensure that Google can
    still at least index some of the content and potentially show it in search results.
  </li>
<li>
    Don't redirect the incoming HTTP requests to a different page for collecting consent or
    providing data. Redirecting all URLs to a single page will remove all but that one page from
    search results, as Googlebot can only fetch that page.
  </li>
</ul>

<p>
  For content behind a mandatory age gate for adult users, we recommend allowing Googlebot
  to crawl your content without triggering the age gate. You can do this by
  <a href="https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot">verifying Googlebot requests</a>
  and serving the content without age gate.
</p>

<devsite-hats-survey></devsite-hats-survey>
