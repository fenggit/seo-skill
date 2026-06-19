---
source: "https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing"
title: "Mobile site and mobile-first indexing best practices"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Mobile site and mobile-first indexing best practices

> Source: https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Google uses the mobile version of a site's content, crawled with the
  <a href="https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers">smartphone agent</a>,
  for indexing and ranking. This is called <b>mobile-first indexing</b>.
</p>

<p>
  While it's not required to have a mobile version of your pages to have your content included
  in Google's Search results, it is very strongly recommended. These best practices apply to
  mobile sites in general, and by definition to mobile-first indexing.
</p>

<p>
  To make sure that your users have the best experience, follow the best practices detailed in
  this guide.
</p>

<h2 id="mobile-site">Create a mobile-friendly site</h2>

<p>
  If you haven't already, create a mobile-friendly website so your users visiting your site
  through a mobile phone can have a stellar experience. There are three configurations you can
  choose from to create a mobile-friendly site:
</p>

<ul>
<li>
<a href="https://web.dev/learn/design"><b>Responsive design:</b></a>
    Serves the same HTML code on the same URL regardless of the users' device (for example,
    desktop, tablet, mobile, non-visual browser), but can display the content differently based
    on the screen size. <strong>Google recommends Responsive Web Design because it's the easiest
    design pattern to implement and maintain.</strong>
</li>
<li>
<b>Dynamic serving:</b> Uses the same URL regardless of device. This
    configuration relies on
    <a href="https://en.wikipedia.org/wiki/Browser_sniffing"><code>user-agent</code> sniffing</a>
    and the
    <a href="https://developer.mozilla.org/docs/Web/HTTP/Headers/Vary"><code>Vary: user-agent</code> HTTP response header</a>
    to serve a different version of the HTML to different devices.
  </li>
<li>
<b>Separate URLs:</b> Serves different HTML to each device, and on separate URLs.
    Like dynamic serving, this configuration relies on the <code>user-agent</code> and
    <code>Vary</code> HTTP headers to redirect users to the device-appropriate version of the
    site.
  </li>
</ul>

<p>
  The contents of this guide only apply to dynamic serving and separate URL configurations. In
  case of responsive design, the content and the metadata are the same on the mobile and desktop
  version of the pages.
</p>

<aside>
<b>If you use a CMS, such as Wix or Blogger</b>, you might need to find a new mobile-friendly
  theme for your site if you can't modify your existing theme. Try searching for the name of
  your CMS and "mobile friendly", for example, "wix mobile friendly".
</aside>

<h2 id="googlebot-can-see-content">Make sure that Google can access and render your content</h2>

<p>Make sure that Google can access and render your mobile page content and resources.</p>

<ul>
<li>
<b>Use the same robots <code>meta</code> tags on the mobile and desktop site.</b>
    If you use a different robots <code>meta</code> tag on the mobile site (especially the
    <code>noindex</code> or <code>nofollow</code> tags), Google may fail to crawl and index your
    page when your site is enabled for mobile-first indexing.
  </li>
<li>
<b>Don't lazy-load primary content upon user interaction.</b> Google won't load
    content that requires user interactions (for example, swiping, clicking, or typing) to load.
    <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading">Make sure that Google can see lazy-loaded content</a>.
  </li>
<li>
<b>Let Google crawl your resources.</b> Some resources have different URLs on the
    mobile site from those on the desktop site. If you want Google to crawl your URLs, make sure
    that you're not blocking the URL with the
    <a href="https://developers.google.com/search/docs/crawling-indexing/robots/robots_txt#disallow"><code>disallow</code> rule</a>.
  </li>
</ul>

<h2 id="content-is-same">Make sure that content is the same on desktop and mobile</h2>

<p>
  Even with the equivalent content, differences in DOM or layout between desktop and mobile page
  can result in Google understanding the content differently. However having the same content on
  the desktop and mobile version ensures that the two versions can rank for the same keywords.
</p>

<ul>
<li>
<b>
      Make sure that your mobile site contains the same content as your desktop site.
    </b>
    If your mobile site has less content than your desktop site, consider updating your mobile
    site so that its primary content is equivalent to your desktop site. You can have a
    different design on mobile to maximize user experience (for example, moving content into
    accordions or tabs); just make sure that the content is equivalent to the desktop site,
    since indexing on your site comes from the mobile site.
    <aside>
      If it's your intention that the mobile page should have less content than the desktop
      page, you can expect some traffic loss when your site is enabled mobile-first indexing,
      since Google can't get as much information from your page as before. Instead of removing
      content, consider moving content into accordions or tabs to save space.
    </aside>
</li>
<li>
<b>
      Use the same clear and meaningful headings</b> on the mobile site as you do on the
      desktop site.
    
</li>
</ul>

<h2 id="structured-data">Check your structured data</h2>

<p>
  If you have structured data on your site, make sure that it's present on both versions of your
  site. Here are some specific things to check:
</p>

<ul>
<li>
<b>Make sure that your mobile and desktop sites have the same structured data.</b>
    If you have to prioritize which types you add to your mobile site, start with
    <a href="https://developers.google.com/search/docs/appearance/structured-data/breadcrumb"><code>Breadcrumb</code></a>,
    <a href="https://developers.google.com/search/docs/appearance/structured-data/product"><code>Product</code></a>, and
    <a href="https://developers.google.com/search/docs/appearance/structured-data/video"><code>VideoObject</code></a>
    structured data.
  </li>
<li>
<b>Use correct URLs in structured data.</b> Make sure that URLs in the structured
    data on the mobile versions are updated to the mobile URLs.
  </li>
<li>
<b>If you use Data Highlighter, train it on your mobile site.</b> If you use
    <a href="https://support.google.com/webmasters/answer/2692911">Data Highlighter</a>
    to provide structured data, regularly check the
    <a href="https://www.google.com/webmasters/tools/data-highlighter">Data Highlighter dashboard</a>
    for extraction errors.
  </li>
</ul>

<h2 id="metadata">Put the same metadata on both versions of your site</h2>

<p>
  Make sure that the
  <a href="https://developers.google.com/search/docs/appearance/title-link#page-titles"><code>title</code> element</a> and
  the
  <a href="https://developers.google.com/search/docs/appearance/snippet#meta-descriptions">meta description</a> are
  equivalent across both versions of your site.
</p>

<h2 id="ads">Check the placement of your ads</h2>

<p>
  Don't let ads harm your mobile page ranking. Follow the
  <a href="https://www.betterads.org/standards/">Better Ads Standard</a>
  when displaying ads on mobile devices. For example, ads at the top of the page can take up too
  much room on a mobile device, which is a bad user experience
</p>

<h2 id="check-visual-content">Check visual content</h2>

<h3 id="check-images">Check your images</h3>

<p>
  Make sure that the images on your mobile site follow the
  <a href="https://developers.google.com/search/docs/appearance/google-images">image best practices</a>. In particular, we
  recommend that you:
</p>

<ul>
<li>
<b>
      Provide
      <a href="https://developers.google.com/search/docs/appearance/google-images#good-quality-photos">high quality images</a>.
    </b> Don't use images that are too small or have a low resolution on the mobile site.
  </li>
<li>
<b>
      Use a
      <a href="https://developers.google.com/search/docs/appearance/google-images#supported-image-formats">supported format for images</a>.
    </b> Don't use unsupported formats or tags. For example, Google supports SVG format
    images, but our systems can't index a .jpg image in the <code>&lt;image&gt;</code> tag
    inside an inline SVG.
  </li>
<li>
<b>Don't use URLs that change every time the page loads for images.</b> Google
    won't be able to process and index your resources properly if you use constantly-changing
    URLs for them.
  </li>
<li>
<b>
      Make sure that the mobile site has the same alt text for images as the desktop site.
    </b> Use
    <a href="https://developers.google.com/search/docs/appearance/google-images#descriptive-alt-text">descriptive alt text</a>
    for images on your mobile site as you do on your desktop site.
  </li>
<li>
<b>
      Make sure that the mobile page content quality is as good as the desktop page.
    </b> Use the same
    <a href="https://developers.google.com/search/docs/appearance/google-images#descriptive-titles-captions-filenames">titles, captions, filenames, and text</a>
    relevant to the images on the mobile site as you do for the desktop site.
  </li>
</ul>

<aside>
<b>If your site is using different image URLs for the desktop and mobile site, you may
    see a temporary image traffic loss while your site transitions to mobile-first indexing.
  </b> This is because the image URLs on the mobile site are new to Google indexing, and
  it will take some time for the new image URLs to gain enough historical search results to get
  a better ranking. To avoid a temporary image traffic loss, use the same image URLs across both
  versions of your site. If you don't mind a temporary image traffic loss, you don't need to
  take any action.
</aside>

<h3 id="check-videos">Check your videos</h3>

<p>
  Make sure that the videos on your mobile site follow the
  <a href="https://developers.google.com/search/docs/appearance/video">video best practices</a>. In particular, we
  recommend that you:
</p>

<ul>
<li>
<b>Don't use URLs that change every time the page loads for your videos.</b>
    Google won't be able to process and index your resources properly if you use constantly
    changing URLs for them.
  </li>
<li>
<b>
      Use a <a href="https://developers.google.com/search/docs/appearance/video#file-types">supported format</a>
</b> for your videos and put videos in supported tags. Videos are identified in the
    page by the presence of an HTML tag, for example: <code>&lt;video&gt;</code>,
    <code>&lt;embed&gt;</code>, or <code>&lt;object&gt;</code>.
  </li>
<li>
<b>Use the same video structured data</b> on both your mobile site and desktop
    site. For more information, <a href="https://developers.google.com#structured-data">check your structured data</a>.
  </li>
<li>
<b>
      Place the video in an easy to find position on the page when viewed on a mobile device.
    </b> For example, it might harm the video's ranking if users need to scroll down too
    much to find the video on mobile page.
  </li>
</ul>

<h2 id="additional-best-practices">Additional best practices for separate URLs</h2>

<p>
  If your site has separate URLs for the desktop and mobile versions of a page (also known as
  m-dot), we recommend the following additional best practices:
</p>

<ul>
<li>
<b>
      Make sure that the error page status is the same on both the desktop and mobile sites.
    </b> If a page on your desktop site serves normal contents and your mobile site's
    version of that page serves an error page, this page will be missing from the index.
  </li>
<li>
<b>Make sure that your mobile version doesn't have URL fragments.</b> The fragment
    part of the URL is the end of the URL that starts with <code>#</code>. Most of the time,
    URL fragments are not indexable, these pages will be missing from the index after your
    domain is enabled for mobile-first indexing.
  </li>
<li>
<b>
      Ensure that the desktop versions that serve different contents have equivalent mobile
      versions.
    </b> If different URLs redirect to the same URL (for example, to the home page on mobile
    devices) after your domain is enabled for mobile-first indexing, all these pages will be
    missing from the index.
  </li>
<li>
<b>
      Verify both versions of your site in
      <a href="https://search.google.com/search-console">Search Console</a>
</b> to make sure that you have access to data and messages for both versions. Your
    site may experience a data shift when Google switches to mobile-first indexing for your
    site.
  </li>
<li>
<p>
<b>Check <code>hreflang</code> links on separate URLs.</b> When you use
       <code>rel=hreflang</code>
<a href="https://developers.google.com/search/docs/specialty/international/localized-versions"><code>link</code> elements</a>
      for
      <a href="https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites">internationalization</a>,
      link between mobile and desktop URLs separately. Your mobile URLs' <code>hreflang</code>
      must point to mobile URLs, and similarly desktop URL <code>hreflang</code> must point to
      desktop URLs.
    </p>
<p>
      Here's an example of <code>hreflang</code> for the home page of a site with separate URLs
      for mobile and desktop.
    </p>
<div>
<section>
<h3 id="mobile">Mobile</h3>
<p>In this example, the mobile site URL is <code>https://m.example.com/</code>.</p>
<devsite-code><pre>&lt;link rel="canonical" href="https://example.com/"&gt;
&lt;link rel="alternate" hreflang="es" href="https://m.example.com/es/"&gt;
&lt;link rel="alternate" hreflang="fr" href="https://m.example.com/fr/"&gt;
&lt;link rel="alternate" hreflang="de" href="https://m.example.com/de/"&gt;
&lt;link rel="alternate" hreflang="th" href="https://m.example.com/th/"&gt;</pre></devsite-code>
</section>
<section>
<h3 id="desktop">Desktop</h3>
<p>In this example, the desktop site URL is <code>https://example.com/</code>.</p>
<devsite-code><pre>&lt;link rel="canonical" href="https://example.com/"&gt;
&lt;link rel="alternate" media="only screen and (max-width: 640px)" href="https://m.example.com/"&gt;
&lt;link rel="alternate" hreflang="es" href="https://example.com/es/"&gt;
&lt;link rel="alternate" hreflang="fr" href="https://example.com/fr/"&gt;
&lt;link rel="alternate" hreflang="de" href="https://example.com/de/"&gt;
&lt;link rel="alternate" hreflang="th" href="https://example.com/th/"&gt;</pre></devsite-code>
</section>
</div>
</li>
<li>
<b>Ensure that your mobile site has enough capacity</b> to handle a potential
    increase in
    <a href="https://support.google.com/webmasters/answer/35253">crawl rate</a>
    on the mobile version of your site.
  </li>
<li>
<b>
      Verify that your
      <a href="https://developers.google.com/search/docs/crawling-indexing/robots/intro">robots.txt rules</a>
</b> work as you intend for both versions of your site. The robots.txt file lets you
    specify which parts of a website may be crawled or not. In most cases, use the same
    robots.txt rules for both mobile and desktop versions of your site.
  </li>
<li>
<p>
<b>
        Use the correct <code>rel=canonical</code> and <code>rel=alternate</code>
<code>link</code> elements
      </b> between your mobile and desktop versions. The desktop URL is always the canonical,
       and the mobile version is the alternate of that URL.
    </p>
<p>
      Here's an example of <code>rel=canonical</code> and <code>rel=alternate</code> for a
      separate URLs site setup.
    </p>
<div>
<section>
<h3 id="mobile_1">Mobile</h3>
<p>
          In this example, the mobile site URL is <code>https://m.example.com/</code> and
          includes a <code>link</code> element that points to the desktop URL as
          the canonical URL.</p>
<devsite-code><pre>&lt;link rel="canonical" href="https://example.com/"&gt;</pre></devsite-code>
</section>
<section>
<h3 id="desktop_1">Desktop</h3>
<p>
          In this example, the desktop site URL is <code>https://example.com/</code> and
          includes a <code>link</code> element that points to itself as the canonical URL,
          followed by another <code>link</code> element that points to the mobile version as the
          alternate version of this URL.</p>
<devsite-code><pre>&lt;link rel="canonical" href="https://example.com/"&gt;
&lt;link rel="alternate" media="only screen and (max-width: 640px)" href="https://m.example.com/"&gt;</pre></devsite-code>
</section>
</div>
</li>
</ul>

<h2 id="troubleshooting">Troubleshooting</h2>

<p>
  Here's a list of the most common errors that can stop sites from being enabled for
  mobile-first indexing or could cause a drop in ranking after a site is enabled for
  mobile-first indexing. If your site isn't enabled for mobile-first indexing yet, you've seen a
  drop in ranking after your site is enabled for mobile-first indexing, or you've received a
  message in Search Console, check the following list of common errors and resolve possible
  errors you may have:
</p>

<table>
<tr><th>Errors</th></tr>
<tr>
<td><h3 id="missing-structured-data">Missing structured data</h3></td>
<td>

<b>What caused the issue</b>: The mobile page doesn't have all the structured
      data markup that the desktop page has.
      <p>
 <b>Fix the issue</b>
</p>
<ol>
<li>
          Verify that the structured data is present on both versions of your site (desktop and
          mobile).
        </li>
<li>Make sure that your mobile and desktop sites have the same structured data.</li>
<li>
          Use correct URLs in structured data. Make sure that URLs in the structured data on the
          mobile versions are updated to the correct URLs.
        </li>
<li>
          Check extraction errors for your structured data. If you use
          <a href="https://support.google.com/webmasters/answer/2692911">Data Highlighter</a>
          to provide structured data, regularly check the
          <a href="https://www.google.com/webmasters/tools/data-highlighter">Data Highlighter dashboard</a>
          for extraction errors.
        </li>
<li>
          Use the
          <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>
          to check that the content is visible on the rendered page (the rendered page is how
          Google sees your page).
        </li>
</ol>
</td>
</tr>
<tr>
<td>
<h3 id="noindex-tag-on-pages"><code>noindex</code> tag on pages</h3>
</td>
<td>

<b>What caused the issue</b>: A mobile page is blocked from indexing by a
      <code>noindex</code> tag.
      <p>
 <b>Fix the issue</b>:
        Use the same robots <code>meta</code> tags on the mobile site and the desktop site. Don't use the
        <code>noindex</code> tag on the mobile page (otherwise, Google won't index your page
        when your site is enabled for mobile-first indexing).
      </p>
</td>
</tr>
<tr>
<td>
<h3 id="missing-image">Missing image</h3>
</td>
<td>

<b>What caused the issue</b>: The mobile page doesn't have all the important
      images that the desktop page has.
      <p>
 <b>Fix the issue</b>
</p>
<ol>
<li>
          Make sure that your mobile site contains the same content as your desktop site. If
          your mobile site has less content than your desktop site, consider updating your
          mobile site so that its primary content is equivalent with your desktop site. Only the
          content shown on the mobile site is used for indexing.
        </li>
<li>
          Use the same robots <code>meta</code> tags on the mobile site and the desktop site. Don't use the
          <code>nofollow</code> tag on the mobile page (otherwise, Google won't crawl and index
          the images on your page when your site is enabled for mobile-first indexing).
        </li>
<li>
          Use a
          <a href="https://developers.google.com/search/docs/appearance/google-images#supported-image-formats">supported format and tag for images</a>.
          For example, Google supports SVG format images, but our systems can't index a .jpg
          image in the <code>&lt;image&gt;</code> tag inside an inline SVG.
        </li>
<li>
          Don't lazy-load primary content upon user interaction. Google won't load content that
          requires user interactions (for example, swiping, clicking, or typing) to load.
          <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading">Make sure that Google can see lazy-loaded content</a>.
        </li>
</ol>
</td>
</tr>
<tr>
<td>
<h3 id="blocked-image">Blocked image</h3>
</td>
<td>

<b>What caused the issue</b>: An important image on the mobile page is blocked
      by robots.txt.
      <p>
 <b>Fix the issue</b>:
        Let Google crawl your resources. Some images have different URLs on the mobile site from
        those on the desktop site. If you want Google to crawl your URLs, don't block the URL
        with the
        <a href="https://developers.google.com/search/doc/crawling-indexing/robots/robots_txt#disallow"><code>disallow</code> rule</a>.
      </p>
</td>
</tr>
<tr>
<td>
<h3 id="low-quality-image">Low quality image</h3>
</td>
<td>

<b>What caused the issue</b>: An important image on the mobile page is too small
      or low resolution.
      <p>
 <b>Fix the issue</b>:
        Provide <a href="https://developers.google.com/search/docs/appearance/google-images#good-quality-photos">high quality images</a>.
        Don't use images that are too small or have a low resolution on the mobile site.
    </p></td>
</tr>
<tr>
<td>
<h3 id="missing-alt-text">Missing alt text</h3>
</td>
<td>

<b>What caused the issue</b>: An important image on the mobile page is missing
      alt text.
      <p>
 <b>Fix the issue</b>:
        Use the same
        <a href="https://developers.google.com/search/docs/appearance/google-images#descriptive-alt-text">alt text</a> for
        images on your mobile site as you do on your desktop site.
    </p></td>
</tr>
<tr>
<td>
<h3 id="missing-page-title">Missing page title</h3>
</td>
<td>

<b>What caused the issue</b>: A mobile page is missing a title.
      <p>
 <b>Fix the issue</b>:
         Make sure that the <a href="https://developers.google.com/search/docs/appearance/title-link#page-titles">titles</a>
         and <a href="https://developers.google.com/search/docs/appearance/snippet#meta-descriptions">meta descriptions</a>
         are equivalent across both versions of your site.
      </p>
</td>
</tr>
<tr>
<td>
<h3 id="missing-meta-description">Missing meta description</h3>
</td>
<td>

<b>What caused the issue</b>: A mobile page is missing the meta description.
      <p>
 <b>Fix the issue</b>:
        Make sure that the <a href="https://developers.google.com/search/docs/appearance/title-link#page-titles">titles</a>
        and <a href="https://developers.google.com/search/docs/appearance/snippet#meta-descriptions">meta descriptions</a>
        are equivalent across both versions of your site.
      </p>
</td>
</tr>
<tr>
<td>
<h3 id="mobile-url-on-error-page">Mobile URL is an error page</h3>
</td>
<td>

<b>What caused the issue</b>: The mobile page is an error page.
      <p>
 <b>Fix the issue</b>:
        Make sure error page status is the same across desktop and mobile site. If a page on
        your desktop site serves normal contents and your mobile site's version of that page
        serves an error page, this page will be missing from the index.
    </p></td>
</tr>
<tr>
<td>
<h3 id="mobile-url-anchor-fragment">Mobile URL has anchor fragment</h3>
</td>
<td>

<b>What caused the issue</b>: The mobile URL includes an anchor fragment; Google
      can't index URLs that include fragments.
      <p>
 <b>Fix the issue</b>:
        Make sure your mobile version doesn't have URL fragments. Most of the time, fragment
        URLs are not indexable, and these pages will be missing from the index after your domain
        is enabled for mobile-first indexing.
      </p>
</td>
</tr>
<tr>
<td>
<h3 id="mobile-page-blocked-robots">Mobile page blocked by robots.txt</h3>
</td>
<td>

<b>What caused the issue</b>: The mobile page is blocked by a robots.txt rule.
      <p>
 <b>Fix the issue</b>:
        Verify that your robots.txt rules and robots <code>meta</code> tags work as you intended for
        both versions of your site. Use the same robots.txt rules for both mobile and
        desktop versions of your site.
      </p>
</td>
</tr>
<tr>
<td>
<h3 id="duplicate-mobile-page-target">Duplicate mobile page target</h3>
</td>
<td>

<b>What caused the issue</b>: Multiple desktop pages redirect to the same mobile
       page.
      <p>
 <b>Fix the issue</b>:
        Ensure desktop versions which serve different contents have equivalent mobile versions.
        If different URLs redirects to the same URL, on mobile devices, after your domain is
        enabled for mobile-first indexing, all these pages will be missing from the index.
      </p>
</td>
</tr>
<tr>
<td>
<h3 id="desktop-redirects-to-mobile">Desktop site redirects to the mobile home page</h3>
</td>
<td>

<b>What caused the issue</b>: Most or all pages on your desktop site redirect to
      the mobile site's home page.
      <p>
 <b>Fix the issue</b>:
        Ensure the desktop version has an equivalent mobile version. If different URLs redirect
        to the home page on mobile devices, all these pages will be missing from the index after
        your domain is migrated for mobile-first indexing.
      </p>
</td>
</tr>
<tr>
<td>
<h3 id="page-quality-issues">Page quality issues</h3>
</td>
<td>

<b>What caused the issue</b>: The mobile page has issues with ads, missing
      content, titles, or descriptive elements for images on the page.
      <p>
 <b>Fix the issue:</b>
</p>
<ol>
<li>
          Don't let ads harm your mobile page ranking. Follow the
          <a href="https://www.betterads.org/standards/">Better Ads Standard</a>
          when displaying ads on mobile devices.
        </li>
<li>
          Make sure your mobile site contains the same content as your desktop site. If your
          mobile site has less content than your desktop site, consider updating your mobile
          site so that its primary content is equivalent with your desktop site. Only the
          content shown on the mobile site is used for indexing.
        </li>
<li>
          Make sure you use the same clear and meaningful headings on the mobile site as you do
          on the desktop site.
        </li>
<li>
          Use the same
          <a href="https://developers.google.com/search/docs/appearance/google-images#descriptive-titles-captions-filenames">titles, captions, filenames, and text</a>
          relevant to the images on the mobile site you do for the desktop site.
        </li>
</ol>
</td>
</tr>
<tr>
<td>
<h3 id="video-issues">Video issues</h3>
</td>
<td>

<b>What caused the issue</b>: The mobile page has a video that is not in a
      supported format, is placed in a difficult to find location, is missing meta descriptions,
      or is very slow to load.
      <p>
 <b>Fix the issue:</b>
</p>
<ol>
<li>
          Use a <a href="https://developers.google.com/search/docs/appearance/video#file-types">supported format</a> for your
          videos and put them in supported tags. Videos are identified in the page by the
          presence of an HTML tag, for example: <code>&lt;video&gt;</code>,
          <code>&lt;embed&gt;</code>, or <code>&lt;object&gt;</code>.
        </li>
<li>
          Don't lazy-load primary content upon user interaction. Google won't load content that
          requires user interactions (for example, swiping, clicking or typing) to load.
          <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/lazy-loading">Make sure Google can see lazy-loaded content</a>.
        </li>
<li>
          Place the video in an easy to find location on your mobile site. For example, it might
          harm the video's ranking if users need to scroll down too much to find the video on
          mobile page.
        </li>
</ol>
</td>
</tr>
<tr>
<td>
<h3 id="hostload-issues">Hostload issues</h3>
</td>
<td>

<b>What caused the issue</b>: Some of the hosts don't have enough hostload.
      <p>
 <b>Fix the issue</b>:
        Ensure that your mobile site has enough capacity to handle a potential increase in
        <a href="https://support.google.com/webmasters/answer/35253">crawl rate</a>
        on the mobile version of your site.
      </p>
</td>
</tr>
</table>

<devsite-hats-survey></devsite-hats-survey>
