"""Three slides for the 1-minute presentation (figures/talk/).

Run from the repository root:  python analysis/make_talk_figures.py
Uses data/plan_pair.csv, data/plan_pair_summary.csv, data/plan_pair_cost_curve.csv,
data/meps_2023_extract.csv, data/fig4_worst_case_vs_cushion.csv and published figures.
"""
import os
from xml.sax.saxutils import escape

import numpy as np
import pandas as pd

OUT = "figures/talk"
os.makedirs(OUT, exist_ok=True)
INK, SUB, NOTE = "#202a36", "#4b5563", "#9ca3af"
A, B = "#1677ff", "#202a36"  # Alipay-style blue + site ink
GRID, PALE, HI, WARM = "#e5e7eb", "#d1d5db", "#1677ff", "#e6f4ff"
FONT = 'font-family="Helvetica Neue, Helvetica, Arial, sans-serif"'
W, H = 1600, 900  # 16:9 slides

pair = pd.read_csv("data/plan_pair.csv", index_col=0)
summ = pd.read_csv("data/plan_pair_summary.csv", index_col=0)["value"]
curve = pd.read_csv("data/plan_pair_cost_curve.csv")
f4 = pd.read_csv("data/fig4_worst_case_vs_cushion.csv")
PA, PB = pair.loc["A"], pair.loc["B"]
S = lambda k: float(summ[k])
money = lambda v: f"${v:,.0f}"


def t(x, y, s, size=16, fill=INK, weight="normal", anchor="start", rotate=None):
    rot = f' transform="rotate({rotate} {x} {y})"' if rotate is not None else ""
    return (f'<text x="{x}" y="{y}" {FONT} font-size="{size}" fill="{fill}" '
            f'font-weight="{weight}" text-anchor="{anchor}"{rot}>{escape(str(s))}</text>')


def r(x, y, w, h, fill, rx=0, stroke="none", sw=1):
    return (f'<rect x="{x}" y="{y}" width="{max(w,0)}" height="{max(h,0)}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def ln(x1, y1, x2, y2, c=GRID, w=1, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"{d}/>'


def person(cx, cy, fill, s=1.0):
    return (f'<circle cx="{cx}" cy="{cy - 10*s}" r="{5.4*s}" fill="{fill}"/>'
            f'<path d="M{cx-8.8*s} {cy+11*s} Q{cx-8.8*s} {cy-2*s} {cx} {cy-2*s} '
            f'Q{cx+8.8*s} {cy-2*s} {cx+8.8*s} {cy+11*s} Z" fill="{fill}"/>')


def frame(step, title, subtitle):
    b = [r(0, 0, W, H, "white")]
    if step:
        b.append(t(80, 78, step, 22, HI, "bold"))
    b.append(t(80, 135, title, 44, INK, "bold"))
    if subtitle:
        b.append(t(80, 180, subtitle, 22, SUB))
    return b


def save(name, body):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">' + "".join(body) + "</svg>"
    open(os.path.join(OUT, name), "w").write(svg)


# ------------------------------------------------------------ Slide 1: understand
def slide1():
    be = S("break_even_medical_bills")
    left = round(100 - S("share_spend_above_break_even_pct"))
    b = frame("STEP 1  HELP THEM UNDERSTAND",
              "Which plan is cheaper? It depends on your year.",
              f"Two real 2026 Pittsburgh plans. Plan A: {money(PA.monthly_premium)}/month, {money(PA.deductible_individual)} deductible.  "
              f"Plan B: {money(PB.monthly_premium)}/month, {money(PB.deductible_individual)} deductible.")
    x0, x1, yt, yb = 190, 1300, 250, 760
    xmax, ymax = 20000, 14000
    X = lambda v: x0 + (x1 - x0) * v / xmax
    Y = lambda v: yb - (yb - yt) * v / ymax
    b.append(r(x0, yt, X(be) - x0, yb - yt, "#eef5ff"))
    b.append(r(X(be), yt, x1 - X(be), yb - yt, "#f3f4f6"))
    for v in range(0, ymax + 1, 4000):
        b.append(ln(x0, Y(v), x1, Y(v), "#d9dee5" if v else "#9ca3af", 1))
        b.append(t(x0 - 14, Y(v) + 6, f"${v//1000}k" if v else "$0", 18, SUB, "normal", "end"))
    for v in range(0, xmax + 1, 5000):
        b.append(t(X(v), yb + 32, f"${v//1000}k" if v else "$0", 18, SUB, "normal", "middle"))
    b.append(t((x0 + x1) / 2, yb + 72, "Medical bills in a year", 20, SUB, "normal", "middle"))
    b.append(t(70, (yt + yb) / 2, "What you pay in a year", 20, SUB, "normal", "middle", rotate=-90))
    c = curve[curve.medical_bills <= xmax]
    for col, colr in [("plan_a_total", A), ("plan_b_total", B)]:
        d = "M" + " L".join(f"{X(m):.1f} {Y(v):.1f}" for m, v in zip(c.medical_bills, c[col]))
        b.append(f'<path d="{d}" fill="none" stroke="{colr}" stroke-width="7" stroke-linejoin="round"/>')
    b.append(t(x1 + 16, Y(float(c.plan_a_total.iloc[-1])) + 8, "Plan A", 24, A, "bold"))
    b.append(t(x1 + 16, Y(float(c.plan_b_total.iloc[-1])) + 8, "Plan B", 24, B, "bold"))
    ybe = 12 * PA.monthly_premium + min(be, PA.deductible_individual)
    b.append(f'<circle cx="{X(be)}" cy="{Y(ybe)}" r="11" fill="white" stroke="{INK}" stroke-width="3"/>')
    b.append(t(X(be) + 18, Y(ybe) + 46, f"Same cost at {money(be)}", 20, INK, "bold"))
    # big callouts in the two zones
    b.append(t(x0 + 18, yt + 52, f"{left} of 100", 44, A, "bold"))
    b.append(t(x0 + 18, yt + 84, "people in their 20s", 19, A))
    b.append(t(x0 + 18, yt + 108, "pay less with Plan A", 19, A))
    b.append(t(x1 - 20, yb - 110, f"{100 - left} of 100", 44, B, "bold", "end"))
    b.append(t(x1 - 20, yb - 78, "people in their 20s", 19, B, "normal", "end"))
    b.append(t(x1 - 20, yb - 54, "pay less with Plan B", 19, B, "normal", "end"))
    b.append(t(80, H - 30, "Sources: CMS 2026 Pennsylvania plan files (age 26, Allegheny County); MEPS 2023, ages 22-30, weighted. Simplified cost model.", 15, NOTE))
    save("slide1_understand.svg", b)


# ------------------------------------------------------------ Slide 2: want
def slide2():
    m = pd.read_csv("data/meps_2023_extract.csv")
    y = m[m.AGE23X.between(22, 30) & (m.PERWT23F > 0)]
    w, s = y.PERWT23F.to_numpy(), y.TOTEXP23.to_numpy()
    d, c, M = PA.deductible_individual, PA.coinsurance_pct / 100, PA.oop_max_individual
    oop = np.minimum(np.where(s <= d, s, d + c * (s - d)), M)
    over = round(np.average(oop > 2000, weights=w) * 100)
    cant = {row.item.split("ages ")[1]: row.value for row in f4.itertuples() if "Can't" in row.item}
    b = frame("STEP 2  HELP THEM WANT IT",
              "The cheaper plan leaves many people in their 20s with a gap",
              f"Out-of-pocket costs in a year under Plan A ({money(d)} deductible), on top of premiums")
    # icon array 10x10, highlighted = over $2,000
    for k in range(100):
        cx = 140 + (k % 10) * 58
        cy = 290 + (k // 10) * 52
        b.append(person(cx, cy, HI if k >= 100 - over else PALE, 1.45))
    b.append(r(80, 830, 22, 22, HI, 3)); b.append(t(112, 848, "owes more than $2,000", 18, INK))
    b.append(r(360, 830, 22, 22, PALE, 3)); b.append(t(392, 848, "owes less", 18, INK))
    # right: the reference point
    rx = 820
    b.append(t(rx, 300, f"{over} of 100", 80, HI, "bold"))
    b.append(t(rx, 345, "would owe more than $2,000 out of pocket", 24, INK))
    b.append(ln(rx, 380, 1520, 380, GRID, 2))
    b.append(t(rx, 470, "1 in 2", 80, INK, "bold"))
    b.append(t(rx, 515, "adults under 35 couldn't raise $2,000", 24, INK))
    b.append(t(rx, 547, f"within a month ({cant['18-24']:.0f}% aged 18-24, {cant['25-34']:.0f}% aged 25-34)", 20, SUB))
    b.append(r(rx, 595, 700, 150, WARM, 14))
    b.append(t(rx + 28, 640, "This gap is what optional insurance is for:", 22, INK, "bold"))
    b.append(t(rx + 28, 675, "hospital and critical-illness cover that pays cash", 22, INK))
    b.append(t(rx + 28, 709, "when something goes wrong.", 22, INK))
    b.append(t(80, H - 10, "Sources: MEPS 2023 x CMS 2026 plan terms (simplified cost model); FINRA Foundation NFCS 2024, weighted.", 15, NOTE))
    save("slide2_want.svg", b)


# ------------------------------------------------------------ Slide 3: one question makes it personal
def by_visits():
    m = pd.read_csv("data/meps_2023_extract.csv")
    y = m[m.AGE23X.between(22, 30) & (m.PERWT23F > 0)].copy()
    s = y.TOTEXP23.to_numpy()

    def tot(row):
        d, c, M = row.deductible_individual, row.coinsurance_pct / 100, row.oop_max_individual
        oop = np.minimum(np.where(s <= d, s, d + c * (s - d)), M)
        return 12 * row.monthly_premium + oop, oop

    y["ta"], y["oa"] = tot(PA)
    y["tb"], _ = tot(PB)
    y["grp"] = pd.cut(y.OBTOTV23, [-1, 1, 4, 1e9], labels=["0-1", "2-4", "5+"])

    def wmed(x, w):
        o = np.argsort(x.to_numpy()); cw = np.cumsum(w.to_numpy()[o]) / w.sum()
        return float(x.to_numpy()[o][np.searchsorted(cw, .5)])

    rows = []
    for g, d in y.groupby("grp", observed=True):
        w = d.PERWT23F
        rows.append({"visits": str(g), "share_pct": w.sum() / y.PERWT23F.sum() * 100,
                     "a_cheaper": np.average(d.ta < d.tb, weights=w) * 100,
                     "a_typical": wmed(d.ta, w), "b_typical": wmed(d.tb, w),
                     "gap_over_2000": np.average(d.oa > 2000, weights=w) * 100})
    out = pd.DataFrame(rows)
    out.round(1).to_csv("data/talk_by_doctor_visits.csv", index=False)
    return out


def slide3():
    g = by_visits()
    b = frame("PUTTING THE TWO STEPS TOGETHER",
              "Ask one question, and the answer is about you",
              "Same two plans. Results for people aged 22-30, grouped by how often they saw a doctor.")
    b.append(r(80, 215, 1440, 64, "#f3f4f6", 32))
    b.append(t(116, 256, "How many times did you see a doctor last year?", 24, INK, "bold"))
    labels = {"0-1": "0-1 visits", "2-4": "2-4 visits", "5+": "5 or more"}
    odds = {"0-1": "about 1 in 12", "2-4": "about 1 in 3", "5+": "about 5 in 6"}
    words = {
        "0-1": ["Plan A fits you, and a big bill", "is unlikely."],
        "2-4": ["Plan A still fits, but hospital cover pays", "you cash if you're admitted. It can help."],
        "5+": ["Plan B is likely cheaper for you,", "by about {d} in a typical year."],
    }
    cw, gap, top = 455, 37, 310
    for k, row in enumerate(g.itertuples()):
        x = 80 + k * (cw + gap)
        winner_a = row.a_cheaper >= 50
        col = A if winner_a else B
        b.append(r(x, top, cw, 520, "white", 16, GRID, 2))
        b.append(r(x + 24, top - 22, 170, 44, col, 22))
        b.append(t(x + 109, top + 7, labels[row.visits], 20, "white", "bold", "middle"))
        b.append(t(x + cw - 24, top + 62, f"{row.share_pct:.0f}% of people in their 20s", 15, SUB, "normal", "end"))
        # step 1: their number
        b.append(t(x + 24, top + 62, "1  WHAT YOU'D PAY", 15, A, "bold"))
        sc = lambda v: 250 * v / 8000
        for i, (lab, v, c) in enumerate([("Plan A", row.a_typical, A), ("Plan B", row.b_typical, B)]):
            yy = top + 80 + i * 44
            b.append(t(x + 24, yy + 24, lab, 17, INK))
            b.append(r(x + 100, yy + 6, sc(v), 26, c, 4))
            b.append(t(x + 108 + sc(v), yy + 26, money(round(v, -1)), 17, c, "bold"))
        b.append(t(x + 24, top + 192, "typical year, premiums + medical bills", 13, SUB))
        b.append(t(x + 24, top + 232, "Your plan: " + ("Plan A" if winner_a else "Plan B"), 34, col, "bold"))
        share = row.a_cheaper if winner_a else 100 - row.a_cheaper
        b.append(t(x + 24, top + 258, f"cheaper for {share:.0f} of 100 people like you", 17, INK))
        # step 2: their gap
        b.append(ln(x + 24, top + 280, x + cw - 24, top + 280, GRID, 1))
        b.append(t(x + 24, top + 310, "2  YOUR CHANCE OF A $2,000+ BILL ON PLAN A", 15, HI, "bold"))
        n = round(row.gap_over_2000)
        for d_ in range(20):
            cx = x + 34 + (d_ % 10) * 22
            cy = top + 334 + (d_ // 10) * 22
            b.append(f'<circle cx="{cx}" cy="{cy}" r="8" fill="{HI if d_ < round(n / 5) else PALE}"/>')
        b.append(t(x + 260, top + 346, odds[row.visits], 24, HI, "bold"))
        b.append(t(x + 260, top + 370, f"({n} of 100 people like you)", 14, SUB))
        # words
        diff = money(round(row.b_typical - row.a_typical if not winner_a else 0, -2)).replace("-", "")
        diff = money(round(abs(row.a_typical - row.b_typical), -2))
        b.append(r(x + 16, top + 410, cw - 32, 92, WARM if row.visits != "0-1" else "#eef4fb", 10))
        for i, line in enumerate(words[row.visits]):
            b.append(t(x + 32, top + 448 + i * 28, line.format(d=diff), 18, INK))
    b.append(t(80, 868, "Each of 20 dots = 5 people. Visits and spending are from the same year; a real tool would ask about last year. "
               "Sources: MEPS 2023 x CMS 2026 plans (simplified cost model).", 15, NOTE))
    save("slide3_one_question.svg", b)


# ------------------------------------------------------------ Slide 3 (main): rare but costly years
def by_event():
    m = pd.read_csv("data/meps_2023_extract.csv")
    y = m[m.AGE23X.between(22, 30) & (m.PERWT23F > 0)].copy()
    s = y.TOTEXP23.to_numpy()
    d, c, M = PA.deductible_individual, PA.coinsurance_pct / 100, PA.oop_max_individual
    y["oop"] = np.minimum(np.where(s <= d, s, d + c * (s - d)), M)

    def grp(r):
        if r.IPDIS23 > 0: return "Hospital stay"
        if r.ERTOT23 > 0: return "ER visit"
        if r.OBTOTV23 >= 5: return "5+ doctor visits"
        if r.TOTEXP23 > 0: return "Some care"
        return "No care"

    y["g"] = y.apply(grp, axis=1)
    rows = []
    for g, dd in y.groupby("g"):
        w = dd.PERWT23F.to_numpy(); x = dd.oop.to_numpy(); o = np.argsort(x)
        med = float(x[o][np.searchsorted(np.cumsum(w[o]) / w.sum(), .5)])
        rows.append({"year_type": g, "share_pct": w.sum() / y.PERWT23F.sum() * 100, "median_oop_plan_a": med})
    out = pd.DataFrame(rows)
    out.round(1).to_csv("data/talk_by_year_type.csv", index=False)
    return out.set_index("year_type")


def slide3b():
    g = by_event()
    b = frame("STEP 2  WHY PEOPLE SKIP OPTIONAL INSURANCE",
              "The costly years are rare, so it feels like \u201cnot me\u201d",
              "People aged 22-30: how common each kind of year is, and what Plan A leaves them to pay")
    x0, x1, yt, yb = 200, 1480, 240, 740
    xmax, ymin, ymax = 50, -1200, 11000
    X = lambda v: x0 + (x1 - x0) * v / xmax
    Y = lambda v: yb - (yb - yt) * (v - ymin) / (ymax - ymin)
    # highlight zone: rare and costly
    b.append(r(x0, yt, X(12) - x0, Y(3000) - yt, WARM, 0))
    b.append(t(x0, yt - 12, "RARE BUT COSTLY", 16, HI, "bold"))
    b.append(ln(x0, yb, x1, yb, "#9ca3af", 1))
    for v in range(0, ymax + 1, 2000):
        b.append(ln(x0, Y(v), x1, Y(v), "#d9dee5", 1))
        b.append(t(x0 - 14, Y(v) + 6, f"${v//1000}k" if v else "$0", 18, SUB, "normal", "end"))
    for v in range(0, xmax + 1, 10):
        b.append(t(X(v), yb + 32, f"{v}%", 18, SUB, "normal", "middle"))
    b.append(t((x0 + x1) / 2, yb + 66, "How common this kind of year is (% of people in their 20s)", 20, SUB, "normal", "middle"))
    b.append(t(70, (yt + yb) / 2, "Typical out-of-pocket on Plan A", 20, SUB, "normal", "middle", rotate=-90))
    GREY = "#9aa8b8"
    style = {"Hospital stay": (HI, "start", 1), "ER visit": (HI, "start", 1), "5+ doctor visits": (GREY, "start", 1),
             "Some care": (GREY, "end", -1), "No care": (GREY, "start", 1)}
    for name, row in g.iterrows():
        col, anchor, side = style[name]
        cx, cy = X(row.share_pct), Y(row.median_oop_plan_a)
        rad = 7 * np.sqrt(row.share_pct)  # area proportional to share of people
        b.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rad:.1f}" fill="{col}" fill-opacity="0.85"/>')
        lx = cx + side * (rad + 12)
        dy = -4
        if name == "Some care":
            lx, anchor, dy = cx, "middle", -rad - 40
        b.append(t(lx, cy + dy, name, 20, INK, "bold", anchor))
        b.append(t(lx, cy + dy + 24, f"{row.share_pct:.0f}% of people, {money(round(row.median_oop_plan_a, -2))}", 17, SUB, "normal", anchor))
    b.append(t(x0, yb + 98, "Bubble size = number of people", 15, NOTE))
    b.append(t(80, H - 24, "Source: MEPS 2023, ages 22-30, weighted, x CMS 2026 Plan A terms (simplified cost model).", 15, NOTE))
    save("slide3_rare_costly.svg", b)


def slide3c():
    g = by_event()
    hosp, er = g.loc["Hospital stay"], g.loc["ER visit"]
    share = hosp.share_pct + er.share_pct          # groups are exclusive
    room = round(30 * share / 100)
    b = frame("STEP 2  HELP THEM WANT IT",
              "\u201cThat won't happen to me.\u201d In a room of 30, it happens to " + str(room) + ".",
              None)
    # left: a room of 30 people in their 20s
    for k in range(30):
        cx = 130 + (k % 10) * 62
        cy = 250 + (k // 10) * 70
        b.append(person(cx, cy, HI if k < room else PALE, 1.7))
    b.append(t(80, 485, f"1 in {round(100/share)}", 64, HI, "bold"))
    b.append(t(80, 522, "people in their 20s had a hospital stay or an ER visit in a year", 22, INK))
    # typical out-of-pocket bars
    b.append(t(80, 590, "What they typically owe on Plan A, on top of premiums", 20, SUB))
    bx, bw = 290, 420
    for i, (lab, v) in enumerate([("ER visit year", er.median_oop_plan_a), ("Hospital stay year", hosp.median_oop_plan_a)]):
        yy = 620 + i * 62
        b.append(t(bx - 14, yy + 29, lab, 20, INK, "normal", "end"))
        b.append(r(bx, yy, bw * v / 10000, 40, HI, 4))
        b.append(t(bx + bw * v / 10000 + 12, yy + 29, f"${v/1000:,.1f}k".replace(".0k", "k"), 24, HI, "bold"))
    # right: what people don't know
    rx = 900
    b.append(t(rx, 240, "WHAT MOST PEOPLE DON'T KNOW: WHO GETS PAID", 18, SUB, "bold"))
    b.append(r(rx, 265, 620, 150, "#f3f4f6", 14))
    b.append(t(rx + 28, 310, "Your health plan", 26, INK, "bold"))
    b.append(t(rx + 28, 348, "pays the hospital, after you pay your share.", 22, INK))
    b.append(t(rx + 28, 382, "The bill shrinks. Your share stays yours.", 22, SUB))
    b.append(r(rx, 435, 620, 185, WARM, 14))
    b.append(t(rx + 28, 480, "Hospital & critical-illness cover", 26, HI, "bold"))
    b.append(t(rx + 28, 518, "pays you a fixed lump sum when a covered", 22, INK))
    b.append(t(rx + 28, 550, "event happens, no matter the bill.", 22, INK))
    b.append(t(rx + 28, 588, "Use it for anything: your share, rent, lost pay.", 22, SUB))
    b.append(t(rx, 690, "51%", 64, HI, "bold"))
    b.append(t(rx + 140, 672, "of employees said they'd enroll once", 22, INK))
    b.append(t(rx + 140, 702, "the lump sum was explained in plain words", 22, INK))
    b.append(t(80, H - 30, "Sources: MEPS 2023, ages 22-30, weighted, x CMS 2026 Plan A terms (simplified cost model); Cigna 2018 Voluntary Benefits Study (1,000 employed adults).", 15, NOTE))
    save("slide3_wont_happen.svg", b)


def slide4():
    b = frame("STEP 2  HOW TO MAKE THEM WANT IT",
              "Explain it to them, and more people actually buy it", None)
    # the awareness fact, as one line of text
    b.append(r(80, 200, 1440, 84, "#f3f4f6", 12))
    b.append(t(110, 254, "Only 35%", 34, HI, "bold"))
    b.append(t(270, 254, "of employees knew a critical-illness payout is a lump sum they can spend on anything.", 24, INK))
    # before / after: actual elections
    yb, yt = 770, 380
    Y = lambda v: yb - (yb - yt) * v / 60
    b.append(ln(160, yb, 1100, yb, "#9ca3af", 1))
    groups = [("Critical-illness insurance", 37, 56), ("Accident insurance", 36, 55)]
    bw = 150
    for i, (name, before, after) in enumerate(groups):
        gx = 220 + i * 470
        for j, (v, col, lab) in enumerate([(before, PALE, "Enrolled on their own"), (after, HI, "Enrolled with guidance")]):
            x = gx + j * (bw + 30)
            b.append(r(x, Y(v), bw, yb - Y(v), col, 4))
            b.append(t(x + bw / 2, Y(v) - 14, f"{v}%", 40, INK if j == 0 else HI, "bold", "middle"))
        b.append(t(gx + bw + 15, yb + 38, name, 22, INK, "bold", "middle"))
        b.append(t(gx + bw + 15, Y(after) - 70, f"+{after - before} points", 22, HI, "bold", "middle"))
    # legend
    b.append(r(1180, 420, 24, 24, PALE, 4)); b.append(t(1216, 440, "Enrolled on their own", 21, INK))
    b.append(r(1180, 462, 24, 24, HI, 4)); b.append(t(1216, 482, "Used a guide that showed", 21, INK))
    b.append(t(1216, 508, "their own risk and costs", 21, INK))
    b.append(t(1180, 580, "Real 2026 enrollments,", 19, SUB))
    b.append(t(1180, 606, "not survey answers.", 19, SUB))
    b.append(t(1180, 650, "People chose whether to use", 17, NOTE))
    b.append(t(1180, 674, "the guide, so this is not a", 17, NOTE))
    b.append(t(1180, 698, "controlled experiment.", 17, NOTE))
    b.append(t(80, H - 46, "Sources: LIMRA, survey of 2,000+ employees offered critical-illness insurance at work (Dec 2017);", 15, NOTE))
    b.append(t(80, H - 24, "Benefitfocus, enrollments for plan year 2026 on its platform (select client groups), users vs non-users of its Decision Support tool.", 15, NOTE))
    save("slide4_explain_it.svg", b)


# ------------------------------------------------------------ Slide 1 (simpler): four kinds of year
def slide1b():
    def total(q, x):
        return 12 * q.monthly_premium + min(x if x <= q.deductible_individual else
               q.deductible_individual + q.coinsurance_pct / 100 * (x - q.deductible_individual), q.oop_max_individual)
    rows = [("No care", "$0 in bills (1 in 4 people)", 0),
            ("A typical year", f"{money(S('spend_p50'))} in bills (half spend less)", S("spend_p50")),
            ("A busier year", f"{money(S('spend_p75'))} in bills (top 1 in 4)", S("spend_p75")),
            ("A bad year", f"{money(S('spend_p95'))} in bills (top 1 in 20)", S("spend_p95"))]
    b = frame("STEP 1  HELP THEM UNDERSTAND", "Which plan is cheaper? It depends on your year.",
              "What you pay in a year (premiums + your share of the bills), for people in their 20s")
    bx, bw, vmax = 520, 680, 14000
    for i, (name, sub, x) in enumerate(rows):
        y = 235 + i * 118
        a, c = total(PA, x), total(PB, x)
        b.append(t(80, y + 30, name, 26, INK, "bold"))
        b.append(t(80, y + 60, sub, 18, SUB))
        for j, (v, col, lab) in enumerate([(a, A, "Plan A"), (c, B, "Plan B")]):
            yy = y + j * 44
            b.append(t(bx - 14, yy + 28, lab, 18, col, "bold", "end"))
            b.append(r(bx, yy + 4, bw * v / vmax, 34, col, 5))
            b.append(t(bx + bw * v / vmax + 12, yy + 29, money(round(v)), 20, col, "bold"))
        win, d = ("Plan A", a) if a < c else ("Plan B", c)
        b.append(t(1520, y + 52, f"{win} saves {money(round(abs(a - c)))}", 22, A if a < c else B, "bold", "end"))
        b.append(ln(80, y + 106, 1520, y + 106, GRID, 1))
    left = S("share_a_cheaper_pct")
    y = 725
    b.append(t(80, y + 5, "Across all people in their 20s", 20, SUB))
    w1 = 1440 * left / 100
    b.append(r(80, y + 20, w1, 56, A, 8)); b.append(r(80 + w1 + 4, y + 20, 1440 - w1 - 4, 56, B, 8))
    b.append(t(100, y + 57, f"{round(left)} of 100 pay less with Plan A", 22, "white", "bold"))
    b.append(t(1500, y + 57, f"{100 - round(left)} of 100 with Plan B", 22, "white", "bold", "end"))
    b.append(t(80, H - 22, f"Plan A: {money(PA.monthly_premium)}/month, {money(PA.deductible_individual)} deductible. Plan B: {money(PB.monthly_premium)}/month, {money(PB.deductible_individual)} deductible. Sources: CMS 2026 PA plan files (age 26, Allegheny County); MEPS 2023, ages 22-30, weighted. Simplified cost model.", 14, NOTE))
    save("slide1_four_years.svg", b)


for f in (slide1b, slide1, slide2, slide3, slide3b, slide3c, slide4):
    f()
print("ok")
