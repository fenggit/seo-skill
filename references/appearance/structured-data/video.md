---
source: "https://developers.google.com/search/docs/appearance/structured-data/video"
title: "Video ( VideoObject , Clip , BroadcastEvent ) structured data"
last_updated: "2026-02-13 UTC"
fetched_at: "2026-06-19"
---

# Video ( VideoObject , Clip , BroadcastEvent ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/video
> Last updated: 2026-02-13 UTC
> Fetched: 2026-06-19

<p>While Google tries to automatically understand details about your video, you can influence the
  information that's shown in video results, such as the description, thumbnail URL, upload date, and duration, by marking up
  your video with <a href="https://developers.google.com#video-object"><code>VideoObject</code></a>. Adding video structured data
  to your <a href="https://developers.google.com/search/docs/appearance/video#watch-page">watch pages</a> can also make it easier
  for Google to find your video. Videos can appear in several different places on Google, including
  the main search results page, Video mode, Google Images, and
  <a href="https://developers.google.com/search/docs/appearance/google-discover">Google Discover</a>.</p>

<img alt="Video content in Google search results, the video tab, and Discover" src="https://developers.google.com/static/search/docs/images/video-on-google.png"/>

<p>
  Based on how you mark up your watch page, your videos may also be eligible for the following
  specific video features:</p>

<table>
<th><b>Video features</b></th>
<tr>
<td><p>
<b>LIVE badge</b>: Get a LIVE badge added to your video by marking your video with
      <a href="https://developers.google.com#broadcast-event"><code>BroadcastEvent</code></a>. The LIVE badge can be applied to
      any public video that is live-streamed for any length of time. Here are a few examples:</p>
<ul>
<li>Sporting events</li>
<li>Awards shows</li>
<li>Influencer videos</li>
<li>Live streaming video games</li>
</ul>
<p>
        Make sure you follow the <a href="https://developers.google.com#livestream-guidelines">LIVE badge guidelines</a> and use
        the <a href="https://developers.google.com/search/apis/indexing-api/v3/quickstart">Indexing API</a> to make sure
        Google crawls your page at the right time.
      </p>
</td>
<td>
<img alt="Video with a LIVE badge in search results" src="https://developers.google.com/static/search/docs/images/video-livestream.png"/>
</td>
</tr>
<tr>
<td>
<p>
<b>Key moments</b>
</p>
<p>
    The key moments feature is a way for users to navigate video segments like chapters in a book,
    which can help users engage more deeply with your content. Google Search tries to automatically
    detect the segments in your video and show key moments to users, without any effort on your
    part. Alternatively, you can tell Google about the important points of your video. We
    will prioritize key moments set by you, either through structured data or the YouTube description.
  </p>
<ul>
<li><b>If your video is embedded on your web page or you're running a video platform</b>, there are two ways that you can enable key moments:
      <ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/video#clip"><code>Clip</code> structured data</a>:
          Specify the exact start and end time to each segment, and what label to display for each
          segment. This is supported in all languages where Google Search is available.</li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/video#seek"><code>SeekToAction</code> structured data</a>:
          Tell Google where timestamps typically go in your URL structure, so that Google can
          automatically identify key moments and link users to those points within the video. This
          is supported for the following languages: English, Spanish, Portuguese, Italian, Chinese,
          French, Japanese, German, Turkish, Korean, Dutch, and Russian.
        </li>
</ul>
</li>
<li><b>If your video is hosted on YouTube</b>, you can specify the exact timestamps and labels
       in the video description on YouTube. Check out the
      <a href="https://developers.google.com/search/docs/appearance/structured-data/video#best-practices-youtube">best practices for marking timestamps in YouTube descriptions</a>.
      This is supported in all languages where Google Search is available. If you want to enable
      Video Chapters on YouTube, follow these
        <a href="https://support.google.com/youtube/answer/9884579">additional guidelines</a>.
    </li>
</ul>
<p>To opt out of the key moments feature completely (including any efforts Google may make to show
    key moments automatically for your video), use the
  <a href="https://developers.google.com/search/docs/appearance/snippet#nosnippet"><code>nosnippet</code></a> <code>meta</code> tag.
  </p>
</td>
<td>
<img alt="Video with key moments in search results" src="https://developers.google.com/static/search/docs/images/video-key-moments.png"/>
</td>
</tr>
</table>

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

<h2 id="examples">Examples</h2>

<h3 id="standard-example">
  Standard video result
</h3>

<img alt="Example of standard video search results" src="https://developers.google.com/static/search/docs/images/video-search-results.png"/>

<p>Here's an example of a single <a href="https://developers.google.com#video-object"><code>VideoObject</code></a>.</p>

<section>
<article>
<header>JSON-LD</header>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Introducing the self-driving bicycle in the Netherlands&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "VideoObject",
      "name": "Introducing the self-driving bicycle in the Netherlands",
      "description": "This spring, Google is introducing the self-driving bicycle in Amsterdam, the world's premier cycling city. The Dutch cycle more than any other nation in the world, almost 900 kilometres per year per person, amounting to over 15 billion kilometres annually. The self-driving bicycle enables safe navigation through the city for Amsterdam residents, and furthers Google's ambition to improve urban mobility with technology. Google Netherlands takes enormous pride in the fact that a Dutch team worked on this innovation that will have great impact in their home country.",
      "thumbnailUrl": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
       ],
      "uploadDate": "2024-03-31T08:00:00+08:00",
      "duration": "PT1M54S",
      "contentUrl": "https://www.example.com/video/123/file.mp4",
      "embedUrl": "https://www.example.com/embed/123",
      "interactionStatistic": {
        "@type": "InteractionCounter",
        "interactionType": { "@type": "WatchAction" },
        "userInteractionCount": 5647018
      },
      "regionsAllowed": ["US", "NL"]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Introducing the self-driving bicycle in the Netherlands&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "VideoObject",
      "name": "Introducing the self-driving bicycle in the Netherlands",
      "description": "This spring, Google is introducing the self-driving bicycle in Amsterdam, the world's premier cycling city. The Dutch cycle more than any other nation in the world, almost 900 kilometres per year per person, amounting to over 15 billion kilometres annually. The self-driving bicycle enables safe navigation through the city for Amsterdam residents, and furthers Google's ambition to improve urban mobility with technology. Google Netherlands takes enormous pride in the fact that a Dutch team worked on this innovation that will have great impact in their home country.",
      "thumbnailUrl": [
        "https://example.com/photos/1x1/photo.jpg",
        "https://example.com/photos/4x3/photo.jpg",
        "https://example.com/photos/16x9/photo.jpg"
       ],
      "uploadDate": "2024-03-31T08:00:00+08:00",
      "duration": "PT1M54S",
      "contentUrl": "https://www.example.com/video/123/file.mp4",
      "embedUrl": "https://www.example.com/embed/123",
      "interactionStatistic": {
        "@type": "InteractionCounter",
        "interactionType": { "@type": "WatchAction" },
        "userInteractionCount": 5647018
      },
      "regionsAllowed": ["US", "NL"]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
<article>
<header>Microdata</header>
<form><input/><textarea>&lt;html itemscope itemprop="VideoObject" itemtype="https://schema.org/VideoObject"&gt;
&lt;head&gt;
  &lt;title itemprop="name"&gt;Introducing the self-driving bicycle in the Netherlands&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
  &lt;meta itemprop="uploadDate" content="2024-03-31T08:00:00+08:00" /&gt;
  &lt;meta itemprop="duration" content="PT1M54S" /&gt;
  &lt;p itemprop="description"&gt;This spring, Google is introducing the self-driving bicycle in Amsterdam, the world's premier cycling city. The Dutch cycle more than any other nation in the world, almost 900 kilometres per year per person, amounting to over 15 billion kilometres annually. The self-driving bicycle enables safe navigation through the city for Amsterdam residents, and furthers Google's ambition to improve urban mobility with technology. Google Netherlands takes enormous pride in the fact that a Dutch team worked on this innovation that will have great impact in their home country.&lt;/p&gt;
  &lt;div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
    &lt;meta itemprop="userInteractionCount" content="5647018" /&gt;
    &lt;meta itemprop="interactionType" itemtype="https://schema.org/WatchAction" /&gt;
  &lt;/div&gt;
  &lt;link itemprop="embedUrl" href="https://www.example.com/embed/123" /&gt;
  &lt;meta itemprop="contentUrl" content="https://www.example.com/video/123/file.mp4" /&gt;
  &lt;meta itemprop="regionsAllowed" content="US" /&gt;
  &lt;meta itemprop="regionsAllowed" content="NL" /&gt;
  &lt;meta itemprop="thumbnailUrl" content="https://example.com/photos/1x1/photo.jpg" /&gt;
&lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html itemscope itemprop="VideoObject" itemtype="https://schema.org/VideoObject"&gt;
&lt;head&gt;
  &lt;title itemprop="name"&gt;Introducing the self-driving bicycle in the Netherlands&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
  &lt;meta itemprop="uploadDate" content="2024-03-31T08:00:00+08:00" /&gt;
  &lt;meta itemprop="duration" content="PT1M54S" /&gt;
  &lt;p itemprop="description"&gt;This spring, Google is introducing the self-driving bicycle in Amsterdam, the world's premier cycling city. The Dutch cycle more than any other nation in the world, almost 900 kilometres per year per person, amounting to over 15 billion kilometres annually. The self-driving bicycle enables safe navigation through the city for Amsterdam residents, and furthers Google's ambition to improve urban mobility with technology. Google Netherlands takes enormous pride in the fact that a Dutch team worked on this innovation that will have great impact in their home country.&lt;/p&gt;
  &lt;div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
    &lt;meta itemprop="userInteractionCount" content="5647018" /&gt;
    &lt;meta itemprop="interactionType" itemtype="https://schema.org/WatchAction" /&gt;
  &lt;/div&gt;
  &lt;link itemprop="embedUrl" href="https://www.example.com/embed/123" /&gt;
  &lt;meta itemprop="contentUrl" content="https://www.example.com/video/123/file.mp4" /&gt;
  &lt;meta itemprop="regionsAllowed" content="US" /&gt;
  &lt;meta itemprop="regionsAllowed" content="NL" /&gt;
  &lt;meta itemprop="thumbnailUrl" content="https://example.com/photos/1x1/photo.jpg" /&gt;
&lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
</section>

<h3 id="live-example">
  LIVE badge
</h3>

<img alt="Example of a video in search results with a LIVE badge" src="https://developers.google.com/static/search/docs/images/video-livestream.png"/>

<p>Here's an example of <a href="https://developers.google.com#video-object"><code>VideoObject</code></a> and <a href="https://developers.google.com#broadcast-event"><code>BroadcastEvent</code></a>.</p>

<section>
<article>
<header>JSON-LD</header>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Bald Eagle at the Park - Livestream&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "VideoObject",
      "contentURL": "https://example.com/bald-eagle-at-the-park.mp4",
      "description": "Bald eagle at the park livestream.",
      "duration": "PT37M14S",
      "embedUrl": "https://example.com/bald-eagle-at-the-park",
      "expires": "2024-10-30T14:37:14+00:00",
      "regionsAllowed": "US",
      "interactionStatistic": {
        "@type": "InteractionCounter",
        "interactionType": { "@type": "WatchAction" },
        "userInteractionCount": 4756
      },
      "name": "Bald eagle nest livestream!",
      "thumbnailUrl": "https://example.com/bald-eagle-at-the-park",
      "uploadDate": "2024-10-27T14:00:00+00:00",
      "publication": [
        {
          "@type": "BroadcastEvent",
          "isLiveBroadcast": true,
          "startDate": "2024-10-27T14:00:00+00:00",
          "endDate": "2024-10-27T14:37:14+00:00"
        },
        {
          "@type": "BroadcastEvent",
          "isLiveBroadcast": true,
          "startDate": "2024-10-27T18:00:00+00:00",
          "endDate": "2024-10-27T18:37:14+00:00"
        }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Bald Eagle at the Park - Livestream&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "VideoObject",
      "contentURL": "https://example.com/bald-eagle-at-the-park.mp4",
      "description": "Bald eagle at the park livestream.",
      "duration": "PT37M14S",
      "embedUrl": "https://example.com/bald-eagle-at-the-park",
      "expires": "2024-10-30T14:37:14+00:00",
      "regionsAllowed": "US",
      "interactionStatistic": {
        "@type": "InteractionCounter",
        "interactionType": { "@type": "WatchAction" },
        "userInteractionCount": 4756
      },
      "name": "Bald eagle nest livestream!",
      "thumbnailUrl": "https://example.com/bald-eagle-at-the-park",
      "uploadDate": "2024-10-27T14:00:00+00:00",
      "publication": [
        {
          "@type": "BroadcastEvent",
          "isLiveBroadcast": true,
          "startDate": "2024-10-27T14:00:00+00:00",
          "endDate": "2024-10-27T14:37:14+00:00"
        },
        {
          "@type": "BroadcastEvent",
          "isLiveBroadcast": true,
          "startDate": "2024-10-27T18:00:00+00:00",
          "endDate": "2024-10-27T18:37:14+00:00"
        }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
<article>
<header>Microdata</header>
<form><input/><textarea>&lt;html itemscope itemprop="VideoObject" itemtype="https://schema.org/VideoObject"&gt;
&lt;head&gt;
  &lt;title itemprop="name"&gt;Bald Eagle at the Park - Livestream&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
  &lt;meta itemprop="uploadDate" content="2024-10-27T14:00:00+00:00" /&gt;
  &lt;meta itemprop="duration" content="PT37M14S" /&gt;
  &lt;p itemprop="description"&gt;Bald eagle at the park livestream.&lt;/p&gt;
  &lt;div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
    &lt;meta itemprop="userInteractionCount" content="4756" /&gt;
    &lt;meta itemprop="interactionType" itemtype="https://schema.org/WatchAction" /&gt;
  &lt;/div&gt;
  &lt;link itemprop="embedUrl" href="https://example.com/bald-eagle-at-the-park" /&gt;
  &lt;meta itemprop="expires" content="2024-10-30T14:37:14+00:00" /&gt;
  &lt;meta itemprop="contentUrl" content="https://example.com/bald-eagle-at-the-park.mp4" /&gt;
  &lt;meta itemprop="regionsAllowed" content="US" /&gt;
  &lt;meta itemprop="thumbnailUrl" content="https://example.com/bald-eagle-at-the-park" /&gt;
  &lt;div itemprop="publication" itemtype="https://schema.org/BroadcastEvent" itemscope&gt;
    &lt;meta itemprop="isLiveBroadcast" content="true" /&gt;
    &lt;meta itemprop="startDate" content="2024-10-27T14:00:00+00:00" /&gt;
    &lt;meta itemprop="endDate" content="2024-10-27T14:37:14+00:00" /&gt;
  &lt;/div&gt;
  &lt;div itemprop="publication" itemtype="https://schema.org/BroadcastEvent" itemscope&gt;
    &lt;meta itemprop="isLiveBroadcast" content="true" /&gt;
    &lt;meta itemprop="startDate" content="2024-10-27T18:00:00+00:00" /&gt;
    &lt;meta itemprop="endDate" content="2024-10-27T18:37:14+00:00" /&gt;
  &lt;/div&gt;
&lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html itemscope itemprop="VideoObject" itemtype="https://schema.org/VideoObject"&gt;
&lt;head&gt;
  &lt;title itemprop="name"&gt;Bald Eagle at the Park - Livestream&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
  &lt;meta itemprop="uploadDate" content="2024-10-27T14:00:00+00:00" /&gt;
  &lt;meta itemprop="duration" content="PT37M14S" /&gt;
  &lt;p itemprop="description"&gt;Bald eagle at the park livestream.&lt;/p&gt;
  &lt;div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
    &lt;meta itemprop="userInteractionCount" content="4756" /&gt;
    &lt;meta itemprop="interactionType" itemtype="https://schema.org/WatchAction" /&gt;
  &lt;/div&gt;
  &lt;link itemprop="embedUrl" href="https://example.com/bald-eagle-at-the-park" /&gt;
  &lt;meta itemprop="expires" content="2024-10-30T14:37:14+00:00" /&gt;
  &lt;meta itemprop="contentUrl" content="https://example.com/bald-eagle-at-the-park.mp4" /&gt;
  &lt;meta itemprop="regionsAllowed" content="US" /&gt;
  &lt;meta itemprop="thumbnailUrl" content="https://example.com/bald-eagle-at-the-park" /&gt;
  &lt;div itemprop="publication" itemtype="https://schema.org/BroadcastEvent" itemscope&gt;
    &lt;meta itemprop="isLiveBroadcast" content="true" /&gt;
    &lt;meta itemprop="startDate" content="2024-10-27T14:00:00+00:00" /&gt;
    &lt;meta itemprop="endDate" content="2024-10-27T14:37:14+00:00" /&gt;
  &lt;/div&gt;
  &lt;div itemprop="publication" itemtype="https://schema.org/BroadcastEvent" itemscope&gt;
    &lt;meta itemprop="isLiveBroadcast" content="true" /&gt;
    &lt;meta itemprop="startDate" content="2024-10-27T18:00:00+00:00" /&gt;
    &lt;meta itemprop="endDate" content="2024-10-27T18:37:14+00:00" /&gt;
  &lt;/div&gt;
&lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
</section>

<h3 id="clips-example">
<code>Clip</code>
</h3>

<img alt="Example of a video in search results with key moments" src="https://developers.google.com/static/search/docs/images/video-key-moments.png"/>

<p>
  Here's an example of <a href="https://developers.google.com#video-object"><code>VideoObject</code></a>
  and <a href="https://developers.google.com#clip"><code>Clip</code></a>.
</p>

<section>
<article>
<header>JSON-LD</header>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;Cat jumps over the fence&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "VideoObject",
      "name": "Cat video",
      "duration": "PT10M",
      "uploadDate": "2024-07-19T08:00:00+08:00",
      "thumbnailUrl": "https://www.example.com/cat.jpg",
      "description": "Watch this cat jump over a fence!",
      "contentUrl": "https://www.example.com/cat_video_full.mp4",
      "ineligibleRegion": "US",
      "hasPart": [{
        "@type": "Clip",
        "name": "Cat jumps",
        "startOffset": 30,
        "endOffset": 45,
        "url": "https://www.example.com/example?t=30"
      },
      {
        "@type": "Clip",
        "name": "Cat misses the fence",
        "startOffset": 111,
        "endOffset": 150,
        "url": "https://www.example.com/example?t=111"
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
    &lt;title&gt;Cat jumps over the fence&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org/",
      "@type": "VideoObject",
      "name": "Cat video",
      "duration": "PT10M",
      "uploadDate": "2024-07-19T08:00:00+08:00",
      "thumbnailUrl": "https://www.example.com/cat.jpg",
      "description": "Watch this cat jump over a fence!",
      "contentUrl": "https://www.example.com/cat_video_full.mp4",
      "ineligibleRegion": "US",
      "hasPart": [{
        "@type": "Clip",
        "name": "Cat jumps",
        "startOffset": 30,
        "endOffset": 45,
        "url": "https://www.example.com/example?t=30"
      },
      {
        "@type": "Clip",
        "name": "Cat misses the fence",
        "startOffset": 111,
        "endOffset": 150,
        "url": "https://www.example.com/example?t=111"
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
<form><input/><textarea>&lt;html itemscope itemprop="VideoObject" itemtype="https://schema.org/VideoObject"&gt;
&lt;head&gt;
  &lt;title itemprop="name"&gt;Cat jumps over the fence&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
  &lt;meta itemprop="uploadDate" content="2024-07-19" /&gt;
  &lt;meta itemprop="duration" content="P10M" /&gt;
  &lt;p itemprop="description"&gt;Watch this cat jump over a fence!&lt;/p&gt;
  &lt;div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
    &lt;meta itemprop="userInteractionCount" content="5647018" /&gt;
    &lt;meta itemprop="interactionType" itemtype="https://schema.org/WatchAction" /&gt;
  &lt;/div&gt;
  &lt;div itemprop="hasPart" itemtype="https://schema.org/Clip" itemscope&gt;
    &lt;meta itemprop="name" content="Cat jumps" /&gt;
    &lt;meta itemprop="startOffset" content="30" /&gt;
    &lt;meta itemprop="endOffset" content="45" /&gt;
    &lt;meta itemprop="url" content="https://www.example.com/example?t=30" /&gt;
  &lt;/div&gt;
  &lt;div itemprop="hasPart" itemtype="https://schema.org/Clip" itemscope&gt;
    &lt;meta itemprop="name" content="Cat misses the fence" /&gt;
    &lt;meta itemprop="startOffset" content="111" /&gt;
    &lt;meta itemprop="endOffset" content="150" /&gt;
    &lt;meta itemprop="url" content="https://www.example.com/example?t=111" /&gt;
  &lt;/div&gt;
  &lt;link itemprop="embedUrl" href="https://www.example.com/embed/123" /&gt;
  &lt;meta itemprop="contentUrl" content="https://www.example.com/cat_video_full.mp4" /&gt;
  &lt;meta itemprop="ineligibleRegion" content="US" /&gt;
  &lt;meta itemprop="thumbnailUrl" content="https://www.example.com/cat.jpg" /&gt;
&lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html itemscope itemprop="VideoObject" itemtype="https://schema.org/VideoObject"&gt;
&lt;head&gt;
  &lt;title itemprop="name"&gt;Cat jumps over the fence&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
  &lt;meta itemprop="uploadDate" content="2024-07-19" /&gt;
  &lt;meta itemprop="duration" content="P10M" /&gt;
  &lt;p itemprop="description"&gt;Watch this cat jump over a fence!&lt;/p&gt;
  &lt;div itemprop="interactionStatistic" itemtype="https://schema.org/InteractionCounter" itemscope&gt;
    &lt;meta itemprop="userInteractionCount" content="5647018" /&gt;
    &lt;meta itemprop="interactionType" itemtype="https://schema.org/WatchAction" /&gt;
  &lt;/div&gt;
  &lt;div itemprop="hasPart" itemtype="https://schema.org/Clip" itemscope&gt;
    &lt;meta itemprop="name" content="Cat jumps" /&gt;
    &lt;meta itemprop="startOffset" content="30" /&gt;
    &lt;meta itemprop="endOffset" content="45" /&gt;
    &lt;meta itemprop="url" content="https://www.example.com/example?t=30" /&gt;
  &lt;/div&gt;
  &lt;div itemprop="hasPart" itemtype="https://schema.org/Clip" itemscope&gt;
    &lt;meta itemprop="name" content="Cat misses the fence" /&gt;
    &lt;meta itemprop="startOffset" content="111" /&gt;
    &lt;meta itemprop="endOffset" content="150" /&gt;
    &lt;meta itemprop="url" content="https://www.example.com/example?t=111" /&gt;
  &lt;/div&gt;
  &lt;link itemprop="embedUrl" href="https://www.example.com/embed/123" /&gt;
  &lt;meta itemprop="contentUrl" content="https://www.example.com/cat_video_full.mp4" /&gt;
  &lt;meta itemprop="ineligibleRegion" content="US" /&gt;
  &lt;meta itemprop="thumbnailUrl" content="https://www.example.com/cat.jpg" /&gt;
&lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
</section>

<h3 id="seektoaction">
<code>SeekToAction</code>
</h3>

<p>
  Here's an example of a single <a href="https://developers.google.com#video-object"><code>VideoObject</code></a>
  that includes the <a href="https://developers.google.com#seek">additional properties</a> needed for <code>SeekToAction</code> markup.
</p>

<section>
<article>
<header>JSON-LD</header>
<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;John Smith (@johnsmith123) on VideoApp: My daily workout! #stayingfit&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "VideoObject",
      "potentialAction" : {
        "@type": "SeekToAction",
        "target": "https://video.example.com/watch/videoID?t={seek_to_second_number}",
        "startOffset-input": "required name=seek_to_second_number"
      },
      "name": "My daily workout!",
      "uploadDate": "2024-07-19T08:00:00+08:00",
      "thumbnailUrl": "https://www.example.com/daily-workout.jpg",
      "description": "My daily workout!",
      "embedUrl": "https://example.com/daily-workout"
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;John Smith (@johnsmith123) on VideoApp: My daily workout! #stayingfit&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "VideoObject",
      "potentialAction" : {
        "@type": "SeekToAction",
        "target": "https://video.example.com/watch/videoID?t={seek_to_second_number}",
        "startOffset-input": "required name=seek_to_second_number"
      },
      "name": "My daily workout!",
      "uploadDate": "2024-07-19T08:00:00+08:00",
      "thumbnailUrl": "https://www.example.com/daily-workout.jpg",
      "description": "My daily workout!",
      "embedUrl": "https://example.com/daily-workout"
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
<article>
<header>Microdata</header>
<form><input/><textarea>&lt;html itemscope itemprop="VideoObject" itemtype="https://schema.org/VideoObject"&gt;
&lt;head&gt;
  &lt;title itemprop="name"&gt;John Smith (@johnsmith123) on VideoApp: My daily workout! #stayingfit&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
  &lt;meta itemprop="uploadDate" content="2024-07-19" /&gt;
  &lt;p itemprop="description"&gt;My daily workout!&lt;/p&gt;
  &lt;div itemprop="potentialAction" itemtype="https://schema.org/SeekToAction" itemscope&gt;
    &lt;meta itemprop="target" content="https://video.example.com/watch/videoID?t={seek_to_second_number}" /&gt;
    &lt;meta itemprop="startOffset-input" content="required name=seek_to_second_number" /&gt;
  &lt;/div&gt;
  &lt;link itemprop="embedUrl" href="https://example.com/daily-workout" /&gt;
  &lt;meta itemprop="thumbnailUrl" content="https://www.example.com/daily-workout.jpg" /&gt;
&lt;/body&gt;
&lt;/html&gt;</textarea></form>
<br/>
<devsite-code><pre>&lt;html itemscope itemprop="VideoObject" itemtype="https://schema.org/VideoObject"&gt;
&lt;head&gt;
  &lt;title itemprop="name"&gt;John Smith (@johnsmith123) on VideoApp: My daily workout! #stayingfit&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
  &lt;meta itemprop="uploadDate" content="2024-07-19" /&gt;
  &lt;p itemprop="description"&gt;My daily workout!&lt;/p&gt;
  &lt;div itemprop="potentialAction" itemtype="https://schema.org/SeekToAction" itemscope&gt;
    &lt;meta itemprop="target" content="https://video.example.com/watch/videoID?t={seek_to_second_number}" /&gt;
    &lt;meta itemprop="startOffset-input" content="required name=seek_to_second_number" /&gt;
  &lt;/div&gt;
  &lt;link itemprop="embedUrl" href="https://example.com/daily-workout" /&gt;
  &lt;meta itemprop="thumbnailUrl" content="https://www.example.com/daily-workout.jpg" /&gt;
&lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>
</article>
</section>

<h2 id="guidelines">Guidelines</h2>

<p>
  For your video structured data to be eligible for usage in Google Search, you must follow the
  <a href="https://developers.google.com/search/docs/essentials">Search Essentials</a>,
  <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">general structured data guidelines</a>,
  and <a href="https://developers.google.com/search/docs/appearance/video#indexing-criteria">video indexing requirements</a>.
</p>

<aside><b>Warning:</b> If Google detects that some of the markup on your pages
  may be using techniques that are outside our structured data guidelines, your site may receive
  a <a href="https://support.google.com/webmasters/answer/9044175">manual action</a>.</aside>

<p>In addition, we recommend that you check out these guidelines if they apply to your video content:</p>

<ul>
<li><a href="https://developers.google.com#livestream-guidelines">Livestream guidelines</a></li>
<li><a href="https://developers.google.com#clip-guidelines"><code>Clip</code> and <code>SeekToAction</code> guidelines</a></li>
<li><a href="https://developers.google.com#best-practices-youtube">Best practices for marking timestamps on YouTube</a></li>
</ul>

<h3 id="livestream-guidelines">
  LIVE badge guidelines
</h3>

<p>
  If you're adding <a href="https://developers.google.com#broadcast-event"><code>BroadcastEvent</code></a> to livestream
  videos, follow these guidelines:
</p>

<ul>
<li>Don't use vulgar or potentially offensive language in the structured data.</li>
<li>To make sure Google crawls your livestream video at the right time, use the
  <a href="https://developers.google.com/search/apis/indexing-api/v3/quickstart">Indexing API</a>. Call the API for the
  following events:
    <ul>
<li>When the video goes live</li>
<li>When the video has stopped streaming, and the page's markup has been updated
        to indicate the <code>endDate</code></li>
<li>Whenever a change has happened in the markup and Google needs to be notified</li>
</ul>
<aside>The Indexing API only supports livestream videos.</aside>
</li>
</ul>

<h3 id="best-practices-youtube">Best practices for marking timestamps on YouTube</h3>

<p>
  If your video is hosted on YouTube, Google Search may automatically enable key moments for your video based
  on the video description on YouTube, and you may not have to mark specific timestamps in your
  YouTube description. However, you can tell us more explicitly about the important points in
  your video and we will prefer that information. The following diagram shows how timestamps and
  labels in a YouTube video description can appear in search results:</p>

<img alt="A video in search results with timestamps and labels" src="https://developers.google.com/static/search/docs/images/video-timestamps-on-youtube.png"/>

<figcaption><b>1. Label</b>: The name of the clip.<br/><b>2. Timestamp</b>: When a clip starts.</figcaption>

<p>
  Keep in mind the following guidelines when formatting timestamps and labels for YouTube descriptions:
</p>

<ul>
<li>Format the timestamp in the following format: <code>[hour]:[minute]:[second]</code>. If
    there's no hour, you don't need to include it.</li>
<li>Specify the label of the timestamp on the same line as the timestamp.</li>
<li>Place each timestamp on a new line in the video description.</li>
<li>Link the timestamp to the specified point in the video.</li>
<li>Make sure the label contains at least one word.</li>
<li>List the timestamps in chronological order.</li>
</ul>

<p>If you want to enable Video Chapters on YouTube, follow these <a href="https://support.google.com/youtube/answer/9884579">additional guidelines</a>.</p>

<h3 id="clip-guidelines"><code>Clip</code> and <code>SeekToAction</code> guidelines</h3>

<p>
  If you're adding <a href="https://developers.google.com#clip"><code>Clip</code></a> or <a href="https://developers.google.com#seek"><code>SeekToAction</code></a>
  structured data to mark video segments, follow these guidelines:
</p>

<ul>
<li>The video must have the ability to deep link into some point other than the start
    point in the video URL. For example, <code>https://www.example.com/example?t=30</code> starts
    30 seconds into a video.</li>
<li><code>VideoObject</code> structured data must be added to a page where users can watch the video. It's
    a bad user experience to point users to a page where they can't watch the video.</li>
<li>The total video duration must be a minimum of 30 seconds.</li>
<li>The video must include the required properties that are listed in the <a href="https://developers.google.com#video-object"><code>VideoObject</code></a> structured data documentation.</li>
<li><b>For <code>Clip</code> structured data only</b>: Make sure that no two clips on the same
    video defined on the same page share a start time.</li>
<li><b>For <code>SeekToAction</code> structured data only</b>: Google must be able to
     <a href="https://developers.google.com/search/docs/appearance/video#allow-fetch">fetch your video content files</a>.</li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>This section describes the structured data types related to video features in Google Search.
  You must include the required <a href="https://developers.google.com#video-object"><code>VideoObject</code></a> properties for your
  markup to be eligible for usage in Google Search. You can also include the
  recommended properties to add more information about your <code>VideoObject</code>, which could provide a better
  user experience. In addition to <a href="https://developers.google.com#video-object"><code>VideoObject</code></a>, you can add the
  following data types to enable video enhancements in Google Search:</p>

<ul>
<li><b><a href="https://developers.google.com#broadcast-event"><code>BroadcastEvent</code></a></b>: Mark up livestream
    videos to enable a LIVE badge on your video.</li>
<li><b><a href="https://developers.google.com#clip"><code>Clip</code></a></b>: Mark important segments in your video to help
    users quickly navigate to specific points in a video.
    </li>
<li><b><a href="https://developers.google.com#seek"><code>SeekToAction</code></a></b>: Enable key moments by indicating how your URL structure
    works, so that Google can automatically identify key moments and link users to those points within the video.
    </li>
</ul>

<h3 id="video-object"><code>VideoObject</code></h3>

<p>The full definition of <code>VideoObject</code> is available at
  <a href="https://schema.org/VideoObject">schema.org/VideoObject</a>.
  If you don't include the required properties, Google may not be able to extract
  any information about the video. You can also include the recommended properties to
  add more information about your content, which could provide a better user experience.
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>name</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The title of the video. Make sure to use unique text in the <code>name</code> property
        for each video on your site.</p></td>
</tr>
<tr>
<td><code>thumbnailUrl</code></td>
<td><p>Repeated <code><a href="https://schema.org/URL">URL</a></code></p>
<p>A URL pointing to the video's unique thumbnail image file. Follow the <a href="https://developers.google.com/search/docs/appearance/video#valid-thumbnail">thumbnail image guidelines</a>.</p>
</td>
</tr>
<tr>
<td><code>uploadDate</code></td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>The date and time the video was first published, in
          <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>.
          We recommend that you provide timezone information; otherwise, we will default to
          <a href="https://developers.google.com/search/docs/crawling-indexing/googlebot#timezone">the timezone used by Googlebot</a>.</p>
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
<td>
<code>contentUrl</code>
</td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<aside>We recommend that your provide the <code>contentUrl</code>
          property, if possible. This is the most effective way for Google to fetch your video
          content files. If <code>contentUrl</code> isn't available, provide <code>embedUrl</code> as an alternative.</aside>
<p>A URL pointing to the video file's actual content bytes, in one of the
          <a href="https://developers.google.com/search/docs/appearance/video#supported-video-files">supported file types</a>.
          Don't link to the page where the video lives; this must be the
          URL of the video file's actual content bytes itself.</p>
<devsite-code><pre>"contentUrl": "https://www.example.com/video/123/file.mp4"</pre></devsite-code>
<p>Make sure to follow our
          <a href="https://developers.google.com/search/docs/appearance/video">video best practices</a>.</p>
<aside><b>Tip</b>: You can ensure that only Googlebot accesses your
            content by using a
          <a href="https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot">reverse DNS lookup</a>.
        </aside>
</td>
</tr>
<tr>
<td><code>description</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The description of the video. Make sure to use unique text in the <code>description</code> property
        for each video on your site. HTML tags are ignored.</p></td>
</tr>
<tr>
<td><code>duration</code></td>
<td><p><code><a href="https://schema.org/Duration">Duration</a></code></p>
<p>The duration of the video in
        <a href="https://en.wikipedia.org/wiki/ISO_8601#Durations">ISO 8601 format</a>.
        For example, <code>PT00H30M5S</code> represents a duration of "thirty minutes and five seconds".</p>
</td>
</tr>
<tr>
<td>
<code>embedUrl</code>
</td>
<td>
<p><code><a href="https://schema.org/URL">URL</a></code></p>
<aside>We recommend that your provide the <code>contentUrl</code>
        property, if possible. This is the most effective way for Google to fetch your video
        content files. If <code>contentUrl</code> isn't available, provide <code>embedUrl</code> as an alternative.</aside>
<p>A URL pointing to a player for the specific video. Don't link to the page where the
          video lives; this must be the URL of the video player itself. Usually this is the information in
          the <code>src</code> attribute of an <code>&lt;embed&gt;</code> element.</p>
<devsite-code><pre>"embedUrl": "https://www.example.com/embed/123"</pre></devsite-code>
<p>Make sure to follow our
        <a href="https://developers.google.com/search/docs/appearance/video">Video best practices</a>.</p>
<aside><b>Tip</b>: You can ensure that only Googlebot accesses your
          content by using a <a href="https://developers.google.com/search/docs/crawling-indexing/verifying-googlebot">reverse DNS lookup</a>.</aside>
</td>
</tr>
<tr>
<td><code>expires</code></td>
<td><code><a href="https://schema.org/DateTime">DateTime</a></code>
<p>If applicable, the date and time after which the video will no longer be available, in
          <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>. Don't
          supply this information if your video does not expire. We recommend that you provide
          timezone information; otherwise, we will default to
          <a href="https://developers.google.com/search/docs/crawling-indexing/googlebot#timezone">the timezone used by Googlebot</a>.</p></td>
</tr>
<tr>
<td>
<code>hasPart</code>
</td>
<td>
<p>If your video has important segments, nest the <a href="https://developers.google.com#clip">required <code>Clip</code> properties</a> in your <code>VideoObject</code>. For example:</p>
<devsite-code><pre>&lt;script type="application/ld+json"&gt;
{
  "@context": "https://schema.org/",
  "@type": "VideoObject",
  "name": "Cat video",
  <strong>"hasPart": {
    "@type": "Clip",
    "name": "Cat jumps",
    "startOffset": 30,
    "url": "https://www.example.com/example?t=30"
  }</strong>
}
&lt;/script&gt;</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>ineligibleRegion</code>
</td>
<td><p><code><a href="https://schema.org/Place">Place</a></code></p>
<p>The region where the video isn't allowed, if applicable. If not specified, then Google assumes the video is
        allowed everywhere. Specify the countries in
        <a href="https://en.wikipedia.org/wiki/ISO_3166-1">two- or three-letter ISO 3166-1 format</a>. For
        multiple values, use multiple country codes (for example, a JSON-LD array or multiple
        <code>meta</code> tags in Microdata).</p>
<aside>We also support the <a href="https://developers.google.com#regions-allowed"><code>regionsAllowed</code></a>
          property. Add either <code>ineligibleRegion</code> or <code>regionsAllowed</code>,
          whichever makes sense for your site.
        </aside>
</td>
</tr>
<tr>
<td><code>interactionStatistic</code></td>
<td><p><code><a href="https://schema.org/InteractionCounter">InteractionCounter</a></code></p>
<p>The number of times the video has been watched. For example:</p>
<devsite-code><pre>"interactionStatistic":
  {
    "@type": "InteractionCounter",
    "interactionType": { "@type": "WatchAction" },
    "userInteractionCount": 12345
  }</pre></devsite-code>
<aside>Starting October 2019, we changed our documentation to recommend
        <code>interactionStatistic</code> instead of <code>interactionCount</code>. While we continue
         to support <code>interactionCount</code>, we recommend <code>interactionStatistic</code>
          moving forward.</aside>
</td>
</tr>
<tr>
<td>
<code>publication</code>
</td>
<td>
<p>If your video is happening live and you want to be eligible for the LIVE badge, nest
          the <a href="https://developers.google.com#broadcast-event"><code>BroadcastEvent</code> properties</a> in your
          <code>VideoObject</code>. For example:</p>
<devsite-code><pre>&lt;script type="application/ld+json"&gt;
{
  "@context": "https://schema.org/",
  "@type": "VideoObject",
  "name": "Cat video",
  <strong>"publication": {
    "@type": "BroadcastEvent",
    "name": "First scheduled broadcast",
    "isLiveBroadcast": true,
    "startDate": "2018-10-27T14:00:00+00:00",
    "endDate": "2018-10-27T14:37:14+00:00"
  }</strong>
}
&lt;/script&gt;</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>regionsAllowed</code>
</td>
<td><p><code><a href="https://schema.org/Place">Place</a></code></p>
<p>The regions where the video is allowed, if applicable. If not specified, then Google assumes the video is
        allowed everywhere. Specify the countries in
        <a href="https://en.wikipedia.org/wiki/ISO_3166-1">two- or three-letter ISO 3166-1 format</a>.
        For multiple values, use multiple country codes (for example, a JSON-LD array or multiple
        <code>meta</code> tags in Microdata).
      </p>
<aside>We also support the <a href="https://developers.google.com#ineligible-region"><code>ineligibleRegion</code></a>
          property. Add either <code>ineligibleRegion</code> or <code>regionsAllowed</code>,
          whichever makes sense for your site.
        </aside>
</td>
</tr>
</tbody>
</table>

<h3 id="broadcast-event"><code>BroadcastEvent</code></h3>

<p>To be eligible for display with a LIVE badge, nest the following
  properties in your <a href="https://developers.google.com#video-object">VideoObject</a>. While
  <code>BroadcastEvent</code> properties aren't required, you must add the following properties if you
  want your video to display with a LIVE badge.</p>

<p>The full definition of <code>BroadcastEvent</code> is available at
  <a href="https://schema.org/BroadcastEvent">schema.org/BroadcastEvent</a>.</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>publication</code>
</td>
<td><p><code><a href="https://schema.org/BroadcastEvent">BroadcastEvent</a></code></p>
<p>Describes when the video is to be streamed live. Can be a list or a single instance.</p>
</td>
</tr>
<tr>
<td><code>publication.endDate</code>
</td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>Time and date of when the livestream ends or is expected to end, in
          <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>.</p>
<p>It's required to provide the <code>endDate</code> once the video has finished and is no
          longer live. If the expected <code>endDate</code> is unknown prior to the livestream
          starting, we recommend providing an approximate <code>endDate</code>.</p>
<p>If <code>endDate</code> is in the past or present, it indicates stream actually ended
          and is no longer live. If <code>endDate</code> is in the future, it indicates stream is
          scheduled to end at that time.</p>
</td>
</tr>
<tr>
<td><code>publication.isLiveBroadcast</code></td>
<td><p>Boolean</p>
<p>
          Set to <code>true</code> if the video is, has been, or will be streamed live.
        </p>
</td>
</tr>
<tr>
<td><code>publication.startDate</code>
</td>
<td><p><code><a href="https://schema.org/DateTime">DateTime</a></code></p>
<p>Time and date of when the livestream starts or is expected to start, in
          <a href="https://en.wikipedia.org/wiki/ISO_8601">ISO 8601 format</a>. If
          <code>startDate</code> is in the past or present, it indicates that the stream actually
          started. If <code>startDate</code> is in the future, it indicates stream is
          scheduled to start at that time.</p>
</td>
</tr>
</tbody>
</table>

<h3 id="clip"><code>Clip</code></h3>

<p>
  To tell Google what timestamp and label to use for the key moments feature, nest the following properties in your
  <a href="https://developers.google.com/search/docs/appearance/structured-data/video#video-object"><code>VideoObject</code></a>. While
  <code>Clip</code> properties aren't required, you must add the following properties if you
  want Google to show the timestamps and labels that you specify for your video, instead of the
  video segments that Google may automatically show for your video.</p>

<p>
  The full definition of <code>Clip</code> is
  available at <a href="https://schema.org/Clip">schema.org/Clip</a>.
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>name</code></td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>A descriptive title for the content of the clip.</p></td>
</tr>
<tr>
<td><code>startOffset</code></td>
<td><p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The start time of the clip expressed as the number of seconds from the beginning of the
          work.</p></td>
</tr>
<tr>
<td><code>url</code></td>
<td><p><code><a href="https://schema.org/URL">URL</a></code></p>
<p>A URL that points to the start time of the clip.</p>
<p>The clip URL must point to the same URL path as the video with additional query
          parameters that specify the time. </p>
<p>For example, the following URL means the video starts at 2:00 minutes:</p>
<devsite-code><pre>"url": "https://www.example.com/example?t=120"</pre></devsite-code>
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
<td><code>endOffset</code></td>
<td>
<p><code><a href="https://schema.org/Number">Number</a></code></p>
<p>The end time of the clip expressed as the number of seconds from the beginning of the
          work.</p>
</td>
</tr>
</tbody>
</table>

<h3 id="seek"><code>SeekToAction</code></h3>

<p>
  To tell Google how your URL structure works (so that Google can display key moments
  that are automatically identified for your video), nest the following properties in your
  <a href="https://developers.google.com#video-object"><code>VideoObject</code></a>. While
  <code>SeekToAction</code> properties aren't required, you must add the following properties if you
  want Google to understand how your URL structure works, so Google can link users to a point within the video.</p>

<aside>If you prefer to identify key moments in a video yourself, instead
  of letting Google automatically identify key moments, use
  <a href="https://developers.google.com#clip"><code>Clip</code> markup</a> instead of <code>SeekToAction</code>.</aside>

<p>
  The full definition of <code>SeekToAction</code> is
  available at <a href="https://schema.org/SeekToAction">schema.org/SeekToAction</a>.
</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>potentialAction</code>
</td>
<td><p><code><a href="https://schema.org/SeekToAction">SeekToAction</a></code></p>
<p>Indicates a potential action. Include the following nested properties</p>
<ul>
<li><a href="https://developers.google.com#start-offset-input"><code>potentialAction.startOffset-input</code></a></li>
<li><a href="https://developers.google.com#target"><code>potentialAction.target</code></a></li>
</ul>
<p>
          For example:
        </p>
<devsite-code><pre>{
  "@context": "https://schema.org",
  "@type": "VideoObject",
  "potentialAction" : {
    "@type": "SeekToAction",
    "target": "https://video.example.com/watch/videoID?t={seek_to_second_number}",
    "startOffset-input": "required name=seek_to_second_number"
  }
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><code>potentialAction.startOffset-input</code>
</td>
<td><p><code><a href="https://schema.org/Text">Text</a></code></p>
<p>The placeholder string that Google will identify as your timestamp structure and then
          replace with the number of seconds to skip to. Use the following value:</p>
<devsite-code><pre>"startOffset-input": "<strong>required name=seek_to_second_number</strong>"</pre></devsite-code>
<p>
<code>startOffset-input</code> is an annotated property. See the
          <a href="https://schema.org/docs/actions.html#part-4"><code>Potential Actions</code></a>
          page for more information.
        </p>
</td>
</tr>
<tr>
<td><code>potentialAction.target</code>
</td>
<td><p><code><a href="https://schema.org/EntryPoint">EntryPoint</a></code></p>
<p>The URL of the page that contains this <code>VideoObject</code>, including a placeholder in the URL structure
          that indicates where Google can insert the number of seconds to skip to in the video.
          This is how Google understands your URL structure and how you format your timestamps.
          Replace the timestamp part of the URL with the following placeholder
          string:</p>
<devsite-code><pre>{seek_to_second_number}</pre></devsite-code>
<p>
          For example, replace the timestamp part of the URL:
        </p>
<devsite-code><pre>"target": "https://video.example.com/watch/videoID?t=<strong>30</strong>"</pre></devsite-code>
<p>So that the timestamp now looks like this:</p>
<devsite-code><pre>"target": "https://video.example.com/watch/videoID?t=<strong>{seek_to_second_number}</strong>"</pre></devsite-code>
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
