# Microdramas: What Viewers Say vs What They Pay

**490,629 public app reviews of ten microdrama apps (December 2025 to November 2026), 1,275 series from the ReelShort and DramaBox websites, and the prices the apps charge**

My first microdrama study followed the money: how fast the market grew, where revenue comes from and who is winning. One question stayed with me after it. These apps have hundreds of millions of installs, so **what do the people actually watching think?**

App stores hold the answer, written by viewers in their own words. So I collected a full year of public reviews for ten apps and built a transparent way to measure what viewers talk about at scale. Then I checked what watching a series really costs, using the apps' own websites and App Store listings.

![Overview](docs/images/page1.png)

---

## Key findings

1. **The stories are the main thing viewers talk about.** Story and content come up in 38% of English reviews and 42% of 4- and 5-star reviews, more than any other topic. On Google Play, the share rose from 33% of reviews in December to February to 41% in September to November. From August 2026, reviews mention the stories more often than paying.
2. **Unhappiness is about paying, not about the shows.** 82% of 1- and 2-star reviews mention paying: ads, paywalls, coins, subscriptions, billing or feeling misled. Of the unhappy reviews that mention the story, 84% also mention paying.
3. **Feeling misled is the sharpest signal.** It is 39 times more common in unhappy reviews than in happy ones, and billing problems are 16 times more common. About 3,700 one- and two-star English reviews (5% of them) say the app was advertised or described as free.
4. **Star ratings flatter the apps.** 42% of all reviews are 5 stars with three words or fewer. On reviews of four words or more, the average falls from 4.23 to 3.79, and ShortMax falls from 3.25 to 2.39. GoodShort has the highest share of very short 5-star reviews: 62% of its reviews. On 8 December 2026, its in-app rewards page offered 10 bonus coins for giving a 5-star rating on Google Play, which may help explain this.
5. **The average rating holds up because of one app's growth, not because apps improved.** On Google Play, the average went from 4.31 (December to February) to 4.25 (September to November), and 6 of 10 apps are rated lower, ReelShort most of all (3.71 to 2.94). Over the same months NetShort went from 5% to 50% of all reviews while its rating rose from 4.16 to 4.55. If each app still had its early-year share of reviews, the late-year average would be 4.09.
6. **AI-made shows have entered the conversation, and viewers are split.** Mentions of AI-made content rose from 0.1% of Google Play reviews in December 2025 to 2.4% in November 2026. Since June, 38% of these reviews give 1 star and 38% give 5 stars. This is an early signal: the held-out sample had too few cases to measure accuracy, but in a check of 30 random matches, 27 were about AI-made shows.
7. **A typical series gives away its first 9 of 52 episodes.** That leaves 82% behind the paywall, and 54% of series start charging between episodes 9 and 12. The most-viewed quarter of series is longer (64 episodes) and gives away a smaller share.
8. **Finishing one series can cost as much as a month of Netflix.** Unlocking the 43 locked episodes of a typical series costs about $8 on ReelShort ($7.71, 18 coins an episode) and GoodShort ($8.51, 20 coins), and about $21 on DramaBox, NetShort and ShortMax (50 coins) when coins are bought in the smallest pack. The best-value packs bring this down to $5.16, $7.16, $14.33, $10.75 and $10.75. A month of US Netflix Standard is $19.99. The free route takes daily effort. GoodShort unlocks one episode per ad, up to 8 a day, so the 43 locked episodes take 43 ads over six days. ShortMax's rewards page offers 140 bonus coins for watching 6 ads, 240 for 30 minutes of viewing a day and 285 for a week of daily check-ins, and bonus coins expire after 5 days.
9. **Paying complaints don't follow the price.** ReelShort ($7.71) and GoodShort ($8.51) cost about the same to finish a series, yet 42% of ReelShort's English reviews are 1- or 2-star reviews that mention paying, against 17% for GoodShort. DramaBox, NetShort and ShortMax all cost about $21, yet draw 36%, 10% and 51%. So price alone does not explain the complaints. This rests on the five apps whose coin price I could check, so it is an observation, not a rule.
10. **Weekly plans add up fast.** The five apps that list a weekly plan on the US App Store charge $19.99 to $29.99 a week. At the typical $19.99, that is about $87 a month, 4.3 times Netflix Standard. On their own websites, DramaBox offers a weekly plan at $5.99 ($3.99 for the first two weeks) under a "Save more on the website" banner, and ReelShort at $12.99. In their Android apps, GoodShort offers a weekly VIP at $5.99 ($4.99 for the first three weeks) and ShortMax at $9.99 ($4.99 for the first week).
11. **The same purchase means very different things around the world.** The typical top-listed purchase on the App Store costs 86% of a day's average income in India, against 8% in the United States.

## What this means

For anyone building or investing, the reviews point to where the next growth can come from:

- **The content is the strength.** Stories are the most discussed topic in happy reviews, and their share of the conversation is growing.
- **Trust is the biggest lever.** Shows promoted as free and then locked drive the angriest reviews. Clear pricing in ads and in the app would remove one of the most common reasons for a 1-star review. Lower prices alone are not the answer: two apps that cost the same to finish a series draw very different levels of paying complaints.
- **Simple, honest billing protects ratings.** Billing and cancellation complaints are among the strongest signs of an unhappy viewer.
- **Written reviews are the real scorecard.** Very short 5-star reviews lift the average. The rating of written reviews, tracked app by app, gives a truer picture than the headline number.
- **Price for the market.** The same purchase is a small treat in the US and most of a day's income in India.
- **Watch how AI-made shows are received.** They are a fast-growing part of the conversation, and opinion is divided.

---

## The report

| Page | Question it answers |
|---|---|
| **Overview** | What do viewers talk about, and how is each topic measured? |
| **Sentiment** | What separates happy viewers from unhappy ones? |
| **Trends** | How have ratings and topics changed over the year? (Google Play only) |
| **Apps** | How does each app compare, and do the apps that charge more draw more paying complaints? |
| **Countries** | How do viewers and prices differ across six countries? |
| **Pricing** | How much of a series is free, and what does it cost to finish one? |

![Sentiment](docs/images/page2.png)
![Trends](docs/images/page3.png)
![Apps](docs/images/page4.png)
![Countries](docs/images/page5.png)
![Pricing](docs/images/page6.png)

---

## How I built it

**Reviews.** Google Play reviews come from the store's English-language review feed for all ten apps, from 1 December 2025 to 30 November 2026. Collection reached the start of the period for every app, so the year is complete. App Store reviews come from Apple's public feed in six countries (United States, United Kingdom, Canada, Australia, the Philippines and India). That feed returns only the 500 most recent reviews per app and country, so App Store reviews are used for the country comparison and left out of the trends over time. Usernames were never stored.

**Series.** For the paywall analysis, I collected the episode count and the first paid episode of every series listed on the ReelShort website (1,022) and DramaBox website (253), leaving out trailers and films under 10 episodes.

**Prices.** App Store purchase prices come from each app's App Store page in six countries, in the order Apple lists them. Coin prices per episode and coin packs were read from the paywalls on the ReelShort, DramaBox and NetShort websites. GoodShort shows its unlock price only after signing in, and ShortMax sends locked episodes to its app, so their prices were read from the paywalls of their Android apps. GoodShort's rewards were studied alongside ShortMax's. Netflix prices come from the Netflix Help Center, exchange rates from the European Central Bank and income from the World Bank (gross national income per person, divided by 365).

**Measuring topics.** I sorted English reviews into ten topics using transparent word and phrase rules, so every result can be traced back to a rule. A review can belong to several topics. The rules are explained in plain language in [docs/topic_rules.md](docs/topic_rules.md), and the exact rules are in [scripts/topics.py](scripts/topics.py).

**Checking the results.** I drew a random sample of 300 English reviews and labelled each review by hand, one by one, using the topic definitions in [docs/topic_rules.md](docs/topic_rules.md). The rules were refined using the first 150 only and measured on the other 150, which they were never tuned on. On those held-out reviews, the main topics reach 76% to 100% precision and 71% to 96% recall. Each figure rests on 17 to 49 examples, so it carries a margin of roughly 10 to 20 points. Where a topic is not reliable enough (app problems), or too rare to test (translation, AI-made content, customer support), the report says so.

**Checking the trends.** Apps grew at very different speeds, so I compared every trend app by app and measured what the average would have been with the early-year mix of apps. That way a change in which apps people review is not mistaken for a change in opinion.

**Report.** Power BI, with a star-schema model of 13 tables and 101 measures, version-controlled in the Power BI Project format. The published data contains only summary tables: no review text and no usernames.

**Limits.** Reviews come from viewers who chose to write one, so they lean towards strong opinions. Topic rules cover English reviews only. Paywall data covers the two apps that publish it on their websites. Coin prices were checked on one or two series per app from one location, so they show a typical price, not every price, and prices can differ by country. App Store listings do not always say how often a subscription renews, so website and App Store plans are not compared directly.

---

## Open the report yourself

1. Download or clone this repository.
2. Open `microdrama-viewer-study.pbip` in Power BI Desktop (free).
3. The data folder is set to a path on my computer. Go to **Transform data > Edit parameters**, set **DataFolder** to the `data\gold\` folder of your copy (keep the backslash at the end), then select **Refresh**.

| Folder | What's inside |
|---|---|
| `data/gold/` | The summary tables behind every chart. No review text and no usernames. |
| `data/validation/` | How well the topic rules scored on the labelled reviews. |
| `docs/topic_rules.md` | The ten topics, their rules and their accuracy. |
| `scripts/topics.py` | The exact topic rules. |
| `docs/images/` | Screenshots of the six report pages. |

## License

My summary tables, report and write-up are shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): you can reuse them if you credit me. The reviews, prices and series details themselves belong to the app stores and the apps.

---

*Halima Bejaoui · [LinkedIn](https://www.linkedin.com/in/bejaoui-halima)*
