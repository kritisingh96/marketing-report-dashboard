# Weekly Marketing Performance Dashboard

An interactive dashboard that answers a common reporting question: **what happened across social media and email, what worked, and what should we try next?**

It combines weekly social and email metrics, lets you pick any period or platform, and turns the result into a plain English summary that rewrites itself with every filter.

**Live demo:** [Open the dashboard](https://kritisingh96.github.io/marketing-report-dashboard/)

![Overview](screenshots/1_Overview.png)

> All data is synthetic: 12 weeks of made up social and email results for a fictional retail brand. No real company or customer data is used.

## What it does

### 1. Choose the period and platform
Pick last week, 4 weeks, 8 weeks or all weeks, or type your own dates. Narrow everything to Instagram, Facebook or LinkedIn. Filters work on whole weeks, and every change compares with the previous period of the same length.

| Control | What it does |
|---|---|
| Period buttons and date pickers | Set the weeks shown in every number, table and summary |
| Platform buttons | Filter social figures to one platform, email stays whole |
| Click a week on a trend chart | Zooms the page to that single week |
| Click a platform row | Filters the page to that platform |
| Click a content format | Filters the top posts to that format |
| Metric and ranking dropdowns | Switch the trend chart measure and how top posts are ranked |
| Reset all | Clears every filter |

Filters are saved in the page address, so a filtered view can be shared as a link.

![Filters](screenshots/2_Filters.png)

### 2. Read the KPIs and the written summary
Seven tiles show impressions, engagement rate, link clicks, new followers, email open rate, email click rate and email revenue, each with its change from the previous period. A short summary leads with the headline, then covers platforms, content, email and a suggested next step.

### 3. Find what content works
Trend charts show twelve weeks with the selected period shaded. A format chart and a top posts table show which content earns the most engagement.

| Format (last 4 weeks) | Posts | Engagement rate | Share of posts |
|---|---|---|---|
| Reel | 6 | 6.5% | 11.8% |
| Carousel | 12 | 4.1% | 23.5% |
| Photo | 21 | 2.3% | 41.2% |
| Link | 12 | 1.1% | 23.5% |

The key insight: Reels earn about six times the engagement rate of link posts, yet make up only 12% of posts. Shifting volume toward the best performing format is the clearest action in the data.

![Trends and content](screenshots/3_Trends_and_Content.png)

### 4. Check email
Weekly open and click rate trends, plus the latest sends in the selected period with revenue.

![Email](screenshots/4_Email.png)

## Method

```
Engagement rate   = engagements ÷ impressions
Email open rate   = opens ÷ delivered emails
Email click rate  = clicks ÷ delivered emails
Period            = the selected whole weeks, Monday to Sunday
Previous period   = the same number of weeks immediately before
Change            = (this period − previous period) ÷ previous period for counts
                    the difference in points for rates
```

The weekly summary is written by fixed rules from the same numbers, so the text always matches the figures. It does not call a language model.

## Run it

Start a local server in this folder and open the page. Browsers block loading the CSV files if you open `index.html` directly.

```
python3 -m http.server
```

Then visit http://localhost:8000.

To try your own data, replace the files in `data/` and keep these columns:

```
social_weekly.csv     week_start,platform,posts,new_followers,impressions,engagements,link_clicks
posts.csv             post_id,post_date,week_start,platform,format,topic,impressions,engagements,link_clicks
email_campaigns.csv   campaign_id,week_start,send_date,campaign,type,sent,delivered,opens,clicks,unsubscribes,orders,revenue
```

`week_start` is the Monday of each week, written as `2026-08-31`. To regenerate the sample data, run `python3 generate_sample_data.py`.

## Limitations

* Weekly detail only, with no daily or hourly view
* Email is not split by platform or audience segment
* No cost or return on ad spend layer yet
* Data is loaded from files, not pulled live from platform APIs
* The summary is rule based, not written by a language model

## Built with

HTML, CSS and JavaScript, with charts drawn in SVG using d3 loaded from a CDN. A small runtime in `runtime.js` handles data loading, filters and redrawing.

## Author

Hardhiq Choudhary · [LinkedIn](https://www.linkedin.com/in/hardhiq-choudhary)
