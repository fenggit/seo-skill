---
source: "https://developers.google.com/search/docs/appearance/site-names"
title: "Provide a site name to Google Search"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Provide a site name to Google Search

> Source: https://developers.google.com/search/docs/appearance/site-names
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  When Google lists a page in search results, it shows the name of the site the page comes from.
  This is called the site name. Note that the site name is different from the per-page
  <a href="https://developers.google.com/search/docs/appearance/title-link">title links</a> (title links are specific to each
  web page, whereas the site name is for the entire site).
</p>

<h2 id="availability">Feature availability</h2>

<p>
  Site names are available in all languages where Google Search is available, on both mobile and
  desktop. Site names can appear for domain-level and subdomain-level sites (learn more in the
  <a href="https://developers.google.com#technical-guidelines">technical guidelines</a>).
</p>

<h2 id="how-site-names-in-google-search-are-created">How site names in Google Search are created</h2>

<p>
  Google's generation of site names on the Google Search results page is completely automated and
  takes into account content from a site's home page and references to it that appear on the web.
  The goal of the site name in Google Search is to best represent and describe the source of each result.
</p>

<p>
  To indicate your site name preference, add <a href="https://developers.google.com#website"><code>WebSite</code> structured data</a>
  to your home page. Our site name system will also consider content in <code>og:site_name</code>,
  <code>&lt;title&gt;</code>, heading elements, and other text on a home page. However, <code>WebSite</code>
  structured data is most important, if you want to specify a preference.
</p>

<p>
  While we can't manually change automatically selected site names, you can <a href="https://developers.google.com#alternative">indicate alternatives</a>
  for our automated system to consider if your primary preference isn't selected.
</p>

<h2 id="choosing-site-name">Choosing your site name</h2>

<ul>
<li><b>Choose a unique name</b> that accurately reflects the identity of your site and isn't
    misleading for users. The name you choose must follow <a href="https://support.google.com/websearch/answer/10622781">Search content policies</a>.</li>
<li><b>Use a concise, commonly-recognized name</b> for your site (for example, "Google" instead
    of "Google, Inc"). While there's no limit to how long a site name can be, long site names may
    be truncated on some devices. </li>
<li><b>Avoid using a generic name</b>. A generic name like "Best Dentists In Iowa" is unlikely
      to be selected by our system as a site name, unless that's an extremely well-recognized brand name.</li>
<li><b>Use your site name consistently across your home page</b>. Make sure whatever you use
    as the site name in structured data is consistent with how you refer to your site in
    <a href="https://developers.google.com#sources">other sources</a> on your home page that our system considers.</li>
<li><b>Provide an alternative name</b>. While our site name system tries to use your preferred
    site name, sometimes the name isn't available for use. For example, our system generally
    won't use the same site name for two different sites that are global in nature. In other
    cases, our system might determine that a site is more commonly recognized by an acronym than
    by a full name. Providing an alternative name using the <code>alternateName</code> property
    allows Google to consider other options if your preferred choice isn't selected.
  </li>
</ul>

<h2 id="add-structured-data">How to add a site name with structured data</h2>

<p>
  Structured data is a standardized format for providing information about a page and classifying
  the page content. If you're new to structured data, you can learn more about
  <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">how structured data works</a>.
</p>

<p>
  This section goes over the technical guidelines, required properties, and how to add and test site
  name structured data.
</p>

<aside><b>Using a CMS?</b> It may be easier to use a plugin that's integrated into your CMS.
  <br/>
<b>Using JavaScript?</b> Learn how to <a href="https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript">generate structured data with JavaScript</a>.
</aside>

<h3 id="guidelines">Follow the guidelines</h3>

<p>
  To help Google better understand your site name, make sure you follow the
  <a href="https://developers.google.com/search/docs/essentials">Search Essentials</a>, <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a>,
  guidelines for <a href="https://developers.google.com#choosing-site-name">choosing your site name</a>, and the following technical guidelines:
</p>

<h4 id="technical-guidelines">Technical guidelines</h4>

<ul>
<li><b>Only one name per site:</b> Currently, Google Search only supports one site name per site, where a <i>site</i> is defined
    by the domain or subdomain. Google Search does not support site names at the subdirectory level.
    Note that subdomain names starting with <code>www</code> or <code>m</code> are generally
    considered as being equivalent.
    <br/>
<b>Supported</b>: <code>https://example.com</code> (this is a domain-level home page)
    <br/>
<b>Supported</b>: <code>https://www.example.com</code> (this is also considered to be a domain-level home page)
    <br/>
<b>Supported</b>: <code>https://m.example.com</code> (this is also considered to be a domain-level home page)
    <br/>
 <b>Supported</b>: <code>https://news.example.com</code> (this is a subdomain-level home page)
    <br/>
<b>Not supported</b>: <code>https://example.com/news</code> (this is a subdirectory-level home page)
    <br/>
</li>
<li><b>Structured data must be on the home page of a site:</b> The <a href="https://developers.google.com#website"><code>WebSite</code> structured data</a> must be on the home page of
    the site. By home page, we mean the domain or subdomain level root URI. For example,
    <code>https://example.com</code> is the home page of the domain, while
    <code>https://example.com/de/index.html</code> isn't the home page.
    <aside><b>Note</b>: If there's no structured data on the subdomain's home page,
      then the domain-level site name may be used for the subdomain as a fallback.</aside>
</li>
<li><b>The home page must be crawlable by Google:</b> If we don't have access to the content on
    your home page because it is <a href="https://developers.google.com/search/docs/crawling-indexing/control-what-you-share">blocked</a>,
    we may not be able to generate a site name.</li>
<li><b>For sites with duplicate home pages:</b> If you have duplicate home pages for the same content (for example, HTTP and HTTPS versions
    of your home page, or www and non-www), make sure that you're using the same structured data
    on all page duplicates, not just on the canonical page.</li>
<li><b>If you already have <code>WebSite</code> structured data on your site</b>,
    make sure that you nest the site name properties in the same node. In other words, avoid
    creating an additional <code>WebSite</code> structured data block on your home page if you
    can help it.
  </li>
</ul>

<h3 id="website">Add required site name properties</h3>

<p>
  Add the required properties to the home page of your website, in either JSON-LD, RDFa, or
  microdata format. You don't need to include this markup on every page of your site; you only
  need to add this markup to the home page of your site.
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>name</code>
</td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The name of the website. Make sure the name meets the <a href="https://developers.google.com#choosing-site-name">guidelines for choosing your site name</a>.</p>
</td>
</tr>
<tr>
<td>
<code>url</code>
</td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>The URL of the home page of the site. Set this to the
        <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">canonical</a>
        home page of your site's domain or subdomain.
        For example, <code>https://example.com/</code> or <code>https://news.example.com/</code>.
      </p>
</td>
</tr>
</tbody>
</table>

<p>Here's an example of <code>WebSite</code> structured data that includes the required fields:</p>

<div>
<section>
<h4 id="json-ld">JSON-LD</h4>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Example: A Site about Examples&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context" : "https://schema.org",
      "@type" : "WebSite",
      "name" : "Example",
      "url" : "https://example.com/"
    }
  &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h4 id="microdata">Microdata</h4>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Example: A Site about Examples&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;div itemscope itemtype="https://schema.org/WebSite"&gt;
    &lt;link itemprop="url" href="https://example.com" /&gt;
    &lt;meta itemprop="name" content="Example"/&gt;
  &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;
          </pre></devsite-code>
</section>
</div>

<h3 id="alternative">Add an alternative site name</h3>

<p>If you want to provide an alternate version of your site name (for example, an acronym
or shorter name), you can do this by adding the <code>alternateName</code> property. This is optional.
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Recommended properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>alternateName</code>
</td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>
          The alternate name of the website (for example, if there's a commonly recognized
          acronym or shorter name for your site), if applicable. Make sure the name meets
          the <a href="https://developers.google.com#choosing-site-name">guidelines for choosing your site name</a>.
        </p>
<p>
          You can list more than one alternative name. Specify them in order of your
          preference, with the most important one listed first. For example:
        </p>
<devsite-code><pre>&lt;script type="application/ld+json"&gt;
  {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "Burnt Toast",
    <strong>"alternateName": ["BT", "B-T", "Burnt Toast Shop"],</strong>
    "url": "https://www.example.com/"
  }
&lt;/script&gt;</pre></devsite-code>
</td>
</tr>
</tbody>
</table>

<p>Here's an example of <code>WebSite</code> structured data that includes all required and recommended fields:</p>

<div>
<section>
<h4 id="json-ld_1">JSON-LD</h4>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Example: A Site about Examples&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context" : "https://schema.org",
      "@type" : "WebSite",
      "name" : "Example Company",
      "alternateName" : "EC",
      "url" : "https://example.com/"
    }
  &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
<section>
<h4 id="microdata_1">Microdata</h4>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Example: A Site about Examples&lt;/title&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;div itemscope itemtype="https://schema.org/WebSite"&gt;
  &lt;link itemprop="url" href="https://example.com" /&gt;
    &lt;meta itemprop="name" content="Example Company"/&gt;
    &lt;meta itemprop="alternateName" content="EC"/&gt;
  &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</section>
</div>

<h3 id="test">Test structured data</h3>

<ol>
<li>Validate your markup with a schema testing tool (for example, <a href="https://validator.schema.org/">Schema Markup Validator</a>) to make sure
    there are no syntax errors. Site names aren't supported in the Rich Results Test.</li>
<li>
    Use the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>
    to test how Google sees the page. Be sure that your home page is accessible to Google and not
    blocked by a robots.txt file, <code>noindex</code>, or login requirements.
  </li>
<li>If the page looks okay, you
    can <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">ask Google to recrawl your URL</a>.
    <aside>
      Allow time for re-crawling and re-indexing. Remember that it can take
      anywhere from a few days to a few weeks after publishing a page for Google to find and crawl
      it.
    </aside>
</li>
</ol>

<h2 id="troubleshooting">
  What to do if your preferred site name isn't selected
</h2>

<p>
  Our system generally tries to use a preferred site name from <code>WebSite</code> structured
  data, when indicated. However, if our system is less confident in a name you provided,
  it may sometimes generate site names using <a href="https://developers.google.com#sources">other sources</a> or show a domain
  or subdomain name.
</p>

<p>If your preferred site name is not selected by our automated system, try these steps:</p>

<ol>
<li>Verify the following:
    <ul>
<li>The site name that's in the <a href="https://developers.google.com#website"><code>WebSite</code> structured data</a>
        on your home page is the preferred name for your site.</li>
<li>Your <code>WebSite</code> structured data doesn't have
        <a href="https://support.google.com/webmasters/answer/13300873">structured data errors</a>.
        Use a schema testing tool (for example, <a href="https://validator.schema.org/">Schema Markup Validator</a>)
        to make sure that there are no syntax errors (the Rich Results Test doesn't
        support site names).</li>
<li>Your structured data <a href="https://developers.google.com#guidelines">follows our guidelines</a>.</li>
<li>Confirm that <a href="https://developers.google.com#sources">other sources</a> on your home page also use the
          preferred name for your site.</li>
<li>Confirm that you're not trying to set up a site name for a subdirectory. Site names
        aren't supported for subdirectories (for example, <code>https://example.com/news</code>
        is a subdirectory-level home page and cannot have its own site name). See our
        <a href="https://developers.google.com#technical-guidelines">technical guidance</a> for more information.
      </li>
</ul>
</li>
<li>Make sure your redirects are working as intended and that Googlebot can access the redirect
    target. Then <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">request a recrawl of that page</a>.
    If your page redirects to a page that's visible to Googlebot, the site name will reflect the redirect target.
  </li>
<li>If you have multiple versions of your site (for example, HTTP and HTTPS), make sure that
    you're using the same site name consistently.
  </li>
<li>If you've updated your site name structured data, allow time for Google to recrawl and
    process the new information. Remember that crawling can take anywhere from several days to
    several weeks, depending on how often our systems determine content needs to be refreshed.
    You can request a recrawl of a page by using the <a href="https://support.google.com/webmasters/answer/9012289#request_indexing">URL Inspection tool</a>.
    <aside><b>Not seeing your preferred site name for internal pages?</b> If your home
      page is already showing your preferred site name, remember to also allow time for Google to recrawl
      and process your internal pages.
    </aside>
</li>
</ol>

<p>If you've followed the guidance and your preferred site name still isn't selected, consider one of these options:</p>

<ol>
<li><b>First, try providing an alternative name using the <code>alternateName</code> property</b>.
      If our site name system isn't confident enough to use your preferred name, it strongly
    considers this option.
  </li>
<li><b>Provide your domain or subdomain name as a backup option.</b> To provide your domain
    or subdomain as a backup option, add your domain or subdomain name as your <a href="https://developers.google.com#alternative">alternative name</a>.
    Your domain or subdomain needs to be in all lowercase (for example, <code>example.com</code>
    not <code>Example.com</code>) for our system to detect this as a site name preference. Our
    system will strongly consider using it if your preferred name isn't selected. In this example,
    Burnt Toast is the most preferred option, followed by BT,
    and ending with the domain example.com as the final name preference:
    <devsite-code><pre>&lt;script type="application/ld+json"&gt;
  {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "Burnt Toast",
    <strong>"alternateName": ["BT", "B-T", "Burnt Toast Shop", "example.com"],</strong>
    "url": "https://www.example.com/"
  }
&lt;/script&gt;</pre></devsite-code>
</li>
<li><b>If that's still not working, then try providing your domain or subdomain name (in all
    lowercase) as your <a href="https://developers.google.com#preferred-name">preferred name</a>, as a last-resort workaround
    option.</b> If you provide your domain or subdomain name as your preferred name, our system
    will generally select that (but we recommend only doing this as a last resort). In this
    example, the only preference is the domain example.com:
    <devsite-code><pre>&lt;script type="application/ld+json"&gt;
  {
    "@context": "https://schema.org",
    "@type": "WebSite",
    <strong>"name": "example.com",</strong>
    "url": "https://www.example.com/"
  }
&lt;/script&gt;</pre></devsite-code>
</li>
</ol>

<p>If you tried the <a href="https://developers.google.com#troubleshooting">troubleshooting steps</a> and still find issues, post in the
  <a href="https://support.google.com/webmasters/thread/227739087">Google Search Central Help Community</a>.
  This will help us look for potential improvements to make in our system.
</p>

<devsite-hats-survey></devsite-hats-survey>
