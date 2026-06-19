---
source: "https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console"
title: "Using Search Console and Google Analytics data for SEO"
last_updated: "2026-01-07 UTC"
fetched_at: "2026-06-19"
---

# Using Search Console and Google Analytics data for SEO

> Source: https://developers.google.com/search/docs/monitor-debug/google-analytics-search-console
> Last updated: 2026-01-07 UTC
> Fetched: 2026-06-19

<p>
  Using <a href="https://developers.google.com/search/docs/monitor-debug/search-console-start">Search Console</a> and
  <a href="https://developers.google.com/analytics">Google Analytics</a> together can give you a more
  comprehensive picture of how your audience discovers and experiences your website, which can help
  you make more informed decisions as you work on your site's SEO. This guide explains how to use
  <a href="https://support.google.com/looker-studio/answer/6283323">Looker Studio</a>
  to monitor metrics from Search Console and Google Analytics, visualize the data together, and
  troubleshoot data discrepancies between the tools.
</p>

<h2 id="about-tools">About Google Analytics and Search Console</h2>

<p>
  Using both of these tools together can help you understand your audience better, and how they
  experience your website (before and after they land on your site). It can give you a quick idea of
  how your site is performing on Google Search and how it relates to other traffic sources.
</p>

<ul>
<li><b>Search Console</b>: Provides data about <strong>how your website is performing
    in Google Search results</strong>, such as how many times your website shows up in search results
    (impressions), how many times people click to visit your site from Search (clicks), which
    search terms bring people to your website (queries), and more. It focuses on activity that
    happened before a person arrived at your website from Google Search.
</li>
<li><b>Google Analytics</b>: Provides data about <strong>visitors' interactions with your
   website</strong>, such as which pages they visit, how long they stay, and what actions they take.
  It also shows you data about where your audience is coming from, which can help you measure the
  effectiveness of your traffic channels, like email, referrals from other websites or social
  platforms, paid search, and organic search.
</li>
</ul>

<aside><b>Just getting started?</b> You'll need Search Console and Google Analytics
  accounts to get started. If you don't have one already, learn how to
<a href="https://support.google.com/webmasters/answer/9008080">verify your site in Search Console</a>
 and <a href="https://support.google.com/analytics/answer/9304153">set up Google Analytics</a>.
</aside>

<h3 id="comparing-data">Comparing data in Google Analytics and Search Console</h3>

<p>
  Comparing Search Console performance data with Google Analytics organic traffic can be
  particularly helpful when attributing conversions (such as ecommerce transactions, newsletter
  signups, lead generation form fill) to Google Search traffic. However, these tools use different
  metrics and systems, which means the data won't match completely and you'll have access to more
  metrics when you visit each tool.
</p>

<p>
  To get an idea of the general pattern of your data, we recommend focusing on these two metrics,
  as they're the most comparable:
</p>

<table>
<tr>
<td>
<p>
<b>Search Console Clicks</b>
</p>
<p>
          A <em><a href="https://support.google.com/webmasters/answer/7042828#click">click</a></em>
          happens when a person clicks on a link in a Google Search result leading to your website.
        </p>
</td>
<td>
<p>
<b>Google Analytics Sessions</b>
</p>
<p>
          A <em><a href="https://support.google.com/analytics/answer/9191807">session</a></em>
          is a period of time during which a user interacts with your website or app.
        </p>
</td>
</tr>
</table>

<aside>Clicks and sessions are calculated differently, which means that when you
  compare the data, you'll likely see different numbers. To learn more about why the numbers are
  different, read the section on <a href="https://developers.google.com#discrepancies">understanding data discrepancies</a>.</aside>

<h2 id="monitor">Monitor your Google organic search traffic in Looker Studio </h2>

<p>
  Using Looker Studio, you can visualize your site's organic search traffic from both Search Console
  and Google Analytics in one view. To start monitoring with your own data, you can use our
  <a href="https://lookerstudio.google.com/reporting/408e669d-07d1-4353-a1dc-94f06bde27ef/page/Hqrp/preview">Looker Studio dashboard template</a>.
</p>

<h3 id="set-up">Set up the dashboard</h3>

<p>When you first open the dashboard template, you'll see several errors. This happens because you need to
  configure your own data before you can see the charts:</p>

<ol>
<li>Open the <a href="https://lookerstudio.google.com/reporting/408e669d-07d1-4353-a1dc-94f06bde27ef/page/Hqrp/preview">dashboard template</a>.</li>
<li>Click <b>Use my own data</b>.</li>
<li>Configure your data sources:
    <ol>
<li><a href="https://cloud.google.com/looker/docs/studio/connect-to-search-console">Connect to Search Console</a>
        and choose <b>URL Impression</b> in the Tables panel.</li>
<li><a href="https://cloud.google.com/looker/docs/studio/connect-to-google-analytics">Connect to Google Analytics</a>.</li>
</ol>
</li>
<li>Continue connecting each chart to its relevant data source.</li>
</ol>

<h3 id="understanding-dashboard">Understanding the dashboard</h3>

<p>
  The dashboard shows you Google Analytics and Search Console data side by side. To help you
  recognize each data source, the dashboard uses orange for Google Analytics and blue for Search
  Console in all charts.
</p>

<h4 id="filters">Filters and data controls</h4>

<p>
  To better focus on Google organic Search traffic, the Google Analytics data is already filtered to
  include only sessions from <code>Session source = google</code> and <code>Session medium = organic</code>.
</p>

<img alt="Filtering the session source and session medium in Looker Studio" src="https://developers.google.com/static/search/docs/images/scga-session-source-medium.png"/>

<aside><b>Advanced tip</b>: If you want to blend or join the data to see per-query
   data, you could use the country, device, landing page dimensions. The most effective way to do
  it is through BigQuery, using <a href="https://support.google.com/webmasters/answer/12917675">Search Console bulk exports</a>
  and <a href="https://support.google.com/analytics/answer/9358801">Google Analytics BigQuery exports</a>.
  You can also do it using the <a href="https://support.google.com/looker-studio/answer/9061421">Looker Studio blending feature</a>.
</aside>

<p>The dashboard includes the following filters and data controls to help you control your data effectively:</p>

<img alt="Filters and data controls in Looker Studio" src="https://developers.google.com/static/search/docs/images/scga-filters-data-controls.png"/>

<ol>
<li><b><a href="https://support.google.com/datastudio/answer/7415591">Data controls</a></b>:
    Choose the Search Console and Google Analytics property you'd like to analyze. Toggling
    between properties can be particularly useful if you have access to multiple accounts and want
    to switch between them.</li>
<li><b>Country and device</b>: Include or exclude countries and device categories.
    <aside>To compare apples to apples, we recommend that you <strong>pick the same
      filter for both data sources</strong>. So if you're filtering Search Console to mobile
      devices in Australia, be sure to change your Google Analytics filters too.
    </aside>
</li>
<li><b>Date range</b>: Choose the date range you'd like to see in the dashboard. The
     default time range of the report is "last 28 days", but Search Console data can be delayed by
    a couple of days. You can always change the time range to suit your needs.</li>
</ol>

<h4 id="metrics">Metrics</h4>

<p>
  The dashboard uses five metrics, which provide an overall picture of the volume and quality of
  your website's organic search traffic:
</p>

<img alt="Metrics in the Looker Studio dashboard: sessions, engagement rate, returning users, clicks and CTR" src="https://developers.google.com/static/search/docs/images/scga-metrics.png"/>

<table>
<thead>
<tr>
<th>Metrics in the dashboard</th>
</tr>
</thead>
<tbody>
<tr>
<td><b>1. Sessions</b>
<br/>(Google Analytics)
      </td>
<td>A period of time during which a user interacts with your website. In the context of a
        website, a session starts when a user views a page or screen on your website and no session
        is active (for example, their previous session has timed out). This shows the
        volume of traffic on your website that is attributed to organic search. Learn more about
        <a href="https://support.google.com/analytics/answer/9191807">how sessions are counted</a>.
      </td>
</tr>
<tr>
<td><b>2. Engagement rate</b>
<br/>(Google Analytics)
      </td>
<td>
<p>
          The percentage of sessions that engage with your content. An engaged session is one that
          meets any of the following criteria:
        </p>
<ul>
<li>A session that had a <i><a href="https://support.google.com/analytics/answer/9355848">key event</a></i></li>
<li>A session that lasted longer than 10 seconds</li>
<li>A session that had 2 or more page views</li>
</ul>
<p>
          Learn more <a href="https://support.google.com/analytics/answer/11109416">about engagement rate</a>.
        </p>
</td>
</tr>
<tr>
<td><b>3. Returning users</b>
<br/>
        (Google Analytics)
      </td>
<td>The percentage of users who have initiated at least one previous session and came back to
        your website. This shows whether people come back to your website through organic Search.
        Learn more <a href="https://support.google.com/analytics/answer/12253918">about returning users</a>.
      </td>
</tr>
<tr>
<td><b>4. Clicks</b>
<br/>(Search Console)
      </td>
<td>The total number of clicks from Google Search results leading the user to your website.
        Learn more about <a href="https://support.google.com/webmasters/answer/7042828#click">how clicks are counted</a>.
      </td>
</tr>
<tr>
<td><b>5. Click-through rate (CTR)</b>
<br/>
        (Search Console)
      </td>
<td>The click count divided by the impression count. This shows how often users who see your
        website on Google Search results click a link to visit it.
      </td>
</tr>
</tbody>
</table>

<h4 id="charts">Charts</h4>

<p>
  The dashboard also includes several charts, which can help you better analyze how your audience is
  visiting your site when coming from Google organic search. Remember that orange is for Google
  Analytics data, and blue is for Search Console data.
</p>

<p>
  These charts focus on patterns that can help you understand when something happens. The dashboard
  goal is not to dive deep into the data; it's for quickly spotting changes in traffic.
</p>

<aside>
  Even though the sources of data are different, the general trends and patterns should be similar. If
  you see that the charts are significantly different, read through the <a href="https://developers.google.com#discrepancies">discrepancies section</a>.
</aside>

<img alt="Charts in the Looker Studio dashboard: sessions and engagement rate over time, percentage of organic search traffic over time, clicks and CTR over time, top pages and queries by click and CTR, and top countries tables" src="https://developers.google.com/static/search/docs/images/scga-charts.png"/>

<ol>
<li><b>Organic sessions and engagement rate over time</b>: Sessions show the volume of
    traffic you're getting from Search, and engagement rate shows the quality of the traffic; having
    both together is a good way to assess if your organic search traffic is doing well.
    <ul>
<li><b>If you see a big change in your organic traffic,</b> go to Search Console to
         analyze further, we have documentation explaining <a href="https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops">what to do if you see a drop in traffic</a>.
      </li>
<li><b>If you see a drop in engagement rates,</b> analyze your content and try to
        understand if you can make it more relevant to your organic search audience (for example by
        making sure that the page content is closely related to the queries your audience is using
        to find you).
      </li>
</ul>
</li>
<li><b>Percentage of organic search traffic over time</b>: There's no good or bad
    percentage, as this depends on your audience and your business. If the trend changes
    significantly, and the sessions and engagement chart did not, go to Google Analytics and
    review your <a href="https://support.google.com/analytics/answer/12923437">Traffic acquisition report</a>.
    Maybe some other traffic source is increasing or decreasing significantly, which could drive
    the organic search percentage up or down.
  </li>
<li><b>Clicks and CTR over time</b>: Clicks and CTR show volume and quality of your
    performance on Google Search: they show if people click your site in search results and if your
    search <a href="https://developers.google.com/search/docs/appearance/snippet">snippets</a> are successful in persuading
    people to click through. If you see a change in your usual pattern, check which specific queries
    and pages <a href="https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops">experienced a drop</a>
    or a spike.
  </li>
<li><b>Top pages and queries by click and CTR:</b> The specific pages and queries that
    are receiving the highest number of clicks. This and the country tables also include columns
    showing how much the metrics available changed from the previous period that was selected in the
    date range picker.</li>
<li><b>Top countries tables</b>: If your site serves multiple countries or regions, it
    might be worth looking deeper into those stats. You can do that both in Google Analytics (using
    a <a href="https://support.google.com/analytics/answer/11377859">report filter</a>)
    or in Search Console (using a <a href="https://support.google.com/webmasters/answer/7576553#filteringdata">performance filter</a>);
    after you filter your data to include only a specific country, you can look for changes in pages
    or queries over time.</li>
</ol>

<h2 id="investigate-more-deeply-in-google-analytics-and-search-console">Investigate more deeply in Google Analytics and Search Console</h2>

<p>
  The source of truth for Search performance will always be Search Console, while the source of
  truth for behavior inside your site will be Google Analytics. The organic Google Search traffic
  dashboard can help you monitor your search traffic, but not necessarily to debug and find
  solutions for issues with your traffic (for that, you can access each tool directly).
</p>

<p>
  In Google Analytics, the following reports are particularly useful for diving deeper and
  investigating your site's organic search performance:
</p>

<ul>
<li><b><a href="https://support.google.com/analytics/answer/12923437">Traffic acquisition report</a></b>:
    Investigate the session sources. Here you can see how many sessions originated from the channel
    "Organic Search" and the source "Google". You can use this to understand more about your Google
    Search traffic, for example, which actions people took on your website, and if eventually they
    made a purchase or subscribed to your content.
  </li>
<li><b><a href="https://support.google.com/analytics/answer/12931766">Landing page report</a>
    with a filter to include only sessions from google organic</b>: This gives you an idea of how useful the page
    is to your organic traffic, and also how well the page does in terms of driving engagement and
    conversions on your website.</li>
</ul>

<p>
  In Search Console, the Performance reports are the most useful for understanding traffic
  fluctuations. Start by reviewing the <a href="https://support.google.com/webmasters/answer/7576553#common_tasks">Performance report common tasks</a>
  to understand the data, and if necessary, try <a href="https://developers.google.com/search/docs/monitor-debug/search-console-start">other reports available</a>
  in the tool.
</p>

<h2 id="discrepancies">Understanding data discrepancies between Google Analytics and Search Console</h2>

<p>
  When comparing the data between these tools, you will notice that even the most similar
  metrics—sessions and clicks—don't match exactly. Although the total counts don't
  match exactly, what's important is that the general trends have the same pattern. This section
  explains why there may be differences, and how to minimize larger discrepancies (if applicable).
</p>

<ul>
<li><b>Small discrepancy</b>: If the difference is small, you can ignore the discrepancies. Since
     the systems are different, it's normal and expected that the numbers will be a little
    different, and it's not something you need to fix.
  </li>
<li><b>Big discrepancy</b>: If the difference is considerable, look further into the <a href="https://developers.google.com#big-discrepancy">following reasons</a>.
    You may be able to minimize the difference, or at least pinpoint the reason why the
    numbers vary.</li>
</ul>

<h3 id="big-discrepancy">Main reasons for a big discrepancy in clicks and sessions</h3>

<p>
  When looking at the organic Google Search traffic dashboard, or when comparing sessions to clicks
  data exported from the tools, you might notice that you have a difference between Google Analytics
  and Search Console data. If you find a discrepancy in the data, check if any of the following
  scenarios apply to your site. There might be more than one reason depending on your site
  configurations, audience, and traffic composition.
</p>

<aside>This list includes the most common issues, but some of these reasons can't
  be effectively debugged (due to the nature of the systems). However, knowing about them will
  help you make <strong>reasonable inferences</strong>.
</aside>

<table>
<thead>
<tr>
<th>Reasons for a big discrepancy in clicks and sessions</th>
</tr>
</thead>
<tbody>
<tr>
<td><b>Implementation in Google Analytics</b></td>
<td>
<p>
          Google Analytics is a tool that lets you collect behavioral data by implementing a
          tag on your website or app — so it depends on what and how you implement it. In
          Google Analytics, there are implementation and configuration issues that can affect your
          data quality. For example, there could be pages on your website where the Analytics tag is
          missing. To make sure your Analytics is set up properly, follow the steps in the
          <a href="https://support.google.com/analytics/answer/9304153">set up guide</a>.
        </p>
<p>
          On the other hand, Search Console is a tool that gives you access to Google Search data,
          which is processed by Google for all properties uniformly. This means that the way you
          configure your settings will have less impact on the data.
        </p>
</td>
</tr>
<tr>
<td><b>Cookies or tracking</b></td>
<td>
<p>
          If your site is asking users to accept tracking, and users opt out, that can skew Google
          Analytics data. Read this
          <a href="https://support.google.com/analytics/answer/12329599">introduction to user consent management</a>
          to learn more about how to handle this from an Analytics perspective.
        </p>
</td>
</tr>
<tr>
<td><b>Timezone</b></td>
<td>
<p>
          You can choose your timezone in Google Analytics, but you can't customize that in Search
          Console, where the <a href="https://support.google.com/webmasters/answer/7576553#timezone">default time zone is Pacific Time (PT)</a>.
          This is particularly noticeable if you set
          your timezone in Google Analytics to a location that has a big offset from PT (for
          example, if your site primarily serves users in Australia).
        </p>
</td>
</tr>
<tr>
<td><b>Attribution</b></td>
<td>
<p>
          There are <a href="https://support.google.com/analytics/answer/10596866">three attribution models</a>
          available to you in Google Analytics, while Search Console counts every click in Google
          Search. The closest attribution model available is the default model in Google Analytics.
        </p>
</td>
</tr>
<tr>
<td><b>Canonical URLs</b></td>
<td>
<p>
          Search Console <a href="https://support.google.com/webmasters/answer/7042828#url">reports only on the Google Search canonical URL</a>,
          whereas Google Analytics reports on any URL that includes the tracking code. That means
          that you'll likely see higher numbers of URLs in Google Analytics.
        </p>
</td>
</tr>
<tr>
<td><b>Traffic breakdowns</b></td>
<td>
<p>
          Search Console breaks down the traffic by web, image, video, news and Discover. These
          category breakdowns are different in Google Analytics.
        </p>
</td>
</tr>
<tr>
<td><b>Non-HTML pages</b></td>
<td>
<p>
          If your site has non-HTML pages (for example, PDFs), Search Console includes
          these pages by default if they're shown or clicked in Search. Your Google Analytics may
          not be configured to measure them — a good place to start is turning on the
          <a href="https://support.google.com/analytics/answer/9216061">enhanced measurement events.</a>
</p>
</td>
</tr>
<tr>
<td><b>Bot traffic</b></td>
<td>
<p>
          Google Analytics <a href="https://support.google.com/analytics/answer/9888366">automatically excludes traffic from known bots</a>
          and spiders automatically, while Search Console doesn't necessarily filter them out.
        </p>
</td>
</tr>
</tbody>
</table>

<h2 id="resources">Resources for using Search Console and Google Analytics together</h2>

<p>
  If you'd like to learn about other ways to analyze and visualize Search Console and Google
  Analytics together, check out these resources:
</p>

<ul>
<li><b><a href="https://support.google.com/analytics/answer/10737381">Connect Search Console to Google Analytics</a></b>:
     This makes a few Search Console reports available within Google Analytics, which can be helpful
    if you're looking for a quick way to access the queries and landing pages that drove Google
    organic search traffic to your website.
  </li>
<li><b><a href="https://sitekit.withgoogle.com/documentation/getting-started/connecting-services/">Site Kit plugin for WordPress</a></b>:
    If your site is on WordPress, you can view both Google Analytics and Search Console data in a
    single dashboard within Wordpress.
  </li>
<li><b>Search Console Bulk data export and Google Analytics export to BigQuery</b>: To
     get the most details and minimize data discrepancies, we recommend
    <a href="https://support.google.com/webmasters/answer/12917675">exporting your Search Console data to BigQuery</a>
     and merging it with data from the <a href="https://support.google.com/analytics/answer/9358801">Google Analytics BigQuery export</a>.</li>
</ul>

<devsite-hats-survey></devsite-hats-survey>
