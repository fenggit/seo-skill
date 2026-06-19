---
source: "https://developers.google.com/search/docs/specialty/international/localized-versions"
title: "Tell Google about localized versions of your page"
last_updated: "2025-12-22 UTC"
fetched_at: "2026-06-19"
---

# Tell Google about localized versions of your page

> Source: https://developers.google.com/search/docs/specialty/international/localized-versions
> Last updated: 2025-12-22 UTC
> Fetched: 2026-06-19

<p>If you have multiple versions of a page for different languages or regions, tell Google about these different variations. Doing so will help Google Search point users to the most appropriate version of your page by language or region.</p>

<p>Note that even without taking action, Google might still find alternate language versions of your page, but it is usually best for you to explicitly indicate your language- or region-specific pages.</p>

<p>Some example scenarios where indicating alternate pages is recommended:</p>

<ul>
<li>If you <b>keep the main content in a single language</b> and <b>translate only the template</b>, such as the navigation and footer. Pages that feature user-generated content, like forums, typically do this.</li>
<li>If your content has <b>small regional variations</b> with similar content, in a single language. For example, you might have English-language content targeted to the US, GB, and Ireland.</li>
<li>If your site content is <b>fully translated into multiple languages</b>. For example, you have both German and English versions of each page.</li>
</ul>

<p>Localized versions of a page are only considered <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">duplicates</a> if the main content of the page remains untranslated.</p>

<h2 id="methods-for-indicating-your-alternate-pages">Methods for indicating your alternate pages</h2>

<p>There are three ways to indicate multiple language/locale versions of a page to Google:</p>

<ul>
<li><a href="https://developers.google.com#html">HTML</a></li>
<li><a href="https://developers.google.com#http">HTTP Headers</a></li>
<li><a href="https://developers.google.com#sitemap">Sitemap</a></li>
</ul>

<p>
      The three methods are equivalent from Google's perspective and you can choose the method
      that's the most convenient for your site. While you can use all three methods at the same
      time, there's no benefit in Search (in fact, it maybe be much harder to manage three
      implementations instead of just picking one).
    </p>

<p>
      Use <code>hreflang</code> to tell Google about the variations of your content, so that we can
      understand that these pages are localized variations of the same content. Google doesn't use
      <code>hreflang</code> or the HTML <code>lang</code> attribute to detect the language of a
      page; instead, we use algorithms to determine the language.
    </p>

<h3 id="all-method-guidelines">Guidelines for all methods</h3>

<ul>
<li>Each language version must list itself <b>as well as</b> all other language versions.</li>
<li>Alternate URLs must be fully-qualified, including the transport method (http/https), so:<br/>
<code>https://example.com/foo</code>, <b>not</b> <code>//example.com/foo</code> or <code>/foo</code></li>
<li>Alternate URLs do not need to be in the same domain.</li>
<li>
  If you have several alternate URLs targeted at users with the same language but in different
  locales, it's a good idea to also provide a catchall URL for geographically unspecified users of
  that language. For example, if you have specific URLs for English speakers in Ireland
  (<code>en-ie</code>), Canada (<code>en-ca</code>), and Australia (<code>en-au</code>), provide a
  generic English (<code>en</code>) page for searchers in the US, UK, and all other English-speaking
  locations. It can be one of the specific pages, if you choose.
</li>
<li>If two pages don't both point to each other, the tags will be ignored. This is so that someone on another site can't arbitrarily create a tag naming itself as an alternative version of one of your pages.</li>
<li>If it becomes difficult to maintain a complete set of bidirectional links for every language, you can omit some languages on some pages; Google will still process the ones that point to each other. However, it is important to link newly expanded language pages bidirectionally to the originating/dominant language(s). For example, if your site was originally created in French with URLs on <code>.fr</code>, it's more important to bidirectionally link newer Mexican (<code>.mx</code>) and Spanish (<code>.es</code>) pages to your strong <code>.fr</code> presence, rather than to bidirectionally link your new Spanish language variant pages (<code>.mx</code> and <code>.es</code>) to each other.</li>
<li>Consider adding a fallback page for unmatched languages, especially on language/country selectors or auto-redirecting home pages. Use the <a href="https://developers.google.com#xdefault">the <code>x-default</code> value</a>:<br/>
<code>&lt;link rel="alternate" href="https://example.com/" hreflang="x-default" /&gt;</code></li>
</ul>

<h3 id="html">HTML tags</h3>

<p>
      Add <code>&lt;link rel="alternate" hreflang="<var>lang_code</var>"... &gt;</code> elements to
      your page header to tell Google all of the language and region variants of a page. This is
      useful if you don't have a sitemap or the ability to specify HTTP response headers for your
      site.
    </p>

<p>
      For each variation of the page, include a set of <code>&lt;link&gt;</code> elements in the
      <code>&lt;head&gt;</code> element, one link for each page variant <b>including itself</b>. The
      set of links is identical for every version of the page.
      <a href="https://developers.google.com#all-method-guidelines">See the additional guidelines.</a>
</p>

<p>Here is the syntax of each <code>link</code> element:</p>

<devsite-code><pre>&lt;link rel="alternate" hreflang="<var><a href="https://developers.google.com#language-codes">lang_code</a></var>" href="<var>url_of_page</var>" /&gt;</pre></devsite-code>

<table>
<tr>
<th>Syntax</th>
</tr>
<tr>
<td><code>lang_code</code></td>
<td>
          A <a href="https://developers.google.com#language-codes">supported language/region code</a> targeted by this version of
          the page, or <code>x-default</code> to match any language not explicitly listed by an
          <code>hreflang</code> tag on the page.
        </td>
</tr>
<tr>
<td><code>url_of_page</code></td>
<td>
          The fully-qualified URL for the version of this page for the specified language/region.
        </td>
</tr>
</table>

<p>
  The <code>&lt;link&gt;</code> tags must be inside a
  <a href="https://developers.google.com/search/docs/crawling-indexing/valid-page-metadata">well-formed <code>&lt;head&gt;</code> section</a>
  of the HTML. If in doubt, paste code from your rendered page into an
  <a href="https://validator.w3.org/">HTML validator</a> to ensure that the
  links are inside the <code>&lt;head&gt;</code> element. Additionally, don't combine
  <code>link</code> tags for alternate representations of the document; for example don't combine
  <code>hreflang</code> annotations with other attributes such as <code>media</code> in a single
  <code>&lt;link&gt;</code> tag.
</p>

<h4 id="example">Example</h4>

<p>Example Widgets, Inc has a website that serves users in the USA, UK, and Germany. The following URLs contain substantially the same content, but with regional variations:</p>

<table>
<tr>
<th>URLs with regional variations</th>
</tr>
<tr>
<td><code>https://en.example.com/page.html</code></td>
<td>Generic English language home page that contains information about fees for shipping internationally from the USA.</td>
</tr>
<tr>
<td><code>https://en-gb.example.com/page.html</code></td>
<td>UK home page that displays prices in pounds sterling.</td>
</tr>
<tr>
<td><code>https://en-us.example.com/page.html</code></td>
<td>US home page that displays prices in US dollars.</td>
</tr>
<tr>
<td><code>https://de.example.com/page.html</code></td>
<td>German language home page.</td>
</tr>
<tr>
<td><code>https://www.example.com/</code></td>
<td>Default page that doesn't target any language or locale; it has selectors to let users pick their language and region.</td>
</tr>
</table>

<p>Note that the language-specific subdomains in these URLs (<code>en</code>, <code>en-gb</code>, <code>en-us</code>, <code>de</code>) are not used by Google to determine the target audience for the page; you must explicitly map the target audience.</p>

<p>Here is the HTML that would be in the <code>&lt;head&gt;</code> section of all the pages listed in the <a href="https://developers.google.com#regional-variations-table">URLs with regional variations table</a>. It would direct US, UK, generic English speakers, and German speakers to localized pages, and all others to a generic home page. Google Search returns the appropriate result for the user, according to their browser settings.</p>

<devsite-code><pre>&lt;head&gt;
 &lt;title&gt;Widgets, Inc&lt;/title&gt;
  &lt;link rel="alternate" hreflang="en-gb"
       href="https://en-gb.example.com/page.html" /&gt;
  &lt;link rel="alternate" hreflang="en-us"
       href="https://en-us.example.com/page.html" /&gt;
  &lt;link rel="alternate" hreflang="en"
       href="https://en.example.com/page.html" /&gt;
  &lt;link rel="alternate" hreflang="de"
       href="https://de.example.com/page.html" /&gt;
 &lt;link rel="alternate" hreflang="x-default"
       href="https://www.example.com/" /&gt;
&lt;/head&gt;</pre></devsite-code>

<h3 id="http">HTTP Headers</h3>

<p>You can return an <a href="https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers">HTTP header</a> with your page's GET response to tell Google about all of the language and region variants of a page. This is useful for non-HTML files (like PDFs).</p>

<p>Here is the format of the header:</p>

<devsite-code><pre>Link: &lt;<var>url1</var>&gt;; rel="alternate"; hreflang="<a href="https://developers.google.com#language-codes"><var>lang_code_1</var></a>", &lt;<var>url2</var>&gt;; rel="alternate"; hreflang="<a href="https://developers.google.com#language-codes"><var>lang_code_2</var></a>", ...</pre></devsite-code>

<table>
<tr>
<th>Syntax</th>
</tr>
<tr>
<td><code>&lt;url_x&gt;</code></td>
<td>The fully-qualified URL of the alternate page corresponding to the locale string assigned
        to the associated <code>hreflang</code> attribute. The URL must include surrounding <code>&lt;</code> and
        <code>&gt;</code> marks. <b>Example:</b> <code>&lt;https://www.google.com&gt;</code></td>
</tr>
<tr>
<td><code>lang_code_x</code></td>
<td>A <a href="https://developers.google.com#language-codes">supported language/region code</a> targeted by this version of
        the page, or <code>x-default</code> to matches any language not explicitly listed by an
        <code>hreflang</code> tag on the page.</td>
</tr>
</table>

<p>You must specify a set of <code>&lt;url&gt;</code>, <code>rel="alternate"</code>, and <code>hreflang</code> values for every version of the page <b>including the requested version</b>, separated by a comma as shown in the following example. The <code>Link:</code> header returned for every version of a page is identical. <a href="https://developers.google.com#all-method-guidelines">See the additional guidelines.</a></p>

<h4 id="example_1">Example</h4>

<p>Here is an example <code>Link:</code> header returned by a site that has three versions of a PDF file: one for English speakers, one for German speakers from Switzerland, and one for all other German speakers:</p>

<devsite-code><pre>
Link: &lt;https://example.com/file.pdf&gt;; rel="alternate"; hreflang="en",
      &lt;https://de-ch.example.com/file.pdf&gt;; rel="alternate"; hreflang="de-ch",
      &lt;https://de.example.com/file.pdf&gt;; rel="alternate"; hreflang="de"</pre></devsite-code>

<h3 id="sitemap">Sitemap</h3>

<p>
      You can use an <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview">XML sitemap</a> to tell Google all
      of the language and region variants for each URL. To do so, add a <code>&lt;loc&gt;</code>
      element specifying a single URL, with child <code>&lt;xhtml:link&gt;</code> entries listing
      every language/locale variant of the page including itself. Therefore if you have 3 versions
      of a page, your sitemap will have entries for the URLs of each version, and each entry will have 3 identical child entries.
    </p>

<p><b>Sitemap rules:</b></p>

<ul>
<li>
        Specify the xhtml namespace as follows:
        <devsite-code><pre>xmlns:xhtml="http://www.w3.org/1999/xhtml"</pre></devsite-code>
</li>
<li>
        Create a separate <code>&lt;url&gt;</code> element for each URL as you would with any
        other sitemap.
      </li>
<li>
        Each <code>&lt;url&gt;</code> element must include a <code>&lt;loc&gt;</code> child
        indicating the page URL.
      </li>
<li>
        Each <code>&lt;url&gt;</code> element must have a child element
        <code>&lt;xhtml:link rel="alternate" hreflang="<a href="https://developers.google.com#language-codes"><var>supported_language-code</var></a>"&gt;</code>
        that lists every alternate version of the page, <b>including itself</b>. The order of these
        child <code>&lt;xhtml:link&gt;</code> elements doesn't matter, though you might want to keep
        them in the same order to make them easier for you to check for mistakes. Child elements don't
        count towards the URL limit for sitemaps.
      </li>
<li>
        Upload the sitemap to a directory on your site that the sitemap is applicable to. Keep in
        mind that a sitemap can only contain descendant URLs of the directory where the sitemap is
        hosted from.
      </li>
<li>Our <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">documentation on sitemaps</a>
        also applies to the sitemap extensions. Make sure to follow
        <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap#general-guidelines">general sitemap guidelines</a>.</li>
<li><a href="https://developers.google.com#all-method-guidelines">See the additional guidelines.</a></li>
</ul>

<h4 id="example_2">Example</h4>

<p>Here is an English language page targeted at English speakers worldwide, with equivalent versions
  of this page targeted at German speakers worldwide and German speakers located in Switzerland. Here
  are all the URLs present on your site:</p>

<ul>
<li><code>www.example.com/english/page.html</code> targeted at English speakers.</li>
<li><code>www.example.de/deutsch/page.html</code> targeted at German speakers.</li>
<li><code>www.example.de/schweiz-deutsch/page.html</code> targeted at German speakers in Switzerland.</li>
</ul>

<p>Here is the sitemap for those three pages:</p>

<devsite-code><pre>&lt;?xml version="1.0" encoding="UTF-8"?&gt;
&lt;urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
  xmlns:xhtml="http://www.w3.org/1999/xhtml"&gt;
  &lt;url&gt;
    &lt;loc&gt;https://www.example.com/english/page.html&lt;/loc&gt;
    &lt;xhtml:link
               rel="alternate"
               hreflang="de"
               href="https://www.example.de/deutsch/page.html"/&gt;
    &lt;xhtml:link
               rel="alternate"
               hreflang="de-ch"
               href="https://www.example.de/schweiz-deutsch/page.html"/&gt;
    &lt;xhtml:link
               rel="alternate"
               hreflang="en"
               href="https://www.example.com/english/page.html"/&gt;
  &lt;/url&gt;
  &lt;url&gt;
    &lt;loc&gt;https://www.example.de/deutsch/page.html&lt;/loc&gt;
    &lt;xhtml:link
               rel="alternate"
               hreflang="de"
               href="https://www.example.de/deutsch/page.html"/&gt;
    &lt;xhtml:link
               rel="alternate"
               hreflang="de-ch"
               href="https://www.example.de/schweiz-deutsch/page.html"/&gt;
    &lt;xhtml:link
               rel="alternate"
               hreflang="en"
               href="https://www.example.com/english/page.html"/&gt;
  &lt;/url&gt;
  &lt;url&gt;
    &lt;loc&gt;https://www.example.de/schweiz-deutsch/page.html&lt;/loc&gt;
    &lt;xhtml:link
               rel="alternate"
               hreflang="de"
               href="https://www.example.de/deutsch/page.html"/&gt;
    &lt;xhtml:link
               rel="alternate"
               hreflang="de-ch"
               href="https://www.example.de/schweiz-deutsch/page.html"/&gt;
    &lt;xhtml:link
               rel="alternate"
               hreflang="en"
               href="https://www.example.com/english/page.html"/&gt;
  &lt;/url&gt;
&lt;/urlset&gt;</pre></devsite-code>

<h2 id="language-codes">Supported language and region codes</h2>

<p>The <code>hreflang</code> attribute's value is comprised of one or optionally two values, separated
  by a dash. For example, <code>en-US</code>. The first code of the <code>hreflang</code> attribute is the language code
  (in <a href="https://en.wikipedia.org/wiki/List_of_ISO_639-1_codes">ISO 639-1</a> format)
  followed by an optional second code that represents the region code (in <a href="https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2">ISO 3166-1 Alpha 2</a>
  format) of an alternate URL. Only language codes listed in ISO 639-1 and region codes
  listed in ISO 3166-1 Alpha 2 are supported; other codes that aren't listed in those standards, such as es-419, aren't supported.</p>

<aside><b>Warning</b>: You can't specify the country code by itself. The first code
     stands for the language and Google doesn't automatically derive the language from a country code.
  </aside>

<p>
    To target different language speakers in Belgium, you might use the following language and region codes:</p>

<ul>
<li> <b>Good (German for users in Belgium)</b>: <code>de-be</code></li>
<li> <b>Good (Dutch for users in Belgium)</b>: <code>nl-be</code></li>
<li> <b>Good (French for users in Belgium)</b>: <code>fr-be</code></li>
<li> <b>Bad because the first code is for language (<code>be</code> is the Belarusian language code)</b>: <code>be</code></li>
</ul>

<p>To simplify your labeling, you can specify a language code by itself. For example:</p>

<ul>
<li><code>de</code>: German language content, independent of region</li>
<li><code>en-GB</code>: English language content, for users in the UK</li>
<li><code>de-ES</code>: German language content, for users in Spain</li>
</ul>

<p><b>For language script variations,</b> the proper script is derived from the country. For example, when using <code>zh-TW</code> for users in Taiwan, the language script is automatically derived (in this example: Chinese-Traditional). You can also specify the script itself explicitly using <a href="https://unicode.org/iso15924/iso15924-codes.html">ISO 15924</a>, like this:</p>

<ul>
<li><code>zh-Hant</code>: Chinese (Traditional)</li>
<li><code>zh-Hans</code>: Chinese (Simplified)</li>
</ul>

<p>
      Like with other language codes, you can also specify an optional region. For example,
      use <code>zh-Hans-US</code> to specify Chinese (Simplified) for users in the United States.
    </p>

<h3 id="xdefault">Use the <code>x-default</code> value for unmatched languages</h3>

<p>
      The reserved <code>x-default</code> value is used when no other language/region matches the
      user's browser setting. This value is recommended for specifying the fallback page for users
      whose language settings don't match any of your site's localized versions. While you can use
      the <code>x-default</code> value for any page, it was designed for language selector pages and
      so it will work best with those.
    </p>

<p>
      There's no need to specify a language code for the <code>x-default</code> value; the page is
      targeted to users whose language settings are unmatched on your site, thus the language of the
      page is irrelevant.
    </p>

<p>
      To implement the <code>hreflang="x-default"</code> annotation, add an additional
      <code>link</code> tag to the existing <code>hreflang</code> annotations, and set the
      <code>href</code> attribute to the URL where you want your users to land if your site doesn't
      support their language. For example, an HTML implementation may look like this:
    </p>

<devsite-code><pre>&lt;link rel="alternate" href="https://example.com/en-gb" hreflang="en-gb" /&gt;
&lt;link rel="alternate" href="https://example.com/en-us" hreflang="en-us" /&gt;
&lt;link rel="alternate" href="https://example.com/en-au" hreflang="en-au" /&gt;
<strong>&lt;link rel="alternate" href="https://example.com/country-selector" hreflang="x-default" /&gt;</strong></pre></devsite-code>

<h2 id="troubleshooting">Troubleshooting</h2>

<h3 id="common-mistakes">Common Mistakes</h3>

<p>Here are the most common mistakes with <code>hreflang</code> usage:</p>

<ul>
<li>
<b>Missing return links</b>: If page X links to page Y, page Y must link back to page X. If
        this is not the case for all pages that use <code>hreflang</code> annotations, those
        annotations may be ignored or not interpreted correctly. For example, considering this link
        on <code>https://de.example.com/index.html</code>:
        <devsite-code><pre>&lt;link rel="alternate" hreflang="en-gb" href="https://en-gb.example.com/index.html" /&gt;</pre></devsite-code>
        You must also have a <code>hreflang</code> link on
        <code>https://en-gb.example.com/index.html</code> that points back to the <code>de</code>
        version of the content:
        <devsite-code><pre>&lt;link rel="alternate" hreflang="de" href="https://de.example.com/index.html" /&gt;</pre></devsite-code>
</li>
<li>
<b>Incorrect language codes</b>: Make sure that all language codes you use identify the
        language (in ISO 639-1 format) and optionally the region (in ISO 3166-1 Alpha 2 format) of
        an alternate URL. Specifying the region alone is not valid.
      </li>
<li>
<b>Incorrect region codes</b>: Make sure you're using officially assigned code elements for
         the regions you're trying to identify (in
        <a href="https://en.wikipedia.org/wiki/ISO_3166-1_alpha-2">ISO 3166-1 Alpha 2 format</a>).
        If you use codes that are listed as reserved for something else, Google Search ignores that
        part of the annotation (for example, using <code>EU</code>, <code>UN</code>, or <code>UK</code>
        in <code>hreflang</code> annotations doesn't have an effect on Google Search).
      </li>
</ul>

<h3 id="debugging-hreflang-errors">Debugging <code>hreflang</code> errors</h3>

<p>
      There are many third-party tools available that you can use to debug <code>hreflang</code>
      annotations. Here are a few popular tools. These tools are not maintained or checked by
      Google.
    </p>

<ul>
<li>
<a href="https://www.aleydasolis.com/english/international-seo-tools/hreflang-tags-generator/">Aleyda Solis's <code>hreflang</code> tags generator tool</a>
        for generating or modifying <code>hreflang</code> tags.
      </li>
<li>
<a href="https://technicalseo.com/seo-tools/hreflang/">Merkle SEO <code>hreflang</code> tag testing tool</a>
        for validating <code>hreflang</code> tags on a single live page.
      </li>
</ul>

<devsite-hats-survey></devsite-hats-survey>
