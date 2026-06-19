---
source: "https://developers.google.com/search/docs/appearance/package-tracking"
title: "Package tracking Early Adopters Program"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Package tracking Early Adopters Program

> Source: https://developers.google.com/search/docs/appearance/package-tracking
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>
  Package tracking is a feature that displays package tracking related information on Google. When
  people come to Search looking to track a package shipped with your company, they'll be able to
  enter a package ID directly. The feature uses your API to retrieve the package tracking
  information and then displays it to the user. Here's how package tracking information may appear
  on Google Search when a user seeks to track a package.
    </p>

<img alt="package tracking in search results" src="https://developers.google.com/static/search/docs/images/package-tracking.png"/>

<aside>
<b>Note</b>: The actual appearance in search results might be different.
    </aside>

<h2 id="feature-availability">
      Feature availability
    </h2>

<p>
      Package tracking is available in all languages and countries where Google Search is available.
    </p>

<h2 id="eligibility-requirements">
      Requirements
    </h2>

<p>
  To be considered for participation in the package tracking early adopters program, you must meet
  the following requirements:
</p>

<ul>
<li>
    Your package delivery company must either be based out of India, Japan, or Brazil, or must be
    the sole authorized provider of packing tracking information for a package delivery company that
    services those areas.
  </li>
<li>
    Google Package Tracking makes real-time calls (POST requests only) to a RESTful JSON API to
    retrieve package tracking information. If you have an existing API that can return this
    information, we can work with you to re-use it. Your API must meet the
    <a href="https://developers.google.com#availability">availability and responsiveness requirement</a> and provide the
    <a href="https://developers.google.com#content">required content</a>.
  </li>
</ul>

<h3 id="availability">Availability and responsiveness</h3>

<p>
      We expect almost no downtime from your API and require that your API respond within 700ms on
      average with the 95th percentile not exceeding 1,000ms. If your API doesn't meet
      these requirements, we may stop displaying your package tracking information.
    </p>

<h3 id="content">Content</h3>

<p>
      For the integration to work, your API must return the following information:
    </p>

<table>
<tr>
<th>Required field</th>
</tr>
<tr>
<td><code>CurrentStatus</code>
</td>
<td>The current status of the package. This includes the date and time this status became
         valid and any error states.
       </td>
</tr>
</table>

<p>
    We strongly recommend that your API also return the following information:
    </p>

<table>
<tr>
<th>Recommended fields</th>
</tr>
<tr>
<td><code>DeliveredDate</code>
</td>
<td>The day and time the package was delivered (if it has been delivered).
       </td>
</tr>
<tr>
<td><code>PromisedDate</code>
</td>
<td>The date the package is expected to be delivered.
       </td>
</tr>
<tr>
<td><code>TrackingNumber</code>
</td>
<td>The tracking number for the package.
       </td>
</tr>
<tr>
<td><code>TrackingURL</code>
</td>
<td>The website URL that a user can visit to view package tracking information and possible additional details.
       </td>
</tr>
<tr>
<td><code>SupportPhoneNumbers</code>
</td>
<td>A list of support phone numbers available per region.
       </td>
</tr>
<tr>
<td><code>TransitEvents</code>
</td>
<td>The set of events that denote when a package makes interim progress on its journey to the recipient, including the Day, Time, City, State, and Country (where applicable).
       </td>
</tr>
<tr>
<td><code>CreateDate</code>
</td>
<td>The day and time the tracking number was created.
       </td>
</tr>
<tr>
<td><code>PickupDate</code>
</td>
<td>The date the package was picked up by the carrier.
       </td>
</tr>
<tr>
<td><code>TimestampEvent</code>
</td>
<td>The timestamp of an event associated with a given package.
       </td>
</tr>
<tr>
<td><code>LocationEvent</code>
</td>
<td>The location of an event associated with a given package.
       </td>
</tr>
<tr>
<td><code>CanReschedule</code>
</td>
<td>Whether this package can be re-scheduled.
       </td>
</tr>
</table>

<p>
      We don't accept the following information:
    </p>

<ul>
<li>Any personal data about the recipient or sender of the package.</li>
<li>Any geographical information about the recipient or sender of the package.</li>
</ul>

<h2 id="express-interest">
      Express interest
    </h2>

<p>
      Interested in participating in the Package tracking Early Adopters Program?
      <a href="https://docs.google.com/forms/d/e/1FAIpQLSeHkDALO5vJg1l4GaUkkBzxeqDtkJukJokBBOtbmlH9Vk9M_w/viewform">Fill out the form</a>.
    </p>

<devsite-hats-survey></devsite-hats-survey>
