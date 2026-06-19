---
source: "https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting"
title: "Fix canonicalization issues"
last_updated: "2025-12-18 UTC"
fetched_at: "2026-06-19"
---

# Fix canonicalization issues

> Source: https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting
> Last updated: 2025-12-18 UTC
> Fetched: 2026-06-19

<p>
  Use the
  <a href="https://support.google.com/webmasters/answer/9012289#google-selected-canonical">URL Inspection tool</a>
  to check
  <a href="https://developers.google.com/search/docs/crawling-indexing/canonicalization">which page Google considers canonical</a>.
  Even if you explicitly designate a canonical page, Google might choose a different canonical
  for various reasons, such as the quality of the content. Before troubleshooting, think about
  whether the Google-selected canonical makes more sense than your preferred canonical URL for
  your users coming from Google Search.
</p>

<p>
  There are various reasons why the selected canonical URL differs from the canonical URL you'd
  prefer to see in Search. The most common issues are:
</p>

<table>
<tr><th>Common canonicalization issues</th></tr>
<tr>
<td><h2 id="language-variants-without-localized-annotations">Language variants without localized annotations</h2></td>
<td>
      If you have multiple websites that serve substantially the same content localized to
      different users around the world, be sure to
      <a href="https://developers.google.com/search/docs/specialty/international">follow our guidelines for localized sites</a>.
      For example, if you have different sites for your English-speaking users in the United
      States, United Kingdom, and Australia respectively, but the content is the same, adding
      <code>hreflang</code> annotations to your pages can help the right pages surface for users
      in different regions.
    </td>
</tr>
<tr>
<td><h2 id="incorrect-canonical-elements">Incorrect canonical elements</h2></td>
<td>
      Some content management systems (CMS) or CMS plugins can make incorrect use of
      canonicalization techniques to point to undesired URLs. Check your HTML with your browser's
      developer tools to see if so. If your site is indicating an unexpected canonical URL
      preference, perhaps through incorrect use of <code>rel="canonical"</code> or a
      <code>3xx</code> redirect, contact your CMS provider and report this error to them.
    </td>
</tr>
<tr>
<td><h2 id="misconfigured-servers">Misconfigured servers</h2></td>
<td>
      Some hosting misconfigurations may cause unexpected cross-domain URL selection. For example:
      <ul>
<li>
          A server may be misconfigured to return content from <code>example.com</code> in
          response to a request for a URL on <code>other.example</code>
</li>
<li>
          Two unrelated web servers may return identical
          <a href="https://developers.google.com/search/docs/crawling-indexing/troubleshoot-crawling-errors#soft-404-errors"><code>soft 404</code> pages</a>
          that Google fails to identify as error pages. If you notice this is the case, get
          in touch with your hosting provider.
        </li>
</ul>
</td>
</tr>
<tr>
<td><h2 id="malicious-hacking">Malicious hacking</h2></td>
<td>
      Some attacks on websites introduce code that returns an HTTP
      <a href="https://developers.google.com/search/docs/crawling-indexing/301-redirects"><code>3xx</code> redirect</a>
      or inserts a cross-domain <code>rel="canonical"</code> <code>link</code> annotation
      into the HTML <code>&lt;head&gt;</code> or HTTP header, usually pointing to a URL
      hosting malicious or spammy content. In these cases, our algorithms may choose the
      malicious or spammy URL instead of the URL on the
      <a href="https://web.dev/articles/hacked">compromised website</a>.
    </td>
</tr>
<tr>
<td><h2 id="syndicated-content">Syndicated content</h2></td>
<td>
      The canonical link element is not recommended for those who want to avoid duplication by
      syndication partners, because the pages are often very different. The most effective
      solution is for partners to block indexing of your content. For more, see
      <a href="https://support.google.com/news/publisher-center/answer/9606800">Avoid article duplication in Google News</a>,
      which also has advice about blocking syndicated content from Google Search.
    </td>
</tr>
<tr>
<td><h2 id="a-copycat-website">A copycat website</h2></td>
<td>
      In rare situations, our algorithm may select a URL from an external site that is hosting
      your content without your permission. If you believe that another site is duplicating
      your content in violation of copyright law, you may contact the site's host to request
      removal. In addition, you can request that Google remove the infringing page from our
      search results by
      <a href="https://support.google.com/legal/answer/1120734">filing a request under the Digital Millennium Copyright Act</a>.
    </td>
</tr>
</table>

<p>
  Keep in mind that if a canonical URL is in a Search Console property that you don't own, you won't
  be able to see any of the traffic for your duplicate page.
</p>

<devsite-hats-survey></devsite-hats-survey>
