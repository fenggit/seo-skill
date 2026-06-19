---
source: "https://developers.google.com/search/docs/crawling-indexing/block-indexing"
title: "Block Search indexing with noindex"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Block Search indexing with noindex

> Source: https://developers.google.com/search/docs/crawling-indexing/block-indexing
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
<code>noindex</code> is a rule set with either a <code>&lt;meta&gt;</code>
      tag or HTTP response header and is used to prevent indexing content by search engines that
      support the <code>noindex</code> rule, such as Google. When Googlebot crawls that page and
      extracts the tag or header, Google will drop that page entirely from Google Search results,
      regardless of whether other sites link to it.
    </p>

<aside>
<b>Important</b>: For the <code>noindex</code> rule to be effective, the page
      or resource <b>must not</b> be blocked by a robots.txt file, and it has to be otherwise
      accessible to the crawler. If the page is blocked by a
      robots.txt file or the crawler can't access the page, the crawler will never see the
      <code>noindex</code> rule, and the page can still appear in search results, for example
      if other pages link to it.
    </aside>

<p>
      Using <code>noindex</code> is useful if you don't have root access to your server, as it
      allows you to control access to your site on a page-by-page basis.
    </p>

<h2 id="implementing-noindex">Implementing <code>noindex</code></h2>

<p>
      There are two ways to implement <code>noindex</code>: as a <code>&lt;meta&gt;</code> tag and
      as an HTTP response header. They have the same effect; choose the method that is more
      convenient for your site and appropriate for the content type. Specifying the
      <code>noindex</code> rule in the robots.txt file is not supported by Google.
    </p>

<p>
      You can also combine the <code>noindex</code> rule with other rules that control indexing. For
      example, you can join a <code>nofollow</code> hint with a <code>noindex</code> rule:
      <code>&lt;meta name="robots" content="<strong>noindex, nofollow</strong>" /&gt;</code>.
    </p>

<h3 id="meta-tag"><code>&lt;meta&gt;</code> tag</h3>

<p>
      To prevent <i>all search engines</i> that support the <code>noindex</code> rule from indexing
      a page on your site, place the following <code>&lt;meta&gt;</code> tag into the
      <code>&lt;head&gt;</code> section of your page:
    </p>

<devsite-code><pre>
&lt;meta name="<strong>robots</strong>" content="noindex"&gt;</pre></devsite-code>

<p>To prevent <i>only Google web crawlers</i> from indexing a page:</p>

<devsite-code><pre>
&lt;meta name="<strong>googlebot</strong>" content="noindex"&gt;</pre></devsite-code>

<p>
      Be aware that some search engines might interpret the
      <code>noindex</code> rule differently. As a result, it is possible that your page might
      still appear in results from other search engines.
    </p>

<p>
<a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#robotsmeta">Read more about the <code>noindex</code> <code>&lt;meta&gt;</code> tag</a>.
    </p>

<aside>
<p>
<b>If you use a CMS, such as Wix, WordPress, or Blogger</b>, you might not be able to edit
        your HTML directly, or you might prefer not to. Instead, your CMS might have a search engine
        settings page or some other mechanism to tell search engines about <code>meta</code> tags.
      </p>
<p>
        If you want to add a <code>meta</code> tag to your website, search for instructions
        about modifying the <code>&lt;head&gt;</code> of your page on your CMS (for example,
        search for "wix add meta tags").
      </p>
</aside>

<h3 id="http-response-header">HTTP response header</h3>

<p>
      Instead of a <code>&lt;meta&gt;</code> tag, you can return an <code>X-Robots-Tag</code>
      HTTP header with a value of either <code>noindex</code> or <code>none</code> in your response.
      A response header can be used for non-HTML resources, such as PDFs, video files, and image
      files. Here's an example of an HTTP response with an <code>X-Robots-Tag</code> header
      instructing search engines not to index a page:
    </p>

<devsite-code><pre>
HTTP/1.1 200 OK
(...)
<strong>X-Robots-Tag: noindex</strong>
(...)</pre></devsite-code>

<p>
<a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#xrobotstag">Read more about the <code>noindex</code> response header</a>.
    </p>

<h3 id="debugging-noindex-issues">Debugging <code>noindex</code> issues</h3>

<p>
      We have to crawl your page in order to see <code>&lt;meta&gt;</code> tags and HTTP headers. If
      a page is still appearing in results, it's probably because we haven't crawled the page since
      you added the <code>noindex</code> rule. Depending on the importance of the page on the
      internet, it may take months for Googlebot to revisit a page. You can request that Google
      recrawl a page using the
      <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>.
    </p>

<p>
      If you need to remove a page of your site quickly from Google's search results, see our
      <a href="https://developers.google.com/search/docs/crawling-indexing/remove-information">documentation about removals</a>.
    </p>

<p>
      Another reason could also be that the robots.txt file is blocking the URL from Google web
      crawlers, so they can't see the tag. To unblock your page from Google, you must
      <a href="https://developers.google.com/search/docs/crawling-indexing/robots/submit-updated-robots-txt">edit your robots.txt file</a>.
    </p>

<p>
      Finally, make sure that the <code>noindex</code> rule is visible to Googlebot. To test if your
      <code>noindex</code> implementation is correct, use the
      <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>
      to see the HTML that Googlebot received while crawling the page.
      You can also use the
      <a href="https://support.google.com/webmasters/answer/7440203">Page Indexing report</a>
      in Search Console to monitor the pages on your site from which Googlebot extracted a
      <code>noindex</code> rule.
    </p>

<devsite-hats-survey></devsite-hats-survey>
