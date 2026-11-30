# Academic and statistical evidence: why profitable retail trading robots/strategies are rare

Notes compiled 30 Nov 2026. Notes in English; final report to be written in Romanian. Study dates are flagged on each item. Several primary PDFs could not be machine-read in this session (no PDF text extractor was available), so some figures come from abstracts, publisher pages or reputable secondary summaries. These are marked "(secondary)" or "(unverified)".

## (a) Backtest overfitting and publication decay

### Takeaway
Testing many strategy variants on the same history mechanically produces impressive backtests that do not persist. In 888 real Quantopian algorithms, backtest Sharpe explained less than 2.5% of out-of-sample Sharpe, and more backtesting meant a bigger gap. Published academic anomalies lose roughly half their return after publication. Jensen, Kelly & Pedersen (2023) counter that most established *factors* (not arbitrary backtests) do replicate, but with smaller premia than in the original papers.

### Cited Findings
**Bailey, Borwein, López de Prado & Zhu, "Pseudo-Mathematics and Financial Charlatanism" (Notices of the AMS, May 2014, p. 458)**
- Abstract: "We prove that high simulated performance is easily achievable after backtesting a relatively small number of alternative strategy configurations, a practice we denote 'backtest overfitting'. The higher the number of configurations tried, the greater is the probability that the backtest is overfit." — [WMU ScholarWorks record](https://scholarworks.wmich.edu/math_pubs/40/)
- Analysts and academics rarely report how many configurations they tried, so "investors cannot evaluate the degree of overfitting in most investment proposals". — [WMU ScholarWorks](https://scholarworks.wmich.edu/math_pubs/40/)
- "Under memory effects, backtest overfitting leads to negative expected returns out-of-sample, rather than zero performance. This may be one of several reasons why so many quantitative funds appear to fail." — [WMU ScholarWorks](https://scholarworks.wmich.edu/math_pubs/40/)
- The paper introduces the Minimum Backtest Length (MinBTL): the backtest length needed grows with the number of trials N, through the expected maximum Sharpe ratio across N trials. — [search summary of paper; PDF at carmamaths.org](https://carmamaths.org/jon/backtest.pdf)
- A companion paper, "The Probability of Backtest Overfitting" (Bailey, Borwein, López de Prado, Zhu; J. Computational Finance, 2017), proposes the CSCV method for estimating PBO. Its follow-up, the "Deflated Sharpe Ratio", adjusts for multiple testing. — [Bailey slides, CDAR Berkeley 2017](https://cdar.berkeley.edu/sites/default/files/dhb-risk-2017.pdf)

**Wiecki, Campbell, Lent & Stauth (Quantopian), "All that Glitters Is Not Gold" (SSRN 2745220, 2016)**
- Dataset: 888 algorithmic strategies developed and backtested on Quantopian, with backtests in 2010–2015 and at least 6 months of real out-of-sample (OOS) performance. — [Quantopian forum archive](https://quantopian-archive.netlify.app/forum/threads/q-paper-all-that-glitters-is-not-gold-comparing-backtest-and-out-of-sample-performance-on-a-large-cohort-of-trading-algorithms); [Quantpedia summary](https://quantpedia.com/quantopians-academic-paper-about-in-vs-out-of-sample-performance-of-trading-alg/)
- Commonly reported backtest metrics such as the Sharpe ratio "offer little value" for predicting OOS performance: R² < 0.025. — [Quantopian archive](https://quantopian-archive.netlify.app/forum/threads/q-paper-all-that-glitters-is-not-gold-comparing-backtest-and-out-of-sample-performance-on-a-large-cohort-of-trading-algorithms)
- CXO Advisory's summary: in-sample metrics explain only about 1–2% of OOS behaviour (R² 0.01–0.02), and all IS–OOS correlations are weak. The tests used minute-level prices with estimated trading frictions. — [CXO Advisory (secondary)](https://www.cxoadvisory.com/?p=28573)
- The more backtests an author ran, the larger the gap between backtest and OOS performance. The authors read this as direct evidence of overfitting. — [Quantopian archive](https://quantopian-archive.netlify.app/forum/threads/q-paper-all-that-glitters-is-not-gold-comparing-backtest-and-out-of-sample-performance-on-a-large-cohort-of-trading-algorithms)
- Volatility, maximum drawdown and hedging had some predictive value. A non-linear ML classifier reached R² = 0.17 on hold-out data. A portfolio built on the ML predictions beat one built from the highest-backtest-Sharpe algorithms. — [Quantopian archive](https://quantopian-archive.netlify.app/forum/threads/q-paper-all-that-glitters-is-not-gold-comparing-backtest-and-out-of-sample-performance-on-a-large-cohort-of-trading-algorithms)

**Harvey, Liu & Zhu, "...and the Cross-Section of Expected Returns" (Review of Financial Studies 29(1): 5–68, 2016; NBER WP 20592, 2014)**
- Given extensive data mining, a newly discovered factor "needs to clear a much higher hurdle, with a t-ratio greater than 3.0", not the usual 2.0. — [NBER w20592](https://nber.org/papers/w20592); [SSRN](https://papers.ssrn.com/abstract=2513152)
- The authors conclude that "most claimed research findings in financial economics are likely false". — [NBER w20592](https://nber.org/papers/w20592)
- Number of factors catalogued: commonly cited as 316 (secondary). One citing paper says 314. — [IDEAS/RePEc record](https://ideas.repec.org/a/oup/rfinst/v29y2016i1p5-68..html)
- The 3.0 threshold is described as a lower bound, because unpublished failed tests are not observed. — (secondary, via search summary of [NBER PDF](https://www.nber.org/papers/w20592.pdf))

**McLean & Pontiff, "Does Academic Research Destroy Stock Return Predictability?" (Journal of Finance 71(1): 5–32, Feb 2016)**
- 97 predictors from 79 academic studies, tested as long-short extreme-quintile portfolios. — [Gwern mirror of JF article](https://Www.Gwern.net/doc/economics/2016-mclean.pdf); [CFA Institute digest](https://rpc.cfainstitute.org/research/cfa-digest/2016/06/does-academic-research-destroy-stock-return-predictability-digest-summary)
- Average monthly long-short return: 0.582% in the original sample, 0.402% out-of-sample but before publication, and 0.264% after publication. By simple ratio that is about 31% and 55% lower. — [Gwern mirror](https://Www.Gwern.net/doc/economics/2016-mclean.pdf)
- The widely quoted abstract figures are "26% lower out-of-sample and 58% lower post-publication", from the paper's regression estimates. These could not be read directly from the abstract in this session (unverified, but widely cited). The paper's lower-bound estimate of the pure publication effect (investors learning from papers) is about 32%. — [IVEY copy](https://ivey.uwo.ca/media/3775549/pontiff.pdf); [BC news summary](https://bc.edu/bc-web/schools/carroll-school/news/2017/pontiff-paper.html)
- Interpretation: the decline after publication, beyond the out-of-sample decline, is consistent with investors learning about mispricing from academic work and trading it away. — [BC summary](https://bc.edu/bc-web/schools/carroll-school/news/2017/pontiff-paper.html)

**Counterpoint: Jensen, Kelly & Pedersen, "Is There a Replication Crisis in Finance?" (Journal of Finance 78(5), 2023; NBER WP 28432, 2021; DOI 10.1111/jofi.13249)**
- Abstract: "The majority of asset pricing factors: (1) can be replicated, (2) can be clustered into 13 themes, the majority of which are significant parts of the tangency portfolio, (3) work out-of-sample in a new large data set covering 93 countries, and (4) have evidence that is strengthened (not weakened) by the large number of observed factors." — [NBER w28432](https://www.nber.org/papers/w28432)
- Data: 153 factors across 93 countries. Data and code are public at jkpfactors.com. — [Alpha Architect (secondary)](https://alphaarchitect.com/is-there-a-replication-crisis-in-finance/)
- Replication rates: about 82.4% in the authors' Bayesian framework, against roughly 56% for a simpler frequentist baseline. They contrast this with the ~35% replication rate in Hou, Xue & Zhang (RFS 2020), which they attribute mainly to methodology. Sources differ on whether 82.4% is a US or a global figure, so check before quoting. — [Alpha Architect (secondary)](https://alphaarchitect.com/is-there-a-replication-crisis-in-finance/); [NBER PDF](https://nber.org/system/files/working_papers/w28432/w28432.pdf)
- Note for balance: JKP also shrink factor alphas toward zero. "Replicates" means the sign and significance survive, not that the original premium size survives. This is consistent with McLean & Pontiff's post-publication decay. (Inference: see below.)

### Inferences
- Backtest overfitting is not marginal; it is the default outcome of a search process. A retail robot vendor showing one great backtest, without saying how many variants were tried, gives essentially no information (Bailey et al.; Wiecki et al.: R² < 0.025).
- The two literatures are reconcilable. Broad, economically motivated factors (value, momentum, quality, low risk) mostly replicate with smaller magnitudes. Narrow, data-mined, short-horizon rules sold as "robots" fall in the zone where Harvey–Liu–Zhu's t > 3 hurdle and Bailey's MinBTL bite hardest.
- Publication decay of roughly a third to a half means even genuine published edges shrink once known. A rule copied from the internet is post-publication by construction.

### Gaps
- The exact "45 configurations with 5 years of daily data give an in-sample Sharpe ≈ 1 when the true Sharpe is 0" example from Bailey et al. (2014) could not be verified from the PDF in this session. It is widely attributed to the paper; treat it as unverified.
- The exact PBO numbers from "The Probability of Backtest Overfitting" (J. Computational Finance, 2017) were not retrieved.
- Hou, Xue & Zhang (2020), "Replicating Anomalies" (RFS): the commonly cited figures (452 anomalies; 65% fail at t ≥ 1.96, rising to 82% at t ≥ 3) are from memory and were not verified here.

## (b) Real outcomes of retail traders (day traders, CFD/forex, options)

### Takeaway
Across countries, decades and data sources (regulators, exchange-level complete records), the large majority of active retail traders lose money. CFD/forex losers are 74–89% (ESMA 2018) and 89% (AMF France 2009–2012). Fewer than 1% of Taiwanese day traders are predictably profitable. In Brazil, 97% of persistent day traders lost money and only 1.1% earned more than the minimum wage.

### Cited Findings
**ESMA product intervention, CFDs and binary options (press release 27 Mar 2018; measures effective 2 Jul 2018 for binary options and 1 Aug 2018 for CFDs)**
- National regulators' analyses of CFD trading across EU jurisdictions show that "74-89% of retail accounts typically lose money on their investments, with average losses per client ranging from €1,600 to €29,000." — [ESMA press release, 27 Mar 2018](https://www.esma.europa.eu/node/84933)
- The measures were leverage caps, margin close-out per account, negative balance protection, a ban on incentives, and a standardised risk warning stating the percentage of the provider's retail CFD accounts that lose money. — [ESMA final measures](https://www.esma.europa.eu/es/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options); [ESMA Decision (EU) 2018/796, EUR-Lex](https://eur-lex.europa.eu/eli/dec/2018/796/oj/eng); [ESMA renewal notice](https://www.esma.europa.eu/es/node/86076)
- ESMA's temporary measures were later made permanent at national level by NCAs, e.g. France's AMF. — [AMF statement on ESMA restrictions](https://www.amf-france.org/sites/institutionnel/files/pdf/57048/fr/CFD_et_options_binaires__l%27AMF_rappelle_aux_epargnants_que_les_mesures_de_restriction_decidees_par_l%27ESMA_visent_a_les_proteger.pdf?1765566863)

**AMF France study of retail forex/CFD clients (published Oct 2014; data 2009–2012, four years)**
- 14,799 active retail clients of authorised providers: 89% lost money, with an average loss of €10,887 per client (about €10,900) and a median loss of €1,843. — [Que Choisir](https://www.quechoisir.org/actualite-trading-en-ligne-neuf-particuliers-sur-dix-perdent-de-l-argent-n4671/); [Finance Magnates](https://www.financemagnates.com/forex/analysis/amf-publishes-four-year-fx-study-89-of-investors-experiencing-losses/); [AMF Observatoire de l'épargne letter no. 10, Oct 2014](https://www.amf-france.org/sites/institutionnel/files/contenu_simple/lettre_ou_cahier/lettre_observatoire/La%20lettre%20de%20l%27Observatoire%20de%20l%27epargne%20de%20l%27AMF%20-%20ndeg%2010%20-%20Octobre%202014.pdf)
- Aggregate net loss was about €161m. An alternative breakdown: about €175m of losses for 13,224 losing clients, while 1,575 winners gained €13.8m in total. — [LeapRate](https://leaprate.com/news/french-fx-and-cfd-traders-lost-more-than-eur-161m-during-2009-2013); [Que Choisir](https://www.quechoisir.org/actualite-trading-en-ligne-neuf-particuliers-sur-dix-perdent-de-l-argent-n4671/)
- The more transactions a client made, the larger the loss. — [Finance Magnates](https://www.financemagnates.com/forex/analysis/amf-publishes-four-year-fx-study-89-of-investors-experiencing-losses/)
- Sources disagree on the period (2009–2012 per the AMF, 2009–2013 in some press). Use 2009–2012 per the AMF letter.

**Barber, Lee, Liu & Odean, "The Cross-Section of Speculator Skill: Evidence from Day Trading" (Journal of Financial Markets 18: 1–24, 2014)**
- Complete transaction data for Taiwanese day traders, 1992–2006. — [eScholarship PDF](https://www.escholarship.org/content/qt7k75v0qx/qt7k75v0qx.pdf?t=ohrd1z); [RePEc](https://econpapers.repec.org/RePEc:eee:finmar:v:18:y:2014:i:c:p:1-24)
- "Less than 1% of the day trader population is able to predictably and reliably earn positive abnormal returns net of fees." Only the roughly 4,000 most profitable day traders of the prior year (less than 1% of all day traders) go on to earn reliably positive returns. An earlier working-paper draft says about 1,000 per year. — [eScholarship](https://www.escholarship.org/content/qt7k75v0qx/qt7k75v0qx.pdf?t=ohrd1z); [Berkeley WP](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf)
- Related paper by the same group ("Learning, Fast or Slow", RFS 2020): more than 90% of all day trading volume comes from investors who predictably lose money. — [Learning fast or slow WP](https://www.econ.puc-rio.br/uploads/adm/seminarios/Learning_fast_or_slow_180606.pdf); [Berkeley WP](https://faculty.haas.berkeley.edu/odean/papers/day%20traders/day%20trading%20and%20learning%20110217.pdf)

**Chague, De-Losso & Giovannetti, "Day Trading for a Living?" (SSRN 3423101, 2019, rev. June 2020; FGV EESP TD 525)**
- Covers all individuals who started day trading mini-Ibovespa index futures in Brazil in 2013–2015 (19,646 individuals per Quantpedia's summary of CVM data). — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3423101); [Quantpedia (secondary)](https://quantpedia.com/retail-day-trading-is-an-uphill-battle/)
- "97% of all individuals who persisted for more than 300 days lost money. Only 1.1% earned more than the Brazilian minimum wage and only 0.5% earned more than the initial salary of a bank teller." — [IDEAS/RePEc](https://ideas.repec.org/p/fgv/eesptd/525.html); [EconPapers](https://econpapers.repec.org/RePEc:fgv:eesptd:525)
- Denominator caution: the 1.1% and 0.5% figures appear to refer to the persistent (>300 days) group, not all 19,646. Verify in the PDF.

**Barber & Odean, "Trading Is Hazardous to Your Wealth" (Journal of Finance 55(2): 773–806, 2000)**
- 66,465 households at a large US discount broker, 1991–1996. — [RePEc abstract](https://econpapers.repec.org/RePEc:bla:jfinan:v:55:y:2000:i:2:p:773-806)
- The average household earned 16.4% a year and turned over 75% of its portfolio annually. The households that traded most earned 11.4% a year, against 17.9% for the market. — [RePEc](https://econpapers.repec.org/RePEc:bla:jfinan:v:55:y:2000:i:2:p:773-806); [EconBiz](https://econbiz.de/Record/trading-is-hazardous-to-your-wealth-the-common-stock-investment-performance-of-individual-investors-barber-brad/10005302621)
- "It is the cost of trading and the frequency of trading, not portfolio selections, that explain the poor investment performance." — [Berkeley PDF](https://faculty.haas.berkeley.edu/odean/Papers%20current%20versions/Individual_Investor_Performance_Final.pdf)
- Critique: Bonaparte & Cooper argue gross returns are similar across households, so how hazardous trading is remains debated, though it is clearly costly. — (per search summary; [NBER](https://www.nber.org/papers/w16022.pdf))

**Bryzgalova, Pavlova & Sikorskaya, "Retail Trading in Options and the Rise of the Big Three Wholesalers" (Journal of Finance 78(6): 3465–3514, 2023)**
- Retail investors prefer cheaper, short-dated (weekly) options with an average bid-ask spread of 12.6%, and they lose money on average. They are often cash-constrained and take part in frenzies. — [LBS published PDF](https://lbsresearch.london.edu/id/eprint/2827/1/The%20Journal%20of%20Finance%20-%202023%20-%20BRYZGALOVA%20-%20Retail%20Trading%20in%20Options%20and%20the%20Rise%20of%20the%20Big%20Three%20Wholesalers.pdf); [LBS page](https://www.london.edu/faculty-and-research/academic-research/r/retail-trading-in-options-and-the-rise-of-the-big-three-wholesalers)
- Retail share of options volume is reported as "over 60%" by the search summary, and nearly 90% of payment for order flow goes to three wholesalers (unverified: check the share figure in the PDF before quoting). — [LBS PDF](https://lbsresearch.london.edu/id/eprint/2827/1/The%20Journal%20of%20Finance%20-%202023%20-%20BRYZGALOVA%20-%20Retail%20Trading%20in%20Options%20and%20the%20Rise%20of%20the%20Big%20Three%20Wholesalers.pdf)
- Draft versions gave a 12.3% spread; use 12.6% from the published version. — [CCAF 2022 draft](https://www.jbs.cam.ac.uk/wp-content/uploads/2022/06/2022-ccaf-conference-version-paper-bryzgalova-pavlova-sikorskaya-final.pdf)

### Inferences
- The evidence is consistent across very different settings: the US in the 1990s, Taiwan 1992–2006, France 2009–2012, the EU in 2018, Brazil 2013–2015 and US options 2019–2021. The loser share among active retail traders is about 70–97%, and persistently skilled traders are about 1%.
- Higher trading frequency goes with worse outcomes (Barber–Odean; AMF). This matters directly for robots, which usually trade more often than humans.
- Leverage (CFD/forex) amplifies average losses into the thousands to tens of thousands of euros per client.

### Gaps
- No rigorous academic study was found in this session that is specific to retail automated or algorithmic traders (e.g. MetaTrader EAs, purchased "robots", copy-trading). The Quantopian study is the closest proxy, though its authors were skilled hobbyist quants, not typical retail buyers. Not searched due to tool budget: eToro/copy-trading studies, and FCA or CFTC data on retail algo users.
- Current broker-specific EU risk-warning percentages (typically 70–80%+) were not collected. They are published on each broker's site under the ESMA rule.
- No ASF Romania statistics were searched or found.
- Barber, Lee, Liu & Odean, "Just How Much Do Individual Investors Lose by Trading?" (RFS 2009): the commonly cited figures (individual investors' trading losses ≈ 3.8 percentage points a year, ≈ 2.2% of Taiwan's GDP) are from memory and unverified here. PDF: https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/justhowmuchdoindividualinvestorslose_rfs_2009.pdf
- De Silva, Smith & So, "Losing is Optional" (retail options around earnings) was not retrieved.

## (c) Competition, market efficiency and long-run systematic premia (balance)

### Takeaway
Before costs, short-term trading is a zero-sum contest against professional, faster and better-informed counterparties. After costs it is negative-sum for the average participant, so publicly known simple edges get arbitraged away (consistent with McLean–Pontiff decay). Some systematic approaches do have long-run support, notably trend following and established factor premia, but at modest realistic magnitudes: single-digit annual excess returns after fees, Sharpe ratios well below 1, and long losing stretches.

### Cited Findings
- Publication itself reduces predictability, which is consistent with arbitrage capital trading away published edges. The lower-bound estimate of the publication effect is about 32%. — [McLean & Pontiff, JF 2016 (IVEY copy)](https://ivey.uwo.ca/media/3775549/pontiff.pdf)
- Retail flow in options is routed via payment for order flow to a few wholesalers (nearly 90% of PFOF to three firms), which shows how concentrated the professional counterparties are. — [Bryzgalova, Pavlova & Sikorskaya, JF 2023](https://lbsresearch.london.edu/id/eprint/2827)
- More than 90% of Taiwanese day trading volume comes from predictable losers. The counterparties earning those losses are other (mostly institutional or skilled) traders. — [Barber et al., Learning fast or slow WP](https://www.econ.puc-rio.br/uploads/adm/seminarios/Learning_fast_or_slow_180606.pdf)
- **Trend following (balance):** Hurst, Ooi & Pedersen, "A Century of Evidence on Trend-Following Investing" (AQR WP 2014; Journal of Portfolio Management 2017).
  - 2014 WP, Jan 1880–Dec 2013: 14.9% annualized gross of fees, 11.2% net of a 2/20 fee, realized volatility 9.7%. — [AQR](https://www.aqr.com/insights/research/journal-article/a-century-of-evidence-on-trend-following-investing); [TrendFollowing.com copy](https://www.TrendFollowing.com/whitepaper/Century_Evidence_Trend_Following.pdf); [Yale copy](https://fairmodel.econ.yale.edu/ec439/hurst.pdf)
  - 2017 JPM version (secondary): 11.0% excess return a year gross of fees and net of costs, volatility 9.3%. After 2/20 fees, 7.3% net excess return with a Sharpe of 0.76. — [Alpha Architect (secondary)](https://alphaarchitect.com/time-series-momentum-aka-trend-following-the-historical-evidence/)
- **Factor premia (balance):** most of the 153 JKP factors replicate in 93 countries and cluster into 13 themes. This is evidence that some systematic premia (value, momentum, quality, low risk, etc.) are real and survive out of sample. — [NBER w28432](https://www.nber.org/papers/w28432)

### Inferences
- The realistic ceiling for a well-designed, diversified systematic strategy is modest: roughly a 0.5–0.8 Sharpe after fees for a century-long trend-following backtest, which still contains its own backtest-design choices. Retail robots marketed with claims of tens of percent a month, or Sharpe > 2–3, are orders of magnitude beyond what peer-reviewed long-run evidence supports.
- What survives tends to be slow, diversified (dozens of markets), low-turnover, risk-premium-like, and available cheaply through funds or ETFs. That leaves little room for a paid retail robot to add value.

### Gaps
- Sharpe (1991), "The Arithmetic of Active Management" (Financial Analysts Journal 47(1)), was not fetched in this session. The argument: before costs, the return on the average actively managed dollar equals that on the average passively managed dollar, so after costs active management as a whole underperforms. It is standard and widely cited, but no URL was verified here.
- Moskowitz, Ooi & Pedersen, "Time Series Momentum" (JFE 2012; 58 liquid futures and forwards): exact figures not retrieved.
- No primary quantitative study on HFT speed advantages over retail (e.g. latency arbitrage, Budish–Cramton–Shim 2015) was retrieved in this session.
- No evidence was collected on recent (2023–2026) trend-following performance or on post-publication decay of trend or factor premia after 2016.
