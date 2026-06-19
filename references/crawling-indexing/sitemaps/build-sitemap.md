---
source: "https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap"
title: "Build and submit a sitemap"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Build and submit a sitemap

> Source: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  This page describes how to build a sitemap and make it available to Google. If you're new to
  sitemaps,
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview">read our introduction first</a>.
</p>

<p>
  Google supports the sitemap formats defined by the
  <a href="https://www.sitemaps.org/protocol.html#otherformats">sitemaps protocol</a>.
  Each format has its own benefits and shortcomings; choose the one that is the most appropriate for
  your site and setup (Google doesn't have a preference). The following table compares the different
  sitemap formats:
</p>

<table>
<tr>
<th>Sitemaps comparison</th>
</tr>
<tr>
<td>
<a href="https://developers.google.com#xml">XML sitemap</a>
</td>
<td>
<p>
        XML sitemaps are the most versatile of the sitemaps formats. It's extensible and can be used
        to supply additional data about
        <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps">images</a>,
        <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps">video</a>, and
        <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap">news</a> content, as well
        as the
        <a href="https://developers.google.com/search/docs/specialty/international/localized-versions">localized versions</a>
        of your pages.
      </p>
<table>
<tr>
<td>
<b>Pros:</b>
<ul>
<li>Extensible and versatile.</li>
<li>It can provide the most information about your URLs.</li>
<li>Most content management systems (CMS) automatically generate sitemaps or CMS users
                can find plenty of sitemap plugins.</li>
</ul>
</td>
<td>
<b>Cons:</b>
<ul>
<li>Can be cumbersome to work with.</li>
<li>
                Can be complex to maintain the mapping on larger sites, or sites where the URLs
                change often.
              </li>
</ul>
</td>
</tr>
</table>
</td>
</tr>
<tr>
<td><a href="https://developers.google.com#rss">RSS, mRSS, and Atom 1.0</a></td>
<td>
<p>
        RSS, mRSS, and Atom 1.0 sitemaps are similar in structure to XML sitemaps, however they
        are often the easiest to provide because CMSes automatically create them.
      </p>
<table>
<tr>
<td>
<b>Pros:</b>
<ul>
<li>Most CMSes automatically generate RSS and Atom feeds.</li>
<li>Can be used to provide Google information about your videos.</li>
</ul>
</td>
<td>
<b>Cons:</b>
<ul>
<li>
                Besides
                <a href="https://developers.google.com/search/docs/crawling-indexing/indexable-file-types">HTML and other indexable textual content</a>,
                it can only provide information about videos, not images or news.
              </li>
<li>Can be cumbersome to work with.</li>
</ul>
</td>
</tr>
</table>
</td>
</tr>
<tr>
<td><a href="https://developers.google.com#text">Text sitemap</a></td>
<td>
<p>
        The simplest of sitemap formats, it can only list URLs to HTML and other indexable
        pages.
      </p>
<table>
<tr>
<td>
<p><b>Pros:</b></p>
<ul>
<li>Simple to do and maintain, especially on large sites.</li>
</ul>
</td>
<td>
<p><b>Cons:</b></p>
<ul>
<li>
                Limited to HTML and other indexable textual content.
              </li>
</ul>
</td>
</tr>
</table>
</td>
</tr>
</table>

<h2 id="general-guidelines">Sitemap best practices</h2>

<p>
  The best practices for sitemaps are defined by the
  <a href="https://www.sitemaps.org/protocol.html">sitemaps protocol</a>.
  The most overlooked best practices are related to the size limits, sitemap location, and the
  URLs included in the sitemaps.
</p>

<p>
<b>Sitemap size limits:</b>
  All formats limit a single sitemap to 50MB (uncompressed) or 50,000 URLs. If you have a larger
  file or more URLs, you must break your sitemap into multiple sitemaps. You can optionally
  create a <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps">sitemap index</a>
  file and submit that single index file to Google. You can submit multiple sitemaps and sitemap
  index files to Google. This may be useful if you want to track the search performance of each
  individual sitemap in Search Console.
</p>

<p>
<b>Sitemap file encoding and location:</b>
  The sitemap file must be UTF-8 encoded. You can host your sitemaps anywhere on your site, but
  unless you submit your sitemap through <a href="https://developers.google.com#addsitemap">Search Console</a>, a sitemap
  affects only descendants of the parent directory. Therefore, a sitemap posted at the site root
  can affect all files on the site, which is where we recommend posting your sitemaps.
</p>

<p>
<b>Referenced URLs' properties:</b>
  Use fully-qualified, absolute URLs in your sitemaps. Google will attempt to crawl your URLs
  exactly as listed. For example, if your site is at <code>https://www.example.com/</code>, don't
  specify a URL such as <code>/mypage.html</code> (a relative URL), use the complete, absolute URL:
  <code>https://www.example.com/mypage.html</code>.
</p>

<p>
  Include the URLs in your sitemap that you want to see in Google's search results. Google
  generally shows the
  <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">canonical URLs</a> in its
  search results, which you can influence with sitemaps. If you have different URLs for mobile
  and desktop versions of a page, we recommend pointing to only one version in a sitemap.
  However, if you want to point to both URLs,
  <a href="https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing#additional-best-practices">annotate</a>
  your URLs to indicate the desktop and mobile versions.
</p>

<p>
  For a complete list of best practices, check out the
  <a href="https://www.sitemaps.org/protocol.html">sitemaps protocol</a>.
</p>

<h2 id="xml">XML sitemap</h2>

<p>
  The XML sitemap format is the most versatile of the supported formats. Using the Google
  supported sitemap extensions, you can also provide additional information about your
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps">images</a>,
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps">video</a>, and
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap">news</a> content, as well as
  the <a href="https://developers.google.com/search/docs/specialty/international/localized-versions">localized versions</a>
  of your pages.
</p>

<p>Here is a very basic XML sitemap that includes the location of a single URL:</p>

<devsite-code><pre>&lt;?xml version="1.0" encoding="UTF-8"?&gt;
&lt;urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"&gt;
  &lt;url&gt;
    &lt;loc&gt;https://www.example.com/foo.html&lt;/loc&gt;
    &lt;lastmod&gt;2022-06-04&lt;/lastmod&gt;
  &lt;/url&gt;
&lt;/urlset&gt;</pre></devsite-code>

<p>
  You can find more complex examples and full documentation at
  <a href="https://www.sitemaps.org/protocol.html">sitemaps.org</a>.
</p>

<h3 id="additional-notes-about-xml-sitemaps">Additional notes about XML sitemaps</h3>

<ul>
<li>
    As with all XML files, all tag values must be
    <a href="https://www.sitemaps.org/protocol.html#escaping">entity escaped</a>.
  </li>
<li>
    Google ignores <code>&lt;priority&gt;</code> and <code>&lt;changefreq&gt;</code> values.
  </li>
<li>
    Google uses the <code>&lt;lastmod&gt;</code> value if it's consistently and verifiably (for
    example by comparing to the last modification of the page) accurate.
    <aside>
      The <code>&lt;lastmod&gt;</code> value should reflect the date and time of the last
      significant update to the page. For example, an update to the main content, the structured
      data, or links on the page is generally considered significant, however an update to the
      copyright date is not.
    </aside>
</li>
</ul>

<h2 id="rss">RSS, mRSS, and Atom 1.0</h2>

<p>
  If your CMS generates an RSS or Atom feed, you can submit the feed's URL as a sitemap.
  Most CMSes create a feed for you, however keep in mind that this feed only provides information on
  recent URLs.
</p>

<h3 id="additional-notes-about-rss,-mrss,-and-atom-1.0">Additional notes about RSS, mRSS, and Atom 1.0</h3>

<ul>
<li>
    Google accepts RSS 2.0 and Atom 1.0 feeds.
  </li>
<li>
    You can use an
    <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps">mRSS (media RSS) feed</a>
    to provide Google details about video content on your site.
  </li>
<li>
    As with all XML files, all tag values must be
    <a href="https://www.sitemaps.org/protocol.html#escaping">entity escaped</a>.
  </li>
</ul>

<h2 id="text">Text sitemap</h2>

<p>
  If you only want to provide web page URLs, you can create a common text file that contains one URL
  per line and submit that to Google. For example, if you have two pages on your site, you could add
  them to your text sitemap located at <code>https://www.example.com/sitemap.txt</code> as follows:
</p>

<devsite-code><pre>https://www.example.com/file1.html
https://www.example.com/file2.html</pre></devsite-code>

<h3 id="additional-notes-for-text-file-sitemaps">Additional notes for text file sitemaps</h3>

<ul>
<li>Don't put anything other than URLs in the sitemap file.</li>
<li>
    You can name the text file anything you want, provided it has a <code>.txt</code> extension
    (for instance, sitemap.txt).
  </li>
</ul>

<h2 id="createsitemap">How to create a sitemap</h2>

<p>
  When creating a sitemap, you're telling search engines about which URLs you prefer to show in
  search results. These are the
  <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">canonical URLs</a>. If you
  have the same content accessible under different URLs, choose the URL you prefer
  and include that in the sitemap instead of all URLs that lead to the same content.
</p>

<p>
  Once you've decided which URLs to include in the sitemap, pick one of the following ways to
  create a sitemap, depending on your site architecture and size:
</p>

<ul>
<li>
<a href="https://developers.google.com#cmssitemap">Let your CMS generate a sitemap for you</a>.
  </li>
<li>
    For sitemaps with less than a few dozen URLs,
    you can <a href="https://developers.google.com#manualsitemap">manually create a sitemap</a>.
  </li>
<li>
    For sitemaps with more than a few dozen URLs,
    <a href="https://developers.google.com#autositemap">automatically generate a sitemap</a>.</li>
</ul>

<h3 id="cmssitemap">Let your CMS generate a sitemap for you</h3>

<p>
  If you're using a CMS such as WordPress, Wix, or Blogger, it's likely that your CMS has
  already made a sitemap available to search engines. Try searching for information about how
  your CMS generates sitemaps, or how to create a sitemap if your CMS doesn't generate a sitemap
  automatically. For example, in case of Wix, search for "wix sitemap", or in case of Blogger,
  search for "Blogger RSS".
</p>

<h3 id="manualsitemap">Manually create a sitemap</h3>

<p>
  For sitemaps with less than a few dozen URLs, you may be able to manually create a sitemap.
  For this, open a text editor such as
  <a href="https://www.microsoft.com/en-us/search?q=windows+notepad">Windows Notepad</a> or
  <a href="https://www.nano-editor.org/">Nano (Linux, MacOS)</a>,
  and follow a syntax described in the <a href="https://developers.google.com#sitemapformat">Sitemap Formats</a> section. You
  can name the file anything you like as long as
  <a href="https://developers.google.com/maps/url-encoding">the characters are allowed in a URL</a>.
</p>

<p>
  You can manually create larger sitemaps, but it's a tedious process and hard to maintain long
  term.
</p>

<h3 id="autositemap">Automatically generate a sitemap with tools</h3>

<p>
  For sitemaps with more than a few dozen URLs, you will need to generate the sitemap. There are
  various tools that can
  <a href="https://www.google.com/search?q=generate+sitemap">generate a sitemap</a>.
  However, the best way is to have your website software generate it for you. For example, you
  can extract your site's URLs from your website's database and then export the URLs to either
  the screen or actual file on your web server. Talk to your developers or server manager about
  this solution. If you need inspiration for the code, check out our old, unmaintained
  collection of
  <a href="http://code.google.com/p/sitemap-generators/wiki/SitemapGenerators">third-party sitemap generators</a>.
</p>

<p>
  You don't have to worry about the order of the URLs in your sitemap, it doesn't matter to
  Google. Note the
  <a href="https://developers.google.com#general-guidelines">size requirements for sitemaps</a>; if the sitemap becomes too
  large, you must split it into smaller sitemaps. Learn more about
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps">managing large sitemaps</a>.
</p>

<h2 id="addsitemap">Submit your sitemap to Google</h2>

<p>
  Keep in mind that submitting a sitemap is merely a hint: it doesn't guarantee that Google will
  download the sitemap or use the sitemap for crawling URLs on the site. There are a few
  different ways to make your sitemap available to Google.
</p>

<ul>
<li>
<b>Submit a sitemap in Search Console</b> using the
    <a href="https://support.google.com/webmasters/answer/7451001">Sitemaps report</a>.
    This will allow you to see when Googlebot accessed the sitemap and also potential processing
    errors.
  </li>
<li>
<b>Use the Search Console API</b> to programmatically
    <a href="https://developers.google.com/webmaster-tools/v1/sitemaps/submit">submit a sitemap</a>.
  </li>
<li>
<b>Insert the following line anywhere in your robots.txt file</b>, specifying the path to
    your sitemap. We will find it the next time we crawl your robots.txt file:
    <devsite-code><pre>Sitemap: https://example.com/my_sitemap.xml</pre></devsite-code></li>
<li>
    If you use Atom or RSS, you can use
    <a href="https://www.w3.org/TR/websub/">WebSub</a> to broadcast your
    changes to search engines, including Google.
  </li>
</ul>

<h2 id="cross-submit">How to cross-submit sitemaps for multiple sites</h2>

<p>
  If you have multiple websites, you can simplify the submission process by creating one or
  more sitemaps that include URLs for all your verified sites, and saving the sitemaps to a
  single location. You can choose to use:
</p>

<ul>
<li>
    A single sitemap that includes URLs for multiple websites, including sites from different
    domains. For example, the sitemap located at
    <code>https://host1.example.com/sitemap.xml</code> can include the following URLs.
    <ul>
<li><code>https://host1.example.com</code></li>
<li><code>https://host2.example.com</code></li>
<li><code>https://host3.example.com</code></li>
<li><code>https://host1.example1.com</code></li>
<li><code>https://host1.example.ch</code></li>
</ul>
</li>
<li>
    Individual sitemaps (one for each site) that all reside in a single location. For example,
    <code>https://host1.example.com</code> may host all of these sitemaps:
    <ul>
<li><code>https://host1.example.com/host1-example-sitemap.xml</code></li>
<li><code>https://host1.example.com/host2-example-sitemap.xml</code></li>
<li><code>https://host1.example.com/host3-example-sitemap.xml</code></li>
<li><code>https://host1.example.com/host1-example1-sitemap.xml</code></li>
<li><code>https://host1.example.com/host1-example-ch-sitemap.xml</code></li>
</ul>
</li>
</ul>

<p>
  To submit cross-site sitemaps that are hosted in a single location, you can either use Search
  Console or robots.txt.
</p>

<h3 id="sitemap-cross-submission-with-search-console">Sitemap cross-submission with Search Console</h3>

<ol>
<li>
    Make sure that you have
    <a href="https://support.google.com/webmasters/answer/35181">verified ownership</a>
    of all the sites that you will add in the sitemap.
  </li>
<li>
<a href="https://developers.google.com#createsitemap">Create a sitemap</a> (or more if you prefer) that includes URLs
    from all the sites that you want to cover. You can include the sitemaps in a
    <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps">sitemap index</a> file if
    you prefer and work with that sitemap index from here on.
  </li>
<li>
    Using Google Search Console,
    <a href="https://support.google.com/webmasters/answer/7451001">submit your sitemaps or sitemap index file</a>.
  </li>
</ol>

<h3 id="sitemap-cross-submission-with-robots.txt">Sitemap cross-submission with robots.txt</h3>

<ol>
<li>
<a href="https://developers.google.com#createsitemap">Create one or more sitemaps</a> for each individual site. For each
    individual sitemap file, make sure you include only URLs from that particular site.
  </li>
<li>
    Upload all sitemaps to a single site you have control over, for example
    <code>https://sitemaps.example.com</code>.
  </li>
<li>
    For each individual site, make sure that the robots.txt file references the sitemap for that
    individual site. For example, if you created a sitemap for <code>https://example.com/</code>
    and you're hosting the sitemap at
    <code>https://sitemaps.example.com/sitemap-example-com.xml</code>, reference the sitemap in
    the robots.txt file at <code>https://example.com/robots.txt</code>.
<devsite-code><pre># robots.txt file of https://example.com/
sitemap: https://sitemaps.example.com/sitemap-example-com.xml</pre></devsite-code>
</li>
</ol>

<h2 id="troubleshooting">Troubleshooting sitemaps</h2>

<p>
      If you're having trouble with your sitemap, you can investigate the errors with Google Search Console.
      See Search Console's
      <a href="https://support.google.com/webmasters/answer/7451001#errors">sitemaps troubleshooting guide</a>
      for help.
    </p>

<devsite-hats-survey></devsite-hats-survey>
