# Roboți de tranzacționare promovați online: tipuri și performanța lor verificabilă

Notes compiled 30 Nov 2026. Notes are in English; the final report is meant to be in Romanian. Where I only had a search-result snippet and did not open the page, the item says "(snippet)". Older material is dated inline.

## 1. Forex/CFD Expert Advisors (MT4/MT5), MQL5 Market/Signals, Myfxbook "verified"

### Takeaway
Verification on Myfxbook or MQL5 proves only that the trades happened on a real broker server. It says nothing about risk, whether the account was picked from many, or whether the account will survive. I found no independent, systematic study measuring what share of MQL5 signals or EAs stay profitable or survive over time. That missing evidence is itself a finding: the platforms do not publish it. The background is regulatory data showing that most retail CFD/FX accounts lose money.

### Cited Findings
- **What Myfxbook verification covers.** Myfxbook has two separate checks:
  - "Track Record" verification confirms that the history shown matches what the broker reports. It needs the account number, the investor (read-only) password, and the broker/server.
  - "Trading Privileges" verification confirms that whoever added the account holds the master password, for example by temporarily setting the investor password to a code Myfxbook supplies.
  - Neither check measures strategy quality or risk. — [Myfxbook Help: Why Verify?](https://www.myfxbook.com/help/verification) (snippet via search)
- **Demo account shown as "real".** On Myfxbook the user labels an account as real or demo. A forex educator reported uploading a demo account labelled as real, and even with Trading Privileges verified, Myfxbook did not catch it. You can only detect this by checking the server name. — [EarnForex forum: ways to recognize fake and real accounts on Myfxbook](https://www.earnforex.com/forum/threads/ways-to-recognize-fake-and-real-accounts-on-myfxbook.33417/latest); [BabyPips forum copy](https://forums.babypips.com/t/ways-to-recognize-fake-and-real-accounts-on-myfxbook/194062) (snippets; forum evidence, not an audit)
- **MQL5 Signals rules (official page, read 30 Nov 2026):**
  - A signal can only be created from a real account. Demo, contest and cent accounts are deleted automatically.
  - Accounts with leverage above 1:500 cannot be subscribed to.
  - There is no minimum trading history.
  - MQL5 keeps 20% of the subscription fee.
  - The rules say nothing about martingale or position sizing.
  - Falsifying past results leads to blocking and refunds.
  - — [MQL5 Signals rules](https://www.mql5.com/en/signals/rules)
- **Survivorship bias on signal lists.** An MQL5 blog post by a signal and EA seller (dated 19 Oct 2026) explains that rankings show only survivors. It uses an invented example: 20 signals, 16 go to -100% and disappear, and the 4 survivors average +23.75%, while the whole field averages -75.25%. The numbers are hypothetical, not measured. The author's own profile shows 3 of his signals closed since late August 2026 and one EA removed from the Market. — [MQL5 blog: "Every signal list has already been filtered"](https://www.mql5.com/en/blogs/post/777995)
- **Displayed statistics can be inflated.** A developer audited 91 MQL5 signals. Trade counts matched MQL5's own on 87 of 91. Profit factors rebuilt from balance curves could be far higher than the real ones (for example 5.24 vs 1.95 shown by MQL5). — [DEV Community: 91 MQL5 signals checked](https://dev.to/crxscent/rebuilding-trades-from-a-balance-curve-skews-profit-factor-91-mql5-signals-checked-5hh6) (snippet; single-author audit)
- **Copying is not the same as the provider's result.** An older MQL5 article (2017 era) found that quote differences between provider and subscriber broker servers accounted for 27.3–99.6% of the provider's profitable trades, so a subscriber's results can differ materially. — [MQL5 article 3166](https://www.mql5.com/en/articles/3166) (snippet; dated)
- **How martingale and grid EAs work and fail:**
  - An MQL5 article says most grid EAs show impressive growth for 3–6 months, then wipe out the account in a single day. In its example, a grid of 200 points with a 2x multiplier reaches 0.16 lots after 1,000 points against the position. — [MQL5 article 22677](https://www.mql5.com/en/articles/22677) (snippet)
  - A TradingView demo script notes that public martingale/grid scripts show "a high win rate and a smooth equity curve" while hiding liquidation. — [TradingView "Martingale Blow-up Demo"](https://www.tradingview.com/script/wu5OSmhL/) (snippet)
  - Myfxbook community threads list the warning signs: a short account life, and position sizes that grow as drawdown deepens. — [Myfxbook forum: The fallacy of Martingale/Grid systems](https://myfxbook.com/community/new-traders/fallacy-martingalegrid-systems/3130769,1) (snippet; opinion)
- **Base rate for retail CFD accounts (EU).**
  - ESMA's March 2018 product intervention cited national-regulator data: 74–89% of retail CFD accounts lose money, with average losses of €1,600–€29,000 per client.
  - It made providers publish their own share of losing accounts.
  - "Lost money" means realised plus unrealised net P&L over a 12-month window is negative.
  - — [ESMA press release, 2018](https://www.esma.europa.eu/node/84933); [ESMA notice esma35-43-1135](https://www.esma.europa.eu/sites/default/files/library/esma35-43-1135_notice_of_pi_decisions_on_cfds_and_binary_options.pdf)
  - Current eToro disclosures quoted by third parties (2026) are around 50–55% of retail CFD accounts losing money, varying by entity and period. — [BrokerChooser eToro CFD risk warning](https://brokerchooser.com/nl/broker-reviews/etoro-review/cfd-risk-warning); [investingintheweb eToro review](https://investingintheweb.com/reviews/etoro-review) (snippets; check the live disclaimer of the relevant entity)

### Inferences
- **Who earns.** The EA seller earns from licence sales and rentals. MQL5 keeps 20% of signal subscriptions. Brokers earn spreads and commissions on every trade, including the heavy turnover of grid EAs, and IBs/affiliates get rebates.
  - None of these parties needs the EA to be profitable for the customer.
  - The "verified" badge creates trust without testing risk.
- **Why a high win rate goes with eventual blow-up.** A martingale or grid EA turns many small wins into a rare, total loss. A verified track record of 3–12 months can look excellent right up to the account's "single day" of ruin.
- **Selection bias.** A vendor can run many accounts in parallel (real, small-cent, or demo labelled real) and promote only the survivor. Verification does not stop this, because each account is "real" taken alone.

### Gaps
- I found no independent dataset or study giving the share of MQL5 signals or Market EAs that are profitable or still alive after 1, 2 or 3 years. MQL5 and Myfxbook do not publish aggregate survival statistics.
- "Account renting" (EA sellers renting or buying aged, good-looking accounts) is widely discussed in forums, but I found no reliable source documenting it. Treat it as unsourced.
- I did not read the MQL5 Market seller rules on what backtests and descriptions sellers may claim.

## 2. Crypto bots (grid, DCA, arbitrage): 3Commas, Pionex, Cryptohopper, Bitsgap

### Takeaway
Grid and DCA bots sell volatility. They harvest small profits while price oscillates in a range and accumulate a losing inventory when price trends, especially downward. Without a view on trend direction their expected value is around zero before fees. The biggest documented user losses came from security failures, not strategy: the 3Commas API-key leak of 2022, with $27.3M in verified losses. I found no independent study of aggregate user outcomes on these platforms.

### Cited Findings
- **Mechanics, in the vendor's own words.** Bybit's documentation says spot grid trading is "most suitable for ranging or volatile markets" and that sustained one-sided markets limit it. It also warns that positive "Grid Profit" does not guarantee overall profitability. In its example, grid profit is positive but the fall in the base asset's value makes total P&L negative. — [Bybit Learn: Spot Grid Bot in different market conditions](https://www.bybit.com/en/learn/bybit-trading-bot/spot-grid-bot-market-conditions)
- **Academic preprint.** "Dynamic Grid Trading Strategy: From Zero Expectation to Market Outperformance" (arXiv 2506.11921, 2025) concludes that without insight into market trends, the expected value of grid trading is effectively zero. I saw only the conclusion and could not review the method. — [arXiv 2506.11921](https://arxiv.org/pdf/2506.11921)
- **Contrary student project.** A Stevens FE800 project with Quantm Capital claims a grid strategy outperformed over long periods. The methodology shown is thin, so this is weak evidence. — [Stevens FSC](https://fsc.stevens.edu/cryptocurrency-market-making-improving-grid-trading-strategies-in-bitcoin/)
- **Practitioner anecdote.** A 6-month BTC grid bot on Gate.io made small gains in ranging months and gave most of them back in trending stretches. — [DEV Community](https://dev.to/joe_hans_6c082d6c1caf189f/i-ran-a-gateio-btc-grid-bot-for-6-months-real-returns-and-3-fatal-mistakes-2i1p) (anecdotal)
- **3Commas incident, October 2022 (FTX).**
  - Unauthorized DMG token trades were made on FTX through 3Commas-linked API keys, and 3Commas and FTX suspended the affected keys.
  - 3Commas blamed phishing sites and said its own database was not breached.
  - — [Cointelegraph](https://cointelegraph.com/news/3commas-issues-security-alert-as-ftx-deletes-api-keys-following-hack); [The Block: FTX API keys connected to 3Commas confirmed exploited](https://www.theblock.co/post/179237/ftx-api-keys-3commas-exploited)
- **3Commas incident, December 2022 (the leak).**
  - On 28 Dec 2022 an anonymous Twitter user published a file of 3Commas API keys (about 100,000 according to reports).
  - CEO Yuriy Sorokin confirmed: "We saw the hacker's message and can confirm that the data in the files is true." 3Commas asked Binance, KuCoin and others to revoke the keys.
  - Earlier, on 11 Dec, Sorokin had called the leak allegations fabricated. He later admitted phishing was only "in some part a contributory factor".
  - — [Cointelegraph, 28 Dec 2022](https://cointelegraph.com/news/3commas-ceo-confirms-api-key-leak-following-warning-from-cz); [Blockworks](https://blockworks.co/news/crypto-trading-bot-platform-3commas-rocked-by-critical-api-leak)
  - The FBI reportedly probed the matter, per CoinDesk reporting relayed by Bitdefender. — [Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/the-fbi-is-reportedly-probing-3commas-after-api-keys-leaked-on-twitter)
- **Size of the 3Commas losses.**
  - HAPI's analysis, published 19 Jan 2023 with data to 10 Jan 2023, found $27,285,845 in verified losses across 86 victims in 32 countries:
    - Binance: 47 users, about $23.5M
    - KuCoin: 28 users, about $2.1M
    - Coinbase Pro: 10 users, about $1.5M
  - It also criticized the exchanges for slow responses. — [ForkLog/HAPI analysis](https://forklog.com/en/news/api-key-leaks-and-exchange-inaction-a-hapi-analysis-of-the-3commas-incident)
  - Note: a search summary cited a lower figure of about $18.3M, likely an earlier tally. Use the $27.3M figure from the article itself.
  - Binance declined to reimburse at least one user, and CZ called the loss "unverifiable". — [Cointelegraph](https://cointelegraph.com/news/3commas-ceo-confirms-api-key-leak-following-warning-from-cz)

### Inferences
- **How the platforms earn.** Bot platforms earn monthly subscriptions (3Commas, Cryptohopper, Bitsgap) or trading fees (Pionex as an exchange). Exchanges earn from bot turnover.
  - None of these revenues depends on users' net returns.
  - A grid's "grid profit" figure is a marketing metric that leaves out unrealized inventory losses.
- **Security risk of bot services.** API-key bots add counterparty and security risk. Keys with trade permission can be used for pump-and-dump trades in illiquid coins with the victim's funds, even without withdrawal rights. That is exactly what happened with 3Commas.
- **Arbitrage bots for retail.** Retail "arbitrage" is mostly erased by fees and latency, and it is the claim most often used in frauds (see the next section).

### Gaps
- I found no independent study or platform disclosure of the share of 3Commas, Pionex, Cryptohopper or Bitsgap users who are net profitable.
- I did not fetch Pionex or 3Commas marketing pages to quote their specific claims (for example "earn while you sleep" or advertised APYs).

## 3. "AI trading bots" promoted on social media, YouTube, TikTok and Telegram

### Takeaway
Regulators (CFTC, SEC, FINRA, NASAA) treat "AI bot with high or guaranteed returns" as a fraud red flag. The largest documented case, Mirror Trading International, took about 29,421 BTC from more than 23,000 US individuals plus many more abroad, and the "bot" did not exist.

### Cited Findings
- **CFTC advisory, 25 Jan 2024.** The advisory, titled "AI Won't Turn Trading Bots into Money Machines", says:
  - Scammers claim AI-powered bots, trade-signal algorithms and crypto-arbitrage algorithms can generate huge returns.
  - Claims of high or guaranteed returns are red flags.
  - "AI technology can't predict the future or sudden market changes."
  - Investors should beware of promotion by social media influencers and strangers met online.
  - — [CFTC Customer Advisory](https://www.cftc.gov/LearnandProtect/AdvisoriesAndArticles/AITradingBots.html); [CFTC release 8854-24](https://www.cftc.gov/PressRoom/PressReleases/8854-24)
- **SEC Investor.gov alert.** Unregistered platforms advertise things like "Our proprietary AI trading system can't lose!", and investors should be wary even of registered firms claiming AI guarantees returns. — [Investor.gov: Artificial Intelligence and Investment Fraud](https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-alerts/artificial-intelligence-ai-and-investment-fraud-investor-alert)
- **Joint 2024 alert.** SEC, NASAA and FINRA jointly warned about AI-hype investment fraud. — [FINRA: AI and Investment Fraud](https://www.finra.org/investors/insights/artificial-intelligence-and-investment-fraud)
- **Mirror Trading International (MTI), South Africa.**
  - MTI promoted "trading intelligence software" with BTC as the base currency.
  - The CFTC found that trading did not use any proprietary bot or software.
  - It collected about 29,421 BTC, including from about 23,000 US individuals.
  - Sept 2023: a consent order made MTI liable for more than $1.7B in restitution. April 2023: a default judgment against CEO Cornelius Steynberg ordered about $1.7B restitution plus an equal penalty, about $3.4B in total, the largest civil penalty in any CFTC case.
  - — [CFTC release 8772-23](https://www.cftc.gov/PressRoom/PressReleases/8772-23); [CFTC release 8696-23](https://www.cftc.gov/PressRoom/PressReleases/8696-23)
- **2025 case.** US regulators alleged that two fake platforms used "AI bots", forged SEC credentials and WhatsApp groups to take at least $15.3M, that the bots did not exist, and that deposits were never traded. One advertised bot claimed $17,500/day. — [IBTimes UK](https://www.ibtimes.co.uk/fake-sec-credentials-ai-trading-bots-investment-scam-1823921) (press; check the primary SEC complaint)
- **CFTC on generative AI, 19 Mar 2025.** A follow-up advisory says generative AI makes it easier for fraudsters to create convincing scams, such as fake videos, profiles and websites. — [CFTC release 9056-25](https://cftc.gov/node/254726) (snippet)

### Inferences
- **The typical economic model** of a social-media "AI bot" is one of four, none of which needs any trading edge:
  - a Ponzi or deposit fraud, where the money is never traded (MTI, the 2025 case);
  - a subscription or course sale;
  - affiliate/IB commissions from an offshore broker where the "bot" generates volume;
  - a pump-and-dump or "withdrawal fee" scam.
- **Compounding check.** Claims like "1–3% per day" compound to impossible annual figures. 1%/day over 250 trading days is about 12x a year. No regulated quant fund publishes anything close.

### Gaps
- I found no TikTok-specific regulator study or dataset. For an EU/Romanian angle, ASF, ESMA or FCA finfluencer warnings were not checked in this pass.
- I found no systematic measurement of the claims made (for example the distribution of advertised daily %).

## 4. Copy trading and signal services (eToro CopyTrader, ZuluTrade, MQL5 Signals, Telegram groups)

### Takeaway
Peer-reviewed evidence on social trading platforms is negative or neutral for followers:
- Copying the top cumulative-return traders loses money.
- No strategy earns a positive risk-adjusted (4-factor) abnormal return after costs.
- Follower counts do not predict returns.
- Platforms steer attention by popularity rather than performance.
- In a lab experiment, copy trading increased excessive risk-taking.

### Cited Findings
- **Dorfleitner et al. (2018), "To follow or not to follow".** Published in *Quarterly Review of Economics and Finance* 70:160–171. — [IDEAS/RePEc](https://ideas.repec.org/a/eee/quaeco/v70y2018icp160-171.html)
  - Investing in the signal providers with the highest accumulated returns "leads to high losses".
  - Sharpe-based selection improves results, and only risk-aware strategies earn positive raw returns.
  - No strategy earns a positive Carhart four-factor abnormal return after transaction costs.
  - High trading activity is negatively associated with providers' weekly returns.
  - There is no wisdom-of-the-crowd effect: the number of followers and the capital invested are not positively related to returns.
- **Oehler, Horn & Wendt (2016), "Benefits from social trading?".** Published in *International Review of Financial Analysis* 46:202–210. On 1,084 wikifolio certificates issued 2012–13, "wikifolios do not outperform the market" on average. The top performers earned significant short-term excess returns. — [IDEAS/RePEc](https://ideas.repec.org/a/eee/finana/v46y2016icp202-210.html)
- **Apesteguia, Oechssler & Weidenholzer (2020), "Copy Trading".** Published in *Management Science* 66(12):5608–5622. In a lab asset market, seeing others' success raises risk-taking, and being able to copy raises it further. The authors conclude copy trading encourages excessive risk-taking, because successful traders often took more risk rather than having skill. — [EconPapers](https://econpapers.repec.org/RePEc:inm:ormnsc:v:66:y:12:i:2020:p:5608-5622)
- **Joseph, Riedl, Pentland & Moro (2025), "When Influence Misleads".** arXiv 2507.01817, a preprint not yet peer-reviewed, using a large social trading platform's trade data:
  - Users choose whom to copy mainly by popularity, which correlates poorly with performance, and this leads to "widespread underperformance".
  - Users who switch whom they copy more often outperform static followers.
  - — [arXiv abstract](https://arxiv.org/abs/2507.01817)
- **Oehler & Schneider (2023), *Review of Managerial Science*.** Signal providers who trade lottery-like stocks expose followers to a lottery-like return structure, which the authors describe as triggering gambling. — cited via search summary; primary page not opened
- **Small or weak studies (directional only):**
  - A Tallinn University of Technology bachelor thesis on 28 hand-picked eToro CopyPortfolios (Jan 2017–Jan 2020) found mixed alphas: 21 positive, 7 negative. Small sample, selection bias. — [TalTech](https://digikogu.taltech.ee/en/Download/9c402020-d23e-447e-bcba-e41823baa02d)
  - A Traders Union survey found 24% of respondents who copied for at least 6 months were "consistently profitable" and 41% stopped because of losses. Self-reported, by a broker-review site. — [Traders Union](https://tradersunion.com/interesting-articles/copy-trading-smart-investing-or-hidden-risk-tu-research/)
- **Base rate on a copy-trading broker.** eToro's mandatory EU/UK disclosures (2026) say about 50–55% of retail CFD accounts lose money with the provider. — see the BrokerChooser and investingintheweb links in section 1
  - ASIC (Australia) sued eToro, alleging most consumers in a CFD product lost money. — [Blockworks](https://blockworks.com/news/australian-regulator-sues-etoro) (snippet)

### Inferences
- **Who earns.** The platform earns spreads, fees and overnight financing on copier volume. Signal providers earn from payment schemes (eToro Popular Investor payments, MQL5 subscriptions minus a 20% cut, ZuluTrade per-volume pay) that reward followers and assets rather than followers' net profit.
  - This encourages risky, high-variance strategies that top short-window rankings.
  - It is consistent with the Apesteguia et al. and Dorfleitner et al. findings.
- **Telegram signal groups** are unregulated. Their usual business is subscriptions or broker-affiliate links (IB rebates per lot), so their revenue rises with follower trading volume, not follower profit.

### Gaps
- I found no rigorous peer-reviewed study specifically on ZuluTrade, MQL5 Signals or Telegram groups, or on multi-year persistence of eToro Popular Investors' rankings. The underlying Pelster or Doering papers were not retrieved.
- No platform publishes aggregate copier net P&L.

## 5. Algorithmic strategy marketplaces: Quantopian, QuantConnect Alpha Streams, Collective2

### Takeaway
The two best-known attempts to "crowdsource alpha" from retail quants both shut down after out-of-sample results disappointed:
- Quantopian returned investors' money in Feb 2020 and closed in Nov 2020.
- QuantConnect retired Alpha Streams v1 around 2022, citing overfitting and alphas that underperformed the S&P 500.

Quantopian's own large-sample study showed that backtest metrics barely predict live performance.

### Cited Findings
- **Wiecki, Campbell, Lent & Stauth (Quantopian, 2016), "All that glitters is not gold".**
  - Of 7,152 user algorithms, 888 with at least 6 months of out-of-sample (OOS) live/paper history were analyzed.
  - In-sample Sharpe explained only about 1–2% of OOS Sharpe variance (R² ≈ 0.01–0.02).
  - The more backtests a user ran, the bigger the gap between in-sample and OOS performance, which the authors read as evidence of overfitting.
  - Nonlinear machine-learning models on many features reached R² ≈ 0.17.
  - A portfolio built on ML predictions beat one built from the highest-backtest-Sharpe algorithms.
  - — [Quantpedia summary](https://quantpedia.com/quantopians-academic-paper-about-in-vs-out-of-sample-performance-of-trading-alg/); [CXO Advisory summary](https://www.cxoadvisory.com/big-ideas/in-sample-vs-out-of-sample-performance-of-888-trading-strategies); [PDF copy](https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf)
  - CXO dates the OOS window around mid-2015 to early 2016. Verify against the paper (the SSRN version exists).
- **Quantopian history and closure.**
  - Founded 2011.
  - Members grew from about 85,000 in July 2016 to more than 210,000 in August 2018.
  - In July 2016 Steve Cohen's Point72 committed up to $250M to Quantopian algorithms and invested in the company.
  - Single algorithms received allocations of up to $50M.
  - Feb 2020: it announced it was returning investors' money because of "underperformance of its investment strategies" (Boston Business Journal).
  - Oct 2020: CEO John Fawcett announced the community platform would wind down, calling crowd-sourced alpha "a moonshot". The platform went offline on 14 Nov 2020, and the team joined Robinhood.
  - — [Wikipedia: Quantopian (citing WSJ 2016, Bloomberg 2018, BBJ 2020, eFinancialCareers 2020)](https://en.wikipedia.org/wiki/Quantopian); [Bloomberg, 16 Dec 2020: "A Crowdsourced Quant Fund Fizzles in Era of Democratized Trading"](https://prod.cm.bloomberg.com/news/articles/2020-12-16/quant-trading-platform-quantopian-closes-down) (paywalled, not read); [eFinancialCareers Nov 2020](https://www.efinancialcareers.com/news/2020/11/quantopian-shutdown)
- **QuantConnect Alpha Streams.** The marketplace licensed community "alphas" to funds. QuantConnect's announcement "Alpha Streams Refactoring 2.0" (around spring 2022; a chart in it is dated 30 Mar 2022) stopped v1 and gave these reasons:
  - "The ultimate result of the overfitting is generally poor performance out-of-sample."
  - The top 5% of alphas, after removing illiquid ones and crypto outliers, "underperformed the S&P500".
  - Adding uncorrelated alphas to a market portfolio was "not additive".
  - Sales and renewals were disabled and wallet balances paid out.
  - — [QuantConnect forum 13441](https://www.quantconnect.com/forum/discussion/13441/alpha-streams-refactoring-2-0/)
  - A QuantConnect blog note says Alpha Streams "ceased February 2022". — [QuantConnect blog](https://www.quantconnect.com/blog/?p=1947) (snippet)
  - Whether a v2 ever launched is unconfirmed.
- **Collective2 (old data, 2009).** CXO Advisory studied 193 stock systems with a mean age of 11 months and median of 6 months, as of 29 Jul 2009:
  - Systems typically did not beat the S&P 500.
  - There was a positive survivorship bias, because weak young systems leave.
  - With many strategies listed, picking winners after the fact involves data snooping.
  - — [CXO Advisory](https://www.cxoadvisory.com/?p=4128) (dated 2009; small sample)

### Inferences
- **These are the best-documented cases.** Even with professional infrastructure, realistic simulators, large money behind them (Point72) and thousands of contributors, crowd-sourced strategies selected by backtest did not deliver. A retail buyer of a single backtested EA or bot faces the same overfitting problem without those filters.
- **How the marketplaces earn.** They earn from subscriptions and data/compute fees (QuantConnect) or subscription cuts (Collective2), whether or not strategies work.

### Gaps
- I found no recent (2024–2026) independent study of Collective2 strategy survival. The leaderboard snapshots give no aggregate numbers.
- Quantopian fund's exact returns, AUM and the Point72 allocation outcome were not found in public sources I could access (the Bloomberg piece is paywalled).

## 6. Real quant funds: Renaissance, Two Sigma, D.E. Shaw; capacity and public results

### Takeaway
The best record, Renaissance's Medallion, has been closed to outsiders since the 1990s/2005. It is deliberately capped in size and charges 5% + 44%. Renaissance's funds open to outsiders (RIEF, RIDA) lost about 20–34% in 2020, the same year Medallion made +76%. The quant industry as a whole had severe drawdowns in the 2007 "quant quake" and the 2018–2020 "quant winter". Real quant results are good but nowhere near bot advertising, and the strategies with real edge are not for sale to retail.

### Cited Findings
- **Medallion closure, fees and size cap.**
  - From 2006 only employees, ex-employees and families can invest. Sources say outside money stopped in 1993 and the last outsiders were bought out in 2005 (Morningstar says 2006).
  - The CFO said the move was to contain the fund's size and keep returns high. AUM was about $5.4B at the time.
  - Fees were raised from 5% + 20% to 5% + 44%.
  - — [Institutional Investor: "Medallion to become a close-knit fund"](https://www.institutionalinvestor.com/article/2btfqaay8z86stkqx8jy8/innovation/medallion-to-become-a-close-knit-fund); [Bloomberg: How Medallion became finance's blackest box](https://www.bloombergquint.com/markets/how-renaissance-s-medallion-fund-became-finance-s-blackest-box); [Morningstar: Medallion Fund Is Like No Other](https://www.morningstar.com/columns/rekenthaler-report/medallion-fund-is-like-no-other)
- **2020: Medallion vs the public funds.** — [Institutional Investor, 13 Jan 2021](https://www.institutionalinvestor.com/article/2bswms7wco7as686o8ikg/portfolio/renaissances-medallion-fund-surged-76-in-2020-but-funds-open-to-outsiders-tanked)
  - Medallion made +76% (per an investor).
  - RIEF fell -22.62% and RIDA -33.58% through 25 Dec 2020 (HSBC data). For RIDA this was the worst year since its Feb 2012 launch.
  - Reasons given:
    - RIEF holds positions 6–12 months and uses factor risk models.
    - Medallion has a far shorter holding period and more leverage, and adapts faster.
    - Covid broke historical patterns.
  - Bloomberg reported RIEF -19% for 2020 from investor letters, a further -9.5% in January 2021, and at least $5B in redemptions since 1 Dec. — [BNN Bloomberg: Renaissance clients pull out](https://www.bnnbloomberg.ca/renaissance-clients-pull-out-after-firm-s-rotten-run-of-results-1.1560482); [Bloomberg via BQ: Simons makes billions while Renaissance investors fume](https://www.bloombergquint.com/amp/markets/simons-makes-billions-while-renaissance-investors-fume-at-losses)
  - Sources differ slightly: RIEF -19% to -22.6%, RIDA -31% to -33.6%.
- **2007 quant quake.**
  - In the week of 6 Aug 2007, many quantitative long/short equity funds had "unprecedented losses".
  - Khandani & Lo's explanation: a rapid unwinding of large, crowded market-neutral portfolios, possibly forced by a margin call or risk cut at a multi-strategy fund, triggered losses that forced others to deleverage.
  - Later evidence: the unwind ran from July to the end of 2007, and market-makers withdrew from 8 Aug.
  - — [Khandani & Lo, MIT working paper](https://web.mit.edu/Alo/www/Papers/august07.html); [NBER w14465](https://www.nber.org/papers/w14465)
  - Published in the *Journal of Financial Markets*, 2011.
- **2018–2020 "quant winter".**
  - The AQR Equity Market Neutral Fund fell 12% in 2018, its worst year since inception, and its assets fell about 50% to $1.1B.
  - 2018 was the worst year since at least 2000 for value portfolios.
  - One factor fund that was a $16B "powerhouse" in July 2018 shrank 92% from its peak.
  - Cliff Asness (AQR) called 2020's value rebound reversal a "gut punch". AQR says 2018–2019 losses were mainly the value factor, with other factors failing to offset them.
  - — [Bloomberg 2018: equity quants reel from worst run in 8 years](https://www.bloomberg.com/news/articles/2018-07-11/equity-quants-reel-from-worst-run-in-8-years-as-aqr-takes-hit); [Bloomberg via BQ: Quant fund shrinks 92% from 2018 peak](https://www.bloombergquint.com/markets/quant-fund-shrinks-92-from-2018-peak-in-factor-investing-crisis); [AQR: A Gut Punch (Dec 2020)](https://aqr.com/Research-Archive/Perspectives/A-Gut-Punch); [Bloomberg 23 Dec 2020](https://www.bloomberg.com/news/articles/2020-12-23/asness-says-longed-for-value-rebound-is-a-gut-punch-for-quants)
  - Several pages are paywalled. Figures come from different funds and dates.

### Inferences
- **Capacity.** Strategies with real, high-Sharpe short-term edge have limited capacity. Their owners keep them closed (Medallion) or charge institutional fees, so there is no economic reason to sell them to retail for $99–$999.
  - A vendor selling a "profitable robot" earns more from selling it than from trading it, which is a strong signal.
- **Even real quant funds go through bad stretches.** Professionally run quant funds can lose 20–35% in a year (RIDA 2020) or shrink 90% (2018–20). A retail bot advertising smooth daily gains with no drawdowns is inconsistent with what real systematic funds deliver.

### Gaps
- I found no Two Sigma or D.E. Shaw fund-level public return data in this pass. Their flagship funds report privately, and press figures (Bloomberg/Reuters annual hedge-fund tallies) were not retrieved.
- I found no source for a specific Medallion capacity number such as "$10B". Only the about $5.4B AUM at closure and the size-containment rationale are sourced.
- There are no 2024–2026 updates on RIEF/RIDA performance or status.
