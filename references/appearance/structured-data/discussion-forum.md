---
source: "https://developers.google.com/search/docs/appearance/structured-data/discussion-forum"
title: "Discussion forum ( DiscussionForumPosting ) structured data"
last_updated: "2026-03-24 UTC"
fetched_at: "2026-06-19"
---

# Discussion forum ( DiscussionForumPosting ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/discussion-forum
> Last updated: 2026-03-24 UTC
> Fetched: 2026-06-19

<img alt="An illustration of the discussions and forums feature" src="https://developers.google.com/static/search/docs/images/discussions-and-forums-rich-result.png"/>

<p>Discussion forum markup is designed for any forum-style site where people collectively share
  first-hand perspectives. When forum sites add this markup, Google Search can better identify online
  discussions across the web and make use of this markup in features such as
  <a href="https://blog.google/products/search/google-search-discussions-forums-news/">Discussions and Forums</a>.</p>

<aside><b>Does your forum follow a question and answer pattern?</b>
  Use <a href="https://developers.google.com/search/docs/appearance/structured-data/qapage">Q&amp;A markup</a> instead.
</aside>

<h2 id="using-with-forums">How to use <code>DiscussionForumPosting</code> within a forum</h2>

<p>In general, we recommend nesting comments under the post they relate to.
   If the forum has its own threading structure, use a tree of comments to represent its structure:
</p>

<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": "DiscussionForumPosting",
  "headline": "Very Popular Thread",
  ...
  "comment": [{
    "@type": "Comment",
    "text": "This should not be this popular",
    ...
    "comment": [{
      "@type": "Comment",
      "text": "Yes it should",
      ...
    }]
  }]
}</pre></devsite-code>

<p>If it's more linear in nature (for example, an original post followed by a series of replies),
  nest them all under the original post as comments. Ideally, later pages of content in multi-page forums
  include the original post with the main page URL:
</p>

<devsite-code><pre>{
  // JSON-LD on non-threaded forum at https://example.com/post/very-popular-thread/14
  "@context": "https://schema.org",
  "@type": "DiscussionForumPosting",
  "headline": "Very Popular Thread", // Only the headline/topic is explicitly present
  "url": "https://example.com/post/very-popular-thread",
  ...
  "comment": [{
    "@type": "Comment",
    "text": "First Post on this Page",
    ...
  },{
    "@type": "Comment",
    "text": "Second Post on this Page",
    ...
  }]
}</pre></devsite-code>

<p>If the URL is primarily about a single post, use <a href="https://schema.org/mainEntity"><code>mainEntity</code></a>
  (or <a href="https://schema.org/mainEntityOfPage"><code>mainEntityOfPage</code></a>) to identify the primary
  <code>DiscussionForumPosting</code>:
</p>

<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": "WebPage",
  "url": "https://example.com/post/very-popular-thread",
  "mainEntity": {
    "@type": "DiscussionForumPosting"
    ...
  }
}</pre></devsite-code>

<p>For web pages that have a list of posts (for example, on a profile, topic, or category page),
  it's common that they don't have all the information present on the same page and require the user
  to click to get the extra information (like replies). It's up to you whether you choose to include
  only the information that is present on the page (and include the URL to the discussion-specific
  posting).
</p>

<p><strong>Don't mark one post on the page as a main entity if it's not a discussion page for the
  post</strong>. To show that pages are a related set of posts, it might be useful to attach them
  all to a
  <a href="https://schema.org/Collection"><code>Collection</code></a>
  or <a href="https://schema.org/ItemList"><code>ItemList</code></a> .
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

<p>The following markup example shows a non-threaded, linear forum page:</p>

<section>
<article>
<header>JSON-LD</header>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;I went to the concert!&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "DiscussionForumPosting",
      "mainEntityOfPage": "https://example.com/post/very-popular-thread",
      "headline": "I went to the concert!",
      "text": "Look at how cool this concert was!",
      "video": {
        "@type": "VideoObject",
        "contentUrl": "https://example.com/media/super-cool-concert.mp4",
        "name": "Video of concert",
        "uploadDate": "2024-03-01T06:34:34+02:00",
        "thumbnailUrl": "https://example.com/media/super-cool-concert-snap.jpg"
      },
      "url": "https://example.com/post/very-popular-thread",
      "author": {
        "@type": "Person",
        "name": "Katie Pope",
        "url": "https://example.com/user/katie-pope",
        "agentInteractionStatistic": {
          "@type": "InteractionCounter",
          "interactionType": "https://schema.org/WriteAction",
          "userInteractionCount": 8
        }
      },
      "datePublished": "2024-03-01T08:34:34+02:00",
      "interactionStatistic": {
        "@type": "InteractionCounter",
        "interactionType": "https://schema.org/LikeAction",
        "userInteractionCount": 27
      },
      "comment": [{
        "@type": "Comment",
        "text": "Who's the person you're with?",
        "author": {
          "@type": "Person",
          "name": "Saul Douglas",
          "url": "https://example.com/user/saul-douglas",
          "agentInteractionStatistic": {
            "@type": "InteractionCounter",
            "interactionType": "https://schema.org/WriteAction",
            "userInteractionCount": 167
          }
        },
        "datePublished": "2024-03-01T09:46:02+02:00"
      },{
        "@type": "Comment",
        "text": "That's my mom, isn't she cool?",
        "author": {
          "@type": "Person",
          "name": "Katie Pope",
          "url": "https://example.com/user/katie-pope",
          "agentInteractionStatistic": {
            "@type": "InteractionCounter",
            "interactionType": "https://schema.org/WriteAction",
            "userInteractionCount": 8
          }
        },
        "datePublished": "2024-03-01T09:50:25+02:00",
        "interactionStatistic": {
          "@type": "InteractionCounter",
          "interactionType": "https://schema.org/LikeAction",
          "userInteractionCount": 7
        }
      }]
    }
  &lt;/script&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;I went to the concert!&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "DiscussionForumPosting",
      "mainEntityOfPage": "https://example.com/post/very-popular-thread",
      "headline": "I went to the concert!",
      "text": "Look at how cool this concert was!",
      "video": {
        "@type": "VideoObject",
        "contentUrl": "https://example.com/media/super-cool-concert.mp4",
        "name": "Video of concert",
        "uploadDate": "2024-03-01T06:34:34+02:00",
        "thumbnailUrl": "https://example.com/media/super-cool-concert-snap.jpg"
      },
      "url": "https://example.com/post/very-popular-thread",
      "author": {
        "@type": "Person",
        "name": "Katie Pope",
        "url": "https://example.com/user/katie-pope",
        "agentInteractionStatistic": {
          "@type": "InteractionCounter",
          "interactionType": "https://schema.org/WriteAction",
          "userInteractionCount": 8
        }
      },
      "datePublished": "2024-03-01T08:34:34+02:00",
      "interactionStatistic": {
        "@type": "InteractionCounter",
        "interactionType": "https://schema.org/LikeAction",
        "userInteractionCount": 27
      },
      "comment": [{
        "@type": "Comment",
        "text": "Who's the person you're with?",
        "author": {
          "@type": "Person",
          "name": "Saul Douglas",
          "url": "https://example.com/user/saul-douglas",
          "agentInteractionStatistic": {
            "@type": "InteractionCounter",
            "interactionType": "https://schema.org/WriteAction",
            "userInteractionCount": 167
          }
        },
        "datePublished": "2024-03-01T09:46:02+02:00"
      },{
        "@type": "Comment",
        "text": "That's my mom, isn't she cool?",
        "author": {
          "@type": "Person",
          "name": "Katie Pope",
          "url": "https://example.com/user/katie-pope",
          "agentInteractionStatistic": {
            "@type": "InteractionCounter",
            "interactionType": "https://schema.org/WriteAction",
            "userInteractionCount": 8
          }
        },
        "datePublished": "2024-03-01T09:50:25+02:00",
        "interactionStatistic": {
          "@type": "InteractionCounter",
          "interactionType": "https://schema.org/LikeAction",
          "userInteractionCount": 7
        }
      }]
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
    &lt;body&gt;
      &lt;div id="main-post" itemtype="https://schema.org/DiscussionForumPosting" itemscope&gt;
        &lt;meta itemprop="mainEntityOfPage" content="https://example.com/post/very-popular-thread" /&gt;
        &lt;meta itemprop="url" content="https://example.com/post/very-popular-thread" /&gt;
        &lt;div class="author-block" itemprop="author" itemtype="https://schema.org/Person" itemscope&gt;
          &lt;div&gt;&lt;a href="https://example.com/user/katie-pope" itemprop="url"&gt;&lt;span itemprop="name"&gt;Katie Pope&lt;/span&gt;&lt;/a&gt;&lt;/div&gt;
          &lt;div itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
            &lt;span itemprop="userInteractionCount"&gt;8&lt;/span&gt;
            &lt;span itemprop="interactionType" content="https://schema.org/WriteAction"&gt;posts&lt;/span&gt;
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div itemprop="datePublished" content="2024-03-01T08:34:34+02:00"&gt;March 1&lt;/div&gt;
        &lt;div itemprop="headline"&gt;I went to the concert!&lt;/div&gt;
        &lt;div&gt;
          &lt;div itemprop="video" itemtype="https://schema.org/VideoObject" itemscope&gt;
            &lt;meta itemprop="name" content="Video of concert" /&gt;
            &lt;meta itemprop="contentUrl" content="https://example.com/media/super-cool-concert.mp4" /&gt;
            &lt;meta itemprop="uploadDate" content="2024-03-01T06:34:34+02:00" /&gt;
            &lt;meta itemprop="thumbnailUrl" content="https://example.com/media/super-cool-concert-snap.jpg" /&gt;
          &lt;/div&gt;
          &lt;span itemprop="text"&gt;Look at how cool this concert was!&lt;/span&gt;
        &lt;/div&gt;
        &lt;div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
          &lt;span itemprop="userInteractionCount"&gt;27&lt;/span&gt;
          &lt;span itemprop="interactionType" content="https://schema.org/LikeAction"&gt;likes&lt;/span&gt;
        &lt;/div&gt;
        &lt;div id="comment-1" itemprop="comment" itemtype="https://schema.org/Comment" itemscope&gt;
          &lt;div class="author-block" itemprop="author" itemtype="https://schema.org/Person" itemscope&gt;
            &lt;div&gt;&lt;a href="https://example.com/user/saul-douglas" itemprop="url"&gt;&lt;span itemprop="name"&gt;Saul Douglas&lt;/span&gt;&lt;/a&gt;&lt;/div&gt;
            &lt;div itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
              &lt;span itemprop="userInteractionCount"&gt;167&lt;/span&gt;
              &lt;span itemprop="interactionType" content="https://schema.org/WriteAction"&gt;posts&lt;/span&gt;
            &lt;/div&gt;
          &lt;/div&gt;
          &lt;div itemprop="datePublished" content="2024-03-01T09:46:02+02:00"&gt;March 1&lt;/div&gt;
          &lt;div&gt;
            &lt;span itemprop="text"&gt;Who's the person you're with?&lt;/span&gt;
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div id="comment-2" itemprop="comment" itemtype="https://schema.org/Comment" itemscope&gt;
          &lt;div class="author-block" itemprop="author" itemtype="https://schema.org/Person" itemscope&gt;
            &lt;div&gt;&lt;a href="https://example.com/user/katie-pope" itemprop="url"&gt;&lt;span itemprop="name"&gt;Katie Pope&lt;/span&gt;&lt;/a&gt;&lt;/div&gt;
            &lt;div itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
              &lt;span itemprop="userInteractionCount"&gt;8&lt;/span&gt;
              &lt;span itemprop="interactionType" content="https://schema.org/WriteAction"&gt;posts&lt;/span&gt;
            &lt;/div&gt;
          &lt;/div&gt;
          &lt;div itemprop="datePublished" content="2024-03-01T09:50:25+02:00"&gt;March 1&lt;/div&gt;
          &lt;div&gt;
            &lt;span itemprop="text"&gt;That's my mom, isn't she cool?&lt;/span&gt;
          &lt;/div&gt;
          &lt;div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
            &lt;span itemprop="userInteractionCount"&gt;7&lt;/span&gt;
            &lt;span itemprop="interactionType" content="https://schema.org/LikeAction"&gt;likes&lt;/span&gt;
          &lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
    &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
    &lt;body&gt;
      &lt;div id="main-post" itemtype="https://schema.org/DiscussionForumPosting" itemscope&gt;
        &lt;meta itemprop="mainEntityOfPage" content="https://example.com/post/very-popular-thread" /&gt;
        &lt;meta itemprop="url" content="https://example.com/post/very-popular-thread" /&gt;
        &lt;div class="author-block" itemprop="author" itemtype="https://schema.org/Person" itemscope&gt;
          &lt;div&gt;&lt;a href="https://example.com/user/katie-pope" itemprop="url"&gt;&lt;span itemprop="name"&gt;Katie Pope&lt;/span&gt;&lt;/a&gt;&lt;/div&gt;
          &lt;div itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
            &lt;span itemprop="userInteractionCount"&gt;8&lt;/span&gt;
            &lt;span itemprop="interactionType" content="https://schema.org/WriteAction"&gt;posts&lt;/span&gt;
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div itemprop="datePublished" content="2024-03-01T08:34:34+02:00"&gt;March 1&lt;/div&gt;
        &lt;div itemprop="headline"&gt;I went to the concert!&lt;/div&gt;
        &lt;div&gt;
          &lt;div itemprop="video" itemtype="https://schema.org/VideoObject" itemscope&gt;
            &lt;meta itemprop="name" content="Video of concert" /&gt;
            &lt;meta itemprop="contentUrl" content="https://example.com/media/super-cool-concert.mp4" /&gt;
            &lt;meta itemprop="uploadDate" content="2024-03-01T06:34:34+02:00" /&gt;
            &lt;meta itemprop="thumbnailUrl" content="https://example.com/media/super-cool-concert-snap.jpg" /&gt;
          &lt;/div&gt;
          &lt;span itemprop="text"&gt;Look at how cool this concert was!&lt;/span&gt;
        &lt;/div&gt;
        &lt;div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
          &lt;span itemprop="userInteractionCount"&gt;27&lt;/span&gt;
          &lt;span itemprop="interactionType" content="https://schema.org/LikeAction"&gt;likes&lt;/span&gt;
        &lt;/div&gt;
        &lt;div id="comment-1" itemprop="comment" itemtype="https://schema.org/Comment" itemscope&gt;
          &lt;div class="author-block" itemprop="author" itemtype="https://schema.org/Person" itemscope&gt;
            &lt;div&gt;&lt;a href="https://example.com/user/saul-douglas" itemprop="url"&gt;&lt;span itemprop="name"&gt;Saul Douglas&lt;/span&gt;&lt;/a&gt;&lt;/div&gt;
            &lt;div itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
              &lt;span itemprop="userInteractionCount"&gt;167&lt;/span&gt;
              &lt;span itemprop="interactionType" content="https://schema.org/WriteAction"&gt;posts&lt;/span&gt;
            &lt;/div&gt;
          &lt;/div&gt;
          &lt;div itemprop="datePublished" content="2024-03-01T09:46:02+02:00"&gt;March 1&lt;/div&gt;
          &lt;div&gt;
            &lt;span itemprop="text"&gt;Who's the person you're with?&lt;/span&gt;
          &lt;/div&gt;
        &lt;/div&gt;
        &lt;div id="comment-2" itemprop="comment" itemtype="https://schema.org/Comment" itemscope&gt;
          &lt;div class="author-block" itemprop="author" itemtype="https://schema.org/Person" itemscope&gt;
            &lt;div&gt;&lt;a href="https://example.com/user/katie-pope" itemprop="url"&gt;&lt;span itemprop="name"&gt;Katie Pope&lt;/span&gt;&lt;/a&gt;&lt;/div&gt;
            &lt;div itemprop="agentInteractionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
              &lt;span itemprop="userInteractionCount"&gt;8&lt;/span&gt;
              &lt;span itemprop="interactionType" content="https://schema.org/WriteAction"&gt;posts&lt;/span&gt;
            &lt;/div&gt;
          &lt;/div&gt;
          &lt;div itemprop="datePublished" content="2024-03-01T09:50:25+02:00"&gt;March 1&lt;/div&gt;
          &lt;div&gt;
            &lt;span itemprop="text"&gt;That's my mom, isn't she cool?&lt;/span&gt;
          &lt;/div&gt;
          &lt;div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
            &lt;span itemprop="userInteractionCount"&gt;7&lt;/span&gt;
            &lt;span itemprop="interactionType" content="https://schema.org/LikeAction"&gt;likes&lt;/span&gt;
          &lt;/div&gt;
        &lt;/div&gt;
      &lt;/div&gt;
    &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
</section>

<h2 id="guidelines">Guidelines</h2>

<p>For your discussion forum structured data to be eligible for usage in Google Search, you must follow these
  guidelines:</p>

<ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com#content-guidelines">Content Guidelines</a></li>
<li><a href="https://developers.google.com#technical-guidelines">Technical Guidelines</a></li>
</ul>

<h3 id="content-guidelines">Content guidelines</h3>

<ul>
<li>Only use <code>DiscussionForumPosting</code> markup to describe a user-generated post on a
    website. Don't use this markup for content that's primarily authored by the publishers of
    the website or their agents.</li>
<li>If your site is more like a generic social media platform, you can use <code>SocialMediaPosting</code>, which is the parent type of
    <code>DiscussionForumPosting</code>, with the same requirements.</li>
<li>While we encourage valid markup of other types (<code>Article</code>, <code>ImageObject</code>,
    <code>VideoObject</code>) that can use very similar markup with comments, author information, interaction
    statistics, those should not use <code>DiscussionForumPosting</code> markup. Here are some examples:
    <p><b>Valid use cases</b>:</p>
<ul>
<li>A community forum page where users can talk about a certain game</li>
<li>A generic forum platform hosting a wide variety of subforum content</li>
<li>A social media platform where users can post and reply to comments or media</li>
</ul>
<p><b>Invalid use cases</b>:</p>
<ul>
<li>An article or blog written directly by an agent for the website (even with comments)</li>
<li>User reviews about a product</li>
</ul>
</li>
<li>Note that for most of Google's use cases, a Q&amp;A page is considered a special case of a
    discussion forum page. If the structure of the forum website is primarily questions with answers,
    we recommend that you use <a href="https://developers.google.com/search/docs/appearance/structured-data/qapage">Q&amp;A markup</a>
    instead. If the structure is more general and isn't usually question and answer
    content, <code>DiscussionForumPosting</code> would be a better choice.</li>
<li>Make sure each <code>DiscussionForumPosting</code> includes the entire text of the post and
    make sure each <code>Comment</code> includes the entire text of the response if it's found on
    that page.</li>
</ul>

<h3 id="technical-guidelines">Technical guidelines</h3>

<ul>
<li>Unlike our general structured data preference, we recommend providing the
    <code>DiscussionForumPosting</code> markup in Microdata (or RDFa) if possible. This
    prevents you from needing to duplicate large text blocks inside markup. However, this is just a
    recommendation, and JSON-LD is still fully supported.</li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>This section describes the structured data types related to <code>DiscussionForumPosting</code>.</p>

<p>
  You must include the required properties for your content to be eligible for usage in Google Search.
  You can also include the recommended properties to add more information about your discussion
  forum pages, which could provide a better user experience.
</p>

<h3 id="dfp"><code>DiscussionForumPosting</code> (or <code>SocialMediaPosting</code>)</h3>

<aside>While Google supports <code>SocialMediaPosting</code> markup, the requirements are the same
  and most websites (specifically forums) will find <code>DiscussionForumPosting</code> more
  appropriate.  So in this section, we use <code>DiscussionForumPosting</code> in the descriptions.</aside>

<p>The <code>DiscussionForumPosting</code> type defines an original posting that is the topic of
  discussion. While this type is generally composed of text, it's possible to have a forum posting
  that only consists of media content.</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><h3 id="author"><code>author</code></h3></td>
<td><code><a href="https://schema.org/Person">Person</a></code> or
        <code><a href="https://schema.org/Organization">Organization</a></code>
<p>Information about the author of the post. To help Google best understand authors across various features,
          we recommend following the <a href="https://developers.google.com/search/docs/appearance/structured-data/article#author-bp">author markup best practices</a>.</p>
<p>Include as many properties that make sense for the author, using the supported properties
          from <a href="https://developers.google.com/search/docs/appearance/structured-data/article#article-types">article</a>
          and <a href="https://developers.google.com/search/docs/appearance/structured-data/profile-page">profile page</a>
          structured data as a guide.</p>
</td>
</tr>
<tr>
<td><h3 id="author.name"><code>author.name</code></h3></td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>The name of the author of the post.</p>
</td>
</tr>
<tr>
<td><h3 id="datepublished"><code>datePublished</code></h3></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time the post was made in <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>.</p></td>
</tr>
<tr>
<td>Either <code>text</code> or <code>image</code> or <code>video</code></td>
<td><p>To represent the content of the post, you must include one of the following properties:</p>
<ul>
<li><a href="https://developers.google.com#text-sd"><code>text</code></a></li>
<li><a href="https://developers.google.com#image-sd"><code>image</code></a></li>
<li><a href="https://developers.google.com#video-sd"><code>video</code></a></li>
</ul>
<p>This is not required if you are representing a post on another page (with an external
          <code>url</code>) as in later pages of forums or forum category pages.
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
<td><h3 id="author.url"><code>author.url</code></h3></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>A link to a web page that uniquely identifies the author of the post, most likely a profile
          page of the forum.  We recommend marking up that page using
          <a href="https://developers.google.com/search/docs/appearance/structured-data/profile-page">profile page structured data</a>.</p>
</td>
</tr>
<tr>
<td><code>comment</code></td>
<td><p><code><a href="https://schema.org/Comment">Comment</a></code></p>
<p>A comment about or response to the post, if applicable. Mark up comments in the order
            in which they appear on the page.</p></td>
</tr>
<tr>
<td><code>commentCount</code></td>
<td><p><code><a href="https://schema.org/Integer">Integer</a></code></p>
<p>The number of comments about this post, if applicable. This is particularly useful
            if they are not all present in the comment markup.</p></td>
</tr>
<tr>
<td><code>creativeWorkStatus</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>When the post has been deleted but remains for context or threading, set this property to
            <code>Deleted</code>, if applicable.</p>
</td>
</tr>
<tr>
<td><code>dateModified</code></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time the post was edited in <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>,
            if applicable. If no changes have happened, it's not necessary to duplicate the publish
            date.</p></td>
</tr>
<tr>
<td><code>digitalSourceType</code></td>
<td><p><code><a href="https://schema.org/IPTCDigitalSourceEnumeration">IPTCDigitalSourceEnumeration</a></code></p>
<p>The <code>digitalSourceType</code> property indicates the type of digital source
          associated with the content, if applicable. This property is particularly relevant for distinguishing
          between human and AI or other machine-generated content.  Google supports the following values:</p>
<ul>
<li><code>TrainedAlgorithmicMediaDigitalSource</code>: Indicates content created by a
              trained model, such as an LLM.</li>
<li><code>AlgorithmicMediaDigitalSource</code>: Indicates content created by a simpler
              algorithmic process, such as an automatic reply bot.</li>
</ul>
<p>If this property is not specified, Google will assume the content is human-generated.</p>
</td>
</tr>
<tr>
<td><h3 id="headline"><code>headline</code></h3></td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>The title of the post. If there isn't a separate title, don't duplicate or truncate the
          text into a headline.  This is not recommended for a <code>SocialMediaPosting</code>.</p></td>
</tr>
<tr>
<td><code>image</code></td>
<td><p><code><a href="https://schema.org/ImageObject">ImageObject</a></code>
        or <code><a href="https://schema.org/URL">URL</a></code></p>
<p>Any inline images within the post, if applicable. If there aren't any images, don't
          include default, icon, placeholder, or author images in this field.  If your image is a
          link preview, include it in the <code>image</code> field of an attached <code>WebPage</code> in
          <code>sharedContent</code>.</p></td>
</tr>
<tr>
<td><code>interactionStatistic</code></td>
<td>
<p><code><a href="https://schema.org/InteractionCounter">InteractionCounter</a></code></p>
<p>User statistics applied to the main post, if applicable.</p>
<p>Google supports the following <code>interactionTypes</code>:</p>
<ul>
<li><a href="https://schema.org/LikeAction">https://schema.org/LikeAction</a>:
            The number of likes or upvotes.</li>
<li><a href="https://schema.org/DislikeAction">https://schema.org/DislikeAction</a>:
            The number of dislikes or downvotes.</li>
<li><a href="https://schema.org/ViewAction">https://schema.org/ViewAction</a>:
            The number of views.</li>
<li><a href="https://schema.org/CommentAction">https://schema.org/CommentAction</a>
            or <a href="https://schema.org/ReplyAction">https://schema.org/ReplyAction</a>:
            The number of comments.</li>
<li><a href="https://schema.org/ShareAction">https://schema.org/ShareAction</a>:
            The number of reshares.</li>
</ul>
</td>
</tr>
<tr>
<td><code>isPartOf</code></td>
<td><p><code><a href="https://schema.org/CreativeWork">CreativeWork</a></code> or <code><a href="https://schema.org/URL">URL</a></code></p>
<p>The primary source of the post if the post occurs on a particular part of the overall
            website, if applicable.
            For example, a subforum or group within the broader website. If a <code>CreativeWork</code>
            (like <code>WebPage</code>) is used, use the <a href="https://schema.org/CreativeWork">URL</a>
            property to specify its URL.</p></td>
</tr>
<tr>
<td><h3 id="sharedcontent"><code>sharedContent</code></h3></td>
<td>Subtype of <code><a href="https://schema.org/CreativeWork">CreativeWork</a></code>
<p>The primary shared content in the post, if applicable. We accept four types here:</p>
<ol>
<li><code>WebPage</code>: The most common way this can be used is to share
           (with URLs) as a topical discussion.
        <p>Here's an example of how to add that there's a link shared in the post:</p>
<devsite-code><pre>  ...
  "sharedContent": { "@type": "WebPage", "url": "https://example.com/external-url" }
  ...</pre></devsite-code>
</li>
<li><code>ImageObject</code>: If the primary content of the post is an image, you can
              use this type to mark it up.</li>
<li><code>VideoObject</code>: If the primary content of the post is a video, you can use
              this type to mark it up.</li>
<li><code>DiscussionForumPosting</code> or <code>Comment</code>: If there is a
              referenced post or comment (quoted or reposted), include a reference to that here.
              <p>Here's an example to mark up a referenced <code>Comment</code>:</p>
<devsite-code><pre>  ...
  "sharedContent": {
    "@type": "Comment",
    "url": "https://example.com/post123#comment456",
    "datePublished": "2025-03-24",
    "author": {
      "@type": "Person",
      "name": "Jane Doe"
    },
    "text": "This is a referenced comment displayed inside the post"
  }
  ...</pre></devsite-code>
</li>
</ol>
</td>
</tr>
<tr>
<td><code>text</code></td>
<td><p><code><a href="https://schema.org/URL">Text</a></code></p>
<p>Any text in the post, if applicable. This is very common, but in some cases can be
            left out if there is other media in the post.</p></td>
</tr>
<tr>
<td><h3 id="url"><code>url</code></h3></td>
<td><code><a href="https://schema.org/URL">URL</a></code>
<p>The canonical URL of the discussion. In multi-page threads, set this property to th
          first page URL. For a single discussion, this is usually the current URL.</p></td>
</tr>
<tr>
<td><code>video</code></td>
<td><p><code><a href="https://schema.org/VideoObject">VideoObject</a></code></p>
<p>Any inline videos within the post, if applicable.</p></td>
</tr>
</tbody>
</table>

<h3 id="comment"><code>Comment</code></h3>

<p>The <code>Comment</code> type defines a comment on a original <code>CreativeWork</code>. In this case,
  this is a <code>DiscussionForumPosting</code>. It shares many of the same properties with
  our guidelines for <code>DiscussionForumPosting</code>.</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><h3 id="author_1"><code>author</code></h3></td>
<td><code><a href="https://schema.org/Person">Person</a></code> or
        <code><a href="https://schema.org/Organization">Organization</a></code>
<p>Information about the author of the comment. To help Google best understand authors across various features,
          we recommend following the <a href="https://developers.google.com/search/docs/appearance/structured-data/article#author-bp">author markup best practices</a>.</p>
<p>Include as many properties that make sense for the author, using the supported properties
          from <a href="https://developers.google.com/search/docs/appearance/structured-data/article#article-types">article</a>
          and <a href="https://developers.google.com/search/docs/appearance/structured-data/profile-page">profile page</a>
          structured data as a guide.</p></td>
</tr>
<tr>
<td><h3 id="datepublished_1"><code>datePublished</code></h3></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time the comment was made in <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>.
          If no changes have happened, it's not necessary to duplicate the publish date.</p></td>
</tr>
<tr>
<td>Either <code>text</code> or <code>image</code> or <code>video</code></td>
<td><p>To represent the content of the comment, you must include one of the following properties:</p>
<ul>
<li><a href="https://developers.google.com#text-sd"><code>text</code></a></li>
<li><a href="https://developers.google.com#image-sd"><code>image</code></a></li>
<li><a href="https://developers.google.com#video-sd"><code>video</code></a></li>
</ul>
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
<td><h3 id="author.url_1"><code>author.url</code></h3></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>A link to a web page that uniquely identifies the author of the comment, most likely a profile
          page of the forum.  We recommend marking up that page using
          <a href="https://developers.google.com/search/docs/appearance/structured-data/profile-page">profile page structured data</a>.</p>
</td>
</tr>
<tr>
<td><code>comment</code></td>
<td><p><code><a href="https://schema.org/Comment">Comment</a></code></p>
<p>Another comment about or in response to the comment, if applicable. Mark up the comments
            in the order in which they appear on the page.</p></td>
</tr>
<tr>
<td><code>commentCount</code></td>
<td><p><code><a href="https://schema.org/Integer">Integer</a></code></p>
<p>The number of comments about this comment, if applicable. This is particularly useful
            if they are not all present in the comment markup.</p></td>
</tr>
<tr>
<td><code>creativeWorkStatus</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>If the comment has been deleted but remains for context or threading, set this property
            to <code>Deleted</code>, if applicable.</p></td>
</tr>
<tr>
<td><code>dateModified</code></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time the comment was last edited in
            <a href="https://wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>,
             if applicable.</p></td>
</tr>
<tr>
<td><code>digitalSourceType</code></td>
<td><p><code><a href="https://schema.org/IPTCDigitalSourceEnumeration">IPTCDigitalSourceEnumeration</a></code></p>
<p>The <code>digitalSourceType</code> property indicates the type of digital source
          associated with the content, if applicable. This property is particularly relevant for distinguishing
          between human and AI or other machine-generated content.  Google supports the following values:</p>
<ul>
<li><code>TrainedAlgorithmicMediaDigitalSource</code>: Indicates content created by a
              trained model, such as an LLM.</li>
<li><code>AlgorithmicMediaDigitalSource</code>: Indicates content created by a simpler
              algorithmic process, such as an automatic reply bot.</li>
</ul>
<p>If this property is not specified, Google will assume the content is human-generated.</p>
</td>
</tr>
<tr>
<td><code>image</code></td>
<td><p><code><a href="https://schema.org/ImageObject">ImageObject</a></code>
        or <code><a href="https://schema.org/URL">URL</a></code></p>
<p>Any inline images within the comment, if applicable. If there aren't any images, don't
          include default, icon, placeholder, or author images in this field.  If your image is a
          link preview, include it in the <code>image</code> field of an attached <code>WebPage</code> in
          <code>sharedContent</code>.</p></td>
</tr>
<tr>
<td><code>interactionStatistic</code></td>
<td>
<p><code><a href="https://schema.org/InteractionCounter">InteractionCounter</a></code></p>
<p>User statistics applied to the comment, if applicable.</p>
<p>Google supports the following <code>interactionTypes</code>:</p>
<ul>
<li><a href="https://schema.org/LikeAction">https://schema.org/LikeAction</a>:
            The number of likes or upvotes.</li>
<li><a href="https://schema.org/DislikeAction">https://schema.org/DislikeAction</a>:
            The number of dislikes or downvotes.</li>
<li><a href="https://schema.org/ViewAction">https://schema.org/ViewAction</a>:
            The number of views.</li>
<li><a href="https://schema.org/CommentAction">https://schema.org/CommentAction</a>
            or <a href="https://schema.org/ReplyAction">https://schema.org/ReplyAction</a>:
            The number of comments.</li>
<li><a href="https://schema.org/ShareAction">https://schema.org/ShareAction</a>:
            The number of reshares.</li>
</ul>
</td>
</tr>
<tr>
<td><h3 id="sharedcontent_1"><code>sharedContent</code></h3></td>
<td>Subtype of <code><a href="https://schema.org/CreativeWork">CreativeWork</a></code>
<p>The primary shared content in the post, if applicable. We recognize four types here:</p>
<ol>
<li><code>WebPage</code>: The most common way this can be used is to share
           (with URLs) as a topical discussion.
        <p>Here's an example of how to add that there's a link shared in the post:</p>
<devsite-code><pre>  ...
  "sharedContent": { "@type": "WebPage", "url": "https://example.com/external-url" }
  ...</pre></devsite-code>
</li>
<li><code>ImageObject</code>: If the primary content of the post is an image, you can
              use this type to mark it up.</li>
<li><code>VideoObject</code>: If the primary content of the post is a video, you can use
              this type to mark it up.</li>
<li><code>DiscussionForumPosting</code> or <code>Comment</code>: If there is a
              referenced post or comment (quoted or reposted), include a reference to that here.
              <p>Here's an example to mark up a referenced <code>Comment</code>:</p>
<devsite-code><pre>  ...
  "sharedContent": {
    "@type": "Comment",
    "url": "https://example.com/post123#comment456",
    "datePublished": "2025-03-24",
    "author": {
      "@type": "Person",
      "name": "Jane Doe"
    },
    "text": "This is a referenced comment displayed inside the post"
  }
  ...</pre></devsite-code>
</li>
</ol>
</td>
</tr>
<tr>
<td><h3 id="url_1"><code>url</code></h3></td>
<td><code><a href="https://schema.org/URL">URL</a></code>
<p>The URL to this specific comment on the page, if applicable. Don't include this property if it's just
          the URL of the original post.</p></td>
</tr>
<tr>
<td><code>video</code></td>
<td><p><code><a href="https://schema.org/VideoObject">VideoObject</a></code></p>
<p>Any inline videos within the comment, if applicable.</p></td>
</tr>
</tbody>
</table>

<h3 id="interaction-counter"><code>InteractionCounter</code></h3>

<p>The <code>InteractionCounter</code> allows a count to be associated with a certain type of
  interaction. This can be used on both content (<a href="https://developers.google.com#dfp"><code>DiscussionForumPosting</code></a> and <a href="https://developers.google.com#comment"><code>Comment</code></a>)
  properties as well as <a href="https://developers.google.com/search/docs/appearance/structured-data/profile-page#profile-target-specification"><code>author</code> properties.</a></p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><h3 id="userinteractioncount"><code>userInteractionCount</code></h3></td>
<td><code><a href="https://schema.org/Integer">Integer</a></code>
<p>The number of times this interaction was performed.</p></td>
</tr>
<tr>
<td><h3 id="interactiontype"><code>interactionType</code></h3></td>
<td><p>Subtype of <a href="https://schema.org/Action"><code>Action</code></a></p>
<p>For a list of valid <code>Action</code> subtypes for this property, check the property that's using <code>InteractionCounter</code>
            (for example, <a href="https://developers.google.com#comment-interactionStatistic"><code>interactionStatistic</code></a>).</p>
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
