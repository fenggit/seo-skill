---
source: "https://developers.google.com/search/docs/crawling-indexing/special-tags"
title: "meta tags and attributes that Google supports"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# meta tags and attributes that Google supports

> Source: https://developers.google.com/search/docs/crawling-indexing/special-tags
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  This page explains what <code>meta</code> tags are, which <code>meta</code> tags and HTML
  attributes Google supports to control indexing, and other important points to note when
  implementing <code>meta</code> tags on your site.
</p>

<h2 id="meta-tags"><code>meta</code> tags</h2>

<p>
<code>meta</code> tags are HTML tags used to provide additional information about a page to
  search engines and other clients. Clients process the <code>meta</code> tags and ignore those they don't
  support. <code>meta</code> tags are added to the <code>&lt;head&gt;</code> section of
  your HTML page and generally look like this:</p>

<devsite-code><pre>&lt;!DOCTYPE html&gt;
  &lt;html&gt;
  &lt;head&gt;
    <strong>&lt;meta charset="utf-8"&gt;</strong>
    <strong>&lt;meta name="description" content="Author: A.N. Author, Illustrator: P. Picture, Category: Books, Price:  £9.24, Length: 784 pages"&gt;</strong>
    <strong>&lt;meta name="google-site-verification" content="+nxGUDJ4QpAZ5l9Bsjdi102tLVC21AIh5d1Nl23908vVuFHs34="&gt;</strong>
    &lt;title&gt;Example Books - high-quality used books for children&lt;/title&gt;
    <strong>&lt;meta name="robots" content="noindex,nofollow"&gt;</strong>
  &lt;/head&gt;
&lt;/html&gt;</pre></devsite-code>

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

<p>Google supports the following <code>meta</code> tags:</p>

<table>
<thead>
<tr><th>List of <code>meta</code> tags that Google supports</th></tr>
</thead>
<tbody>
<tr>
<td><h3 id="description">description</h3>
</td>
<td>
<devsite-code><pre>&lt;meta name="description" content="A description of the page"&gt;</pre></devsite-code>
        Use this tag to provide a short description of the page. In some situations, this
        description is used in the
        <a href="https://developers.google.com/search/docs/appearance/snippet">snippet shown in search results</a>.</td>
</tr>
<tr>
<td><h3 id="robots">robots and googlebot</h3></td>
<td>
<devsite-code><pre>&lt;meta name="robots" content="..., ..."&gt;</pre></devsite-code>
<devsite-code><pre>&lt;meta name="googlebot" content="..., ..."&gt;</pre></devsite-code>
<p>
          These <code>meta</code> tags control the behavior of search engine crawling and
          indexing.
        </p>
<p>The <code>&lt;meta name="robots" ...</code> tag applies to all search engines, while
          the <code>&lt;meta name="googlebot ...</code> tag is specific to Google.</p>
<p>In the case of conflicting <code>robots</code> (or <code>googlebot</code>)
          <code>meta</code> tags, the more restrictive tag applies. For example, if a page has
          both the <code>max-snippet:50</code> and <code>nosnippet</code> tags, the
          <code>nosnippet</code> tag will apply.</p>
<p>The default values are <code>index, follow</code> and don't need to be specified.
          For a full list of values that Google supports, see the
          <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#directives">list of valid rules</a>.
        </p>
<p>You can also specify this information in the header of your pages using the
          <code>X-Robots-Tag</code> HTTP header rule. This is particularly useful if you wish to limit
          indexing of non-HTML files like graphics or other kinds of documents.
          <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag">More information about robots <code>meta</code> tags</a>.</p>
</td>
</tr>
<tr>
<td>
<h3 id="notranslate">notranslate</h3>
</td>
<td>
<devsite-code><pre>&lt;meta name="googlebot" content="notranslate"&gt;</pre></devsite-code>
<p>
          When Google recognizes that the contents of a page aren't in the language that the
          user likely wants to read, Google may provide a <a href="https://developers.google.com/search/docs/appearance/translated-results">translated title link and snippet</a> in search results.
          If the user clicks the translated title link, all further user interaction with the page
          is through Google Translate, which will automatically translate any links followed. In
          general, this gives you the chance to provide your unique and
          compelling content to a much larger group of users. However, there may be situations
          where this is not desired. This <code>meta</code> tag tells Google that you don't want
          us to provide a translation for this page.
        </p>
</td>
</tr>
<tr>
<td><h3 id="nopagereadaloud">nopagereadaloud</h3></td>
<td>
<devsite-code><pre>&lt;meta name="google" content="nopagereadaloud"&gt;</pre></devsite-code>
<p>Prevents various <a href="https://developers.google.com/search/docs/crawling-indexing/read-aloud-user-agent">Google text-to-speech services</a>
           from reading aloud web pages using text-to-speech (TTS).</p>
</td>
</tr>
<tr>
<td><h3 id="google-site-verification">google-site-verification</h3></td>
<td>
<devsite-code><pre>&lt;meta name="google-site-verification" content="..."&gt;</pre></devsite-code>
<p>
          You can use this tag on the top-level page of your site to <a href="https://support.google.com/webmasters/answer/9008080">verify ownership for Search Console</a>.
          Note that while the values of the <code>name</code> and
          <code>content</code> attributes must match exactly what is provided to you (including
          upper and lower case), it doesn't matter if you change the tag from XHTML to HTML or
          if the format of the tag matches the format of your page.
        </p>
</td>
</tr>
<tr>
<td>
<h3 id="content-type">Content-Type and charset</h3>
</td>
<td>
<devsite-code><pre>&lt;meta http-equiv="Content-Type" content="...; charset=..."&gt;</pre></devsite-code>
<devsite-code><pre>&lt;meta charset="..."&gt;</pre></devsite-code>
<p>
          These tags define the page's content type and character set respectively. Make sure that you
          surround the value of the <code>content</code> attribute in the
          <a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Element/meta#attr-http-equiv"><code>http-equiv</code></a>
<code>meta</code> tag with quotes—otherwise the
          <a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Element/meta#charset"><code>charset</code></a>
          attribute may be interpreted incorrectly. We recommend using Unicode/UTF-8 where possible.
        </p>
</td>
</tr>
<tr>
<td><h3 id="refresh">refresh</h3></td>
<td>
<devsite-code><pre>&lt;meta http-equiv="refresh" content="...;url=..."&gt;</pre></devsite-code>
<p>
          This tag, commonly called meta-refresh, sends the user to a new URL after a certain
          amount of time, and is sometimes used as a simple form of redirection. However, it is
          <a href="https://www.w3.org/TR/WCAG10-HTML-TECHS/#meta-element">not supported by all browsers and can be confusing to the user</a>.
          We recommend using a server-side
          <a href="https://developers.google.com/search/docs/crawling-indexing/301-redirects"><code>301</code> redirect</a>
          instead.
        </p>
</td>
</tr>
<tr>
<td><h3 id="viewport">viewport</h3></td>
<td>
<devsite-code><pre>&lt;meta name="viewport" content="..."&gt;</pre></devsite-code>
<p>
          This tag tells the browser how to render a page on a mobile device. Presence of this tag
          indicates to Google that the page is mobile friendly.
          <a href="https://web.dev/articles/responsive-web-design-basics#size-content">Read more about how to configure the <code>viewport</code> <code>meta</code> tag.</a>
</p>
</td>
</tr>
<tr>
<td>
<h3 id="rating">rating</h3>
</td>
<td>
<devsite-code><pre>&lt;meta name="rating" content="adult"&gt;</pre></devsite-code>
<devsite-code><pre>&lt;meta name="rating" content="RTA-5042-1996-1400-1577-RTA"&gt;</pre></devsite-code>
<p>
          Labels a page as containing sexually-explicit adult content, to signal that it be filtered by SafeSearch
          results. <a href="https://developers.google.com/search/docs/crawling-indexing/safesearch">Learn more about labeling SafeSearch pages.</a>
</p>
</td>
</tr>
</tbody>
</table>

<h2 id="data-nosnippet">HTML tag attributes</h2>

<p>
<a href="https://developer.mozilla.org/docs/Web/HTML/Attributes">HTML tag attributes</a>
  are additional values of HTML tags that configure the parent tag. For example, the
  <code>href</code> attribute of the <code>&lt;a&gt;</code> tag configures the resource the anchor
  tag points to: <code>&lt;a <strong>href="https://example.com/"</strong>...&gt;</code>.
</p>

<p>
  Google Search supports a limited number of HTML attributes for indexing purposes. Attributes
  like <code>src</code> and <code>href</code> are used for discovering resources such as images
  and URLs. Google also supports various
  <a href="https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links"><code>rel</code> attributes</a>
  that allow site owners to qualify outbound links.
</p>

<p>
  The
  <a href="https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag#data-nosnippet-attr"><code>data-nosnippet</code> attribute</a>
  of <code>div</code>, <code>span</code>, and <code>section</code> tags allow you to exclude
  parts of an HTML page from snippets.
</p>

<h2 id="other-points-to-note">Other points to note</h2>

<ul>
<li>
    Google can read both HTML and XHTML-style <code>meta</code> tags, regardless of the code
    used on the page.
  </li>
<li>
    To ensure machine readability, the <code>head</code> section must be
    <a href="https://developers.google.com/search/docs/crawling-indexing/valid-page-metadata">valid HTML</a> and in case of
    attributes, all parent tags closed accordingly.
  </li>
<li>
    With the exception of <code>google-site-verification</code>, letter case is generally not
    important in <code>meta</code> tags.
  </li>
<li>
    You can use other <code>meta</code> tags if they are important to your site, but Google will
    ignore <code>meta</code> tags that it doesn't support.
  </li>
<li>
    If you're considering using JavaScript to inject or change <code>meta</code> tags, proceed
    with caution. We recommend that you avoid using JavaScript to inject or change
    <code>meta</code> tags whenever possible, and if you must use it,
    <a href="https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript">test your implementations</a>
    thoroughly.
  </li>
<li>
    To check the <code>meta</code> tags and attributes on your pages, use the
    <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection Tool</a>.
  </li>
</ul>

<devsite-expandable>
<h2 id="unsupported-tags-and-attributes">Unsupported tags and attributes</h2>
<p>
    The following tags and attributes aren't supported by Google Search and are ignored. We're
    including them here because they're either very common in HTML or we used to support them.
  </p>
<table>
<tbody>
<tr>
<th>Unsupported tags and attributes</th>
</tr>
<tr>
<td>meta-keyword tag</td>
<td>
<code>&lt;meta name="keywords" content="..."&gt;</code>
        The meta-keyword tag is not used by Google Search, and it has no effect on indexing and
        ranking at all.</td>
</tr>
<tr>
<td>HTML tag <code>lang</code> attributes</td>
<td>Google Search detects the language of a page
      based on the textual content of the page. It doesn't rely on code annotations such as the
      <code>lang</code>.</td>
</tr>
<tr>
<td>
<code>next</code> and <code>prev</code> <code>rel</code> attribute values
      </td>
<td>
<devsite-code><pre>&lt;link rel="next" href="..."&gt;</pre></devsite-code>
<devsite-code><pre>&lt;link rel="prev" href="..."&gt;</pre></devsite-code>
<p>
          Google no longer uses these HTML <code>&lt;link&gt;</code> tags, and they have no effect on
          indexing.
        </p>
</td>
</tr>
<tr>
<td>
<h3 id="nositelinkssearchbox">nositelinkssearchbox</h3>
</td>
<td>
<devsite-code><pre>&lt;meta name="google" content="nositelinkssearchbox"&gt;</pre></devsite-code>
<p>
          The <code>nositelinkssearchbox</code> rule is no longer used by Google Search to control
          whether the sitelink search box is shown for a given page, as the feature no longer exists.
        </p>
</td>
</tr>
</tbody>
</table>
</devsite-expandable>

<devsite-hats-survey></devsite-hats-survey>
