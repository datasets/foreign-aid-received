Foreign aid was equal to 21% of Ukraine's national income in 2023, up from 1% in 2021. In Botswana it fell from 31% in 1966 to 1.5% in 2023. This dataset gives the aid received each year since 1960 by about 170 countries and territories, in dollars and as a share of national income.

## What stands out

- **Ukraine received $39 billion in 2023, a record at the time,** even after allowing for inflation. That was about 15% of all the world's aid that year, and it does not include military aid. The OECD's first figures for 2025 are higher still, [about $45 billion](https://www.norway.no/no/missions/oecd-unesco/norge-oecd-unesco/nyheter-arr/historisk-fall-i-offisiell-utviklingsbistand-oda-i-2025.-norge-na-eneste-giver-over-1--av-bni/).
- **South Korea stopped receiving aid.** It was 9% of national income in 1961 and close to nothing by the 1980s.
- **Fewer countries rely heavily on aid.** It was at least a tenth of income in 44 countries in 1990 and in 23 in 2023.
- **In small places aid can rival income.** The highest share in 2023 was in Tuvalu, a Pacific island state of about 10,000 people, at 91%.

## Data

`data/foreign-aid-received.csv` has one row per country and year, and one per year for the world.

- `aid_percent_of_income`: aid as a percentage of gross national income.
- `aid_million_usd`: aid in millions of US dollars at that year's prices.

For who gives the aid, see [foreign aid by donor country](https://datahub.io/core/oda-by-donor).

## Caveats

- **This is official development aid only.** It covers grants and cheap loans from governments and bodies such as the World Bank. It leaves out military aid, private charity and money sent home by migrants.
- **Aid equal to 21% of income does not mean 21% of the budget.** Some aid never passes through the government, and some is spent in the donor country.
- **Loans are counted net.** When a country repays more than it receives, the figure goes below zero, as China's does in recent years.
- **A share can jump because income fell.** Rwanda's reached 95% in 1994, the year of the genocide, when aid doubled and income fell by more than half. Iraq's 142% in 1991 comes from a collapse in its estimated income.
- **The figures stop at 2023,** so they do not show the aid cuts of 2025. Dollar figures are not adjusted for inflation.
- **Countries appear only while donors count them as aid recipients.** South Korea's figures stop in 1999 and Ukraine's share starts in 2005. In 2023 there are figures for 136 countries and territories. The world total also includes aid not assigned to any country.
- Some countries have dollar figures but no share, because there is no estimate of their income: Yemen in recent years is one.

## Source and licence

World Bank, World Development Indicators, [aid as a share of income](https://data.worldbank.org/indicator/DT.ODA.ODAT.GN.ZS) and [aid in dollars](https://data.worldbank.org/indicator/DT.ODA.ODAT.CD), licensed under [Creative Commons Attribution 4.0](https://datacatalog.worldbank.org/public-licenses#cc-by). The aid figures come from the OECD's Development Assistance Committee. We shortened some country names.

## Upkeep

Updated annually, when the World Bank adds a year. A GitHub Actions job looks every quarter, runs `python3 scripts/build.py` and a data check, and commits if the figures changed. The figures above are from the Bank's update of 16 December 2026.
