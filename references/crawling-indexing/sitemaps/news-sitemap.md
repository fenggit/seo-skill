---
source: "https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap"
title: "News sitemaps"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# News sitemaps

> Source: https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  If you are a news publisher, use news sitemaps to tell Google about your news articles and
  additional information about them. You can either extend your existing sitemap with news
  specific tags, or create a separate news sitemap that's reserved just for your news articles.
  Either option is fine with Google, however creating a separate sitemap just for your news
  articles may enable better tracking of your content in Search in Search Console.
</p>

<h2 id="news-sitemap-best-practices">News sitemap best practices</h2>

<p>
  News sitemaps are based on generic sitemaps, so the
  <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#general-guidelines">general sitemap best practices</a>
  also apply to news sitemaps.
</p>

<p>
  Update your news sitemap with fresh articles as they're published. Don't create a new sitemap
  with each update. Google News crawls news sitemaps as often as it crawls the rest of your
  site.
</p>

<p>
  Only include recent URLs for articles that were created in the last two days. Once the
  articles are older than two days, either remove those URLs from the news sitemap or remove
  the <code>&lt;news:news&gt;</code> metadata in your sitemap from the older URLs.
</p>

<p>
  If you choose the method of removing old URLs from your news sitemap, this could mean that
  your sitemap becomes empty for a period of time (for example, if you haven't published
  articles in the last few days). You may see an Empty Sitemap warning in Search Console,
  but this is just to make sure it was intentional on your behalf. It won't cause any problems with
  Google Search if the file is empty.
</p>

<h2 id="example-news-sitemap">Example news sitemap</h2>

<p>
  The following example shows a regular sitemap with news extension. It contains one
  <code>&lt;url&gt;</code> tag and a single <code>&lt;news:news&gt;</code> tag with its required
  child tags:
</p>

<devsite-code><pre>&lt;?xml version="1.0" encoding="UTF-8"?&gt;
&lt;urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
    xmlns:news="http://www.google.com/schemas/sitemap-news/0.9"&gt;
  &lt;url&gt;
  &lt;loc&gt;http://www.example.org/business/article55.html&lt;/loc&gt;
  &lt;news:news&gt;
    &lt;news:publication&gt;
      &lt;news:name&gt;The Example Times&lt;/news:name&gt;
      &lt;news:language&gt;en&lt;/news:language&gt;
    &lt;/news:publication&gt;
    &lt;news:publication_date&gt;2008-12-23&lt;/news:publication_date&gt;
    &lt;news:title&gt;Companies A, B in Merger Talks&lt;/news:title&gt;
  &lt;/news:news&gt;
  &lt;/url&gt;
&lt;/urlset&gt;</pre></devsite-code>

<h2 id="news-sitemap-reference">News sitemap reference</h2>

<p>The <code>news</code> tags are defined in the news sitemap namespace:
  <a href="http://www.google.com/schemas/sitemap-news/0.9"><code>http://www.google.com/schemas/sitemap-news/0.9</code></a>
</p>

<p>
  To make sure Google can use your news sitemap, you must use the following required tags:
</p>

<table>
<tr>
<th>Required tags</th>
</tr>
<tr>
<td><code>&lt;news:news&gt;</code></td>
<td>
      The parent tag of other tags in the <code>news:</code> namespace. Each <code>url</code>
      sitemap tag can have only one <code>news:news</code> tag (plus the respective closing tag)
      and a sitemap may have up to 1,000 <code>news:news</code> tags. If there are more than
      1,000 <code>&lt;news:news&gt;</code> tags in a news sitemap,
      <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/large-sitemaps">split your sitemap into several smaller sitemaps</a>.
    </td>
</tr>
<tr>
<td><code>&lt;news:publication&gt;</code></td>
<td>
<p>
        The parent tag for the <code>&lt;news:name&gt;</code> and
        <code>&lt;news:language&gt;</code> tags. Each <code>&lt;news:news&gt;</code> parent tag
        may only have one <code>&lt;news:publication&gt;</code> tag.
      </p>
</td>
</tr>
<tr>
<td><code>&lt;news:name&gt;</code></td>
<td>
<p>
        The <code>&lt;news:name&gt;</code> tag is the name of the news publication. It must
        exactly match the name as it appears on your articles on
        <a href="https://news.google.com/">news.google.com</a>, omitting
        anything in parentheses.
      </p>
</td>
</tr>
<tr>
<td><code>&lt;news:language&gt;</code></td>
<td>
<p>
        The <code>&lt;news:language&gt;</code> tag is the language of your publication. Use an
        <a href="http://www.loc.gov/standards/iso639-2/php/code_list.php">ISO 639 language code</a>
        (two or three letters).
      </p>
<p>
<b>Exception</b>: For Simplified Chinese, use <code>zh-cn</code> and for Traditional
        Chinese, use <code>zh-tw</code>.
      </p>
</td>
</tr>
<tr>
<td><code>&lt;news:publication_date&gt;</code></td>
<td>
<p>
        The article publication date in
        <a href="http://www.w3.org/TR/NOTE-datetime">W3C format</a>. Use
        either the "complete date" format (<code>YYYY-MM-DD</code>) or the "complete date plus
        hours, minutes, and seconds" format with time zone designator format
        (<code>YYYY-MM-DDThh:mm:ssTZD</code>). Specify the original date and time when the
        article was first published on your site. Don't specify the time when you added the
        article to your sitemap.
      </p>
<p>Google accepts any of the following formats:</p>
<ul>
<li>Complete date: <code>YYYY-MM-DD (1997-07-16)</code></li>
<li>
          Complete date plus hours and minutes:
          <code>YYYY-MM-DDThh:mmTZD (1997-07-16T19:20+01:00)</code>
</li>
<li>
          Complete date plus hours, minutes, and seconds:
          <code>YYYY-MM-DDThh:mm:ssTZD (1997-07-16T19:20:30+01:00)</code>
</li>
<li>
          Complete date plus hours, minutes, seconds, and a decimal fraction of a second:
          <code>YYYY-MM-DDThh:mm:ss.sTZD</code> (<code>1997-07-16T19:20:30.45+01:00</code>)
        </li>
</ul>
</td>
</tr>
<tr>
<td><code>&lt;news:title&gt;</code></td>
<td>
<p>The title of the news article.</p>
<aside>
<b>Tip:</b> Google may shorten the title of the news article for space reasons when
        displaying the article on various devices. Include the title of the article as it
        appears on your site. Don't include the author name, publication name, or publication
        date in the <code>&lt;news:title&gt;</code> tag. Learn more about
        <a href="https://developers.google.com/search/docs/appearance/title-link">creating better titles</a>.
      </aside>
</td>
</tr>
</table>

<h2 id="troubleshooting">Troubleshooting sitemaps</h2>

<p>
      If you're having trouble with your sitemap, you can investigate the errors with Google Search Console.
      See Search Console's
      <a href="https://support.google.com/webmasters/answer/7451001#errors">sitemaps troubleshooting guide</a>
      for help.
    </p>

<devsite-recommendations>
<h2 id="additional-resources">
    Additional resources
  </h2>
<p>
    Want to learn more? Check out the following resources:
  </p>
<ul>
<li>
<a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#addsitemap">Submit your sitemap to Google</a>
</li>
<li>
<a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/combine-sitemap-extensions">Learn how to combine sitemap extensions</a>
</li>
</ul>
</devsite-recommendations>

<devsite-hats-survey></devsite-hats-survey>
