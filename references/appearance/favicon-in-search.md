---
source: "https://developers.google.com/search/docs/appearance/favicon-in-search"
title: "Define a favicon to show in search results"
last_updated: "2026-02-04 UTC"
fetched_at: "2026-06-19"
---

# Define a favicon to show in search results

> Source: https://developers.google.com/search/docs/appearance/favicon-in-search
> Last updated: 2026-02-04 UTC
> Fetched: 2026-06-19

<p>
  If your site has a
  <a href="https://www.google.com/search?q=what+is+a+favicon">favicon</a>, it
  can be included in Google Search results for your site.
</p>

<aside>
  This documentation is for organic search results. For logos on Google Ads results,
  visit the <a href="https://support.google.com/adspolicy/answer/12499303#business_logo">business logo specifications</a>.
</aside>

<h2 id="implementation">Implementation</h2>

<p>Here's how to make your site eligible for a favicon in Google Search results:</p>

<ol>
<li>Create a favicon that follows the <a href="https://developers.google.com#guidelines">guidelines</a>.</li>
<li>Add a <code>&lt;link&gt;</code> tag to the header of your <a href="https://developers.google.com#guidelines">home page</a>
    with the following syntax:
<devsite-code><pre>&lt;link rel="icon" href="/path/to/favicon.ico"&gt;</pre></devsite-code>
<p>
      To extract the favicon information, Google relies on the following attributes of the
      <code>link</code> element:
    </p>
<table>
<tr>
<th>Attributes</th>
</tr>
<tr>
<td>
<code>rel</code>
</td>
<td>
<p>
            Google supports the following <code>rel</code> attribute values for specifying a favicon; use
            whichever one fits your use case:
          </p>
<table>
<tr>
<td>
<code>icon</code>
</td>
<td>
<p>
                  The icon that represents your site, as defined in the <a href="https://html.spec.whatwg.org/#rel-icon">HTML standard</a>.
                </p>
<aside>For historical reasons, we also support <code>shortcut icon</code>,
                    which is an earlier, alternative version of <code>icon</code>.
                  </aside>
</td>
</tr>
<tr>
<td>
<code>apple-touch-icon</code>
</td>
<td>
<p>An iOS-friendly icon that represents your site, per <a href="https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html">Apple's developer documentation</a>.</p>
</td>
</tr>
<tr>
<td>
<code>apple-touch-icon-precomposed</code>
</td>
<td>
<p>An alternative icon for earlier versions of iOS, per <a href="https://developer.apple.com/library/archive/documentation/AppleApplications/Reference/SafariWebContent/ConfiguringWebApplications/ConfiguringWebApplications.html">Apple's developer documentation</a>.</p>
</td>
</tr>
</table>
</td>
</tr>
<tr>
<td>
<code>href</code>
</td>
<td>
<p>
            The URL of the favicon. The URL can be a relative path (<code>/smile.ico</code>) or
            absolute path (<code>https://example.com/smile.ico</code>). The URL doesn't need to be
            hosted on your site (for example, your favicon could be hosted on a content delivery
            network (CDN)).
          </p>
</td>
</tr>
</table>
</li>
<li>
    Allow time for Google to recrawl and process the new information on your home page. Remember
    that crawling can take anywhere from several days to several weeks, depending on how
    often our systems determine content needs to be refreshed. You can
    <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">request indexing</a> of your
    site's home page by using the URL Inspection tool.
  </li>
</ol>

<h2 id="guidelines">Guidelines</h2>

<p>
  You must follow these guidelines to be eligible for a favicon in Google Search results.
</p>

<aside>
  A favicon isn't guaranteed to appear in Google Search results, even if all guidelines are met.
</aside>

<ul>
<li>
    Google Search only supports one favicon per site, where a <i>site</i> is defined by the
    hostname. For example, <code>https://www.example.com/</code> and
    <code>https://code.example.com/</code> are two different hostnames, and therefore can have two
    different favicons. However, <code>https://www.example.com/sub-site</code> is a subdirectory of
    a site, and you can only set one favicon for <code>https://www.example.com/</code>, which
    applies to the site and its subdirectories.
    <br/>
<b>Supported</b>: <code>https://example.com</code> (this is a domain-level home page)
    <br/>
<b>Supported</b>: <code>https://news.example.com</code> (this is a subdomain-level home page)
    <br/>
<b>Not supported</b>: <code>https://example.com/news</code> (this is a subdirectory-level home page)
  </li>
<li>
    Googlebot-Image must be able to crawl the favicon file and Googlebot must be able to crawl the
    home page; they cannot be
    <a href="https://developers.google.com/search/docs/crawling-indexing/control-what-you-share">blocked</a>
    for crawling.
  </li>
<li>
    To help people quickly identify your site when they scan through search results, make sure your
    favicon is visually representative of your website's brand.
  </li>
<li>
    Your favicon must be a square (1:1 aspect ratio) that's at least 8x8px. While the minimum size
    requirement is 8x8px, we recommend using a favicon that's larger than 48x48px so that it looks
    good on various surfaces. Any
    <a href="https://en.wikipedia.org/wiki/Favicon#Image_file_format_support">valid favicon format</a>
    is supported.
  </li>
<li>The favicon URL must be stable (don't change the URL frequently).</li>
<li>
    Google won't show any favicon that it deems inappropriate, including pornography or hate
    symbols (for example, swastikas). If this type of imagery is discovered within a favicon,
    Google replaces it with a default icon.</li>
</ul>

<h2 id="feedback">Submit feedback about favicons in search results</h2>

<p>
  If you have feedback about Google's handling of favicons in search results,
  <a href="https://forms.gle/KVBeuGWTg1yTwy7p9">fill out our favicon feedback form</a>.
  Note that feedback submitted here is designed to help our teams to improve the systems in Google
  Search overall and doesn't guarantee it will be acted upon individually.
</p>

<devsite-hats-survey></devsite-hats-survey>
