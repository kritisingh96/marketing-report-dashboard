"""Generates 12 weeks of SAMPLE social and email metrics (not real data)."""
import csv, random, datetime as dt, math
random.seed(42)
start = dt.date(2026, 8, 31)
weeks = [start + dt.timedelta(days=7 * i) for i in range(12)]

PLAT = {
    "Instagram": dict(posts=5, imp=5200, eng=1.00, ctr=1.0,
                      fmt={"Reel": .30, "Carousel": .25, "Photo": .35, "Link": .10}),
    "Facebook": dict(posts=4, imp=3800, eng=0.55, ctr=0.9,
                     fmt={"Reel": .20, "Carousel": .15, "Photo": .40, "Link": .25}),
    "LinkedIn": dict(posts=3, imp=1900, eng=0.70, ctr=1.5,
                     fmt={"Carousel": .30, "Photo": .30, "Link": .40}),
}
FMT_IMP = {"Reel": 2.1, "Carousel": 1.25, "Photo": 1.0, "Link": 0.65}
FMT_ENG = {"Reel": .062, "Carousel": .048, "Photo": .030, "Link": .016}
FMT_CTR = {"Reel": .006, "Carousel": .009, "Photo": .007, "Link": .024}
TOPICS = ["Product spotlight", "Behind the scenes", "Seasonal promo", "Event", "Tips and how to", "Customer story"]

posts, weekly = [], []
pid = 0
for wi, w in enumerate(weeks):
    for plat, c in PLAT.items():
        n = c["posts"] + random.choice([-1, 0, 0, 1])
        agg = dict(impressions=0, engagements=0, link_clicks=0)
        for _ in range(n):
            pid += 1
            f = random.choices(list(c["fmt"]), weights=list(c["fmt"].values()))[0]
            growth = 1 + 0.012 * wi
            spike = 1.45 if (wi == 8 and plat != "LinkedIn") else 1.0
            imp = int(c["imp"] * FMT_IMP[f] * growth * spike * random.lognormvariate(0, .25))
            em = 0.85 if (wi == 11 and plat == "Facebook") else 1.0
            er = FMT_ENG[f] * c["eng"] * em * random.uniform(.85, 1.15)
            cr = FMT_CTR[f] * c["ctr"] * random.uniform(.8, 1.2)
            eng, clk = int(imp * er), int(imp * cr)
            day = w + dt.timedelta(days=random.choice([0, 1, 2, 3, 4, 5, 6]))
            posts.append(dict(post_id=f"P{pid:03d}", post_date=day.isoformat(), week_start=w.isoformat(),
                              platform=plat, format=f, topic=random.choice(TOPICS),
                              impressions=imp, engagements=eng, link_clicks=clk))
            agg["impressions"] += imp; agg["engagements"] += eng; agg["link_clicks"] += clk
        fol = int(agg["impressions"] * 0.0025 * random.uniform(.8, 1.2) * (1.4 if plat == "Instagram" else 0.6))
        weekly.append(dict(week_start=w.isoformat(), platform=plat, posts=n, new_followers=fol, **agg))

posts.sort(key=lambda r: (r["post_date"], r["post_id"]))
TYPES = {"Newsletter": (.38, .026, 40), "Promo": (.31, .034, 52), "Event invite": (.42, .041, 30), "Re-engagement": (.22, .018, 25)}
NAMES = {"Newsletter": "Weekly Newsletter", "Promo": "Sale Promo", "Event invite": "Event Invite", "Re-engagement": "Win Back Offer"}
emails, eid = [], 0
for wi, w in enumerate(weeks):
    lst = 17500 + wi * 120
    kinds = ["Newsletter", random.choice(["Promo", "Promo", "Event invite", "Re-engagement"])]
    if wi == 11: kinds = ["Newsletter", "Promo"]
    for k in kinds:
        eid += 1
        o, c, aov = TYPES[k]
        sent = int(lst * random.uniform(.9, 1.0) if k != "Re-engagement" else lst * .25)
        deliv = int(sent * .985)
        big = 1.18 if (wi == 11 and k == "Promo") else 1.0
        opens = int(deliv * o * random.uniform(.92, 1.08) * (1.05 if wi == 11 and k == "Newsletter" else 1))
        clicks = int(deliv * c * random.uniform(.88, 1.12) * big)
        orders = int(clicks * random.uniform(.05, .08) * (1.4 if k == "Promo" else 1))
        send = w + dt.timedelta(days=random.choice([1, 2, 3, 4]))
        label = NAMES[k] + (f" #{wi+1}" if k == "Newsletter" else "")
        if wi == 11 and k == "Promo": label = "Holiday Sale Preview"
        emails.append(dict(campaign_id=f"E{eid:02d}", week_start=w.isoformat(), send_date=send.isoformat(),
                           campaign=label, type=k, sent=sent, delivered=deliv, opens=opens, clicks=clicks,
                           unsubscribes=int(deliv * random.uniform(.001, .004)), orders=orders,
                           revenue=int(orders * aov * random.uniform(.9, 1.1))))

def dump(name, rows):
    with open(f"data/{name}.csv", "w", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)
dump("social_weekly", weekly); dump("email_campaigns", emails); dump("posts", posts)
print(len(weekly), len(emails), len(posts))
