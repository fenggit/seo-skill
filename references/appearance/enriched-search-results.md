---
source: "https://developers.google.com/search/docs/appearance/enriched-search-results"
title: "Enriched search results"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Enriched search results

> Source: https://developers.google.com/search/docs/appearance/enriched-search-results
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>In addition to standard rich results, Google Search supports a more interactive and enhanced class of rich result called <i>enriched search results</i>. Enriched search results often include an immersive experience or other advanced interaction feature. For example, here is a Jobs enriched result that might appear if a user searched for "jobs in United States":</p>

<img alt="Jobs enriched search result" src="https://developers.google.com/static/search/docs/images/jobs-search-ui.png"/>

<p>Enriched search enables the user to search across the various properties of a structured data item; for example, a user might search for chicken soup recipes under 200 calories, or recipes that take less than 1 hour of preparation time.</p>

<h2 id="implementing-enriched-search">Implementing enriched search</h2>

<p>Enriched search is a subset of rich results, and is implemented using <a href="https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data">structured data</a>. Some rich result types are only available as enriched search types (for example, recipes, jobs, and events); other rich result types can be extended to be an enriched search type with the addition of a few properties. The documentation for a rich result type explains whether and how it can be extended from a basic rich result to an enriched result.</p>

<p><a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery">Technical information and a gallery of results is available here.</a></p>

<p>Enriched search is driven by the Google Search ranking algorithm; in addition to adding the correct structured data on your pages, you must follow the following quality guidelines so that Google can properly index and rank your pages.</p>

<ul>
<li>The <a href="https://developers.google.com/search/docs/appearance/structured-data/sd-policies#quality-guidelines">Structured data quality guidelines</a></li>
<li>The <a href="https://developers.google.com/search/docs/essentials">Search Essentials</a></li>
<li>The <a href="https://developers.google.com#guidelines">enriched search quality guidelines</a></li>
</ul>

<aside><b>A note about duplicate structured data content</b>: Structured data is typically duplicated across many pages within a site, and for good reason. For example, you might post several Job listings for the same opening in multiple locations. These listings would have identical description values but different location values. The enriched search algorithm takes this into account, and these objects are not considered to be duplicates.</aside>

<h2 id="enriched-search-types">Enriched search types</h2>

<p>The following search types support an enriched search experience:</p>

<ul>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/job-posting">Job Posting</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/recipe">Recipe</a></li>
<li><a href="https://developers.google.com/search/docs/appearance/structured-data/event">Event</a></li>
</ul>

<h2 id="guidelines">Enriched search quality guidelines</h2>

<p>You must follow these spam policies to be eligible for enriched search. If the enriched search ranking algorithm decides that a large part of a site is not meeting the quality bar, it can exclude the entire site from enriched search results.</p>

<ul>
<li><b>Required properties:</b> Each enriched search type defines a required set of properties. Items missing the required properties are ineligible.</li>
<li><b>Completeness:</b> The more additional (recommended) properties you provide, the higher
  quality the item is to our users. For a job posting, users prefer jobs with explicitly stated
  salaries than those without, and enriched search ranking also takes this into consideration. If
  your recipes have actual user reviews and genuine star ratings, that is also valuable to users
  of your site and enriched search. Completeness is one of the most important ranking signals for
  enriched search.</li>
<li><b>Relevance:</b> Your marked up data must be relevant to the enriched search you are participating in. Here are some examples of irrelevant data:
    <ul>
<li>A sports live streaming site labeling broadcasts as local events.</li>
<li>A woodworking site labeling instructions as recipes.</li>
</ul>
</li>
<li><b>Leaf content:</b> Enriched search is only available for leaf pages, not for listing pages. A leaf page is a page that describes the detailed properties of an item. A listing page, on the other hand, is a category page that links to multiple leaf pages. The following are examples of listing pages:
    <ul>
<li>A page that describes "10 best ideas for cooking turkey" with links out to each recipe.</li>
<li>A page listing all the jobs at Mountain View, CA, with links to individual jobs.</li>
</ul>
</li>
<li><b>Content policies:</b> Individual enriched search has additional content-type-specific policies for each data type, as described in its documentation. Documents or sites that violate these content policies may receive less favorable ranking or ineligible for the feature.<br/>
</li>
</ul>

<devsite-hats-survey></devsite-hats-survey>
