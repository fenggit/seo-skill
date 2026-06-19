---
source: "https://developers.google.com/search/docs/monitor-debug/bubble-chart-analysis"
title: "Improving SEO with a Search Console bubble chart"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Improving SEO with a Search Console bubble chart

> Source: https://developers.google.com/search/docs/monitor-debug/bubble-chart-analysis
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Analyzing Search performance data is always a challenge, but even more so when you have plenty of
  long-tail queries, which are harder to visualize and understand. A
  <a href="https://support.google.com/datastudio/answer/7207785">bubble chart</a>
  can help you understand which queries are performing well for your site, and which could be improved.
</p>

<p>
  If you'd like to test the techniques discussed here, you can
  <a href="https://datastudio.google.com/reporting/1e5b5f6a-38d7-4547-a54b-69594681a09b/page/xFbeC/preview">connect your data to Looker Studio</a> and play with the chart settings.
</p>

<p>
  If you haven't read <a href="https://developers.google.com/search/blog/2022/03/connecting-data-studio">connecting Search Console to Looker Studio</a> and
  <a href="https://developers.google.com/search/blog/2022/03/monitoring-dashboard">monitoring Search traffic with Looker Studio</a>,
  consider checking them out to understand more about what you can do with Search Console in Looker
  Studio.
</p>

<h2 id="understanding-the-chart">Understanding the chart</h2>

<p>
  A bubble chart is a great visualization when you have multiple metrics and dimensions because it
  lets you to see relationships and patterns in your
  data more effectively. In the example shown here, you can see
  <a href="https://support.google.com/webmasters/answer/7576553#choosingmetrics">click-through rate</a>
  (CTR), average position, and clicks for the query and device dimensions in one view.
</p>

<img alt="Elements in the Search Console bubble chart" src="https://developers.google.com/static/search/docs/images/search-console-bubble-chart.png"/>

<p>
  This section goes into detail on some of the chart elements to clarify what the chart shows, and what it doesn't.
</p>

<h3 id="data-source">Data source</h3>

<p>
  The bubble chart shown in this page uses the Site Impression table available through the
  <a href="https://support.google.com/datastudio/answer/7314895">Search Console data source</a>,
  which includes <a href="https://support.google.com/webmasters/answer/7576553">Search performance data</a>
  aggregated by site and queries.
</p>

<h3 id="filters-and-data-controls">Filters and data controls</h3>

<p>
  There are five customization options in the chart to help you control your data effectively:
</p>

<ol>
<li><b><a href="https://support.google.com/datastudio/answer/7415591">Data control</a></b>:
    Choose the Search Console property you'd like to analyze.</li>
<li><b>Date range</b>: Choose the date range you'd like to see in the report; by default you'll see
    the last 28 days.</li>
<li><b>Query</b>: Include or exclude queries to focus on. You can <a href="https://developers.google.com/search/blog/2021/06/regex-negative-match">filter your data</a>
    similar to how you do it in Search Console.</li>
<li><b>Country</b>: Include or exclude countries.</li>
<li><b>Device</b>: Include or exclude device categories.</li>
</ol>

<h3 id="axes">Axes</h3>

<p>
  The axes in the chart are average position (y-axis) and site CTR (x-axis). There are three
  significant transformations in the axes:
</p>

<ol>
<li><b>Reverse y-axis direction</b>: Since the y-axis shows average position,
  inverting it means that 1 is at the top.
    For most charts, the best position is in the top right corner, so it is more intuitive to invert
    the y-axis when using it to display average position.</li>
<li><b>Log scale</b>: Using a <a href="https://en.wikipedia.org/wiki/Logarithmic_scale">logarithmic scale</a>
    for both axes lets you to have a better understanding of queries that are in the extremities of
    the chart (very low CTR, average position, or both).</li>
<li><b><a href="https://support.google.com/datastudio/answer/9921462">Reference lines</a></b>:
    The reference line is very helpful to highlight values that are above or below a certain threshold.
    Looking at the average, median, or a certain percentile can call attention to deviations from the
    pattern.</li>
</ol>

<h3 id="bubbles">Bubbles</h3>

<p>
  Each bubble in the chart represents a single query, with the following
  <a href="https://support.google.com/datastudio/answer/7207785#style-properties">style properties</a>:
</p>

<ul>
<li><b>Size</b>: Using the number of clicks as the bubble size helps you see in a glance which
  queries are driving the bulk of the traffic—the larger the bubble the more traffic the query
  generates.</li>
<li><b>Color</b>: Using the device category as the bubble color helps you understand the differences
    between mobile and desktop Search performance. You can use any dimension as the color, but as the
    number of values increases, the harder it is to recognize patterns.</li>
</ul>

<h2 id="analyzing-the-data">Analyzing the data</h2>

<p>
  The goal of this visualization is to help surface query optimization opportunities. The chart
  shows query performance, where the y-axis represents average position, the x-axis represents CTR
  the bubble size represents total number of clicks, and the bubble color represents
  device category.
</p>

<p>
  The red Average dashed reference lines show the average for each of the axes, which split the chart
  into quadrants, showing four types of query performance. Your quadrants are likely to look
  different than the one shared in this post; they'll depend on how your site queries
  are distributed.
</p>

<img alt="Bubble chart showing four types of query performance" src="https://developers.google.com/static/search/blog/images/query-performance-types.png"/>

<p>
  The chart shows four groups of queries, which you can analyze to help you decide where to invest
  your time when optimizing your Google Search performance.
</p>

<ol>
<li><b>Top position, high CTR</b>: There's not much you need to do for those; you're doing a
  great job already.</li>
<li><b>Low position, high CTR</b>: Those queries seem relevant to users; the queries get a high CTR
    even when ranking lower
    than the average query on your website. If the query average position moves up, it could have a
    significant impact on your performance—focus on improving SEO for these queries. For example,
    a top query in quadrant 2 for a gardening website could be "how to build a wooden shed."
    Check if you have a page about this already, and proceed in two ways:
    <ul>
<li>If you don't have a page, consider creating one to centralize all the info you have in the
      website about the subject.</li>
<li>If you do have a page, consider adding content to better address that user need.</li>
</ul>
</li>
<li><b>Low position, low CTR</b>: When looking at queries with low CTR (both with low and top
    position), it's especially interesting to look at the bubble sizes to understand which queries
    have a low CTR but are still driving significant traffic. While the queries in this
    quadrant might seem unworthy of your effort, they can be divided into two main groups:
  <ul><li><b>Related queries</b>: If the query in question is important to you, it's a good start to
    have it appearing in Search already. Prioritize these queries over queries that are not appearing
    in Search results at all, as they'll be easier to optimize.</li>
<li><b>Unrelated queries</b>: If your site doesn't cover content related to this query, maybe it's a
    good opportunity to fine tune your content or focus on queries that will bring relevant traffic.</li></ul></li>
<li><b>Top position, low CTR</b>: Those queries might have a low CTR for various reasons. Check the
    largest bubbles to find signs of the following:
    <ul>
<li>Your competitors may have <a href="https://developers.google.com/search/docs/appearance/search-result-features">structured data markup</a>
        and are showing up with rich results, which might attract users to click their results instead of
        yours. Consider optimizing for the most common
        <a href="https://developers.google.com/search/docs/appearance/visual-elements-gallery">visual elements in Google Search</a>.</li>
<li>You may have optimized, or be "accidentally" ranking, for a query that users are not interested
        in relation to your site. This might not be an issue for you, in which case you can ignore those
        queries. If you prefer people not to find you through those queries (for example, they contain
        offensive words), try to fine-tune your content to remove mentions that could be seen as
        synonyms or related queries to the one bringing traffic.</li>
<li>People may have already found the information they needed, for example your company's opening
        hours, address, or phone number. Check the queries that were used and the URLs that contained the
        information. If one of your website goals is to drive people to your stores, this is working as
        intended; if you believe that people should visit your website for extra information, you could
        try to optimize your titles and description to make that clear. See next section for more details.</li>
</ul>
</li>
</ol>

<p>
  We haven't mentioned the device categories because they can be used as additional signs of query
  performance. For example, suppose some queries are more relevant when people are navigating in the
  street, trying to find a location; in that case, the query might have a high performance
  on mobile devices, but a low performance on desktop.
</p>

<h2 id="improving-seo-for-specific-queries">Improving SEO for specific queries </h2>

<p>
  Once you find queries that are worth the time and effort, make sure to optimize or create pages
  related to those queries.
</p>

<p>
  After you find the queries using the visualization shown in this page, you can
  <a href="https://support.google.com/webmasters/answer/7576553#filteringdata">create a query filter</a>
  for specific queries using the Search Console user interface, or create a
  <a href="https://support.google.com/looker-studio/answer/7516660">pivot table</a>
  using Looker Studio; in both ways, you can check all the pages that are receiving
  traffic for a specific query. After you know the queries you want to optimize and their related
  URLs, use the <a href="https://developers.google.com/search/docs/fundamentals/seo-starter-guide">SEO starter guide</a>
  to optimize your content. Here are some tips:
</p>

<ul>
<li>Ensure that your <a href="https://developers.google.com/search/docs/appearance/title-link#page-titles">title</a> elements,
  <a href="https://developers.google.com/search/docs/appearance/snippet#meta-descriptions">description meta tags</a>, and alt
  attributes are descriptive, specific, and accurate.</li>
<li>Use heading elements to emphasize important text and help create a hierarchical structure for
    your content, making it easier for users and search engines to navigate through your document.</li>
<li>Think about other words that a user might search for to find a piece of your content, for
    example, synonyms and related queries. You can
    use the <a href="https://ads.google.com/home/tools/keyword-planner/">Keyword Planner</a>
    provided by Google Ads to help you discover new keyword variations and see the approximate search
    volume for each keyword. You can also
    <a href="https://developers.google.com/search/docs/monitor-debug/google-trends">use Google Trends</a> to find ideas
    from rising topics and queries related to your website.</li>
</ul>

<devsite-hats-survey></devsite-hats-survey>
