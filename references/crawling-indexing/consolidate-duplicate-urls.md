---
source: "https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls"
title: "How to specify a canonical URL with rel=\"canonical\" and other methods"
last_updated: "2026-03-27 UTC"
fetched_at: "2026-06-19"
---

# How to specify a canonical URL with rel="canonical" and other methods

> Source: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
> Last updated: 2026-03-27 UTC
> Fetched: 2026-06-19

<p>
  To specify a <a href="https://developers.google.com/search/docs/crawling-indexing/canonicalization">canonical URL</a> for
  duplicate or very similar pages to Google Search, you can indicate your preference using a
  number of methods. These are, in order of how strongly they can influence canonicalization:
</p>

<ul>
<li>
<a href="https://developers.google.com#redirects-method"><b>Redirects</b></a>: A strong signal that the target
    of the redirect should become canonical.
  </li>
<li>
<a href="https://developers.google.com#rel-canonical-link-method"><b><code>rel="canonical"</code> <code>link</code> annotations</b></a>:
    A strong signal that the specified URL should become canonical.
  </li>
<li>
<a href="https://developers.google.com#sitemap-method"><b>Sitemap inclusion</b></a>: A weak signal that helps
    the URLs that are included in a sitemap become canonical.
  </li>
</ul>

<p>
  Keep in mind that these methods can stack and thus become more effective when combined.
  This means that when you use two or more of the methods, that will increase the chance
  of your preferred canonical URL appearing in search results.
</p>

<p>
  While we encourage you to use these methods, none of them are required; your
  site will likely do just fine without specifying a canonical preference. That's because
  if you don't specify a canonical URL,
  <a href="https://developers.google.com/search/docs/crawling-indexing/canonicalization#canonical-how">Google will identify which version of the URL is objectively the best version to show to users in Search</a>.
</p>

<aside>
<b>If you use a CMS, such as WordPress, Wix, or Blogger</b>, you might not be able to
  edit your HTML directly. Instead, your CMS might have a search engine settings page
  or some other mechanism to tell search engines about the canonical URL. Search for
  instructions about modifying the <code>&lt;head&gt;</code> of your page on your CMS
  (for example, search for "wordpress set the canonical element").
</aside>

<h2 id="reasons-to-specify-a-canonical-url">Reasons to specify a canonical URL</h2>

<p>
  While it's generally not critical to specify a canonical preference for your URLs, there
  are a number of reasons why you would want to explicitly tell Google about a canonical
  page in a set of duplicate or similar pages:
</p>

<ul>
<li>
<b>To specify which URL that you want people to see in search results.</b>
    You might prefer people to reach your green dress product page through
    <code>https://www.example.com/dresses/green/green-dress.html</code> rather than
    <code>https://example.com/dresses/cocktail?gclid=ABCD</code>.
  </li>
<li>
<b>To consolidate signals for similar or duplicate pages.</b> It helps
    search engines to be able to consolidate the signals they have for the individual
    URLs (such as links to them) into a single, preferred URL. This means that signals
    from other sites to <code>https://example.com/dresses/cocktail?gclid=ABCD</code> get
    consolidated with links to
    <code>https://www.example.com/dresses/green/green-dress.html</code> if the latter
    becomes canonical.
  </li>
<li>
<b>To simplify tracking metrics for a piece of content.</b> With a variety
    of URLs, it can be more challenging for you to get consolidated metrics for a
    specific piece of content.
  </li>
<li>
<b>To avoid spending crawling time on duplicate pages.</b> You may want
    Googlebot to get the most out of your site, so it's better for it to spend time
    crawling new (or updated) pages on your site, rather than crawling duplicate
    versions of the same content.
  </li>
</ul>

<h2 id="best-practices">Best practices</h2>

<p>For all canonicalization methods, follow these best practices:</p>

<ul>
<li>
<b>Don't</b> use the robots.txt file for canonicalization purposes. Google may still index URLs
    that are disallowed in robots.txt without their content.
  </li>
<li>
<b>Don't</b> use the URL removal tool for canonicalization. It hides
    <em>all</em> versions of a URL from Search.
  </li>
<li>
<b>Don't</b> specify different URLs as canonical for the same page using
    different canonicalization techniques (for example, don't specify one URL in a
    sitemap, but a different URL for that same page using <code>rel="canonical"</code>).
  </li>
<li>
<b>Don't</b> specify a URL fragment as canonical, as
    <a href="https://developers.google.com/search/docs/crawling-indexing/url-structure#fragments">Google generally doesn't support URL fragments</a>.
  </li>
<li>
<b>We don't recommend</b> using
    <a href="https://developers.google.com/search/docs/crawling-indexing/block-indexing"><code>noindex</code></a> to prevent
    selection of a canonical page within a single site, because it will completely block the page
    from Search. <code>rel="canonical"</code> <code>link</code> annotations are the preferred
    solution.
  </li>
<li>
    If you're using
    <a href="https://developers.google.com/search/docs/specialty/international/localized-versions"><code>hreflang</code> elements</a>,
    make sure to specify a canonical page in the same language, or the best possible
    substitute language if a canonical page doesn't exist for the same language.
  </li>
<li>
    When linking within your site, link to the canonical URL rather than a duplicate URL.
    Linking consistently to the URL that you consider to be canonical helps Google
    understand your preference.
  </li>
<li>
    If you're using client-side rendering with JavaScript, it's important to make sure that the
    information about the canonical URL is as clear as possible. The best way to do this is to
    specify the canonical URL in the HTML source code and make sure that JavaScript doesn't change
    the canonical link element. If you can't set the canonical URL in the HTML source code, leave it
    out and only set it with JavaScript. This ensures that the information about the canonical URL
    is as clear as possible.
  </li>
</ul>

<h2 id="comparison-of-canonicalization-methods">Comparison of canonicalization methods</h2>

<p>
  The following table compares the different canonicalization methods, highlighting their
  strengths and weaknesses when it comes to maintenance and efficacy in different scenarios.
</p>

<table>
<tr>
<th>Method and description</th>
</tr>
<tr>
<td>
<a href="https://developers.google.com#rel-canonical-link-method"><code>rel="canonical" link</code> element</a>
</td>
<td>
<p>
        Add a <code>&lt;link&gt;</code> element in the code for all duplicate pages,
        pointing to the canonical page.
      </p>
<table>
<tr>
<td>
<b>Pros:</b>
<ul>
<li>Can map an infinite number of duplicate pages.</li>
</ul>
</td>
<td>
<b>Cons:</b>
<ul>
<li>
                Can be complex to maintain the mapping on larger sites, or sites where
                the URLs change often.
              </li>
<li>
                Only works for HTML pages, not for files such as PDF. In such cases,
                you can use the <code>rel="canonical"</code> HTTP header.
              </li>
</ul>
</td>
</tr>
</table>
</td>
</tr>
<tr>
<td>
<a href="https://developers.google.com#rel-canonical-header-method"><code>rel="canonical"</code> HTTP header</a>
</td>
<td>
<p>Send a <code>rel="canonical"</code> header in your page response.</p>
<table>
<tr>
<td>
<b>Pros:</b>
<ul>
<li>Doesn't increase page size.</li>
<li>Can map an infinite number of duplicate pages.</li>
</ul>
</td>
<td>
<b>Cons:</b>
<ul>
<li>
                Can be complex to maintain the mapping on larger sites, or sites where
                the URLs change often.
              </li>
</ul>
</td>
</tr>
</table>
</td>
</tr>
<tr>
<td><a href="https://developers.google.com#sitemap-method">Sitemap</a></td>
<td>
<p>Specify your canonical pages in a sitemap.</p>
<table>
<tr>
<td>
<p><b>Pros:</b></p>
<ul>
<li>Simple to implement and maintain, especially on large sites.</li>
</ul>
</td>
<td>
<p><b>Cons:</b></p>
<ul>
<li>
                Google must still determine the associated duplicate for any
                canonicals that you declare in the sitemap.
              </li>
<li>
                Less powerful signal to Google than the <code>rel="canonical"</code>
                mapping technique.
              </li>
</ul>
</td>
</tr>
</table>
</td>
</tr>
<tr>
<td><a href="https://developers.google.com#redirects-method">Redirects</a></td>
<td>
      Use permanent redirects to tell Google that a redirected URL is a worse version than the URL
      it redirects to. Use this only when deprecating a duplicate page.
    </td>
</tr>
<tr>
<td><a href="https://developers.google.com/search/docs/crawling-indexing/amp">AMP variant</a></td>
<td>
      If one of your variants is an AMP page, follow the AMP guidelines to
      indicate the canonical page and AMP variant.
    </td>
</tr>
</table>

<h2 id="use-rel=canonical-link-annotations">Use <code>rel="canonical"</code> <code>link</code> annotations</h2>

<p>
  Google supports explicit <code>rel</code> canonical <code>link</code>
  annotations as described in
  <a href="https://www.rfc-editor.org/rfc/rfc6596">RFC 6596</a>.
  <code>rel="canonical"</code> annotations that suggest alternate versions of a page are ignored;
  specifically, <code>rel="canonical"</code> annotations with <code>hreflang</code>,
  <code>lang</code>, <code>media</code>, and <code>type</code> attributes are not used for
  canonicalization. Instead, use the appropriate <code>link</code> annotations to specify alternate
  versions of a page; for example, <code>link</code> <code>rel="alternate"</code>
<a href="https://developers.google.com/search/docs/specialty/international/localized-versions"><code>hreflang</code></a> for
  language and country annotations.
</p>

<p>
  You can provide the <code>rel="canonical"</code> <code>link</code> annotations in two ways:
</p>

<ul>
<li>
<a href="https://developers.google.com#rel-canonical-link-method">The <code>rel="canonical"</code> <code>link</code> element in the HTML</a>
</li>
<li>
<a href="https://developers.google.com#rel-canonical-header-method">The <code>rel="canonical"</code> <code>link</code> HTTP header</a>
</li>
</ul>

<p>
  We recommend that you choose one of these and go with that; while supported, using
  both methods at the same time is more error prone (for example, you might provide
  one URL in the HTTP header, and another URL in the <code>rel="canonical"</code>
<code>link</code> element).
</p>

<h3 id="rel-canonical-link-method">
  The <code>rel="canonical"</code> <code>link</code> element
</h3>

<p>
  A <code>rel="canonical"</code> <code>link</code> element (also known as a
  <em>canonical element</em>) is an element used in the <code>head</code> section of HTML
  to indicate that another page is representative of the content on the page.
</p>

<p>
  Suppose you want <code>https://example.com/dresses/green-dresses</code> to be the
  canonical URL, even though a variety of URLs can access this content. Indicate this
  URL as canonical with these steps:
</p>

<ol>
<li>
    Add a <code>&lt;link&gt;</code> element with the attribute
    <code>rel="canonical"</code> to the <code>&lt;head&gt;</code> section of
    duplicate pages, pointing to the canonical page. For example:
<devsite-code><pre>&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Explore the world of dresses&lt;/title&gt;
<strong>&lt;link rel="canonical" href="https://example.com/dresses/green-dresses" /&gt;</strong>
&lt;!-- other elements --&gt;
&lt;/head&gt;
&lt;!-- rest of the HTML --&gt;</pre></devsite-code>
</li>
<li>
    If the canonical page has a mobile variant on a separate URL, add a
    <code>rel="alternate"</code> <code>link</code> element to it, pointing to the mobile
    version of the page:
<devsite-code><pre>&lt;html&gt;
&lt;head&gt;
&lt;title&gt;Explore the world of dresses&lt;/title&gt;
<strong>&lt;link rel="alternate" media="only screen and (max-width: 640px)"  href="https://m.example.com/dresses/green-dresses"&gt;</strong>
&lt;link rel="canonical" href="https://example.com/dresses/green-dresses" /&gt;
&lt;!-- other elements --&gt;
&lt;/head&gt;
&lt;!-- rest of the HTML --&gt;</pre></devsite-code>
</li>
<li>
    Add any
    <a href="https://developers.google.com/search/docs/specialty/international/localized-versions"><code>hreflang</code></a>
    or other elements that are appropriate for the page.
  </li>
</ol>

<p>
  Use absolute paths rather than relative paths with the <code>rel="canonical"</code>
<code>link</code> element. Even though relative paths are supported by Google, they
  can cause problems in the long run (for example, if you unintentionally allow your
  testing site to be crawled) and thus we don't recommend them.
</p>

<p>
<b>Good example</b>:
  <code>https://www.example.com/dresses/green/green-dress.html</code>
</p>

<p>
<b>Bad example</b>:
  <code>/dresses/green/green-dress.html</code>
</p>

<p>
  The <code>rel="canonical"</code> <code>link element</code> is only accepted if it
  appears in the <code>&lt;head&gt;</code> section of the HTML, so make sure at least the
  <a href="https://developers.google.com/search/docs/crawling-indexing/valid-page-metadata"><code>&lt;head&gt;</code> section is valid HTML</a>.
</p>

<p>
  If you use JavaScript to add the <code>rel="canonical"</code> <code>link</code> element,
  make sure to
  <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics#properly-inject-canonical-links">inject the canonical link element properly</a>.
</p>

<h3 id="rel-canonical-header-method">The <code>rel="canonical"</code> HTTP header</h3>

<p>
  If you can change the configuration of your server, you can use a <code>link</code>
<a href="https://en.wikipedia.org/wiki/List_of_HTTP_header_fields">HTTP response header</a>
  with a <code>rel="canonical"</code> target attribute as defined by
  <a href="https://www.rfc-editor.org/rfc/rfc5988.html#section-5.1">RFC5988</a>
  rather than an HTML element to indicate the canonical URL for a document supported
  by Search, including non-HTML documents such as PDF files.
</p>

<p>Google supports this method for web search results only.</p>

<p>
  If you publish content in many file formats, such as PDF or Microsoft Word, each on
  their own URL, you can return a <code>rel="canonical"</code> HTTP header to tell
  Googlebot what is the canonical URL for the non-HTML files. For example, to indicate
  that the PDF version of the <code>.docx</code> version should be canonical, you might
  add this HTTP header for the <code>.docx</code> version of the content:
</p>

<devsite-code><pre>HTTP/1.1 200 OK
Content-Length: 19
...
<strong>Link: &lt;https://www.example.com/downloads/white-paper.pdf&gt;; rel="canonical"</strong>
...</pre></devsite-code>

<p>
  As with the <code>rel="canonical"</code> <code>link</code> element, use absolute URLs
  in the <code>rel="canonical"</code> HTTP header.
</p>

<h2 id="sitemap-method">Use a sitemap</h2>

<p>
  Pick a canonical URL for each of your pages and submit them in a
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview">sitemap</a>. All pages
  listed in a sitemap are suggested as canonicals; Google will decide which pages
  (if any) are duplicates, based on similarity of content.
</p>

<p>
  Supplying the preferred canonical URLs in the sitemaps is a straightforward way of defining
  canonicals for a large site, and sitemaps are a useful way to tell Google which pages
  you consider most important on your site.
</p>

<h2 id="redirects-method">Use redirects</h2>

<p>
  Use this method when you want to get rid of existing duplicate pages. All
  <a href="https://developers.google.com/search/docs/crawling-indexing/301-redirects">permanent redirection methods</a>
  have the same effect on Google Search, however the time it takes for search engines to notice the
  different redirect methods may differ.
</p>

<p>
  For the quickest effect, use HTTP (also known as <em>server-side</em>) redirects.
</p>

<p>Suppose your page can be reached in multiple ways:</p>

<ul>
<li><code>https://example.com/home</code></li>
<li><code>https://home.example.com</code></li>
<li><code>https://www.example.com</code></li>
</ul>

<p>
  Pick one of those URLs as your canonical URL, and use redirects to send traffic from
  the other URLs to your preferred URL.
</p>

<h2 id="other-signals">Other signals</h2>

<p>
  Apart from explicitly provided methods, Google also uses a set of canonicalization signals
  that are generally based on site setup: preferring HTTPS over HTTP, and URLs in
  <code>hreflang</code> clusters.
</p>

<h3 id="prefer-https-over-http-for-canonical-urls">Prefer HTTPS over HTTP for canonical URLs</h3>

<p>
  Google prefers HTTPS pages over equivalent HTTP pages as canonical, except when there
  are issues or conflicting signals such as the following:
</p>

<ul>
<li>The HTTPS page has an invalid SSL certificate.</li>
<li>The HTTPS page contains insecure dependencies (other than images).</li>
<li>The HTTPS page redirects users to or through an HTTP page.</li>
<li>
    The HTTPS page has a <code>rel="canonical"</code> <code>link</code>
    to the HTTP page.
  </li>
</ul>

<p>
  Although our systems prefer HTTPS pages over HTTP pages by default, you can ensure this
  behavior by taking any of the following actions:
</p>

<ul>
<li>Add redirects from the HTTP page to the HTTPS page.</li>
<li>
    Add a <code>rel="canonical"</code> <code>link</code> from the HTTP
    page to the HTTPS page.
  </li>
<li>
    Implement
    <a href="https://en.wikipedia.org/wiki/HTTP_Strict_Transport_Security">HSTS</a>.
  </li>
</ul>

<p>
  To prevent Google from incorrectly making the HTTP page canonical, <strong>avoid</strong>
  the following practices:
</p>

<ul>
<li>
    Avoid bad TLS/SSL certificates and HTTPS-to-HTTP redirects because they cause Google
    to prefer HTTP very strongly. Implementing HSTS cannot override this strong preference.
  </li>
<li>
    Don't include the HTTP version of your pages in your sitemap or
    <a href="https://developers.google.com/search/docs/specialty/international/localized-versions"><code>hreflang</code> annotations</a>
    rather than the HTTPS version.
  </li>
<li>
    Avoid implementing your SSL/TLS certificate for the wrong host-variant. For example,
    <code>example.com</code> serving the certificate for <code>subdomain.example.com</code>.
    The certificate must match your complete site URL, or be a wildcard certificate that
    can be used for multiple subdomains on a domain.
  </li>
</ul>

<h3 id="prefer-urls-in-hreflang-clusters">Prefer URLs in <code>hreflang</code> clusters</h3>

<p>
  To help with sites' localization efforts, for canonicalization purposes Google prefers
  URLs that are part of <code>hreflang</code> clusters. For example, if
  <code>https://example.com/de-de/cats</code> and
  <code>https://example.com/de-ch/cats</code> reciprocally point to each other with
  <code>hreflang</code> annotations, but not to
  <code>https://example.com/de-at/cats</code>, the pages for
  <code>de-de</code> and <code>de-ch</code> will be preferred as canonicals instead
  of the <code>/de-at/</code> page that doesn't appear in the
  <code>hreflang</code> cluster.
</p>

<p>
  Read more about
  <a href="https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting">troubleshooting and fixing canonicalization issues</a>.
</p>

<devsite-hats-survey></devsite-hats-survey>
