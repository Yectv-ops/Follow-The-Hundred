# Claims — Follow $100 at Costco (costco-hot-dog)

Fiscal 2026 = 52 weeks ended **August 30, 2026**. $ in millions unless stated. Status: **researched 2026-12-09; independent check: round 1 NOT APPROVED (fixed), round 2 **APPROVED**.**

Primary source: Costco Wholesale Corp. Form 10-K for FY2026, filed 2026-10-07, accession 0000909832-26-000093
- 10-K: https://www.sec.gov/Archives/edgar/data/909832/000090983226000093/cost-20260830.htm
- Income statement (XBRL R3): https://www.sec.gov/Archives/edgar/data/909832/000090983226000093/R3.htm
- Q4/FY2026 results release (Costco IR): https://s201.q4cdn.com/287523651/files/doc_news/Costco-Wholesale-Corporation-Reports-Fourth-Quarter-and-Fiscal-Year-2026-Operating-Results-2026.pdf

| ID | Claim (exact figure) | Source | Where | Checked |
|---|---|---|---|---|
| C1 | Net sales FY2026: 297,247 | 10-K | Item 8, Consolidated Statements of Income (R3); also Q4 release | ☑ |
| C2 | Merchandise costs FY2026: 264,279 | 10-K | Income statement (R3) | ☑ |
| C3 | SG&A FY2026: 27,190 (9.15% of net sales) | 10-K | Income statement (R3); Item 7 SG&A | ☑ |
| C4 | Total revenue 303,154; operating income 11,685; interest expense 145; interest income & other 711; income taxes 3,025; net income 9,226 | 10-K | Income statement (R3) | ☑ |
| C5 | Membership fees: FY2026 5,907; FY2025 5,323; FY2024 4,828 | 10-K FY2026 | Income statement (R3) | ☑ |
| C6 | Membership fees: FY2023 4,580; FY2022 4,224 | 10-K FY2024 https://www.sec.gov/Archives/edgar/data/909832/000090983224000049/cost-20240901.htm | Item 7, Membership Fees table | ☑ |
| C7 | Paid members 84.1M (thousands: 84,100); Executive 42.3M; total cardholders 150.4M | 10-K FY2026 | Item 1, Membership | ☑ |
| C8 | Renewal rate 92.3% U.S. & Canada; 89.8% worldwide | 10-K FY2026 | Item 1, Membership | ☑ |
| C9 | Annual fee $65 in the U.S.; U.S./Canada fee increase effective Sept 1, 2024 | 10-K FY2026 | Item 1; Item 7 Membership Fees | ☑ |
| C10 | 355,000 employees; "Compensation and benefits for employees is our largest expense after the cost of merchandise" | 10-K FY2026 | Item 1, Human Capital | ☑ |
| C11 | 939 warehouses at Aug 30, 2026 | 10-K FY2026 | Item 2, Properties (p. 20) | ☑ |
| C12 | Gross margin 11.09% of net sales; "The membership format is integral to our business and profitability." | 10-K FY2026 | Item 7 | ☑ |
| C13 | Effective tax rate 24.7% | 10-K FY2026 | Item 7 | ☑ |
| C14 | CFO Gary Millerchip on his first earnings call (May 2024): "I also want to confirm the $1.50 hot dog price is safe." | NPR, 2024-06-03 https://www.npr.org/2024/06/03/nx-s1-4990206/costco-hot-dog-price | quote | ☑ |
| C15 | Hot dog + soda combo $1.50 since 1985 | Fox Business https://www.foxbusiness.com/lifestyle/why-costco-hot-dogs-have-kept-1-50-price-tag-since-1985 ; NPR says "since the mid-1980s" | headline / text | ☑ (press, not a filing) |
| C17 | Fee rose $60 → $65 (first increase since 2017) | CBS News https://cbsnews.com/amp/news/costco-membership-fee-rising-2024 ; 10-K FY2026 Item 7 (effective Sept 1, 2024) | text | ☑ (press + 10-K) |
| C18 | <4,000 active SKUs per warehouse; avg warehouse ≈148,000 sq ft | 10-K FY2026 | Item 1 | ☑ |
| C19 | Gasoline 11% of net sales; 774 gas stations | 10-K FY2026 | Item 1 | ☑ |
| C20 | Digitally-enabled sales 11% of net sales; digitally-enabled comparable sales +21%; total comparable sales +8% | 10-K FY2026 | Item 1; Item 7 | ☑ |
| C21 | Average U.S. hourly rate ≈ $33.00; target ≥50% full-time | 10-K FY2026 | Item 1, Human Capital | ☑ |
| C22 | Executive members 42.3M; reward generally 2%; Executive ≈75.2% of worldwide net sales | 10-K FY2026 | Item 1 | ☑ |
| C23 | 292 warehouses outside the U.S. (31%); 647 in U.S. & Puerto Rico; country list incl. Canada, Japan, Australia | 10-K FY2026 | Item 1A; Item 2; Item 1 | ☑ (country names to re-confirm) |
| C24 | Cash dividends declared $2,458M; worldwide renewal 89.8% | 10-K FY2026 | Consolidated Statements of Equity (R7); Item 1 | ☑ |
| C25 | "prices we believe are consistently lower than elsewhere" | 10-K FY2026 | Item 1 | ☑ |
| C16 | Costco said it sold nearly 200 million hot dog and soda combos in fiscal 2023 | NPR (above) | text | ☑ (press) |

## Derived (recomputed in Python, pipeline/split.py + inline check)

| ID | Derived figure | Formula |
|---|---|---|
| D1 | Left over from selling goods: 5,778 (1.94% of net sales) | C1 − C2 − C3. Note: SG&A also pays for running the membership; this is "what's left after suppliers and running the company", not a segment profit |
| D2 | Membership fees = 64% of net income | 5,907 / 9,226 |
| D3 | Membership fees (5,907) exceed D1 (5,778) | comparison |
| D4 | Net income per $100 of total revenue: $3.04; membership fees per $100 of total revenue: $1.95 | 9,226 / 303,154; 5,907 / 303,154 |
| D5 | Membership fees up ~40% FY2022→FY2026 | 5,907 / 4,224 − 1 |
| D7 | ~$800M of goods sold per day | 297,247 / 364 days = 816.6 |
| D8 | Warehouse ≈ 2.5 football fields | 148,000 / 57,600 sq ft (field incl. end zones) = 2.57 |
| D9 | Without fees, pre-tax profit −48% | (12,251 − 5,907) / 12,251 − 1 |
| D10 | ~$110 net profit per paid member | 9,226 / 84.1 |
| D11 | Dividends ≈ a quarter of net income | 2,458 / 9,226 = 26.6% |
| D12 | Half of paid members are Executive | 42.3 / 84.1 = 50.3% |
| D6 | Membership fees ≈ $70 per paid member per year (rough: fees are recognised over the membership year and include Executive upgrades) | 5,907 / 84.1 |

## Split table (pipeline/split.py, base = net sales)

| Slice | Amount | Of $100 | Claim |
|---|---:|---:|---|
| Cost of the goods | 264,279.00 | $88.91 | C2 |
| Running the company | 27,190.00 | $9.15 | C3 |
| Left over | 5,778.00 | $1.94 | D1 |

## Independent check

Round 1 (2026-12-09, general-purpose agent with no access to this research): **NOT APPROVED**. All numbers verified; fixes applied:
1. "Paid to suppliers" → "Cost of the goods": merchandise costs include shipping, depots, fresh-food/food-court staff, net of vendor consideration (10-K Note 1, https://www.sec.gov/Archives/edgar/data/909832/000090983226000093/R9.htm).
2. SG&A scene no longer lists trucks / food court.
3. Twist softened: goods side alone ≈ half of operating income; fees only ~2% above goods leftover; SG&A not split by Costco (said in description).
4. Share repurchases $847M acknowledged ("most of the rest"); dividends "declared/set aside".
5. Executive causal claim removed.
6–7. One number per spoken sentence restored (card3, card7).
8–9. Wording tightened (gas stations, renewals).
10. Combo got a water option in May 2026 at the same price (Axios 2026-05-02; Fortune 2026-03-21 CEO confirms $1.50) — "still the price today" holds.

Round 2 (2026-12-09, a different fresh agent): **APPROVED**. Optional notes applied: hook2 source tag says NPR gives "mid-1980s"; thin4 says "same-store sales".
