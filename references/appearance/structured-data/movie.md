---
source: "https://developers.google.com/search/docs/appearance/structured-data/movie"
title: "Movie carousel ( Movie ) structured data"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Movie carousel ( Movie ) structured data

> Source: https://developers.google.com/search/docs/appearance/structured-data/movie
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<img alt="An illustration of how a movie rich result can appear in Google Search. It shows 3 different movies from the same website in a carousel format that users can explore and select a specific movie" src="https://developers.google.com/static/search/docs/images/movie-rich-result.png"/>

<p>
      Mark up your movie lists with structured data so users can explore movies on Google
      Search in new ways. You can provide details about the movies, such as the title of the movie, director
      of the movie, and an image of the movie. The movie carousel is only available on mobile devices.
    </p>

<aside><b>Do you want to claim a specific movie in the knowledge panel?</b> <a href="https://support.google.com/knowledgepanel/answer/7534902">Get verified on Google</a>.
      <br/>
<b>Do you want to enable a watch button?</b> <a href="https://developers.google.com/actions/media">Get started with Media
      Actions</a>.</aside>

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

<h2 id="examples">
      Examples
    </h2>

<h3 id="summary">
      Summary page + multiple full details pages
    </h3>

<p>
      The summary page has a short description of each item in the list, and each description points
      to a separate details page that is focused entirely on one item. Here's an example of the
      summary movie list in JSON-LD:
    </p>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;The Best Movies from the Oscars - 2024&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context":"https://schema.org",
      "@type":"ItemList",
      "itemListElement":[
        {
          "@type":"ListItem",
          "position":1,
          "url":"https://example.com/a-star-is-born.html"
        },
        {
          "@type":"ListItem",
          "position":2,
          "url":"https://example.com/bohemian-rhapsody.html"
        },
        {
          "@type":"ListItem",
          "position":3,
          "url":"https://example.com/black-panther.html"
        }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h3 id="single">
      Single, all-in-one-page list
    </h3>

<p>
      A single, all-in-one-page list hosts all list information, including full text of each item.
      Here's an example of a single, all-in-one movie list in JSON-LD:
    </p>

<form><input/><textarea>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;The Best Movies from the Oscars - 2024&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "ItemList",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "item": {
            "@type": "Movie",
            "url": "https://example.com/2024-best-picture-noms#a-star-is-born",
            "name": "A Star Is Born",
            "image": "https://example.com/photos/6x9/photo.jpg",
            "dateCreated": "2024-10-05",
            "director": {
                "@type": "Person",
                "name": "Bradley Cooper"
              },
            "review": {
              "@type": "Review",
              "reviewRating": {
                "@type": "Rating",
                "ratingValue": 5
              },
              "author": {
                "@type": "Person",
                "name": "John D."
              }
            },
              "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": 90,
                "bestRating": 100,
                "ratingCount": 19141
              }
            }
          },
        {
          "@type": "ListItem",
          "position": 2,
          "item": {
            "@type": "Movie",
            "name": "Bohemian Rhapsody",
            "url": "https://example.com/2024-best-picture-noms#bohemian-rhapsody",
            "image": "https://example.com/photos/6x9/photo.jpg",
            "dateCreated": "2024-11-02",
            "director": {
                "@type": "Person",
                "name": "Bryan Singer"
              },
            "review": {
              "@type": "Review",
              "reviewRating": {
                "@type": "Rating",
                "ratingValue": 3
              },
              "author": {
                "@type": "Person",
                "name": "Vin S."
              }
            },
              "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": 61,
                "bestRating": 100,
                "ratingCount": 21985
              }
            }
          },
        {
          "@type": "ListItem",
          "position": 3,
          "item": {
            "@type": "Movie",
            "name": "Black Panther",
            "url": "https://example.com/2024-best-picture-noms#black-panther",
            "image": "https://example.com/photos/6x9/photo.jpg",
            "dateCreated": "2024-02-16",
            "director": {
                "@type": "Person",
                "name": "Ryan Coogler"
              },
            "review": {
              "@type": "Review",
              "reviewRating": {
                "@type": "Rating",
                "ratingValue": 2
              },
              "author": {
                "@type": "Person",
                "name": "Trevor R."
              }
            },
              "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": 96,
                "bestRating": 100,
                "ratingCount": 88211
              }
            }
          }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</textarea></form>

<devsite-code><pre>&lt;html&gt;
  &lt;head&gt;
    &lt;title&gt;The Best Movies from the Oscars - 2024&lt;/title&gt;
    &lt;script type="application/ld+json"&gt;
    {
      "@context": "https://schema.org",
      "@type": "ItemList",
      "itemListElement": [
        {
          "@type": "ListItem",
          "position": 1,
          "item": {
            "@type": "Movie",
            "url": "https://example.com/2024-best-picture-noms#a-star-is-born",
            "name": "A Star Is Born",
            "image": "https://example.com/photos/6x9/photo.jpg",
            "dateCreated": "2024-10-05",
            "director": {
                "@type": "Person",
                "name": "Bradley Cooper"
              },
            "review": {
              "@type": "Review",
              "reviewRating": {
                "@type": "Rating",
                "ratingValue": 5
              },
              "author": {
                "@type": "Person",
                "name": "John D."
              }
            },
              "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": 90,
                "bestRating": 100,
                "ratingCount": 19141
              }
            }
          },
        {
          "@type": "ListItem",
          "position": 2,
          "item": {
            "@type": "Movie",
            "name": "Bohemian Rhapsody",
            "url": "https://example.com/2024-best-picture-noms#bohemian-rhapsody",
            "image": "https://example.com/photos/6x9/photo.jpg",
            "dateCreated": "2024-11-02",
            "director": {
                "@type": "Person",
                "name": "Bryan Singer"
              },
            "review": {
              "@type": "Review",
              "reviewRating": {
                "@type": "Rating",
                "ratingValue": 3
              },
              "author": {
                "@type": "Person",
                "name": "Vin S."
              }
            },
              "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": 61,
                "bestRating": 100,
                "ratingCount": 21985
              }
            }
          },
        {
          "@type": "ListItem",
          "position": 3,
          "item": {
            "@type": "Movie",
            "name": "Black Panther",
            "url": "https://example.com/2024-best-picture-noms#black-panther",
            "image": "https://example.com/photos/6x9/photo.jpg",
            "dateCreated": "2024-02-16",
            "director": {
                "@type": "Person",
                "name": "Ryan Coogler"
              },
            "review": {
              "@type": "Review",
              "reviewRating": {
                "@type": "Rating",
                "ratingValue": 2
              },
              "author": {
                "@type": "Person",
                "name": "Trevor R."
              }
            },
              "aggregateRating": {
                "@type": "AggregateRating",
                "ratingValue": 96,
                "bestRating": 100,
                "ratingCount": 88211
              }
            }
          }
      ]
    }
    &lt;/script&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;/body&gt;
&lt;/html&gt;</pre></devsite-code>

<h2 id="guidelines">Guidelines</h2>

<p>You must follow these guidelines to be eligible to appear in a movie carousel.</p>

<aside><b>Warning:</b> If Google detects that some of the markup on your pages
      may be using techniques that are outside our structured data guidelines, your site may receive
      a <a href="https://support.google.com/webmasters/answer/2604824">manual action</a>.</aside>

<ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/carousel#guidelines">Carousel guidelines</a></li>
<li><a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies">General structured data guidelines</a></li>
</ul>

<h2 id="structured-data-type-definitions">Structured data type definitions</h2>

<p>You must include the required properties for your content to be eligible for display as a
      rich result. You can also include the recommended properties to add more information about
      your content, which could provide a better user experience.</p>

<h3 id="movie">
<code>Movie</code>
</h3>

<p>
      In addition to the <a href="https://developers.google.com/search/docs/appearance/structured-data/carousel">Carousel properties</a>, define
      the following properties in your Carousel object.</p>

<p>
      The full definition of <code>Movie</code> is available at
      <a href="https://schema.org/Movie">schema.org/Movie</a>.
    </p>

<p>The Google-supported properties are the following:</p>

<table>
<colgroup><col/></colgroup>
<thead>
<tr><th>Required properties</th></tr>
</thead>
<tbody>
<tr>
<td><code>image</code></td>
<td><code><a href="https://schema.org/URL">URL</a></code> or <code><a href="https://schema.org/ImageObject">ImageObject</a></code>
<p>
          An image that represents the movie. Additional image guidelines:</p>
<ul>
<li>Image URLs must be
            <a href="https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps">crawlable and indexable</a>.</li>
<li>Images must represent the marked up content.</li>
<li>Images must be in .jpg, .png, or .gif format.</li>
<li>Images must have a high resolution and have a 6:9 aspect ratio. While Google can crop images
            that are close to a 6:9 aspect ratio, images largely deviating from this ratio aren't
            eligible for the feature.</li>
</ul>
</td>
</tr>
<tr>
<td><code>name</code></td>
<td><code><a href="https://schema.org/Text">Text</a></code>
<p>
          The name of the movie.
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
<td><h3 id="aggregaterating">
<code>aggregateRating</code>
</h3></td>
<td><p><code><a href="https://schema.org/AggregateRating">AggregateRating</a></code></p>
<p>Annotation for the average review score assigned to the movie. Follow the <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#guidelines">Review snippet guidelines</a> and list of required and recommended <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#aggregate-rating">AggregateRating properties</a>.</p>
</td>
</tr>
<tr>
<td><code>dateCreated</code></td>
<td><code><a href="https://schema.org/Date">Date</a></code> or <code><a href="https://schema.org/DateTime">DateTime</a></code>
<p>
          The date the movie was released.
        </p>
</td>
</tr>
<tr>
<td><code>director</code></td>
<td><code><a href="https://schema.org/Person">Person</a></code>
<p>
          The director of the movie. For example:</p>
<devsite-code><pre>"director": {
  "@type": "Person",
  "name": "Bradley Cooper"
}</pre></devsite-code>
</td>
</tr>
<tr>
<td><h3 id="review">
<code>review</code>
</h3></td>
<td><p><code><a href="https://schema.org/Review">Review</a></code></p>
<p>A nested <code>Review</code> of the movie. Follow the
            <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#guidelines">Review snippet
              guidelines</a> and the list of required and recommended
            <a href="https://developers.google.com/search/docs/appearance/structured-data/review-snippet#review-properties">review
              properties</a>.</p></td>
</tr>
</tbody>
</table>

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
