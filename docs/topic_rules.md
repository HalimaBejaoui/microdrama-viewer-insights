# Topic rules and labelling guide

This page explains how every English review was sorted into topics, and how those topics were checked. The exact rules are in [`scripts/topics.py`](../scripts/topics.py). This page gives them in plain language.

## How a review gets a topic

- Only English reviews of three words or more are sorted into topics. Shorter reviews and other languages are still counted in the totals.
- Each topic has a list of words and phrases. If a review contains one of them, the review gets that topic. Upper and lower case don't matter.
- A review can get several topics, or none.
- The five topics in the **Paying** group are what the report means by "mentions paying". A review mentions paying if it gets at least one of them.

## The ten topics

| Group | Topic | What it covers (used when labelling) | Main words and phrases in the rule |
|---|---|---|---|
| Paying | **Paywall & Coins** | Locked episodes, coins or points, daily limits, having to pay to keep watching, free episodes and rewards | coin, points, unlock, locked, paywall, "have to pay", "pay to", "pay per episode", free, daily limit, "only 3 episodes", "the whole series", "watch the rest", check-in, rewards, bonus |
| Paying | **Price & Value** | Whether the price is fair: too expensive, not worth it, a waste of money | expensive, overpriced, price, rip-off, "not worth", "worth it", cost, cheap, afford, "waste of money", greedy, "$20 a week" |
| Paying | **Ads** | Adverts inside the app, including watching ads to unlock episodes | ad, ads, adds, advert, advertisement, commercial |
| Paying | **Subscription & Billing** | Subscriptions, VIP plans, charges, renewals, cancelling and refunds | subscription, subscribe, cancel, refund, charged, billing, bank, card, auto-renew, trial, VIP, membership, weekly plan |
| Paying | **Trust & Scam** | Feeling misled or cheated, including apps advertised as free | scam, fraud, "false advertising", misleading, stole, deceptive, predatory, lie, lying, cheat, "says it's free", "advertised as free", "supposed to be free" |
| Watching | **Story & Content** | The shows themselves: stories, plots, acting, endings, genres | story, plot, acting, actors, actress, storyline, drama, show, series, movie, ending, characters, romance, content, cliffhanger, film, genre |
| Watching | **App Problems** | Technical faults: crashes, loading, freezing, purchases not arriving | crash, bug, glitch, loading, buffering, freezing, black screen, error, lag, "won't play", "not working", "kicks me out", "coins never arrived" |
| Watching | **Translation & Dubbing** | Subtitles, dubbing and language | translation, subtitles, dubbed, captions, language, voice-over |
| Watching | **AI-made Content** | Shows or actors that viewers say are made with AI | AI, A.I., AI-generated, "artificial intelligence", generated |
| Watching | **Customer Support** | Contacting the company and getting (or not getting) a reply | customer service, support, "no response", "contacted them", email |

A few guards stop common false matches. For example, "the whole series" or "unlock the movie" counts as Paywall & Coins, not as Story & Content.

## How the rules were checked

1. I drew a random sample of 300 English reviews.
2. I labelled each review by hand, one by one, using the "What it covers" column above. A review could get any number of topics, or none.
3. The rules were refined using reviews 1 to 150 only.
4. They were then scored on reviews 151 to 300, which they were never tuned on.

**Precision** answers: when the rule tags a review, how often is it right? **Recall** answers: of the reviews that really are about the topic, how many does the rule find?

| Topic | Precision | Recall | Labelled examples (151–300) | Used as |
|---|---|---|---|---|
| Paywall & Coins | 83% | 81% | 43 | Reliable |
| Price & Value | 92% | 71% | 17 | Reliable |
| Ads | 92% | 96% | 46 | Reliable |
| Subscription & Billing | 94% | 94% | 18 | Reliable |
| Trust & Scam | 100% | 75% | 28 | Reliable |
| Story & Content | 76% | 76% | 49 | Reliable |
| App Problems | 57% | 25% | 16 | Indicative only |
| Translation & Dubbing | n/a | n/a | 0 | Too few to test |
| AI-made Content | 100% | 100% | 3 | Too few to test |
| Customer Support | 100% | 100% | 3 | Too few to test |

A topic counts as **reliable** when it has at least 10 labelled examples and both precision and recall are 70% or more.

## Known limits

- With 17 to 49 examples per topic, each figure has a margin of roughly 10 to 20 points.
- I labelled all 300 reviews myself. There is no second labeller to measure agreement against.
- Word rules miss reviews that describe a problem without the usual words. This is why recall is lower than precision for most topics.
- App Problems is the weakest rule: complaints about the app are phrased in too many ways. The report shows it as indicative only.
- AI-made Content was too rare in the sample to score. A separate check of 30 random matches found 27 that were really about AI-made shows.
