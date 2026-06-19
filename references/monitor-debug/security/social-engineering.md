---
source: "https://developers.google.com/search/docs/monitor-debug/security/social-engineering"
title: "Social engineering (phishing and deceptive sites)"
last_updated: "2025-12-10 UTC"
fetched_at: "2026-06-19"
---

# Social engineering (phishing and deceptive sites)

> Source: https://developers.google.com/search/docs/monitor-debug/security/social-engineering
> Last updated: 2025-12-10 UTC
> Fetched: 2026-06-19

<p>Social engineering is content that tricks visitors into doing something dangerous, such as
  revealing confidential information or downloading software. If Google detects that your website
  contains social engineering content, the Chrome browser may display a "Deceptive site ahead"
  warning when visitors view your site. You can check if any pages on your site are suspected of
  containing social engineering attacks by visiting the Security Issues report in Search Console.
</p>

<p><a href="https://search.google.com/search-console/security-issues">Open
  the Security Issues Report</a></p>

<h2 id="what-is-social-engineering">What is social engineering?</h2>

<p>A <i>social engineering attack</i> is when a web user is tricked into doing something
  dangerous online.</p>

<p>There are different types of social engineering attacks:</p>

<ul>
<li><b><a href="https://support.google.com/websearch/answer/106318">Phishing</a>:</b>
    The site tricks users into revealing their personal information (for example, passwords,
    phone numbers, or social security numbers). In this case, the content pretends to act, or looks and
    feels, like a trusted entity — for example, a browser, operating system, bank, or government.</li>
<li><b>Deceptive content:</b> The content tries to trick you into doing
    something you'd only do for a trusted entity — for example, sharing a password, calling tech
    support, downloading software, or the content contains an ad that falsely claims that device
    software is out-of-date, prompting users into installing unwanted software.</li>
<li><b>Insufficiently labeled third-party services:</b> A <i>third-party service</i>
    is someone that operates a site or service on behalf of another entity. If you (third party)
    operate a site on behalf of another (first) party without making the relationship clear,
    that might be flagged as social engineering. For example, if you (first party) run a charity
    website that uses a donation management website (third party) to handle collections for your
    site, the donation site must clearly identify that it is a third-party platform acting on
    behalf of that charity site, or else it could be considered social engineering.</li>
</ul>

<p><a href="https://www.google.com/transparencyreport/safebrowsing">Google Safe
  Browsing</a> protects web users by warning users before they visit pages that consistently
  engage in social engineering.</p>

<p>Web pages are considered social engineering when they either:</p>

<ul>
<li>Pretend to act, or look and feel, like a trusted entity, like your own device or browser,
    or the website itself, or</li>
<li>Try to trick you into doing something you'd only do for a trusted entity, like sharing a
    password,  or calling a tech support number, or downloading software.</li>
</ul>

<h3 id="social-engineering-in-embedded-content">Social engineering in embedded content</h3>

<p>Social engineering can also show up in content that is embedded in otherwise benign websites,
  usually in ads. Embedded social engineering content is a policy violation for the host page.</p>

<p>Sometimes embedded social engineering content will be visible to users on the host page, as
  shown in the <a href="https://developers.google.com#example">examples</a>. In other cases, the host site does not contain
  any visible ads, but leads users to social engineering pages via pop-ups, pop-unders, or other
  types of redirection. In both cases, this type of embedded social engineering content will
  result in a policy violation for the host page.</p>

<h2 id="hacking-embedded">But I don't engage in social engineering!</h2>

<p>Deceptive social engineering content may be included via resources embedded in the page, such
  as images, other third-party components, or ads. Such deceptive content may trick site visitors
  into downloading <a href="https://www.google.com/about/unwanted-software-policy.html">unwanted
  software</a>.</p>

<p>Additionally, <b>hackers</b> can take control of innocent sites and use them to
  host or distribute social engineering content. The hacker could change the content of the site
  or add additional pages to the site, often with the intent of tricking visitors into parting
  with personal information such as credit card numbers. You can find out if your site has been
  identified as a site that hosts or distributes social engineering content by checking the
  Security Issues report in Search Console.</p>

<p>See our <a href="https://web.dev/articles/hacked">Help
  for Hacked Sites</a> if you believe that your site has been hacked.</p>

<h2 id="example">Examples of social engineering violations</h2>

<h3 id="deceptive-content-examples">Deceptive content examples</h3>

<p>Here are some examples of pages that engage in social engineering practices:</p>

<p><figure><img alt="Social engineering popup that tries to make the user install an unwanted application" src="https://lh3.googleusercontent.com/M1marY2U0TpG5jlbdOE-ISvmUaoLErD03-95JxDdxD89VDuUmgmctDiOOMmKOzZxB2Q=w280"/>
<figcaption>Deceptive popup intended to trick the user into installing malware.</figcaption>
</figure></p>

<p><figure><img alt="Example of social engineering attempt claiming a browser update is required" src="https://lh3.googleusercontent.com/Opsb7huiddG8az9vN9rF6Ds0I_QLsJpd_VVQfjElnB9hZNQxnDwO21YJBloBq8YAs4OB=w673"/>
<figcaption>Deceptive popup claiming to help the user update their browser</figcaption>
</figure></p>

<p><figure><img alt="Fake Google login page" src="https://lh3.googleusercontent.com/uTWvxf7NR7alzT_VEF1wD31v3l6CeKG7M7nN4wpa-Z_nSGb5xsMUi19RTUTKQimqbu0=w577"/>
<figcaption>Fake Google login page</figcaption>
</figure></p>

<aside>Note the deceptive URL. Other phishing sites like this could trick you into
  giving up other personal information such as credit card information. Phishing sites may look
  exactly like the real site—so be sure to look at the address bar to check that the URL is
  correct, and also check to see that the website begins with <code>https://</code>.</aside>

<h3 id="deceptive-ad-examples">Deceptive ad examples</h3>

<p>Here are some examples of deceptive content inside embedded ads. These ads appear to be part
  of the page interface rather than ads.</p>

<p><figure><img alt="Deceptive ad claiming to be a media player update on the page" src="https://lh3.googleusercontent.com/DppbfyYk_wlh1FGF4yJC2JjngwUXWJ1byLiLcBC8XApJjf1Qw6JNdmKc9SO0EJ0XTBoQ=w320"/>
<figcaption>Deceptive popup claiming that the user's software is out of date.</figcaption>
</figure></p>

<p><figure><img alt="Deceptive ad claiming to be an installer for a required component" src="https://lh3.googleusercontent.com/bIKFz8xmrKW5dS7TS40NVQRqoy0eN3GB6FsE2l5tCWGexueJSlgxoQYCiIafk8YWFg=w320"/>
<figcaption>Deceptive popup claiming to come from the FLV developer</figcaption>
</figure></p>

<p><figure><img alt="Deceptive ads claiming to be playback controller buttons on the host page" src="https://lh3.googleusercontent.com/oSuub3M4dcqc_UD5F1pCpPQEG_--gDnpro8PKG0V9kEirLl3Q9WjZQXeaLbZkT192P6l=w320"/>
<figcaption>Ads masquerading as page action buttons.</figcaption>
</figure></p>

<h2 id="fixing-the-problem">Fixing the problem</h2>

<p>If your site is flagged for containing social engineering (deceptive content), ensure that
  your page doesn't engage in any of the <a href="https://developers.google.com#examples">practices</a>, and then follow these steps:</p>

<ol>
<li>
<b>Check in Search Console</b>.
    <ul>
<li>
<a href="https://support.google.com/webmasters/answer/2739618">Verify that you own your site in Search Console</a>
        and that no new, suspicious owners have been added.
      </li>
<li>
<p>
          Check the
          <a href="https://search.google.com/search-console/security-issues">Security Issues report</a>
          to see if your site is listed as containing deceptive content (the
          reporting term for social engineering). If the report contains sample flagged URLs, visit
          some of those URLs listed in the report, but use a computer that's not inside the network
          that is serving your website (clever hackers can disable their attacks if they think the
          visitor is a website owner).
        </p>
<p>
          If the report doesn't contain sample URLs and you're confident your site doesn't contain
          social engineering (deceptive content),
          <a href="https://support.google.com/webmasters/answer/9044101#fix">request a security review</a>
          in the Security Issues report.
      </p></li>
</ul>
</li>
<li>
<b>Remove deceptive content</b>. Ensure that none of your site's pages contain
    deceptive content. If you believe Safe Browsing has classified a web page in error,
    <a href="https://www.google.com/safebrowsing/report_error/">report it</a>.
  </li>
<li>
<b>Check the third-party resources included in your site</b>. Ensure that any ads, images, or
    other embedded third-party resources on your site's pages are not deceptive.
    <ul>
<li>Note that ad networks may rotate the ads shown on your site's pages. Therefore, you
        might need to refresh a page a few times before you're able to see any social
        engineering ads appear.</li>
<li>Some ads may appear differently on mobile devices and desktop computers. You can use
        the <a href="https://support.google.com/webmasters/answer/9012289">URL
        Inspection tool</a> to view your site in both mobile and desktop views.</li>
<li>Follow the <a href="https://developers.google.com#third-party-guidelines">third-party service guidelines</a> for any third-party services,
        such as payment services, that you use in your site.</li>
</ul>
</li>
<li>
<b>Request a review</b>. After you remove all social engineering content from your site, you can
    <a href="https://support.google.com/webmasters/answer/9044101#fix">request a security review</a>
    in the Security Issues report. A review can take several days to complete.
  </li>
</ol>

<h3 id="third-party-guidelines">Third-party service guidelines</h3>

<p>If you include a third-party service in your site, we recommend that you meet the following conditions
  in order to avoid being labeled as social engineering:</p>

<ul>
<li>On every page, the third-party site clearly includes the third-party brand in a way
    that ensures users understand who is operating the site. For example, by including the
    third-party brand at the top of the page.</li>
<li>On every page that contains first-party branding, explicitly state the relationship between
    the first and third party, and provide a link for more information. For example, a statement
    like this:
    <p><i>This service is hosted by Example.com on behalf of Example.charities.com. More
      information.</i></p>
</li>
</ul>

<p>A good usability guideline is whether a user viewing the page in isolation understands which
  site they are on, and the relationship between the first and third party at all times.</p>

<aside>
<b>Best practice:</b> If you need a third party to perform a basic support service
  for your site, a best practice is to use an industry standard third party for that service.
  For example, to manage user authentication on your site, use
  <a href="https://oauth.net/">OAuth</a> rather than managing authentication
  yourself.</aside>

<section>
<p>
    If you're a Search Console user and are having trouble with persistent or unfixable security issues on your site, you can let us know.
      </p>
<p><a href="https://support.google.com/webmasters/contact/report_security_issues">Report a security issue</a><p>
</p></p></section>

<devsite-hats-survey></devsite-hats-survey>
