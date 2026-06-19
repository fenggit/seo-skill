---
source: "https://developers.google.com/search/docs/appearance/structured-data/profile-page"
title: "Profile page ( ProfilePage ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Profile page ( ProfilePage ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/profile-page
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<img alt="An illustration of the discussions and forums feature" src="https://developers.google.com/static/search/docs/images/discussions-and-forums-rich-result.png"/>

<p><code>ProfilePage</code> markup is designed for any site where creators (either people or
  organizations) share first-hand perspectives. Adding this markup helps Google Search understand
  the creators that post in an online community, and show better content from that community in
  search results, including the <a href="https://blog.google/products/search/google-search-discussions-forums-news/">Discussions and Forums</a> feature.
</p>

<p>Other structured data features can link to pages with <code>ProfilePage</code> markup too. For example,
  <a href="https://developers.google.com/search/docs/appearance/structured-data/article">Article</a>
  and <a href="https://developers.google.com/search/docs/appearance/structured-data/recipe">Recipe</a> structured data have authors,
  and there are often several authors present in <a href="https://developers.google.com/search/docs/appearance/structured-data/discussion-forum">discussion forum</a>
  and <a href="https://developers.google.com/search/docs/appearance/structured-data/qapage">Q&amp;A page</a> structured data.
</p>

<h2 id="add-structured-data">
    How to add structured data
  </h2>

<p>
    Structured data is a standardized format for providing information about a page and classifying the page
    content. If you're new to structured data, you can learn more about
    <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">how structured data works</a>.
    </p>

<p>
    Here's an overview of how to build, test, and release structured data.</p>

<ol>
<li>Add the <a href="https://developers.google.com#structured-data-type-definitions">required properties</a>. Based on the
      format you're using, learn where to <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data#format-placement">insert structured data on the page</a>.
    <aside>
<b>Using a CMS?</b> It may be easier to use a plugin that's integrated into your CMS.
      <br/>
<b>Using JavaScript?</b> Learn how to
      <a href="https://developers.google.com/search/docs/appearance/structured-data/generate-structured-data-with-javascript">generate structured data with JavaScript</a>.</aside>
</li>
<li>Follow the <a href="https://developers.google.com#guidelines">guidelines</a>.</li>
<li>Validate your code using the
      <a href="https://search.google.com/test/rich-results">Rich Results Test</a>
      and fix any critical errors. Consider also fixing any non-critical issues that may be flagged
      in the tool, as they can help improve the quality of your structured data (however, this isn't necessary to be eligible for rich results). </li>
<li>Deploy a few pages that include your structured data and use the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a> to test how Google sees the page. Be sure that your page is
      accessible to Google and not blocked by a robots.txt file, the <code>noindex</code> tag, or
      login requirements. If the page looks okay, you can
      <a href="https://developers.google.com/search/docs/crawling-indexing/ask-google-to-recrawl">ask Google to recrawl your URLs</a>.
    <aside><b>Note</b>: Allow time for re-crawling and re-indexing. Remember that it
      may take several days after publishing a page for Google to find and crawl it.</aside>
</li>
<li>To keep Google informed of future changes, we recommend that you
      <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap">submit a sitemap</a>. You can automate this with the
      <a href="https://developers.google.com/webmaster-tools/v1/sitemaps">Search Console Sitemap API</a>.</li>
</ol>

<h2 id="json-ld example">Examples</h2>

<p>Here's an example of a profile page with markup:</p>

<section>
<article>
<header>JSON-LD</header>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Angelo Huff on Cool Forum Platform&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "ProfilePage",
      "dateCreated": "2024-12-23T12:34:00-05:00",
      "dateModified": "2024-12-26T14:53:00-05:00",
      "mainEntity": {
        "@type": "Person",
        "name": "Angelo Huff",
        "alternateName": "ahuff23",
        "identifier": "123475623",
        "interactionStatistic": [{
          "@type": "InteractionCounter",
          "interactionType": "https://schema.org/FollowAction",
          "userInteractionCount": 1
        },{
          "@type": "InteractionCounter",
          "interactionType": "https://schema.org/LikeAction",
          "userInteractionCount": 5
        }],
        "agentInteractionStatistic": {
          "@type": "InteractionCounter",
          "interactionType": "https://schema.org/WriteAction",
          "userInteractionCount": 2346
        },
        "description": "Defender of Truth",
        "image": "https://example.com/avatars/ahuff23.jpg",
        "sameAs": [
          "https://www.example.com/real-angelo",
          "https://example.com/profile/therealangelohuff"
        ]
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Angelo Huff on Cool Forum Platform&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "ProfilePage",
      "dateCreated": "2024-12-23T12:34:00-05:00",
      "dateModified": "2024-12-26T14:53:00-05:00",
      "mainEntity": {
        "@type": "Person",
        "name": "Angelo Huff",
        "alternateName": "ahuff23",
        "identifier": "123475623",
        "interactionStatistic": [{
          "@type": "InteractionCounter",
          "interactionType": "https://schema.org/FollowAction",
          "userInteractionCount": 1
        },{
          "@type": "InteractionCounter",
          "interactionType": "https://schema.org/LikeAction",
          "userInteractionCount": 5
        }],
        "agentInteractionStatistic": {
          "@type": "InteractionCounter",
          "interactionType": "https://schema.org/WriteAction",
          "userInteractionCount": 2346
        },
        "description": "Defender of Truth",
        "image": "https://example.com/avatars/ahuff23.jpg",
        "sameAs": [
          "https://www.example.com/real-angelo",
          "https://example.com/profile/therealangelohuff"
        ]
      }
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
<article>
<header>Microdata</header>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Angelo Huff on Cool Forum Platform&lt;/title&gt;
  &lt;/head&gt;
  &lt;body itemtype="https://schema.org/ProfilePage" itemscope&gt;
    &lt;meta itemprop="dateCreated" content="2024-12-23T12:34:00-05:00" /&gt;
  	&lt;meta itemprop="dateModified" content="2024-12-26T14:53:00-05:00" /&gt;
    &lt;div itemprop="mainEntity" itemtype="https://schema.org/Person" itemscope&gt;
      &lt;div&gt;&lt;span itemprop="alternateName" id="handle"&gt;ahuff23&lt;/span&gt; (&lt;span itemprop="name" id="real-name"&gt;Angelo Huff&lt;/span&gt;)&lt;/div&gt;
      &lt;meta itemprop="identifier" content="123475623" /&gt;
      &lt;div itemprop="description"&gt;Defender of Truth&lt;/div&gt;
      &lt;img itemprop="image" src="https://example.com/avatars/ahuff23.jpg" /&gt;
      &lt;div&gt;Links: &lt;a itemprop="sameAs" href="https://www.therealangelohuff.com"&gt;Home Page&lt;/a&gt;&lt;br&gt;
                  &lt;a itemprop="sameAs" href="https://example.com/profile/therealangelohuff"&gt;Other Social Media Site&lt;/a&gt;&lt;/div&gt;
      &lt;div&gt;&lt;span itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
              &lt;span itemprop="userInteractionCount"&gt;5&lt;/span&gt;
              &lt;span itemprop="interactionType" content="https://schema.org/LikeAction"&gt;likes&lt;/span&gt;
           &lt;/span&gt;,
           &lt;span itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
              &lt;span itemprop="userInteractionCount"&gt;1&lt;/span&gt;
              &lt;span itemprop="interactionType" content="https://schema.org/FollowAction"&gt;follower&lt;/span&gt;
           &lt;/span&gt;, and
           &lt;span itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
              &lt;span itemprop="userInteractionCount"&gt;2346&lt;/span&gt;
              &lt;span itemprop="interactionType" content="https://schema.org/WriteAction"&gt;posts&lt;/span&gt;
           &lt;/span&gt;
       &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Angelo Huff on Cool Forum Platform&lt;/title&gt;
  &lt;/head&gt;
  &lt;body itemtype="https://schema.org/ProfilePage" itemscope&gt;
    &lt;meta itemprop="dateCreated" content="2024-12-23T12:34:00-05:00" /&gt;
  	&lt;meta itemprop="dateModified" content="2024-12-26T14:53:00-05:00" /&gt;
    &lt;div itemprop="mainEntity" itemtype="https://schema.org/Person" itemscope&gt;
      &lt;div&gt;&lt;span itemprop="alternateName" id="handle"&gt;ahuff23&lt;/span&gt; (&lt;span itemprop="name" id="real-name"&gt;Angelo Huff&lt;/span&gt;)&lt;/div&gt;
      &lt;meta itemprop="identifier" content="123475623" /&gt;
      &lt;div itemprop="description"&gt;Defender of Truth&lt;/div&gt;
      &lt;img itemprop="image" src="https://example.com/avatars/ahuff23.jpg" /&gt;
      &lt;div&gt;Links: &lt;a itemprop="sameAs" href="https://www.therealangelohuff.com"&gt;Home Page&lt;/a&gt;&lt;br&gt;
                  &lt;a itemprop="sameAs" href="https://example.com/profile/therealangelohuff"&gt;Other Social Media Site&lt;/a&gt;&lt;/div&gt;
      &lt;div&gt;&lt;span itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
              &lt;span itemprop="userInteractionCount"&gt;5&lt;/span&gt;
              &lt;span itemprop="interactionType" content="https://schema.org/LikeAction"&gt;likes&lt;/span&gt;
           &lt;/span&gt;,
           &lt;span itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
              &lt;span itemprop="userInteractionCount"&gt;1&lt;/span&gt;
              &lt;span itemprop="interactionType" content="https://schema.org/FollowAction"&gt;follower&lt;/span&gt;
           &lt;/span&gt;, and
           &lt;span itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
              &lt;span itemprop="userInteractionCount"&gt;2346&lt;/span&gt;
              &lt;span itemprop="interactionType" content="https://schema.org/WriteAction"&gt;posts&lt;/span&gt;
           &lt;/span&gt;
       &lt;/div&gt;
    &lt;/div&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
</section>

<h2 id="guidelines">Guidelines</h2>

<p>For your profile page structured data to be eligible for usage in Google Search, you must follow these
  guidelines:</p>

<ul>
<li> <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a> </li>
<li> <a href="https://developers.google.com/search/docs/essentials">Search Essentials</a> </li>
<li> <a href="https://developers.google.com#content-guidelines">Content Guidelines</a> </li>
<li> <a href="https://developers.google.com#technical-guidelines">Technical Guidelines</a> </li>
</ul>

<h3 id="content-guidelines">Content guidelines</h3>

<ul>
<li>The primary focus of the page must be a single person or organization that is
    affiliated with the overall website. Here are some examples of profile pages:
    <br/>
<p><b>Valid use cases</b>:</p>
<ul>
<li>A user profile page on a forum or social media site</li>
<li>An author page on a news site</li>
<li>An "About Me" page on a blog site</li>
<li>An employee page on a company website</li>
</ul>
<p><b>Invalid use cases</b>:</p>
<ul>
<li>The main home page of a store (usually contains lots of non-profile info)</li>
<li>An organization review site (the organization isn't associated with the website)</li>
</ul>
</li>
</ul>

<h3 id="technical-guidelines">Technical guidelines</h3>

<p>
  If the profile page also includes the creator's recent activity, you can include markup
  using URLs on those objects to reference the page with the full content and markup. For
  example, this is one possible markup structure:
</p>

<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": "ProfilePage",
  "mainEntity": {
    "@id": "#main-author",
    "@type": "Person",
    "name": "Marlo Smith"
  },
  "hasPart": [{
    "@type": "Article",
    "headline": "Things to see in NJ",
    "url": "https://example.com/things-to-see-nj",
    "datePublished": "2014-02-23T18:34:00Z",
    "author": { "@id": "#main-author" }
  }]
}</pre></devsite-code>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>You must include the required properties for your structured data to be eligible for display in search
  results. You can also include the recommended properties to add more information about your profile pages,
  which could provide a better user experience.</p>

<h3 id="review-properties"><code>ProfilePage</code></h3>

<p>The full definition of <code>ProfilePage</code> is available at
  <a href="https://schema.org/ProfilePage">schema.org/ProfilePage</a>.</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td>
<code>mainEntity</code>
</td>
<td><p><code><a href="https://schema.org/Person">Person</a></code> or
        <code><a href="https://schema.org/Organization">Organization</a></code></p>
<p>The person or organization that this profile page is about. This indicates that the primary
          focus of this page is information about this entity.</p>
<p>Try to use the correct type if that information is available (meaning, if you know whether
          the page represents an individual or an organization); otherwise, default to <code>Person</code>
          (for example, if it's an unknown type of account).
        </p>
</td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Recommended properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>dateCreated</code></td>
<td>
<p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time that the profile was created, if applicable, in
          <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601</a> date
          format.
        </p>
</td>
</tr>
<tr>
<td><code>dateModified</code></td>
<td>
<p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time that information in the profile was modified, if applicable, in
            <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601</a> date
            format. Ideally, this only represents human-edited metadata changes to the profile (for
            example, adding extra outlinks to places this profile is referenced wouldn't be a
            modification).
          </p>
</td>
</tr>
</tbody>
</table>

<h3 id="profile-target-specification"><code>Person</code> or <code>Organization</code></h3>

<p>Both <a href="https://schema.org/Person">schema.org/Person</a>
  and <a href="https://schema.org/Organization">schema.org/Organization</a>
  share common properties that are used by Google.</p>

<table>
<colgroup><col/></colgroup>
<thead><tr><th>Required properties</th></tr></thead>
<tbody>
<tr>
<td><code>name</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The primary way the person or organization is identified. We recommend using this field
          for real names (and <code>alternateName</code> for social media handles). However, you
          can use this field to specify a social media handle if that's the only way the person is
          identified on your site.</p>
<aside>If the <code>name</code> property isn't available, you can provide the
          <code>alternateName</code> property to fulfill this requirement.
      </aside></td>
</tr>
</tbody>
</table>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Recommended properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>agentInteractionStatistic</code></td>
<td>
<p><code><a href="https://schema.org/InteractionCounter">InteractionCounter</a></code></p>
<p>User statistics about the profile page entity's own behavior, if applicable.<p>
<p>Google recognizes the following <code>interactionTypes</code>:</p>
<ul>
<li><a href="https://schema.org/FollowAction">https://schema.org/FollowAction</a>:
            The number of other accounts being followed.</li>
<li><a href="https://schema.org/LikeAction">https://schema.org/LikeAction</a>:
            The number of likes (generally of other entity's posts).</li>
<li><a href="https://schema.org/WriteAction">https://schema.org/WriteAction</a>:
            The number of posts.</li>
<li><a href="https://schema.org/ShareAction">https://schema.org/ShareAction</a>:
            The number of reshares of posts.</li>
</ul>
</p></p></td>
</tr>
<tr>
<td><code>alternateName</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>An alternate public identifier, if applicable. For example, a social media handle if
          a person's real name is used in the <code>name</code> field.</p>
</td>
</tr>
<tr>
<td><code>description</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The user's byline or applicable credential, if applicable.</p>
</td>
</tr>
<tr>
<td><code>identifier</code></td>
<td>
<p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>Any unique identifier that's used within your site, if applicable. This could be an
          internal database ID that your site uses to identify a user even if their social media
          handle changes.</p>
</td>
</tr>
<tr>
<td><code>image</code></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code> or
        <code><a href="https://schema.org/ImageObject">ImageObject</a></code></p>
<p>The URL or <code>ImageObject</code> of a profile image of the creator, if applicable. If there are no
          images, don't include a default image, icon, or placeholder image in this field.</p>
<p>Additional image guidelines:
  <ul>
<li>Image URLs must be crawlable and indexable. To check if Google can access your URLs, use
      the <a href="https://support.google.com/webmasters/answer/9012289">URL Inspection tool</a>.</li>
<li>Images must represent the marked up content.</li>
<li>Images must be in a file format that's <a href="https://developers.google.com/search/docs/appearance/google-images#supported-image-formats">supported by Google Images</a>.</li>
<li>For best results, we recommend providing multiple high-resolution images (minimum of 50K pixels when
      multiplying width and height) with the following aspect ratios: 16x9, 4x3, and 1x1.</li>
</ul>
<p>For example:</p>
<devsite-code><pre>"image": [
  "https://example.com/photos/1x1/photo.jpg",
  "https://example.com/photos/4x3/photo.jpg",
  "https://example.com/photos/16x9/photo.jpg"
]</pre></devsite-code>
</p></td>
</tr>
<tr>
<td><code>interactionStatistic</code></td>
<td>
<p><code><a href="https://schema.org/InteractionCounter">InteractionCounter</a></code></p>
<p>User statistics applied to the profile page entity, if applicable. Only include stats
          about the platform that the profile page is hosted on (don't reference that the creator
          also has 100,000 followers on their home page).<p>
<p>Google recognizes the following <code>interactionTypes</code>:</p>
<ul>
<li><a href="https://schema.org/FollowAction">https://schema.org/FollowAction</a>:
            The number of followers.</li>
<li><a href="https://schema.org/LikeAction">https://schema.org/LikeAction</a>:
            The number of likes of this entity.</li>
<li><a href="https://schema.org/BefriendAction">https://schema.org/BefriendAction</a>:
            A bi-directional relationship.</li>
</ul>
</p>
</p></td>
</tr>
<tr>
<td><code>sameAs</code></td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>The URL to other external profiles or home pages for the profile, if applicable.</p>
</td>
</tr>
</tbody>
</table>

<h2 id="monitor">Monitor rich results with Search Console</h2>

<p>
   Search Console is a tool that helps you monitor how your pages perform in Google Search.
   You don't have to sign up for Search Console to be included in Google Search results,
   but it can help you understand and improve how Google sees your site. We
   recommend checking Search Console in the following cases:
  <ol>
<li><a href="https://developers.google.com#after-deploying">After deploying structured data for the first time</a></li>
<li><a href="https://developers.google.com#after-releasing">After releasing new templates or updating your code</a></li>
<li><a href="https://developers.google.com#analyzing-periodically">Analyzing traffic periodically</a></li>
</ol>

<h3 id="after-deploying">
    After deploying structured data for the first time
  </h3>
<p>
    After Google has indexed your pages, look for issues using the relevant
    <a href="https://support.google.com/webmasters/answer/7552505">Rich result status report</a>.
    Ideally, there will be an increase of valid items, and no increase in invalid items. If you find issues
    in your structured data:</p>
<ol>
<li><a href="https://developers.google.com#troubleshooting">Fix the invalid items</a>.</li>
<li><a href="https://support.google.com/webmasters/answer/9012289#test_live_page">Inspect a live URL</a> to check if the issue persists.</li>
<li><a href="https://support.google.com/webmasters/answer/13300208">Request validation</a> using the status report.</li>
</ol>
<h3 id="after-releasing">
    After releasing new templates or updating your code
  </h3>
     When you make significant changes to your website, monitor for increases in structured data invalid items.
  <ul>
<li>If you see an <b>increase in invalid items</b>, perhaps you rolled out a new template that doesn't work, or your site interacts with the existing
    template in a new and bad way.</li>
<li>If you see a <b>decrease in valid items</b> (not matched by an increase in invalid items), perhaps you are
      no longer embedding structured data in your pages. Use the <a href="https://support.google.com/webmasters/answer/9012289">
      URL Inspection tool</a> to learn what is causing the issue.</li>
</ul>
<h3 id="analyzing-periodically">
    Analyzing traffic periodically
  </h3>
    Analyze your Google Search traffic using the <a href="https://support.google.com/webmasters/answer/7576553">Performance Report</a>.
      The data will show you how often your page appears as a rich result in Search, how often users click on it and what is
      the average position you appear on search results. You can also automatically pull these
      results with the <a href="https://developers.google.com/webmaster-tools/search-console-api-original/v3/how-tos/search_analytics">Search Console API</a>.

  <h2 id="troubleshooting">Troubleshooting</h2>
<p>
    If you're having trouble implementing or debugging structured data, here are some resources that
    may help you.
  </p>
<ul>
<li>If you're using a content management system (CMS) or someone else is taking care of your site,
      ask them to help you. Make sure to forward any Search Console message that details the issue to them.</li>
<li>Google does not guarantee that features that consume structured data will show up in search results.
      For a list of common reasons why Google may not show your content in a rich result, see the
      <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General Structured Data Guidelines</a>.</li>
<li>You might have an error in your structured data. Check the
      <a href="https://support.google.com/webmasters/answer/13300873">list of structured data errors</a>
      and the <a href="https://support.google.com/webmasters/answer/9166415">Unparsable structured data report</a>.</li>
<li>If you received a structured data manual action against your page, the structured data on
      the page will be ignored (although the page can still appear in Google Search results). To fix
      <a href="https://support.google.com/webmasters/answer/9044175#zippy=%2Cstructured-data-issue">structured data issues</a>, use the <a href="https://support.google.com/webmasters/answer/9044175">Manual Actions report</a>.
    </li>
<li>Review the <a href="https://developers.google.com#guidelines">guidelines</a> again to identify if your content isn't compliant
      with the guidelines. The problem can be caused by either spammy content or spammy markup usage.
        However, the issue may not be a syntax issue, and so the Rich Results Test won't be able to
        identify these issues.
    </li>
<li><a href="https://support.google.com/webmasters/answer/13300208">Troubleshoot missing rich results / drop in total rich results</a>.</li>
<li>Allow time for re-crawling and re-indexing. Remember that it may take several days after
      publishing a page for Google to find and crawl it. For general questions about crawling and indexing, check the
      <a href="https://developers.google.com/search/help/crawling-index-faq">Google Search crawling and indexing FAQ</a>.
    </li>
<li>Post a question in the <a href="https://support.google.com/webmasters/community">Google Search Central forum</a>.</li>
</ul>
<devsite-hats-survey></devsite-hats-survey>
</p>
