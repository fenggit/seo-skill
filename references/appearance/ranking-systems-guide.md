---
source: "https://developers.google.com/search/docs/appearance/ranking-systems-guide"
title: "A guide to Google Search ranking systems"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# A guide to Google Search ranking systems

> Source: https://developers.google.com/search/docs/appearance/ranking-systems-guide
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Google uses automated ranking systems that
  <a href="https://www.google.com/search/howsearchworks/how-search-works/ranking-results/">look at many factors and signals</a>
  about hundreds of billions of web pages and other content in our Search index to present the
  most relevant, useful results, all in a fraction of a second.
  This page is a guide to understanding some of our more notable ranking systems. It covers some
  systems that are part of our core ranking systems, which are the underlying technologies that
  produce search results in response to queries. It also covers some systems involved with specific
  ranking needs.
</p>

<p>
  Our ranking systems are designed to work on the page level, using a variety of signals and
  systems to understand how to rank individual pages. Site-wide signals and classifiers are also
  used and contribute to our understanding of pages. Having some good site-wide signals does not
  mean that all content from a site will always rank highly, just as having some poor site-wide
  signals does not mean all the content from a site will rank poorly.
</p>

<p>
  We regularly improve our ranking systems through
  <a href="https://www.google.com/search/howsearchworks/how-search-works/rigorous-testing/">rigorous testing and evaluation</a>
  and provide notice of
  <a href="https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history">updates to our ranking systems</a>
  when those might be useful to content creators and others.
</p>

<p>
  You can also visit our <a href="https://www.google.com/search/howsearchworks/">How Search Works site</a>
  to understand how our <a href="https://www.google.com/search/howsearchworks/how-search-works/ranking-results/">ranking systems</a>,
  combined with other processes, work together so that Google Search delivers on our mission to
  organize the world's information and make it universally accessible and useful.
</p>

<h2 id="bert">BERT</h2>

<p>
  Bidirectional Encoder Representations from Transformers (<a href="https://blog.google/products/search/how-ai-powers-great-search-results/">BERT</a>)
  is an AI system Google uses that allows us to understand how combinations of words express
  different meanings and intent.
</p>

<h2 id="crisis-info">Crisis information systems</h2>

<p>
  Google has developed systems to provide helpful and timely information during times of crisis,
  whether those involve personal crisis situations, natural disasters, or other wide-spread
  crisis situations:
</p>

<ul>
<li><b>Personal crisis:</b> Our systems work to understand when people are seeking
    information about personal crisis situations to display hotlines and content from trusted
    organizations for certain queries related to suicide, sexual assault, poison ingestion,
    gender-based violence, or drug addiction. Learn more about how
    <a href="https://support.google.com/websearch/answer/9988513">personal crisis information is displayed in Google Search</a>.</li>
<li><b>SOS Alerts: </b>During times of natural disasters or wide-spread crisis
    situations, our SOS Alerts system works to show updates from local, national, or
    international authorities. These updates may include emergency phone numbers and websites,
    maps, translations of useful phrases, donation opportunities, and more. Learn more about
    <a href="https://support.google.com/sosalerts/">how SOS Alerts work</a> and how they're part
    of Google's <a href="https://crisisresponse.google/forecasting-and-alerts/">crisis alerts</a>
    that help in times of floods, wildfires, earthquakes, hurricanes, and other disasters.</li>
</ul>

<h2 id="deduplication">Deduplication systems</h2>

<p>
  Searches on Google may find thousands or even millions of matching web pages. Some of these
  may be very similar to each other. In such cases, our systems show only the most relevant
  results to avoid unhelpful duplication. Learn more about
  <a href="https://support.google.com/websearch/answer/9603785">how deduplication works and how to see omitted results</a>
  if desired, when deduplication happens.
</p>

<p>
  Deduplication also happens with <a href="https://support.google.com/websearch/answer/9351707">featured snippets</a>.
  If a web page listing is elevated to become a featured snippet, we don't repeat the listing
  later on the first page of results. This declutters the results and helps people locate relevant
  information more easily.
</p>

<h2 id="exact-match">Exact match domain system</h2>

<p>
  Our ranking systems consider the words in domain names as one of many factors to determine if
  content is relevant to a search. However, our exact match domain system works to ensure we don't
  give too much credit for content hosted under domains designed to exactly match particular
  queries. For example, someone might create a domain name containing the words "best-places-to-eat-lunch"
  in hopes all those words in the domain name would propel content high in the rankings. Our
  system adjusts for this.
</p>

<h2 id="freshness">Freshness systems</h2>

<p>
  We have various "query deserves freshness" systems designed to show fresher content for queries
  where it would be expected.  For example, if someone is searching about a movie that's
  just been released, they probably want recent reviews rather than older articles from when
  production began. For another example, ordinarily a search for "earthquake" might bring back
  material about preparation and resources. However, if an earthquake happened recently, then
  news articles and fresher content might appear.
</p>

<h2 id="link-analysis">Link analysis systems and PageRank</h2>

<p>
  We have various systems that understand how pages link to each other as a way to determine
  what pages are about and which might be most helpful in response to a query. Among these is
  PageRank, one of our core ranking systems used when Google first launched. Those curious can
  learn more by reading the original <a href="http://infolab.stanford.edu/~backrub/google.html">PageRank research paper</a>
  and <a href="https://patents.google.com/patent/US6285999">patent</a>.
  How PageRank works has evolved a lot since then, and it continues to be part of our core
  ranking systems.
</p>

<h2 id="local-news">Local news systems</h2>

<p>
  We have systems that work to identify and surface local sources of news whenever relevant,
  <a href="https://blog.google/products/news/local-news-update-census-mapper/">such as through</a>
  our "Top stories" and "Local news" features.
</p>

<h2 id="mum">MUM</h2>

<p>
  Multitask Unified Model (<a href="https://blog.google/products/search/how-ai-powers-great-search-results/">MUM</a>)
  is an AI system capable of both understanding and generating language. It's not currently
  used for general ranking in Search but rather for some specific applications such as to
  <a href="https://blog.google/products/search/how-mum-improved-google-searches-vaccine-information/">improve searches for COVID-19 vaccine information</a>
  and to <a href="https://blog.google/products/search/information-literacy/">improve featured snippet callouts we display</a>.
</p>

<h2 id="neural-matching">Neural matching</h2>

<p>
<a href="https://blog.google/products/search/how-ai-powers-great-search-results/">Neural matching</a>
  is an AI system that Google uses to understand representations of concepts in queries and
  pages and match them to one another.
</p>

<h2 id="original-content">Original content systems</h2>

<p>
  We have systems to help ensure we are showing original content prominently in search results,
  <a href="https://blog.google/products/search/original-reporting/">including original reporting</a>,
  ahead of those who merely cite it. This includes support of a special
  <a href="https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls">canonical markup</a>
  creators can use to help us better understand what is the primary page if a page has been
  duplicated in several places.
</p>

<h2 id="removals">Removal-based demotion systems</h2>

<p>
  Google has policies that allow the removal of certain types of content. If we process a significant
  volume of such removals involving a particular site, we use that as a signal to improve our
  results. In particular:
</p>

<ul>
<li>
<b>Legal removals:</b> 
    When we receive a significant volume of
    <a href="https://support.google.com/transparencyreport/answer/7347743">valid copyright removal requests</a>
    involving a given site,
    <a href="https://search.googleblog.com/2012/08/an-update-to-our-search-algorithms.html">we are able to use that</a>
    to demote other content from the site in our results. This way, if there is other
    infringing content, people are less likely to encounter it versus the original content. We
    apply similar demotion signals to complaints involving defamation, counterfeit goods, and
    court-ordered removals. In the case of child sexual abuse material (CSAM), we always remove
    such content when it is identified and we demote all content from sites with a significant
    proportion of CSAM content.
  
  </li>
<li>
<b>Personal information removals:</b> 
    If we process a significant volume of personal information removals involving a site with
    <a href="https://support.google.com/websearch/answer/9172218">exploitative removal practices</a>,
    we demote other content from the site in our results.
    <a href="https://blog.google/products/search/improving-search-better-protect-people-harassment/">We also look to see</a>
    if the same pattern of behavior is happening with other sites and, if so, apply demotions to
    content on those sites. We may apply similar demotion practices for sites that receive a significant
    volume of removals of content involving
    <a href="https://support.google.com/websearch/answer/9673730">doxxing content</a>,
    <a href="https://support.google.com/websearch/answer/6302812">explicit
      personal imagery created or shared without consent</a>, or
    <a href="https://support.google.com/websearch/answer/9116649">explicit
      non-consensual fake content</a>.
  </li>
</ul>

<h2 id="passage-ranking-system">Passage ranking system</h2>

<p>
<a href="https://www.blog.google/products/search/search-on/">Passage ranking</a>
  is an AI system we use to identify individual sections or "passages" of a web page to
  better understand how relevant a page is to a search.
</p>

<h2 id="rankbrain">RankBrain</h2>

<p>
<a href="https://blog.google/products/search/how-ai-powers-great-search-results/">RankBrain</a>
  is an AI system that helps us understand how words are related to concepts. It means we can
  better return relevant content even if it doesn't contain all the exact words used in a search,
  by understanding the content is related to other words and concepts.
</p>

<h2 id="reliable-information-systems">Reliable information systems</h2>

<p>
  Multiple systems work in various ways to show the most reliable information possible, such as
  to <a href="https://blog.google/products/search/our-latest-quality-improvements-search/">help surface more authoritative pages and demote low-quality content</a>
  and <a href="https://blog.google/outreach-initiatives/google-news-initiative/elevating-quality-journalism/">to elevate quality journalism</a>.
  In cases where reliable information might be lacking, our systems automatically display
  <a href="https://blog.google/products/search/information-literacy/">content advisories</a>
  about rapidly-changing topics or when our systems don't have high confidence in the overall
  quality of the results available for the search. These provide tips on how to search in ways
  that might lead to more helpful results. Learn more about our <a href="https://blog.google/products/search/how-google-delivers-reliable-information-search/">approach to delivering high-quality
  information in Search</a>.
</p>

<h2 id="reviews-system">Reviews system</h2>

<p>
  The <a href="https://developers.google.com/search/updates/reviews-update">reviews system</a> aims to better
  reward high quality reviews, content that provides insightful analysis and original research,
  and is written by experts or enthusiasts who know the topic well.
</p>

<h2 id="site-diversity-system">Site diversity system</h2>

<p>
  Our site diversity system works so that we generally won't show more than two web page listings
  from the same site in our top results, so that no single site tends to dominate all the top
  results. However, we may still show more than two listings in cases where our systems determine
  it's especially relevant to do so for a particular search. Site diversity generally treats
  subdomains as part of a root domain. IE: listings from a subdomain (subdomain.example.com) and
  the root domain (example.com) will all be considered from the same single site. However,
  sometimes subdomains are treated as separate sites for diversity purposes when deemed relevant
  to do so.
</p>

<h2 id="spam-detection-systems">Spam detection systems</h2>

<p>
  No one wants their email inbox filled with spam, which is why spam filters are so helpful.
  Search faces a similar challenge, because the internet includes huge amounts of spam that,
  if not dealt with, would prevent us from showing the most helpful and relevant results. We
  employ a range of <a href="https://www.google.com/search/howsearchworks/how-search-works/detecting-spam/">spam detection systems</a>,
  including <a href="https://developers.google.com/search/blog/2022/04/webspam-report-2021">SpamBrain</a>, to deal with
  content and behaviors that violate our <a href="https://developers.google.com/search/docs/essentials/spam-policies">spam policies</a>.
  These systems are constantly <a href="https://developers.google.com/search/updates/spam-updates">updated</a> to keep up
  with the latest ways that the spam threat evolves.
</p>

<h2 id="retired-systems">Retired systems</h2>

<p>
  The following systems are noted for historical purposes. They've either been incorporated into
  successor systems or made part of our core ranking systems.
</p>

<h3 id="helpful-content">Helpful content system</h3>

<p>
<a href="https://developers.google.com/search/blog/2022/08/helpful-content-update">Announced in 2022</a> as the
  "Helpful Content Update", this was a system designed to better ensure people see original, helpful content written by
  people, for people, in search results, rather than content made primarily to gain search engine
  traffic. In March 2024, it evolved and <a href="https://developers.google.com/search/blog/2024/03/core-update-spam-policies">became part of</a>
  our core ranking systems, as our systems use a variety of signals and systems to
  present helpful results to users.
</p>

<h3 id="hummingbird">Hummingbird</h3>

<p>
  This was a major improvement to our overall ranking systems made in August 2013. Our
  ranking systems have continued to evolve since then, just as they had been evolving before.
</p>

<h3 id="panda-system">Panda system</h3>

<p>
  This was a system designed  to better ensure high-quality and original content was appearing
  in our search results. <a href="https://googleblog.blogspot.com/2011/02/finding-more-high-quality-sites-in.html">Announced in 2011</a>
  and given the nickname of the "Panda," it evolved and became part of our core ranking systems in 2015.
</p>

<h3 id="penguin-system">Penguin system</h3>

<p>
  This was a system designed to combat link spam. <a href="https://developers.google.com/search/blog/2012/04/another-step-to-reward-high-quality">Announced in 2012</a>
  and given the nickname of the "Penguin Update", it was <a href="https://developers.google.com/search/blog/2016/09/penguin-is-now-part-of-our-core">integrated</a>
  into our core ranking systems in 2016.
</p>

<devsite-hats-survey></devsite-hats-survey>
