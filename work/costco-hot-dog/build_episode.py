import json
TENK = "Costco 10-K FY2026"
def S(id, type, narration, **kw):
    secs = kw.pop("seconds", None)
    d = {"id": id, "type": type, "seconds": secs or max(3, round(len(narration.split()) / 2.4 + 1, 1)), "narration": narration}
    d.update(kw); return d
src = lambda fig, where: {"figure": fig, "ref": f"{TENK}, {where}"}
calc = lambda fig: {"figure": fig, "ref": "Computed from Costco 10-K FY2026"}
MIXDATA = [{"label":"Food & sundries","value":39.29},{"label":"Non-foods","value":26.03},{"label":"Fresh foods","value":14.03},{"label":"Outside the aisles","value":20.65}]
sc = [
 S("intro","hero","",seconds=6,title="Follow the hundred"),
 # HOOK (<=20 s)
 S("hook1","three-hotdog","A hot dog. A soda. One dollar and fifty cents.",title="$1.50"),
 S("hook2","title","That was the price in 1985. It is still the price today.",kicker="THE PUZZLE",title="Same price. Forty years.",source={"figure":"$1.50 hot dog + soda combo since 1985","ref":"Fox Business; NPR: \"mid-1980s\" (June 2024)"}),
 S("hook3","title","Rent went up. Wages went up. Hot dogs went up everywhere else. So how does Costco keep doing this?",title="How is this still $1.50?"),
 S("hook4","three-bill","To find out, we are going to follow one hundred dollars through Costco. Every cent of it.",title="Follow $100"),
 # CH1 THE CART
 S("ch1","chapter","",seconds=3,title="The $100 cart"),
 S("cart1","three-store","Picture a normal Saturday. You park, you grab a cart, and you walk into a building the size of two and a half football fields.",title="A normal Saturday",source=src("Average warehouse ≈ 148,000 sq ft","Item 1")),
 S("cart2","title","Inside, there are fewer choices than you might think. Under four thousand different products per warehouse.",kicker="FEWER CHOICES",title="Under 4,000 products",source=src("\"less than 4,000 active stock keeping units (SKUs) per warehouse\"","Item 1")),
 S("cart3","title","Fewer products means huge orders of each one. Huge orders mean suppliers fight for the deal. Keep that in mind.",title="Fewer items, bigger orders"),
 S("cart4","number","Last year, shoppers spent almost three hundred billion dollars on goods at Costco.",title="Spent on goods in one year",value="$297B",comparison="about $800 million every single day",source=src("Net sales $297,247M (52 weeks)","Consolidated Statements of Income")),
 S("cart5","title","One in every nine of those dollars was gasoline. Yes, Costco is also a gas station. Almost eight hundred of them.",kicker="SIDE NOTE",title="1 in 9 dollars: gas",source=src("Gasoline 11% of net sales; 774 gas stations","Item 1")),
 S("cart6","title","Now, one thing is missing from that huge number. The membership card in your wallet. Remember it. It comes back.",kicker="REMEMBER THIS",title="The card is not in the cart"),
 S("cart7","bar","So, your hundred dollars hits the register. Where does it go first?",title="Your $100 at the register",upTo=0),
 S("cart8","bar","Almost all of it leaves right away. About eighty-nine dollars pays for the goods themselves, and for getting them to the shelf.",title="First stop: the goods",upTo=1,highlight=0,source=src("Merchandise costs $264,279M = $88.91 per $100 of net sales","Income statement")),
 S("cart9","number","Think about that. After paying for the goods, Costco keeps only about eleven dollars of your hundred.",title="Kept after paying for the goods",value="$11.09",comparison="per $100 you spend",source=src("Gross margin 11.09% of net sales","Item 7")),
 S("cart10","title","Costco says its whole strategy is prices that are consistently lower than elsewhere. Eleven dollars is what that looks like.",kicker="FROM THE 10-K",title="“Consistently lower than elsewhere”",source=src("\"prices we believe are consistently lower than elsewhere\"","Item 1")),
 # CH1b WHAT'S IN THE CART (added 2026-12-10)
 S("ch1b","chapter","",seconds=3,title="What's really in the cart"),
 S("mix1","waffle","Let's open the cart. Picture your hundred dollars as one hundred little squares.",title="Your $100, by aisle",data=MIXDATA,source=src("Net sales by category: foods & sundries $116,788M; non-foods $77,375M; fresh foods $41,715M; warehouse ancillary & other $61,369M","Note 11, Segment Reporting")),
 S("mix2","waffle","The biggest pile is packaged food and household basics. Snacks, drinks, paper towels. About thirty-nine dollars.",title="Food & sundries: ~$39",data=MIXDATA,highlight=0,source=src("Foods & sundries $116,788M = 39.3% of net sales","Note 11")),
 S("mix3","waffle","Next come the TVs, the tires, the clothes and the furniture. About twenty-six dollars.",title="Non-foods: ~$26",data=MIXDATA,highlight=1,source=src("Non-foods $77,375M = 26.0% of net sales","Note 11")),
 S("mix4","waffle","Fresh food, the meat, the fruit and the bakery, takes about fourteen.",title="Fresh foods: ~$14",data=MIXDATA,highlight=2,source=src("Fresh foods $41,715M = 14.0% of net sales","Note 11")),
 S("mix5","waffle","And then there is the surprising pile. About twenty-one dollars goes to things outside the aisles.",title="Outside the aisles: ~$21",data=MIXDATA,highlight=3,source=src("Warehouse ancillary & other businesses $61,369M = 20.6% of net sales","Note 11")),
 S("mix6","title","Gas pumps. The pharmacy. Glasses and hearing aids. Tire fitting. Online orders and travel. And the food court, where our hot dog lives.",kicker="THE OTHER CART",title="Gas, glasses, tires… and hot dogs",source=src("Ancillary: gasoline, pharmacy, food court, optical, hearing aids, tire installation; other: e-commerce, business centers, travel","Item 7")),
 S("mix6b","number","The biggest piece of that pile is fuel. Gasoline alone is about eleven dollars of your hundred. That is more than half of everything outside the aisles.",title="Gasoline, per $100",value="~$11",comparison="of the ~$21 outside the aisles",source=src("Gasoline ≈ 11% of net sales; ancillary & other 20.6%","Item 1; Note 11")),
 S("mix7","bars","That outside pile is also growing fastest. It grew about twenty percent in one year. The aisles grew about eight.",title="Sales growth in one year",data=[{"label":"The aisles","value":8},{"label":"Outside the aisles","value":20}],unit="%",source=src("Core merchandise categories +$17,136M (8%); warehouse ancillary & other +$10,199M (20%)","Item 7")),
 S("mix8","title","And a lot of what is in that cart carries Costco's own label, Kirkland Signature. Costco says that brand is a growing part of its sales.",kicker="FROM THE 10-K",title="Kirkland Signature: “a growing portion”",source=src("Kirkland Signature products \"represent a growing portion of our overall sales\"","Item 1A, Risk Factors")),
 # CH2 PEOPLE
 S("ch2","chapter","",seconds=3,title="Who runs the floor"),
 S("staff1","three-store","Now take those eleven dollars. Someone has to unload the trucks, stack the pallets, and scan your giant pack of paper towels.",title="Eleven dollars to run a giant"),
 S("staff2","number","Costco has about three hundred and fifty-five thousand employees.",title="People on the payroll",value="355,000",comparison="a small city's worth of people",source=src("355,000 employees worldwide","Item 1, Human Capital")),
 S("staff3","number","And this is not minimum wage. The average hourly worker in the US makes about thirty-three dollars an hour.",title="Average US hourly pay",value="$33/hr",comparison="at the end of fiscal 2026",source=src("Average U.S. hourly rate ≈ $33.00","Item 1, Human Capital")),
 S("staff4","title","Costco also aims to keep at least half of its staff full time. In retail, that is unusual.",title="At least half full-time",source=src("\"target ratio of at least 50% of our base being full-time employees\"","Item 1")),
 S("staff5","title","In its own annual report, Costco says pay and benefits are its biggest cost after the products themselves.",kicker="FROM THE 10-K",title="People: the second-biggest cost",source=src("\"Compensation and benefits for employees is our largest expense after the cost of merchandise\"","Item 1")),
 S("staff6","bar","Most of the wages, the buildings, the electricity, the card processing, the whole machine. About nine dollars of your hundred.",title="Second stop: running the company",upTo=2,highlight=1,source=src("SG&A $27,190M = $9.15 per $100 of net sales","Income statement; Item 7")),
 S("staff7","number","Those nine dollars keep almost nine hundred and forty warehouses running around the world.",title="Warehouses",value="939",comparison="647 of them in the US and Puerto Rico",source=src("939 warehouses at Aug 30, 2026; 647 U.S. & Puerto Rico","Item 2, Properties")),
 # CH3 THE THIN MIDDLE
 S("ch3","chapter","",seconds=3,title="The thin middle"),
 S("thin1","bar","So what is left of your hundred dollars after the suppliers and the people? Here it is.",title="What's left?",upTo=3,highlight=2),
 S("thin2","number","About two dollars. That is it.",title="Left over from selling goods",value="$1.94",comparison="out of every $100",source=calc("Net sales − merchandise costs − SG&A = $5,778M = 1.94%")),
 S("thin3","title","Two dollars from a hundred. That is less than the coffee you might buy on the way home.",title="Less than a coffee"),
 S("thin4","title","And this is a store that is growing fast. Same-store sales rose eight percent last year.",title="Busy, and still thin",source=src("Total company comparable sales +8% in 2026","Item 7")),
 S("thin5","title","Online orders are growing even faster. Digital sales jumped by about a fifth in one year.",title="Online: growing faster",source=src("Digitally-enabled comparable sales +21%; 11% of net sales","Item 1; Item 7")),
 S("thin6","title","But busy does not mean rich. On every hundred dollars of goods, the margin stays razor thin.",title="Busy ≠ rich"),
 # CH3b SOLD BEFORE IT'S PAID FOR (added 2026-12-10)
 S("ch3b","chapter","",seconds=3,title="Sold before it's paid for"),
 S("float1","three-store","There is one more trick, hidden in the balance sheet. Think about everything sitting on Costco's shelves right now.",title="Everything on the shelves"),
 S("float2","number","At the end of the year, all those goods were worth about nineteen billion dollars.",title="Goods on the shelves (year end)",value="$19.3B",comparison="merchandise inventories",source=src("Merchandise inventories $19,324M at Aug 30, 2026","Consolidated Balance Sheets")),
 S("float3","number","On the same day, Costco's unpaid bills were even bigger. About twenty-three billion dollars.",title="Bills not yet paid (year end)",value="$22.6B",comparison="accounts payable",source=src("Accounts payable $22,591M at Aug 30, 2026","Consolidated Balance Sheets")),
 S("float4","bars","Put them side by side. The bills are bigger than the whole stockroom.",title="At year end, $ billions",data=[{"label":"Goods on shelves","value":19.3},{"label":"Unpaid bills","value":22.6}],unit=""),
 S("float5","title","Costco explains it in its own words. It often sells the goods before it even has to pay for them.",kicker="FROM THE 10-K",title="“We often sell inventory before we are required to pay for it”",source=src("\"We often sell inventory before we are required to pay for it, even while taking advantage of early payment discounts.\"","Item 1")),
 S("float6","number","On average, the goods sit on the shelves for only about four weeks.",title="Average time on the shelf",value="~4 weeks",comparison="rough estimate from year-end numbers",source=calc("Inventories $19,324M / merchandise costs $264,279M × 364 days ≈ 27 days")),
 S("float7","title","So shoppers often pay first, and suppliers get paid later. A thin margin feels a lot less thin when the cash shows up early.",title="Shoppers pay first"),
 S("float8","number","And Costco's cash earns something too. Its interest and other income was about five times its interest bill.",title="Interest & other income vs. interest paid",value="~5x",comparison="$711M in, $145M out",source=src("Interest income and other, net $711M; interest expense $145M","Income statement")),
 S("thin7","title","Out of those two dollars, Costco still has to pay tax. So how does a company on a slice this thin end up with nine billion dollars of profit?",kicker="TWIST",title="Then where do the billions come from?"),
 # CH4 THE CARD
 S("ch4","chapter","",seconds=3,title="The twist: the card"),
 S("card1","title","Remember the membership card? The one that was not in your cart?",title="Remember the card?"),
 S("card2","number","In the US, a basic membership costs sixty-five dollars a year.",title="Basic membership, US",value="$65",comparison="per year, before you buy a thing",source=src("Annual fee $65 in the U.S.","Item 1, Membership")),
 S("card3","title","It used to be sixty. Then Costco raised it. The first raise in seven years.",title="$60 → $65 in 2024",source={"figure":"U.S./Canada fee increase effective Sept 1, 2024 (10-K); first since 2017, $60 → $65","ref":"Costco 10-K FY2026 Item 7; CBS News, July 2024"}),
 S("card4","number","And around eighty-four million households and businesses pay for one.",title="Paid members",value="84.1M",comparison="150 million cards in people's wallets",source=src("84,100 thousand paid members; 150,400 thousand cardholders","Item 1, Membership")),
 S("card5","title","Half of them pay extra for an Executive card. They get two percent back, and they tend to be the biggest spenders.",title="Executive: the big spenders",source=src("42,300 thousand Executive members; reward generally 2% on qualified purchases","Item 1")),
 S("card6","number","How much more? Executive members make up about three quarters of all Costco sales.",title="Share of sales from Executive members",value="75%",comparison="of worldwide net sales",source=src("Executive members ≈ 75.2% of worldwide net sales","Item 1")),
 S("card7","line","The fee money climbs year after year. Altogether, it grew by about forty percent.",title="Membership fees since 2022, $ billions",data=[{"label":"2022","value":4.22},{"label":"2023","value":4.58},{"label":"2024","value":4.83},{"label":"2025","value":5.32},{"label":"2026","value":5.91}],source={"figure":"Membership fees FY2022 $4,224M → FY2026 $5,907M","ref":"Costco 10-K FY2024 Item 7; 10-K FY2026 income statement"}),
 S("card8","number","Last year, those fees came to almost six billion dollars.",title="Membership fees in one year",value="$5.9B",comparison="paid just for the right to shop",source=src("Membership fees $5,907M","Income statement")),
 S("card9","bars","Now put two numbers side by side. Everything left over from selling every product in every warehouse. And the membership fees.",title="Left from selling goods vs. card fees ($B)",data=[{"label":"Selling goods","value":5.78},{"label":"Card fees","value":5.91}],unit=""),
 S("card10","title","The card brings in slightly more than the entire store does, once the goods and the staff are paid for.",kicker="THE TWIST",title="The card beats the store",source=calc("Fees $5,907M vs. $5,778M left from goods")),
 S("card11","title","And the card does not come with a cost of goods. No pallets, no shelves, no hot dogs to buy first.",title="A product with no product"),
 S("card12","number","Compare the fees with Costco's final profit after tax. They equal almost two thirds of it.",title="Card fees vs. net profit",value="64%",comparison="of net income",source=calc("$5,907M fees / $9,226M net income = 64%")),
 S("whatif","number","Now a thought experiment. Take away every membership fee. Costco's profit before tax would be cut roughly in half.",title="Profit before tax without card fees",value="-48%",comparison="from $12.3B to about $6.3B",source=calc("Pre-tax income $12,251M − fees $5,907M = $6,344M (−48%)")),
 S("card13","title","Costco says it plainly in its annual report. The membership format is integral to its profitability.",kicker="FROM THE 10-K",title="“Integral to our business and profitability”",source=src("\"The membership format is integral to our business and profitability.\"","Item 7")),
 S("recap","bar","Quick check on your hundred dollars. Most of it paid for the goods. A slice ran the company. A sliver was left over. And on top of all that, sits the card.",title="So far",upTo=3,transition="fade"),
 # CH5 RENEWALS
 S("ch5","chapter","",seconds=3,title="Why people keep paying"),
 S("renew1","number","Here is the part other stores dream about. In the US and Canada, about nine out of ten members renew every single year.",title="Members who renew (US & Canada)",value="92.3%",comparison="come back and pay again",source=src("Renewal rate 92.3% U.S. & Canada; 89.8% worldwide","Item 1, Membership")),
 S("renew2","title","Even after the price went up, almost all of them came back.",title="Price up. Still renewing."),
 S("renew3","title","They renew because the prices feel low. And the prices can stay low because the card pays a big part of the bills.",title="A loop that feeds itself"),
 S("renew4","three-store","Low prices bring members. Members pay fees. Fees keep prices low. And around it goes.",title="Low prices → members → fees"),
 # CH5b BEYOND THE US
 S("ch5b","chapter","",seconds=3,title="Around the world"),
 S("world1","title","This is not only an American habit. About three in ten Costco warehouses are outside the US, from Canada to Japan to Australia.",title="3 in 10 warehouses abroad",source=src("292 warehouses outside the U.S. (31% of locations)","Item 1A")),
 S("world2","number","And worldwide, almost nine in ten members still renew.",title="Renewal rate, worldwide",value="89.8%",comparison="same habit, different countries",source=src("Worldwide renewal rate 89.8%","Item 1, Membership")),
 S("seg0","number","The United States is still the giant. Nearly three of every four dollars come from the US.",title="US share of Costco's revenue",value="73%",comparison="Canada 13%, other countries 14%",source=calc("Revenue: US $219,823M; Canada $40,561M; Other $42,770M of $303,154M (Note 11)")),
 S("seg1","bars","Now look at how much each region keeps as operating profit, for every hundred dollars that comes in.",title="Operating profit per $100 of revenue",data=[{"label":"United States","value":3.48},{"label":"Canada","value":5.19},{"label":"Other countries","value":4.51}],unit="$",source=calc("Operating income / total revenue by segment: US $7,647M / $219,823M; Canada $2,107M / $40,561M; Other $1,931M / $42,770M (Note 11)")),
 S("seg2","number","The surprise is Canada. It brings in less than one in seven of Costco's dollars. Yet it earns close to one in five of its operating profit.",title="Canada's share of operating profit",value="18%",comparison="from about 13% of the revenue",source=calc("Canada: revenue $40,561M / $303,154M = 13.4%; operating income $2,107M / $11,685M = 18.0% (Note 11)")),
 S("seg3","title","And the machine keeps growing. Last year, Costco opened twenty-eight new warehouses.",title="28 new warehouses in a year",source=src("\"We opened 28 new warehouses, including three relocations, for a total of 25 net new warehouses\"","Item 7")),
 S("world3","title","The gas pumps do the same job as the hot dog. Cheap fuel gets you into the parking lot. The card gets you through the door.",title="Gas, hot dogs, and the door"),
 # CH6 WHERE THE PROFIT GOES
 S("ch6","chapter","",seconds=3,title="Where the profit goes"),
 S("profit1","number","Put everything together, goods and cards, and Costco made about nine billion dollars in profit last year.",title="Net income, one year",value="$9.2B",comparison="about $3 of every $100 that came in",source=src("Net income $9,226M; total revenue $303,154M","Income statement")),
 S("profit2","number","The government took its share first. About a quarter of the pre-tax profit went to taxes.",title="Effective tax rate",value="24.7%",comparison="about $3 billion",source=src("Provision for income taxes $3,025M; effective rate 24.7%","Income statement; Item 7")),
 S("profit3","title","Of what was left, about a quarter was set aside for shareholders as dividends. Most of the rest stays in the business.",title="Dividends, then the business",source=src("Cash dividends declared $2,458M; share repurchases $847M","Consolidated Statements of Equity")),
 S("profit4","number","Here is a strange way to see it. Costco earns about one hundred and ten dollars of profit for every paying member.",title="Profit per paid member",value="~$110",comparison="per year",source=calc("$9,226M net income / 84.1M paid members")),
 S("profit5","title","So your yearly fee covers a big chunk of the profit Costco makes on you. The shopping mostly covers the costs.",title="The fee pays. The shopping covers."),
 # CH7 ANSWER
 S("ch7","chapter","",seconds=3,title="The answer"),
 S("ans1","three-hotdog","Which brings us back to the hot dog. Costco does not need to make money on it. It needs you to walk in, and to feel that the card was worth it.",title="The hot dog's real job"),
 S("ans2","number","Costco said it sold nearly two hundred million of these combos in a single year.",title="Hot dog combos sold (FY2023)",value="~200M",comparison="one price tag everyone remembers",source={"figure":"\"Nearly 200 million\" combos in fiscal 2023, per Costco","ref":"NPR, June 3, 2024"}),
 S("ans2b","number","Do the math. Each combo costs a dollar fifty. Multiply that by all those combos, and you get roughly three hundred million dollars.",title="Hot dog combo sales, roughly",value="~$300M",comparison="200 million × $1.50",source={"figure":"~200M combos × $1.50 ≈ $300M (rough; FY2023)","ref":"NPR, June 2024; computed"}),
 S("ans2c","title","Sounds big. But it is only about one dollar out of every eight hundred Costco sold that year. Even if every combo lost a little money, you would barely see it.",title="$1 of every $800 (FY2023)",source={"figure":"$300M / FY2023 net sales $237,710M ≈ 0.13%","ref":"Costco 10-K FY2024, Item 7; computed"}),
 S("ans3","title","When people worried the price might rise, Costco's finance chief answered on an earnings call. The dollar fifty hot dog price is safe.",kicker="ON THE RECORD",title="“The $1.50 hot dog price is safe”",source={"figure":"CFO Gary Millerchip, first earnings call, May 2024","ref":"NPR, June 3, 2024"}),
 S("ans4","title","A hot dog that never changes price is a promise you can taste. It tells you the whole store plays by the same rule.",title="A promise you can taste"),
 S("ans5","title","So the puzzle was never really about hot dogs. Costco sells you the goods at a razor-thin margin. And it sells you the door.",title="It sells you the door"),
 # SUMMARY + TEASER
 S("summary","summary","Here is where your hundred dollars went. About eighty-nine for the goods. About nine to run the company. About two left over. And the card in your pocket brought in about as much again."),
 S("next","teaser","Next time: a fifteen dollar movie ticket. You will not believe how little of it the cinema keeps.",title="Next: where your $15 movie ticket goes"),
]
ep = json.load(open("episode.json"))
ep["placeholder"] = False
ep["scenes"] = sc
ep["thumbnail"] = {"object": "hotdog", "number": "$1.50", "words": "Since 1985. How?"}
json.dump(ep, open("episode.json", "w"), indent=2, ensure_ascii=False)
words = sum(len(s["narration"].split()) for s in sc)
secs = sum(s["seconds"] for s in sc)
print(len(sc), "scenes", words, "words", sum(len(s["narration"]) for s in sc), "chars; est", round(secs/60,1), "min")
