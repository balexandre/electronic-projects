# Electricity supplier comparison

Should we leave Andel Energi for another hourly-price supplier? A one-page answer built from a year of our own hourly meter data (Eloverblik in Home Assistant) and the suppliers' prices on 19 Dec 2026.

📄 **The page:** [index.html](index.html). GitHub shows HTML as source code, so open it [rendered via htmlpreview](https://htmlpreview.github.io/?https://github.com/balexandre/electronic-projects/blob/main/electricity-supplier/index.html), or download it and open it in a browser.

## Findings

| | |
|---|---|
| Usage, 19 Dec 2025 to 18 Dec 2026 | 14,011 kWh (heat pump + EV) |
| Paid for that power, incl. VAT | 26,475 kr (1.89 kr/kWh) |
| Split | spot 61%, grid & taxes 31%, supplier 8% |
| Andel TimeEnergi (now) | ≈ 2,226 kr/yr (14.26 øre + 19 kr/md) |
| Norlys FlexEl | ≈ 1,707 kr/yr |
| Altid Energi | ≈ 1,176 kr/yr (98 kr/md at 12,000–20,000 kWh) |
| **OK El Højt Forbrug** | **≈ 588 kr/yr** (0 øre up to 15,000 kWh + 49 kr/md), the pick |
| Nordisk Energi Flex | ≈ 460 kr/yr, but rated 0/5 by stromligning.dk |

Supplier costs are add-on × kWh + 12 monthly fees, incl. VAT, without payment fees. The spot price, grid tariffs and taxes are the same at every supplier.

## Status

| Step | State |
|---|---|
| Compare suppliers on our own usage | ✅ Done, Dec 2026 |
| Decide and order | ⬜ |
| Point Home Assistant's cost tracking at the new supplier's prices | ⬜ |
