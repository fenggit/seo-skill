---
source: "https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops"
title: "Debugging drops in Google Search traffic"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Debugging drops in Google Search traffic

> Source: https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  A drop in organic Search traffic can happen for several reasons, and it may not be straightforward
  to understand what exactly happened to your site. This guide explains how to use the
  Search Console <a href="https://support.google.com/webmasters/answer/7576553">Performance report</a> and
  <a href="https://trends.google.com/">Google Trends</a> to investigate the
  reasons for a drop in Search traffic and how to address it.
</p>

<h2 id="main-causes">Main causes for drops in organic Search traffic</h2>

<p>
  To get an idea of what is affecting your Search traffic, check the sketches in the image. They show
  roughly what could potentially affect your traffic and how your graph shape would look like.
</p>

<p>
  The following sections cover the main causes you should investigate
  when analyzing a traffic drop. Also make sure to check the Search Console
  <a href="https://support.google.com/webmasters/answer/6211453">Data Anomalies page</a>
  to see if there is anything applicable to your site. The drop might be related to a change in the
  data processing or a logging error.
</p>

<h3 id="algo">Algorithmic update</h3>

<p>
  Google is always improving how it assesses content and updating its search ranking and serving
  algorithms accordingly; <a href="https://developers.google.com/search/updates/core-updates">core updates</a> and other smaller
  updates may change how some pages perform in Google Search results. We post about notable
  improvements to our systems on our <a href="https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history">list of ranking updates page</a>;
  check it to see if there's anything that's applicable to your site.
</p>

<p>
  If you suspect a drop in traffic is due to an algorithmic update, it's important to understand
  that there might not be anything fundamentally wrong with your content. To determine whether you
  need to make a change, review your top pages in Search Console and assess how they were ranking:
</p>

<ul>
<li><b><a href="https://developers.google.com#small">Small drop in position?</a></b> For example, dropping from position 2 to 4.</li>
<li><b><a href="https://developers.google.com#large">Large drop in position?</a></b> For example, dropping from position 4 to 29.</li>
</ul>

<aside>Keep in mind that positions aren't static or fixed in place. Google's
  search results are dynamic in nature because the open web itself is constantly changing with new
  and updated content. This constant change can cause both gains and drops in organic Search traffic.</aside>

<h3 id="small">Small drop in position</h3>

<p>
  A <i>small drop in position</i> is when there's a small shift in position in the top results
  (for example, dropping from position 2 to 4 for a search query). In Search Console, you might see
  a noticeable drop in traffic without a big change in impressions.
</p>

<p>
  Small fluctuations in position can happen at any time (including moving back up in position,
  without you needing to do anything). In fact, we recommend avoiding making radical changes if
  your page is already performing well.
</p>

<h3 id="large">Large drop in position</h3>

<p>
  A <i>large drop in position</i> is when you see a notable drop out of the top results for a wide
  range of terms (for example, dropping from the top 10 results to position 29).
</p>

<p>
  In cases like this, self-assess your whole website overall (not just individual pages) to make
  sure it's <a href="https://developers.google.com/search/docs/fundamentals/creating-helpful-content">helpful, reliable and people-first</a>.
  If you've made changes to your site, it may take time to see an effect: some changes can take
  effect in a few days, while others could take several months. For example, it may take months
  before our systems determine that a site is now producing helpful content in the long term. In
  general, you'll likely want to wait a few weeks to analyze your site in Search Console again to
  see if your efforts had a beneficial effect on ranking position.
</p>

<aside>
  Keep in mind that there's no guarantee that changes you make to your website will result in
  noticeable impact in search results. If there's more deserving content, it will
  <a href="https://developers.google.com/search/updates/core-updates">continue to rank well with our systems</a>.
</aside>

<h3 id="technical-issues">Technical issues </h3>

<p>
  Technical issues are errors that can prevent Google from crawling, indexing, or serving your pages
  to users. For example, server availability, robots.txt fetching, "page not found", and others.
</p>

<p>
  Note that the issues can be site-wide (for example, your website is down) or page-wide (for
  example, a misplaced <code>noindex</code> tag, which would depend on Google crawling the page,
  meaning there would be a slower drop in traffic).
</p>

<p>
  Check the <a href="https://search.google.com/search-console/settings/crawl-stats">Crawl stats report</a> and
  <a href="https://search.google.com/search-console/index">Page indexing report</a>
  to find if there's a corresponding spike in issues detected, this might help you pinpoint the
  problem.
</p>

<h3 id="security-issues">Security issues </h3>

<p>
  If your site is affected by a <a href="https://developers.google.com/search/docs/monitor-debug/security">security threat</a>,
  like malware or phishing, Google may
  alert users before they reach your site with warnings or interstitial pages, which may decrease
  Search traffic.
</p>

<p>
  Check the <a href="https://search.google.com/search-console/security-issues">Security Issues report</a>
  to find if Google detected a security threat on your website.
</p>

<h3 id="spam-issues">Spam issues</h3>

<p>
  Google detects practices that violate Google Search spam policies both through
  automated systems and, as needed, human review that can result in a <a href="https://search.google.com/search-console/manual-actions">manual action</a>.
  If your site doesn't comply with the <a href="https://developers.google.com/search/docs/essentials/spam-policies">Spam policies for Google web search</a>,
  your content might rank lower in results or not appear in results at all.
</p>

<p>
  If you suspect a drop due to a spam violation, review our <a href="https://developers.google.com/search/docs/essentials/spam-policies">spam policies</a>
  to ensure you're not engaging in spam practices that our automated systems would detect. Also, check the
  <a href="https://search.google.com/search-console/manual-actions">Manual Actions report</a>
  on Search Console to see if any have been issued to your website.
</p>

<h3 id="seasonality-and-changing-interests">Seasonality and changing interests</h3>

<p>
  Sometimes changes in user behavior will change the demand for certain queries, either due to a new
  trend, or seasonality throughout the year. This means your traffic may drop as a result of
  external influences.
</p>

<p>
  Find queries that saw a drop in clicks and impressions using the
  <a href="https://search.google.com/search-console/performance/search-analytics">Performance report</a>
  by <a href="https://support.google.com/webmasters/answer/7576553#filteringdata">applying a filter</a>
  to include only a query at a time (choose the queries that receive the most traffic); then, check
  them on <a href="https://trends.google.com/trends/">Google Trends</a> to
  understand if the drop was only for your website or throughout the web.
</p>

<h3 id="site-moves-and-migrations">Site moves and migrations</h3>

<p>
  If you change the URLs of existing pages on your site, you may experience ranking fluctuations
  while Google recrawls and reindexes your site. As a general rule, a medium-sized website can take
  a few weeks for Google to notice the change; larger sites can take longer.
</p>

<p>
  If you see a drop after moving and it's not recovering, check the <a href="https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes#troubleshooting">site move troubleshooting section</a>
  for common mistakes when migrating a site with URL changes.
</p>

<h2 id="analyze-your-search-traffic-drop-pattern">Analyze your Search traffic drop pattern</h2>

<p>
  The best way to understand what happened to your traffic is to look at the main chart in your
  Search Console Performance report, as it summarizes a lot of information.
</p>

<p>
  If both impressions and clicks dropped, check the <a href="https://developers.google.com#main-causes">list of the most common reasons</a> that
  could have caused it. If your impressions remain the same but your clicks drop, you might not be
  generating the best <a href="https://developers.google.com/search/docs/appearance/title-link">page title</a>
  and <a href="https://developers.google.com/search/docs/appearance/snippet">snippet</a> that you could, and so users don't
  understand the content of your page, or perhaps other sites had a more appealing
  <a href="https://developers.google.com/search/docs/appearance/structured-data/search-gallery">rich result</a>.
</p>

<p>
  Visit the <a href="https://search.google.com/search-console/performance/search-analytics">Search Performance report</a>
  and try <a href="https://support.google.com/webmasters/answer/7576553#filteringdata">applying filters</a>
  to your data as discussed in the following sections.
</p>

<h3 id="change-the-date-range-to-include-16-months">Change the date range to include 16 months</h3>

<p>
  Choose the <b>Date</b> filter on top of the chart and select <b>Last 16 months</b>.
  This will help you analyze the traffic drop in context and make sure it's not a drop that happens
  every year due to a festivity or a trend. If you'd like to extend the 16 months,
  you could use the <a href="https://developers.google.com/webmaster-tools/search-console-api-original/v3/searchanalytics">Search Analytics API</a> or
  <a href="https://support.google.com/webmasters/answer/12917675">bulk data exports</a>
  to pull data and store it in your systems.
</p>

<p>
<img alt="Date range filter showing Last 16 months in the Performance report in Search Console" src="https://developers.google.com/static/search/docs/images/performance-report-date-range.png"/>
</p>

<p>
  The following chart shows a Performance chart with yearly seasonality (16 months of data). Notice
  how the recent drop happened exactly as it did the previous year.
</p>

<img alt="Yearly seasonality in the Performance report in Search Console" src="https://developers.google.com/static/search/docs/images/yearly-seasonality-chart.png"/>

<h3 id="compare-the-drop-period-to-a-similar-period">Compare the drop period to a similar period</h3>

<p>
  Choose the <b>Date</b> filter on top of the chart, select the <b>Compare</b>
  tab, and then <b>Compare last 3 months to previous period</b> or <b>Compare last 3
  months year over year</b>. This will help you review what exactly changed. Make sure to click
  all tabs to find out if the change happened only for specific queries, URLs, countries, devices,
  or search appearances (learn how to create a
  <a href="https://support.google.com/webmasters/answer/7576553#comparingdata">comparison filter</a>).
</p>

<img alt="Date range filter comparison" src="https://developers.google.com/static/search/docs/images/search-console-date-range-filter-comparison.png"/>

<p>
  The following chart shows a three month comparison Performance chart. Notice how the drop in
  traffic is clear when comparing the full line (last three months) to the dotted line (previous
  three months).
</p>

<img alt="Comparison mode on Performance report showing drop in traffic" src="https://developers.google.com/static/search/docs/images/search-traffic-drop-comparison.png"/>

<h3 id="analyze-different-search-types-separately">Analyze different search types separately</h3>

<p>
  Choose the <b>Search type</b> filter on top of the chart and try the different options
  available. This will help you understand whether the drop you've seen happened in web Search,
  Google Images, or the Video or News tab.
</p>

<img alt="Search type filter in the Performance report in Search Console" src="https://developers.google.com/static/search/docs/images/performance-search-type-filter.png"/>

<h3 id="monitor-your-average-position-in-search-results">Monitor your average position in search results</h3>

<p>
  Click <b>Average position</b> above the chart. In general, you shouldn't focus too much
  on your absolute position. Impressions and clicks are ultimately the measure of success for your
  site. However, if you do see a dramatic, persistent drop in position, try
  <a href="https://developers.google.com/search/docs/fundamentals/creating-helpful-content#self-assess">self-assessing your content</a>
  to gauge if it's helpful and reliable.
</p>

<img alt="Average position decline in the Performance report in Search Console" src="https://developers.google.com/static/search/docs/images/search-average-position-decline.png"/>

<h3 id="look-for-patterns-in-the-pages-affected">Look for patterns in the pages affected</h3>

<p>
  Review the <b>Pages</b> table below the chart to find patterns that might explain where
  the drop is coming from. For example, one important factor is finding out if the drop happened
  across the whole site, a group of pages, or even just one very important page in your site. You
  can do that by comparing the drop period to a similar period, and comparing the pages
  that lost a significant amount of clicks. Select <b>Clicks Difference</b> to order it
  based on pages that lost the most traffic.
</p>

<p>
  If it's a site-wide issue, check the <a href="https://search.google.com/search-console/index">Page indexing report</a>.
  If the drop only affects a group of pages, use the
  <a href="https://support.google.com/webmasters/answer/9012289">URL inspection tool</a>
  to investigate a few pages.
</p>

<img alt="Page comparison in the Performance report in Search Console" src="https://developers.google.com/static/search/docs/images/search-console-performance-page-comparison.png"/>

<h2 id="investigate-overall-trends-in-your-industry">Investigate overall trends in your industry</h2>

<p>
  If you want to go the extra mile, you can <a href="https://developers.google.com/search/docs/monitor-debug/trends-start">use Google Trends</a>
  to understand whether the drop is a wider trend or if it's just happening for your site. These
  changes can be caused by two main factors:
</p>

<ol>
<li><b>Changing interests</b>. If there are major changes in
    what and how people search, people may start searching for different queries, or using their
    devices for different purposes. In addition, if you sell a specific brand online, there might be
    new products for the same search queries.</li>
<li><b><a href="https://en.wikipedia.org/wiki/Seasonality">Seasonality</a></b>.
    For example, the <a href="https://rhythm-of-food.net/">rhythm of food website</a>
    shows that food related queries are very seasonal: people search for diets in January, turkey in
    November, and champagne in December. Different industries have different levels of seasonality.</li>
</ol>

<p>
  To analyze trends in different industries, you can use Google Trends, which provides access to a
  largely unfiltered sample of actual search requests made to Google. It's anonymized, categorized,
  and aggregated. This allows Google to display interest in topics from around the globe or down to
  city-level.
</p>

<p>
  Check the queries that are driving traffic to your website to see if they have clear drops in
  different times of the year. In this example, you can see three types of trends
  (<a href="https://trends.google.com/trends/explore?date=today%205-y&amp;geo=US&amp;q=turkey,chicken,coffee">check the data</a>):
</p>

<ol>
<li>Turkey has a strong seasonality, peaking every year in November.</li>
<li>Chicken shows some seasonality, but less accentuated.</li>
<li>Coffee is significantly more stable; it looks like people need it throughout the year.</li>
</ol>

<img alt="Trends for turkey, chicken and coffee in Google Trends" src="https://developers.google.com/static/search/docs/images/google-trends-analysis.png"/>

<p>
  You may also want to check some other interesting insights that can help you with your Search traffic:
</p>

<ul>
<li><b>Check top queries in your region and compare them to the queries that you're getting
    traffic from</b>, as shown in Search Console's Performance report. If there are queries
    missing from your traffic, check if you have content on that subject and make sure it's being
    crawled and indexed.</li>
<li><b>Check queries related to important topics</b>. This might surface rising related
    queries and help you prepare your site for them, for example by adding related content to
    address those new topics.</li>
</ul>

<devsite-hats-survey></devsite-hats-survey>
