---
source: "https://developers.google.com/search/docs/specialty/explicit/troubleshooting"
title: "What to do if your site is incorrectly flagged as explicit in Google Search results"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# What to do if your site is incorrectly flagged as explicit in Google Search results

> Source: https://developers.google.com/search/docs/specialty/explicit/troubleshooting
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Many users prefer not to have explicit content (such as sexually explicit and graphic violent
  content) shown in their search results, and Google's <a href="https://support.google.com/websearch/answer/510">SafeSearch settings</a>
  provide users with the ability to filter explicit content. However, sometimes our systems
  may flag other content as explicit (for example, content that's more nuanced or subtly suggestive
  in nature, such as: lingerie websites, sex education sites, massage sites, racy content), which
  means this content may be incorrectly filtered by SafeSearch. This guide explains how to figure
  out if your site is being incorrectly flagged as explicit in Google Search results, and how to
  resolve common mistakes.
</p>

<h2 id="determine-if-safesearch-is-filtering-your-website">Determine if SafeSearch is filtering your website</h2>

<p>
  First, check whether SafeSearch is filtering a few pages or your entire website, so you can better
  understand how the issue is manifesting and how to resolve it moving forward:
</p>

<ol>
<li><b>Check a particular page</b>. To determine if a specific page on your site is being identified as
    explicit:
    <ol>
<li><a href="https://support.google.com/websearch/answer/510">Confirm that SafeSearch is set to Off</a>.</li>
<li>Search for a term where you can find that page in search results.</li>
<li><a href="https://support.google.com/websearch/answer/510">Set SafeSearch to Filter</a>.
        If you don't see your page in the results anymore, it is likely being affected by SafeSearch
        filtering on this query.
      </li>
</ol>
</li>
<li><b>Check your site as a whole</b>: To determine if your entire site is being identified as
    explicit, use the <a href="https://developers.google.com/search/docs/monitor-debug/search-operators/all-search-site"><code>site:</code> search operator</a>
    to find your site in search results, then set SafeSearch to Filter. If you don't see your site
    anymore, then Google is filtering your site when SafeSearch is enabled.
  </li>
<li><b>Make changes on your site, as applicable</b>: Once you have a better idea of how the issue
    is manifesting, check the list of <a href="https://developers.google.com#common-mistakes">common mistakes</a>
    and resolve the applicable issues.
  </li>
<li><b>Request a review</b>: If you applied fixes, wait at least 2-3 months before
    <a href="https://support.google.com/webmasters/contact/safesearch_review">requesting a review</a>,
    as it can take up to 2-3 months for our classifiers to re-process your content. If your site has
    always <a href="https://developers.google.com/search/docs/specialty/explicit/guidelines">followed the guidance for optimizing your site</a>, you may
    request a review immediately.
    <aside>SafeSearch relies on automated systems, and we only overturn automatic
    decisions for cases where your site has clearly been incorrectly categorized by SafeSearch.</aside>
</li>
</ol>

<h2 id="common-mistakes">Resolve common mistakes</h2>

<p>
  Here are the most common mistakes that can cause sites to be incorrectly flagged as explicit:
</p>

<table>
<tbody>
<tr>
<th>
        Common mistakes
      </th>
</tr>
<tr>
<td>
<h3 id="adult-rating-meta">Adding the adult rating <code>meta</code> tag to content that's
          not sexually explicit</h3>
</td>
<td>
<p>
          Sometimes site owners apply the adult rating <code>meta</code> tag to pages that aren't sexually
          explicit. SafeSearch filters out all pages that use the adult rating <code>meta</code> tag, regardless of
          their content.
        </p>
<p>
          To fix, remove the <a href="https://developers.google.com/search/docs/crawling-indexing/special-tags#rating">adult rating <code>meta</code> tag</a>
          from pages that are not sexually explicit (the <a href="https://developers.google.com/search/docs/crawling-indexing/special-tags#meta-tags">adult rating <code>meta</code> tag</a>
          should only be used on pages that <em>are</em> sexually explicit).
        </p>
</td>
</tr>
<tr>
<td><h3 id="family-friendly-tag">Labeling videos that aren't explicit as not <code>family_friendly</code> in your video sitemap</h3>
</td>
<td>
<p>
          Sometimes site owners apply the <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps#family-friendly"><code>&lt;video:family_friendly&gt;</code> tag</a>
          too broadly, and SafeSearch filters out all pages that are not <code>family_friendly</code>,
          regardless of their content.
        </p>
<p>
          To fix, only apply the family friendly tag with a value of <code>no</code> if your content is
          sexually explicit or contains graphic violence.
        </p>
</td>
</tr>
<tr>
<td><h3 id="ugc-comments">Allowing all UGC comments without content moderation</h3>
</td>
<td>
<p>
          Be aware that your site might be deemed explicit if you allow users to write or upload
          explicit content with insufficient content moderation.
        </p>
<p>
          To fix, we recommend implementing measures to <a href="https://developers.google.com/search/docs/monitor-debug/prevent-abuse">prevent spammy UGC comments</a>
           and other content moderation best practices.
        </p>
</td>
</tr>
<tr>
<td><h3 id="age-gate">Restricting Googlebot with an age gate</h3></td>
<td>
<p>If you have an age gate and don't allow Googlebot to crawl without triggering that age
          gate, our systems might determine that your entire site seems explicit in nature and
          filter the entire site from search results, even if some pages might not be explicit.
        </p>
<p>
          To fix, be sure to <a href="https://developers.google.com/search/docs/specialty/explicit/guidelines#allow-googlebot-to-crawl">allow Googlebot to crawl without an age gate</a>
          restriction, follow <a href="https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials#mandatory-interstitials">our guidelines for mandatory interstitials</a>,
          and confirm that Googlebot is able to crawl without triggering any age gate by using the
          <a href="https://support.google.com/webmasters/answer/9012289#test_live_page">Live URL test</a>
          in Search Console.
        </p>
</td>
</tr>
<tr>
<td><h3 id="not-separating-explicit-pages">Not separating explicit pages from non-explicit pages</h3>
</td>
<td>
<p>
        If you have a large amount of sexually explicit content and don't group those pages on a
        separate domain or subdomain, our systems might determine that your entire site seems explicit.
      </p>
<p>
        To fix, we recommend <a href="https://developers.google.com/search/docs/specialty/explicit/guidelines#group-explicit-pages">grouping explicit pages in a separate domain or subdomain</a>.
      </p>
</td>
</tr>
</tbody>
</table>

<h2 id="troubleshooting">Troubleshooting</h2>

<p>
  If you've made changes and still find that your website is being incorrectly flagged as explicit,
  consider the following:
</p>

<ul>
<li>If you recently made the changes, our classifiers may need more time to process them. It can
    take up to 2-3 months.</li>
<li>Understand that if your website contains a significant amount of nudity or sexually explicit
    content (including computer generated), as well as graphic violence, the whole site may be
    classified as explicit and therefore won't display under the SafeSearch filter.</li>
<li>If you're blurring explicit images on a page, the page may still be deemed explicit if the
    images can be unblurred or if it leads to an unblurred image.</li>
<li>Note that explicit pages aren't eligible for some search features, such as rich results,
    featured snippets, or video previews, regardless of whether the SafeSearch filter is used. Learn
    more about <a href="https://support.google.com/websearch/answer/10622781#features_policies">Search feature policies</a>.
  </li>
</ul>

<devsite-hats-survey></devsite-hats-survey>
