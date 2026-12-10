"""Two vertical Shorts cut from the Costco long video (CLAUDE.md §5). Facts come from claims.md (C/D ids).
Writes work/costco-hot-dog-short1/episode.json and work/costco-hot-dog-short2/episode.json."""
import json, pathlib
HERE = pathlib.Path(__file__).parent
TENK = "Costco 10-K FY2026"
def S(id, type, narration, **kw):
    secs = kw.pop("seconds", None)
    d = {"id": id, "type": type, "seconds": secs or max(2.5, round(len(narration.split()) / 2.6 + 0.8, 1)), "narration": narration}
    d.update(kw); return d
src = lambda fig, where: {"figure": fig, "ref": f"{TENK}, {where}"}
calc = lambda fig: {"figure": fig, "ref": "Computed from Costco 10-K FY2026"}
parent = json.load(open(HERE / "episode.json"))
MIX = [{"label":"Food & sundries","value":39.29},{"label":"Non-foods","value":26.03},{"label":"Fresh foods","value":14.03},{"label":"Outside the aisles","value":20.65}]

short1 = [
 S("a1","number","Spend a hundred dollars at Costco. After paying for the goods and running the place, about two are left.",instant=True,title="Left from your $100",value="$1.94",comparison="after the goods and running the company",source=calc("Net sales − merchandise costs − SG&A = $5,778M = 1.94%")),
 S("a2","bar","About eighty-nine dollars pays for the goods. About nine runs the company.",title="Your $100 at Costco",upTo=3,highlight=2,source=src("Merchandise costs $88.91; SG&A $9.15 per $100 of net sales","Income statement")),
 S("a3","title","So where do the billions in profit come from?",kicker="THE PUZZLE",title="Then where's the money?"),
 S("a4","number","The card in your wallet. A basic membership costs sixty-five dollars a year.",title="Basic membership, US",value="$65",comparison="per year, before you buy a thing",source=src("Annual fee $65 in the U.S.","Item 1, Membership")),
 S("a5","number","About eighty-four million households and businesses pay for one.",title="Paid members",value="84.1M",comparison="and about 9 in 10 renew",source=src("84.1M paid members; renewal 92.3% U.S. & Canada","Item 1, Membership")),
 S("a6","bars","Last year, those fees brought in slightly more than everything left over from selling goods.",title="Left from goods vs. card fees ($B)",data=[{"label":"Selling goods","value":5.78},{"label":"Card fees","value":5.91}],unit="",source=calc("Fees $5,907M vs. $5,778M left from goods")),
 S("a7","title","Thin margins in the store, and the card does the heavy lifting. Full breakdown on the channel.",kicker="THE TWIST",title="The card beats the store"),
]
short2 = [
 S("b1","title","Take your Costco hundred. About twenty-one dollars of it never reaches the warehouse aisles.",instant=True,kicker="YOUR $100 AT COSTCO",title="$21 outside the aisles",source=src("Warehouse ancillary & other businesses = 20.6% of net sales","Net sales by category")),
 S("b2","waffle","Picture your hundred as a grid of squares. About thirty-nine go to packaged food and household basics.",title="Your $100, by aisle",data=MIX,highlight=0,source=src("Foods & sundries $116,788M = 39.3% of net sales","Net sales by category")),
 S("b3","waffle","About twenty-six go to TVs, tires and clothes.",title="Non-foods: ~$26",data=MIX,highlight=1,source=src("Non-foods $77,375M = 26.0%","Net sales by category")),
 S("b4","waffle","Fresh food takes about fourteen.",title="Fresh foods: ~$14",data=MIX,highlight=2,source=src("Fresh foods $41,715M = 14.0%","Net sales by category")),
 S("b5","waffle","And about twenty-one go outside the aisles.",title="Outside the aisles: ~$21",data=MIX,highlight=3,source=src("Warehouse ancillary & other $61,369M = 20.6%","Net sales by category")),
 S("b6","title","Gas pumps. The pharmacy. Glasses and hearing aids. Tire installation. Online orders and travel. And the food court.",kicker="THE OTHER CART",title="Gas, glasses, tires… hot dogs",source=src("Ancillary: gasoline, pharmacy, food court, optical, hearing aids, tire installation; other: e-commerce, travel","Item 7")),
 S("b7","number","Gasoline alone is about eleven dollars of every hundred.",title="Gasoline, per $100",value="~$11",comparison="more than half of the outside pile",source=src("Gasoline ≈ 11% of net sales","Item 1")),
 S("b8","bars","That pile grew about twenty percent in a year. The aisles grew about eight. Full breakdown on the channel.",title="Sales growth in one year",data=[{"label":"The aisles","value":8},{"label":"Outside the aisles","value":20}],unit="%",source=src("Core +$17,136M (8%); ancillary & other +$10,199M (20%)","Item 7")),
]
for slug, sc, title in [("costco-hot-dog-short1", short1, "Costco keeps $2 of your $100. So how does it make billions?"),
                        ("costco-hot-dog-short2", short2, "$21 of your $100 Costco trip never hits the aisles")]:
    ep = {"slug": slug, "title": title, "placeholder": False, "split": parent["split"], "scenes": sc}
    d = HERE.parent / slug; d.mkdir(exist_ok=True)
    json.dump(ep, open(d / "episode.json", "w"), indent=2, ensure_ascii=False)
    w = sum(len(s["narration"].split()) for s in sc)
    print(slug, len(sc), "scenes", w, "words ≈", round(w * 0.4 + 2, 1), "s")
