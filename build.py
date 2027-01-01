#!/usr/bin/env python3
"""Builds the report in English and Chinese, the landing README, the CSV files and the charts from source/dataset.json plus the typed tables below.
Run: python3 build.py. Every count in the text is computed here; nothing is ranked, tables are in name order."""
import json,csv,collections,statistics as st
import charts
X=json.load(open('source/dataset.json')); B=X['brokers']; MO=X['money']; G=X['gold']; RG=X['regulators']; CT=X['countries']; N={b['slug']:b['name'] for b in B}; U='https://xaulx.com'
PL={'BMA':('Bermuda','百慕大'),'SCB':('Bahamas','巴哈马'),'FSA_SC':('Seychelles','塞舌尔'),'FSC_BVI':('British Virgin Islands','英属维尔京群岛'),'CIMA':('Cayman Islands','开曼群岛'),'FSC_BZ':('Belize','伯利兹'),'VFSC':('Vanuatu','瓦努阿图'),'FSC_MU':('Mauritius','毛里求斯'),'MISA':('Comoros (Mwali)','科摩罗（莫埃利岛）'),'SVG':('St Vincent and the Grenadines','圣文森特和格林纳丁斯'),'OFA_KM':('Comoros','科摩罗')}
ON={'FCA':('UK','英国'),'ASIC':('Australia','澳大利亚'),'CFTC':('United States','美国'),'MAS':('Singapore','新加坡'),'JFSA':('Japan','日本'),'BaFin':('Germany','德国'),'CBI':('Ireland','爱尔兰'),'CIRO':('Canada','加拿大'),'FINMA':('Switzerland','瑞士'),'SFC':('Hong Kong','香港'),'DFSA_DK':('Denmark','丹麦'),'KNF':('Poland','波兰'),'CySEC':('Cyprus','塞浦路斯'),'DFSA':('Dubai (DIFC)','迪拜 DIFC'),'FSRA':('Abu Dhabi (ADGM)','阿布扎比 ADGM'),'CMA_AE':('UAE','阿联酋'),'FSCA':('South Africa','南非'),'CMA_KE':('Kenya','肯尼亚')}
code=lambda r:{'DFSA_DK':'Danish FSA','CMA_KE':'CMA Kenya','CMA_AE':'CMA UAE','FSA_SC':'FSA Seychelles','FSC_BVI':'FSC BVI','FSC_BZ':'FSC Belize','FSC_MU':'FSC Mauritius','SVG':'SVG FSA','OFA_KM':'OFA Comoros'}.get(r,r)
place=lambda r:PL.get(r) or ON[r]
retail=lambda b:{e['regulator'] for e in b['entities'] if e.get('retail') is not False}
EU={'BaFin','DFSA_DK','CySEC','CBI','KNF'}; STRONG=EU|{'FCA','ASIC','CFTC','MAS','JFSA','CIRO','FINMA','SFC'}
LOCAL={'us':{'CFTC'},'uk':{'FCA'},'de':EU,'au':{'ASIC'},'ca':{'CIRO'},'sg':{'MAS'},'jp':{'JFSA'},'hk':{'SFC'},'ae':{'DFSA','FSRA','CMA_AE'},'za':{'FSCA'},'ke':{'CMA_KE'}}
I=[b for b in B if b.get('globalEntity',-1)>=0]; GE={b['slug']:b['entities'][b['globalEntity']] for b in I}
pc=collections.Counter(place(GE[b['slug']]['regulator']) for b in I); places=[(a,z,n) for (a,z),n in sorted(pc.items(),key=lambda x:(-x[1],x[0]))]
strong=[b for b in I if retail(b)&STRONG]; nolic=[c for c in CT if not any(retail(b)&LOCAL.get(c['code'],set()) for b in B)]
loc=[(c['en'],c['zh'],[b['name'] for b in B if retail(b)&LOCAL.get(c['code'],set())]) for c in CT]; locn=sorted([(a,z,len(v)) for a,z,v in loc if v],key=lambda x:(-x[2],x[0]))
nent=sum(len(b['entities']) for b in B); nreg=len({e['regulator'] for b in B for e in b['entities']})
GOLD=[('January',4340.0,5586.2,4319.7,4745.1),('February',4816.0,5299.0,4423.2,5247.9),('March',5360.0,5434.1,4100.0,4647.6),('April',4698.4,4917.7,4522.2,4629.6),('May',4636.9,4783.4,4363.5,4593.0),('June',4575.2,4577.3,3955.4,4038.5),('July',4025.0,4215.5,3963.0,4107.0),('August',4135.2,4755.0,4074.0,4481.5),('September',4498.7,4558.5,4143.1,4202.3),('October',4204.6,4259.0,3879.3,3898.9),('November',3890.0,4157.7,3425.2,3665.8)]
RAW=sorted([('AvaTrade','CFD MT5',.3557,0),('Eightcap','Raw',.1622,7),('FP Markets','Raw',.0945,6),('IC Markets','Raw Spread',.0854,7),('IG','CFD MT4',.37,0),('Pepperstone','Razor',.1204,7),('Tickmill','Raw',.1157,6),('Fintrix','Zero',.1602,0),('Global Prime','Raw',.0810,7),('TabTrade','Edge',.1323,7),('TMGM','Edge',.0893,5)],key=lambda x:x[0].lower()); RAW=[(a,t,s,c,round(s*100+c,2)) for a,t,s,c in RAW]
STD=sorted([('Eightcap',.16),('Pepperstone',.176),('IC Markets',.179),('FP Markets',.23),('RoboForex Pro',.237),('Tickmill',.24),('Exness',.24),('Vantage',.27),('JustMarkets',.28),('FBS',.287),('VT Markets',.295),('OctaFX',.318),('XTB',.323),('FxPro',.33),('AvaTrade',.34),('HFM Premium',.35),('LiteFinance',.39),('OANDA',.41),('XM',.52)],key=lambda x:x[0].lower())
CP='https://copi-tools.com/blog/xauusd-swap-calculator/'; IB='https://www.ibfxw.com/en/spreads/'; AV=('average, 12 May 2025 – 3 Jul 2026','2025-05-12 至 2026-07-03 平均')
NI=[('ebc',57,'',('own account, Oct–Nov 2026 average','自有账户，2026 年 10–11 月平均'),''),('exness',53.2,'0–268',AV,CP),('fp-markets',62.89,'',('18 Nov 2026','2026-11-18'),G['fp-markets']['swap']['url']),('fxtm',22.47,'',('24 Dec 2026','2026-12-24'),IB+'fxtm/'),('hfm',71,'54.6–79',AV,CP),('ic-markets',52.32,'',('23 Dec 2026','2026-12-23'),IB+'ic-markets/'),('pepperstone',78.56,'',('20 Nov 2026','2026-11-20'),IB+'pepperstone/'),('tickmill',51.77,'',('24 Dec 2026','2026-12-24'),G['tickmill']['swap']['url']),('vantage',68.9,'46.2–182.4',AV,CP),('xm',98.8,'47.9–297.1',AV,CP)]
rm=st.median(x[4] for x in RAW); sm=st.median(x[1]*100 for x in STD); nm=st.median(x[1] for x in NI)
WD=[('admirals','','','Instant to 3 business days','即时到 3 个工作日'),('avatrade','Within 24 hours','24 小时内','Up to 10 business days','最长 10 个工作日'),('ebc','Same day if requested before 11:00 (GMT+3); about 1 working day otherwise','11:00（GMT+3）前申请当天处理，其余约 1 个工作日','International wire 3–5 business days','国际电汇 3–5 个工作日'),('eightcap','Same day if requested before 13:00 AEST','13:00（AEST）前申请当天处理','Bank and card: a few days','银行和卡：几天'),('exness','Most requests automatic, within seconds','多数自动处理，几秒钟','Bank up to 3 business days, cards up to 5','银行最长 3 个工作日，卡最长 5 个'),('fbs','','','15 minutes to 48 hours, by method and country','按方式和国家，15 分钟到 48 小时'),('forex-com','24 to 48 hours','24 到 48 小时','',''),('fp-markets','Most within 1 business day','多数 1 个工作日内','Bank and card 2–10 business days','银行和卡 2–10 个工作日'),('fxtm','','','Instant to 10 business days, by method','按方式，即时到 10 个工作日'),('hfm','Same day if requested before 10:00 (GMT+3)','10:00（GMT+3）前申请当天处理','Instant to 10 business days','即时到 10 个工作日'),('ic-markets','Same day if requested before noon AEST, otherwise next business day','中午 12 点（AEST）前申请当天处理，否则下一个工作日','Up to 7 business days','最长 7 个工作日'),('ig','','','Up to 5 business days, by method','按方式，最长 5 个工作日'),('octa','1 to 3 hours','1 到 3 小时','',''),('pepperstone','Same day if requested before 07:00 AEST, otherwise next business day','07:00（AEST）前申请当天处理，否则下一个工作日','',''),('thinkmarkets','Within 24 hours','24 小时内','',''),('tickmill','','','Instant to 7 business days','即时到 7 个工作日'),('tmgm','','','Bank wire 1–3 business days; crypto faster','银行电汇 1–3 个工作日，加密货币更快'),('vantage','Business days 09:00–19:00 AEST; later requests next day','工作日 09:00–19:00（AEST）处理，之后的顺延一天','',''),('xtb','Most within 24 hours','多数 24 小时内','','')]
fast=[w for w in WD if w[1].startswith('Same day') or 'seconds' in w[1] or 'hours' in w[1] and w[1].startswith('1 ')]
FEE=[('admirals','Two free withdrawals a month, then a fee','每月两次免费，之后收费'),('forex-com','Free; minimum withdrawal $100','免费；最低出金 100 美元'),('hfm','Free, except 1% on crypto','免费，加密货币收 1%'),('ic-markets','Free, except about $20 on bank wire','免费，银行电汇约 20 美元'),('ig','Free; minimum withdrawal 100 unless the balance is lower','免费；最低出金 100，余额不足时除外'),('pepperstone','Free, except about $20 on bank wire and some methods','免费，银行电汇和部分方式约 20 美元'),('saxo','Free online; $40 by paper form','线上免费；纸质申请 40 美元'),('thinkmarkets','$25 on bank wire; other methods free','银行电汇 25 美元，其他方式免费'),('xm','Free, except $15 on bank wires under $200','免费，200 美元以下的电汇收 15 美元'),('xtb','Free above $50 ($100 by wire); otherwise $30','50 美元以上免费（电汇 100 美元），否则 30 美元')]
IDLE=[('admirals','€10 a month after 24 months','24 个月后每月 10 欧元'),('avatrade','$50 a quarter after 3 months; $100 a year after 12 months','3 个月后每季度 50 美元；12 个月后每年 100 美元'),('cmc-markets','£10 a month after 12 months','12 个月后每月 10 英镑'),('forex-com','$15 a month after 12 months','12 个月后每月 15 美元'),('fxpro','$15 once, then $5 a month, after 6 months','6 个月后一次性 15 美元，再每月 5 美元'),('fxtm','$5 a month after 6 months','6 个月后每月 5 美元'),('hfm','$5 after 6 months','6 个月后 5 美元'),('ig','£12 a month after 24 months','24 个月后每月 12 英镑'),('oanda','$10 a month after 12 months','12 个月后每月 10 美元'),('xm','$10 a month after 90 days','90 天后每月 10 美元'),('xtb','$10 a month after 12 months','12 个月后每月 10 美元')]
SO=sorted((N[s],g['stopOut']['pct'],g['stopOut']['url']) for s,g in G.items() if g.get('stopOut') and s in N)
LOSS=[('CMC Markets',69),('IG',68),('Pepperstone',75.2),('Plus500',76),('Saxo',59),('Tickmill',71),('XTB',71)]
LOTS=[.05,.1,.2,.5,1.0]; P=3580; room=lambda l,s,lev=500,eq=1000:(eq-s/100*P*100*l/lev)/(l*100)
SRC=[('World Gold Council, Gold Demand Trends Q3 2026','https://www.gold.org/download/file/21338/Executive-summary.pdf'),('World Gold Council, Gold Outlook 2027','https://www.gold.org/news-and-events/press-releases/golds-2027-outlook-upside-potential-outweighs-downside-risks'),('Gold in 2026: −17%, year-end near $3,578, record $5,595','https://longbridge.com/en/news/310219609'),('COMEX gold by month, 2026','https://goldoilprice.com/historical/gold/2026'),('Finance Magnates, metals share of retail CFD volume and GVZ, December 2026','https://www.financemagnates.com/forex/analysis/2027-outlook-could-gold-capture-85-of-the-cfd-market/'),('Finance Magnates Intelligence, 265 brokers tracked, June 2026','https://www.financemagnates.com/forex/finance-magnates-intelligence-expands-broker-volumes-coverage-to-265-brokers/'),('Finance Magnates, second-quarter volume, November 2026','https://www.tradingview.com/news/financemagnates:0fdd1eea9094b:0-gold-loses-ground-in-retail-cfd-trading-as-currency-pairs-gain/'),('Finance Magnates, five trends of 2025','https://www.financemagnates.com/forex/cfd-industry-stats-from-2025-five-defining-trends-and-one-prediction-for-2026/'),('FinanceFeeds, MT5 share, first quarter 2026','https://financefeeds.com/mt4-brokers-that-support-token-trading/'),('BIS Triennial Survey, April 2025','https://www.bis.org/press/p250930.htm'),('FCA, twenty-four CFD firms closing, September 2026','https://www.fca.org.uk/news/press-releases/twenty-four-cfd-firms-closing-crackdown-misuse-uk-authorisation'),('FCA, firms selling CFDs, December 2025','https://www.fca.org.uk/freedom-information/information-firms-selling-contract-difference-products-december-2025'),('FCA rules on client categories (PS26/23), summary by Sidley','https://www.sidley.com/en/insights/newsupdates/2026/12/uk-eu-investment-management-update-december-2026'),('KNF prepares a new CFD intervention, November 2026','https://liquidityfinder.com/news/polands-knf-prepares-new-cfd-product-intervention-as-xtb-shares-fall-175'),('ESMA statement of 24 February 2026, summary by Devexperts','https://devexperts.com/blog/how-cfd-regulation-in-europe-is-pushing-brokers-toward-listed-markets/'),('Bahamas, Securities Industry (Contracts for Differences) Rules 2020','https://laws.bahamas.gov.bs/cms/images/LEGISLATION/SUBORDINATE/2020/2020-0078/2020-0078.pdf'),('Offshore retail rules compared, December 2026','https://www.fxbrokertrust.com/insights/maslicensed-vs-offshore-forex-brokers-in-singapore'),('Bermuda and Seychelles licence rules, December 2026','https://prifinance.com/en/forex/'),('UK loss rates by broker, April 2026','https://www.theinvestorscentre.co.uk/trading/statistics/cfd-trading/'),('Loss rates of 29 providers, December 2026','https://tradinglookup.com/brokers/'),('CompareForexBrokers, live gold spread test, 30 Nov – 11 Dec 2026','https://www.compareforexbrokers.com/platforms/gold/'),('RinTrade, 19 standard accounts, 9 July 2026','https://rintrade.com/rankings/lowest-spread-xauusd-brokers/'),('Copi-Tools, daily overnight charges','https://copi-tools.com/blog/xauusd-swap-calculator/'),('CME gold margins, January and February 2026','https://investinglive.com/commodities/more-on-cme-raises-margins-on-comex-gold-and-silver-futures-after-extreme-volatility-20260205/'),('CME margin dates, ThinkMarkets','https://www.thinkmarkets.com/uk/trading-academy/commodities/how-to-trade-gold-and-silver-during-extreme-volatility/'),('Weekend gold, launches in 2026','https://www.fxbrokertrust.com/insights/weekend-gold-trading-liquidity-pricing-and-hedging'),('Exness, gold margin around news','https://get.exness.help/hc/en-us/articles/17854173039388-Commodities'),('XM, stable leverage','https://www.xm.com/stable-leverage'),('EBC, leverage around data releases','https://www.ebc.com/forex/important-notice-notice-on-leverage-adjustments-during-pmt'),('Gold daily range in December 2026, IFC Markets daily prices','https://www.ifcmarkets.com/en/historical-data/precious-metals-history/xauusd'),('Federal Reserve, FOMC calendar','https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm'),('Gold low of $3,428 on 25 November 2026, World Gold Council via The Romania Journal','https://www.romaniajournal.ro/business/gold-is-heading-towards-its-most-volatile-year-since-2008/')]
KEY=['gdt','out','yr','mon','fm','fmi','fmq','fm25','mt5','bis','fca','fca74','ps','knf','esma','bah','off','ber','uk','loss','cfb','rin','copi','cme','cmed','wk','exn','xm','ebc','rng','fomc','low']; R={k:f'[\\[{i}\\]]({u})' for i,(k,(_,u)) in enumerate(zip(KEY,SRC),1)}; assert len(KEY)==len(SRC)
NOPAGE={'acy','capital-com','pu-prime'}; BEST={'de':'european-union'}
NEXT={1:[('gold-price','Live gold price','实时金价'),('gold-trading-hours','Gold trading hours in your time zone','你所在时区的黄金交易时间')],
5:[('brokers/check','Look up a licence in two minutes','两分钟查一张牌照'),('brokers/ratings','All broker reviews','全部券商评测')],
8:[('brokers/category/fast-withdrawal','Brokers with fast withdrawals','出金快的券商')],
9:[('guides/money-management/currency-conversion-fees-trading-account','What currency conversion costs you','换汇费到底收多少')],
10:[('tools/spread','Spread cost calculator','点差成本计算器'),('guides/money-management/cost-of-trading-one-lot-of-gold','The full cost of one lot','做一手黄金的全部成本'),('guides/money-management/how-to-measure-your-gold-spread','Measure your own spread','怎么测自己的点差')],
11:[('tools/swap','Overnight cost calculator','过夜费计算器'),('guides/money-management/triple-swap-wednesday-gold','The night that counts three times','为什么有一晚收三倍'),('guides/regulation/swap-free-gold-account-explained','How swap-free accounts work','免息账户怎么运作')],
12:[('tools/margin','Margin calculator','保证金计算器'),('tools/position-size','Position size calculator','仓位计算器')],
13:[('calendar','Economic calendar','财经日历')],
15:[('calendar','Economic calendar','财经日历'),('daily','Daily gold brief','每日黄金简报')],
16:[('brokers/match','Find a broker for your country','按你的国家找券商'),('brokers','Compare brokers side by side','券商逐项对比')]}
def addnext(x,Z):
    L=x.split('\n'); base=U+('/zh-CN' if Z else ''); out=[]; cur=None
    def flush():
        if cur in NEXT: out.extend(['**'+('在网站上接着看：' if Z else 'On the site: ')+'** '+(' · '.join(f'[{z if Z else e}]({base}/{p})' for p,e,z in NEXT[cur])),''])
    for l in L:
        if l.startswith(('# ','## ')):
            flush(); cur=int(l[3:].split('.')[0]) if l.startswith('## ') and l[3:].split('.')[0].isdigit() else None
        out.append(l)
    return '\n'.join(out)
def T(h,rows): return '\n| '+' | '.join(h)+' |\n|'+'---|'*len(h)+'\n'+'\n'.join('| '+' | '.join(str(c) if c not in(None,'') else ' ' for c in r)+' |' for r in rows)+'\n'
def dump(n,h,rows):
    with open(f'data/{n}.csv','w',newline='') as f: w=csv.writer(f); w.writerow(h); w.writerows(rows)
dump('companies-and-licences',['broker','company','regulator','place','licence','serves_retail','signs_international_clients','checked','source'],[(b['name'],e['name'],code(e['regulator']),place(e['regulator'])[0],e.get('licence',''),'no' if e.get('retail') is False else 'yes','yes' if i==b.get('globalEntity') else 'no',b.get('licencesChecked',''),b['sources'][0]) for b in B for i,e in enumerate(b['entities'])])
dump('local-licences-by-country',['country','brokers_with_local_retail_company','names'],[(a,len(v),'; '.join(v)) for a,_,v in loc])
dump('withdrawal-times',['broker','handling','arrival','source'],[(N[s],a,c,'https://www.ebc.com/funding/' if s=='ebc' else MO[s]['source']) for s,a,_,c,_ in WD])
dump('fees',['broker','kind','fee','source'],[(N[s],'withdrawal',e,MO[s]['source']) for s,e,_ in FEE]+[(N[s],'inactivity',e,MO[s]['source']) for s,e,_ in IDLE])
dump('gold-cost-low-spread-accounts',['broker','account','spread_usd_per_oz','commission_usd_round_turn','total_usd_per_lot'],RAW); dump('gold-spread-standard-accounts',['broker','spread_usd_per_oz','total_usd_per_lot'],[(a,s,round(s*100,1)) for a,s in STD])
dump('gold-overnight-long',['broker','cost_usd_per_lot_per_night','range','measured','source'],[(N[s],v,r,d[0],u) for s,v,r,d,u in NI]); dump('stop-out-levels',['broker','stop_out_pct','source'],SO); dump('gold-2026-monthly',['month','open','high','low','close'],GOLD)
charts.run(dict(gold=GOLD,places=places,local=locn,raw=RAW,rawmed=rm,night=[(N[s],v) for s,v,*_ in NI],room=[(l,room(l,30)) for l in LOTS]))
ms=['1 月','2 月','3 月','4 月','5 月','6 月','7 月','8 月','9 月','10 月','11 月']
HQ={'London, UK':'英国伦敦','Melbourne, Australia':'澳大利亚墨尔本','Sydney, Australia':'澳大利亚悉尼','New York, US':'美国纽约','New Jersey, US':'美国新泽西','Limassol, Cyprus':'塞浦路斯利马索尔','Dublin, Ireland':'爱尔兰都柏林','Copenhagen, Denmark':'丹麦哥本哈根','Warsaw, Poland':'波兰华沙','Tallinn, Estonia':'爱沙尼亚塔林'}
def report(l):
    Z=l=='zh'; t=lambda a,b:b if Z else a; pr=U+('/zh-CN' if Z else ''); img=lambda n,a:f'\n![{a}](../charts/{n}-{l}.svg)\n'; J='、' if Z else ', '; own=lambda s:'Own' if not Z else '自有平台'
    link=lambda b:b['name'] if b['slug'] in NOPAGE else f"[{b['name']}]({pr}/brokers/{b['slug']})"; SL={c['en']:c['slug'] for c in CT}; best=lambda a,z:f'[{z if Z else a}]({pr}/brokers/best/{SL[a]})'
    f=lambda x:f'{x:,.0f}'; o=[]; w=lambda a,b:o.append(t(a,b))
    w(f'''# Global Gold and Forex Broker White Paper 2027

### Who holds the money, how it comes back, and what a gold trade really costs

**{len(B)} brokers, {nent} companies, {nreg} regulators, {len(CT)} countries and regions. Data as of 31 December 2026. Edition 1.0, January 2027.**
Published by [Lin Trades Gold]({U}).

In 2026 the business of leveraged trading for individuals became a gold business. Metals, mostly gold, made up about 77% of the volume {R['fm']}. The rules, the costs and the habits around it were built for currency pairs, which move less, cost less to hold and do not lose more than a third of their price in ten months.

This paper asks what that means for the person placing the trade. It follows the money in the order a trader meets it: which company signs the contract, how a withdrawal comes back, what one lot costs to open and to keep, and what happens on a day when gold moves $100. Brokers are listed by name. There is no ranking, no score and no price forecast. Broker and country names link to their pages on [{U[8:]}]({U}), where the details are kept up to date.

## Ten findings
''',f'''# 2027 全球黄金外汇券商白皮书

### 钱放在哪、怎么拿回来、做一手黄金到底花多少钱

**{len(B)} 家券商，{nent} 家公司，{nreg} 个监管机构，{len(CT)} 个国家和地区。数据截至 2026 年 12 月 31 日。1.0 版，2027 年 1 月。**
发布方：[Lin Trades Gold]({pr})。

2026 年，散户的杠杆交易变成了一门黄金生意：以黄金为主的金属，占了成交量的约 77% {R['fm']}。可是这一行的规则、收费和习惯，都是照着货币对建起来的。货币对波动小，拿着过夜便宜，也不会十个月跌掉三分之一以上。

这份白皮书想弄清楚，这对真正下单的人意味着什么。它按交易者碰到事情的顺序往下走：跟你签约的是哪家公司，出金怎么回来，做一手要花多少、拿着又要花多少，黄金一天走 100 美元的时候会发生什么。券商按名称排列，不排名，不打分，不预测金价。点券商名或国家名，可以打开 [{U[8:]}]({pr}) 上对应的页面，那里的资料会持续更新。

## 十个发现
''')
    w(f'''1. **Gold is now the industry.** Metals were 78% of retail CFD volume in each of the first two quarters and 76% in the third {R['fm']}.
2. **Licence and contract sit in different places.** {len(strong)} of the {len(I)} brokers with a single company for international clients also run a retail company under a regulator such as the FCA, ASIC or an EU authority. The international client signs with a different one, in one of {len(places)} small jurisdictions, most often {places[0][0]} ({places[0][2]} brokers).
3. **Most traders have no local option.** In {len(nolic)} of the {len(CT)} countries and regions studied, not one of the {len(B)} brokers runs a locally licensed retail company.
4. **Offshore is no longer one thing.** The Bahamas, Seychelles and Bermuda now require negative balance protection for retail clients. Others leave it to the broker {R['off']} {R['ber']}.
5. **Handling is quick, arrival is slow.** {len(fast)} of {len(WD)} brokers with a stated time handle a withdrawal within hours or on the same day. Banks and cards can add up to 10 business days.
6. **Entry costs have converged.** In one live test of {len(RAW)} low-spread accounts, one lot cost ${min(x[4] for x in RAW):.2f} to ${max(x[4] for x in RAW):.2f}, with a middle value of ${rm:.2f}.
7. **Holding costs have not.** One lot held long for a night cost ${min(x[1] for x in NI):.0f} to ${max(x[1] for x in NI):.0f}. The middle value, ${nm:.0f}, equals more than three entries.
8. **For a trade held three nights, about {24*nm/10/(24*nm/10+8*rm/10)*100:.0f}% of the cost is the nights.** Comparing spreads tells that trader very little.
9. **On a small account the lot size decides everything.** With $1,000 and 0.5 lot, a move of ${room(.5,30):.0f} closes the trade. The average day in December was $102.
10. **The week is losing its weekend.** CME and at least three brokers opened weekend gold in 2026 {R['wk']}.

# Part I. The market

## 1. Gold in 2026: a record, then the longest way down since 2013

Gold touched about $5,595 an ounce on 29 January and $3,428 on 25 November, and ended the year near $3,580, about 17% lower {R['yr']} {R['low']}. That was its worst year since 2013. It was also one of the roughest: realised volatility reached 29% by the end of November, close to the record of 31% set in 2008 {R['low']}.
''',f'''1. **黄金就是这一行。** 前两个季度，金属都占散户差价合约成交量的 78%，第三季度 76% {R['fm']}。
2. **牌照在一处，合同在另一处。** 有 {len(I)} 家券商用单一公司服务国际客户，其中 {len(strong)} 家的集团另有散户公司，受 FCA、ASIC 或欧盟等监管机构管。国际客户签的不是那一家，而是开在 {len(places)} 个小型司法管辖区之一的公司，最多的是{places[0][1]}（{places[0][2]} 家）。
3. **多数交易者在当地没得选。** 本报告看了 {len(CT)} 个国家和地区，其中 {len(nolic)} 个，这 {len(B)} 家券商没有一家在当地有持牌的散户公司。
4. **离岸和离岸不一样了。** 巴哈马、塞舌尔、百慕大现在都要求给散户负余额保护，其他地方看券商自己 {R['off']} {R['ber']}。
5. **处理快，到账慢。** {len(WD)} 家写明了出金时间，{len(fast)} 家几小时内或当天处理。银行和卡最长还要再加 10 个工作日。
6. **进场成本已经拉近。** 同一次真实账户测试，{len(RAW)} 个低点差账户，一手花 {min(x[4] for x in RAW):.2f} 到 {max(x[4] for x in RAW):.2f} 美元，中间值 {rm:.2f} 美元。
7. **持仓成本没有。** 一手多单拿一晚，{min(x[1] for x in NI):.0f} 到 {max(x[1] for x in NI):.0f} 美元。中间值 {nm:.0f} 美元，够进出三次还有余。
8. **拿三晚的单子，约 {24*nm/10/(24*nm/10+8*rm/10)*100:.0f}% 的成本是过夜费。** 这种做法只比点差，几乎看不出什么。
9. **账户小，手数决定一切。** 1,000 美元做 0.5 手，金价反着走 {room(.5,30):.0f} 美元就被平仓。12 月平均一天走 102 美元。
10. **周末正在消失。** 2026 年，CME 和至少三家券商开了周末黄金 {R['wk']}。

# 第一部分：市场

## 1. 2026 年的黄金：先创纪录，再走出 2013 年以来最差的一年

黄金 1 月 29 日碰到约 5,595 美元，11 月 25 日最低 3,428 美元，年底在 3,580 美元附近，全年跌约 17% {R['yr']} {R['low']}，是 2013 年以来最差的一年。它也是波动最大的年份之一：到 11 月底，实际波动率 29%，逼近 2008 年 31% 的纪录 {R['low']}。
''')
    o.append(img('gold-2026',t('Gold in 2026 by month','2026 年黄金逐月走势')))
    o.append(T(t(['Month','Open','High','Low','Close'],['月份','开盘','最高','最低','收盘']),[(ms[i] if Z else r[0],*(f(v) for v in r[1:])) for i,r in enumerate(GOLD)]))
    w(f'''COMEX futures, US dollars per ounce {R['mon']}. Futures and spot prices differ by a few dollars, and price feeds disagree by up to $20 on the year-end close.

Three things stand out.

**Demand held while the price fell.** Buyers took 3,881 tonnes in nine months, level with the record of 2025. Central banks bought 675 tonnes of it, 6% more than a year before {R['gdt']}.

**Asia bought, America sold.** Counting only each region's trading hours, gold gained about 20% in Asian hours through November and lost about 29% in US hours {R['out']}. A trader who holds through the New York session was in a different market from one who closes before it.

**Margins followed volatility up.** CME moved gold futures from fixed dollar margins to a percentage on 13 January, raised it from 6% to 8% after 30 January, and to 9% in the first week of February {R['cme']} {R['cmed']}. Nine per cent is leverage of about 11:1. Offshore brokers were advertising 500:1 and more on the same metal.

## 2. The industry around it

Finance Magnates Intelligence tracks 265 brokers with 17.7 million active accounts {R['fmi']}. Their clients traded about $30.4 trillion a month in the second quarter of 2026, 9.3% less than in the first {R['fmq']}. About four fifths of that data is estimated by the publisher, so read it as a scale, not a count.

| | |
|---|---|
| Metals in retail CFD volume, first / second / third quarter 2026 | 78% / 78% / 76% |
| Share of the three largest brokers, third quarter 2025 | nearly 15%, without Japan |
| MT5 in MetaTrader volume, first quarter 2025 / 2026 | 54% / 65% |
| Global currency turnover, April 2025 | $9.6 trillion a day, up 28% in three years |

Sources: {R['fm']} {R['fm25']} {R['mt5']} {R['bis']}

**The dependence runs both ways.** When gold calms down, so does broker income. The CBOE gold volatility index went from above 45 in early February to about 21 in late October and back to around 30 in December {R['fm']}. An industry that earns three quarters of its volume from one metal has a strong interest in that metal moving, and in clients trading it often.

**The platform question is settled.** MT5 passed MT4 in volume in early 2025 and has widened the gap since. Traders who still use MT4 mostly stay for an old robot or indicator.

**Regulators moved in the same year.** The UK regulator said in September that 21 CFD firms had closed since 2025 and three more were giving up their permissions; many had used the licence as a badge for business abroad {R['fca']}. In December 2025, 74 firms could sell CFDs to UK retail clients {R['fca74']}. Poland has announced new limits without a date, after counting 267,000 losing clients in 2025 {R['knf']}. ESMA told firms in February that a product which works like a CFD is a CFD, whatever it is called {R['esma']}.

## 3. What brokers say about results

UK and EU rules make brokers print the share of retail accounts that lose money. In December 2026 the figures of 29 providers ran from 55% to 84% {R['loss']}. Seven that appear in one April comparison of UK companies {R['uk']}:
''',f'''COMEX 期货，美元/盎司 {R['mon']}。期货和现货差几美元，各家报价对年底收盘价最多差 20 美元。

有三件事值得记住。

**价格跌，需求没跌。** 前九个月买走 3,881 吨，和 2025 年的纪录持平；其中央行买了 675 吨，比上年同期多 6% {R['gdt']}。

**亚洲在买，美国在卖。** 只算各地区的交易时段，到 11 月为止，亚洲时段黄金累计涨约 20%，美国时段跌约 29% {R['out']}。拿着单子过纽约盘的人，和纽约盘之前就平掉的人，做的几乎是两个市场。

**波动上去，保证金也上去。** CME 在 1 月 13 日把黄金期货保证金从固定金额改成百分比，1 月 30 日之后从 6% 提到 8%，2 月第一周提到 9% {R['cme']} {R['cmed']}。9% 大约是 11 倍杠杆。同一种金属，离岸券商宣传的是 500 倍以上。

## 2. 这一行现在长什么样

Finance Magnates Intelligence 跟踪 265 家券商，共 1,770 万个活跃账户 {R['fmi']}。2026 年第二季度，这些客户每月成交约 30.4 万亿美元，比第一季度少 9.3% {R['fmq']}。这套数据约五分之四是发布方估算的，适合看规模，不适合当精确数字。

| | |
|---|---|
| 金属占散户差价合约成交量，2026 年一、二、三季度 | 78% / 78% / 76% |
| 最大三家券商的份额，2025 年三季度 | 近 15%，不含日本 |
| MT5 占 MetaTrader 成交量，2025 年 / 2026 年一季度 | 54% / 65% |
| 全球外汇日均成交，2025 年 4 月 | 9.6 万亿美元，三年增长 28% |

来源：{R['fm']} {R['fm25']} {R['mt5']} {R['bis']}

**依赖是双向的。** 黄金安静下来，券商的收入也跟着安静。CBOE 黄金波动率指数 2 月初在 45 以上，10 月底回到 21 左右，12 月又到 30 附近 {R['fm']}。一个行业有四分之三的成交来自同一种金属，它自然希望这种金属多动，也希望客户多做。

**平台之争已经有结果。** MT5 在 2025 年初超过 MT4，之后差距越拉越大。还在用 MT4 的人，多半是为了一个旧的 EA 或指标。

**监管也在同一年动了。** 英国监管机构 9 月说，2025 年以来有 21 家差价合约公司关门，另有 3 家正在交回许可，其中不少只是拿这张牌照给海外业务撑门面 {R['fca']}。2025 年 12 月，有 74 家公司可以向英国散户卖差价合约 {R['fca74']}。波兰统计出 2025 年有 26.7 万名客户亏钱，已宣布会出新限制，日期未定 {R['knf']}。欧洲证监会（ESMA）2 月提醒：运作方式像差价合约的产品，叫什么名字都算差价合约 {R['esma']}。

## 3. 券商自己公布的亏损比例

英国和欧盟要求券商写明有多少散户账户亏钱。2026 年 12 月，29 家公布的数字在 55% 到 84% 之间 {R['loss']}。下面 7 家来自同一份 4 月的英国公司对比 {R['uk']}：
''')
    o.append(T(t(['Broker (UK company)','Retail accounts that lose money'],['券商（英国公司）','亏钱的散户账户']),[(a,f'{v:g}%') for a,v in LOSS]))
    w(f'''The figure covers all CFDs, not gold alone, and it is published only for companies under UK and EU rules. For the offshore companies that sign most of the world's gold traders, no such number exists.

# Part II. Where the money sits

## 4. The company behind the brand

A broker is a group. The {len(B)} brokers in this paper run {nent} companies under {nreg} regulators, an average of {nent/len(B):.0f} each. The country you live in decides which one signs your contract. That company's regulator, not the group's best licence, decides your protection.

The table shows the company most international clients sign with. People who live where the group has a local company usually sign with that one instead.
''',f'''这个数字算的是所有差价合约，不只是黄金，而且只有受英国和欧盟规则约束的公司才公布。全世界多数黄金交易者签约的离岸公司，没有这个数字。

# 第二部分：钱放在哪

## 4. 品牌背后的公司

一家券商其实是一组公司。本报告的 {len(B)} 家券商，一共有 {nent} 家公司，受 {nreg} 个监管机构管，平均每家 {nent/len(B):.0f} 家公司。你住在哪个国家，决定跟你签约的是哪一家。决定你有什么保护的，是那家公司的监管机构，不是集团最好的那张牌照。

下表是多数国际客户签约的公司。住在集团设有当地公司的国家，一般签当地那一家。
''')
    o.append(T(t(['Broker','Company for international clients','Place','Licence or registration'],['券商','国际客户签约的公司','所在地','牌照或注册号']),[(link(b),GE[b['slug']]['name'],place(GE[b['slug']]['regulator'])[Z],GE[b['slug']].get('licence','')) for b in I]))
    o.append(img('contract-places',t('Contract companies by place','签约公司所在地')))
    w(f'''Saxo is missing because it serves clients through local companies only. St Vincent and the Grenadines and Mwali in the Comoros keep company registers; they do not supervise brokers the way a securities regulator does.

**The licence gap.** {len(strong)} of these {len(I)} groups also run a retail company under a stricter regulator. Their websites can name it truthfully. The reader who signs from Jakarta, Lagos or Hanoi gets the other company.

## 5. Where a local licence exists

For each country and region we counted how many of the {len(B)} brokers run a retail company licensed there.
''',f'''盛宝（Saxo）不在表里，因为它只通过各地的公司服务客户。圣文森特和格林纳丁斯、科摩罗的莫埃利岛只是公司登记处，不像证券监管机构那样监督券商。

**牌照落差。** 这 {len(I)} 家里，{len(strong)} 家的集团另有一家散户公司，受更严的监管。官网上写出那张牌照，说的是实话；可是从雅加达、拉各斯或河内签约的人，拿到的是另一家公司。

## 5. 哪里有当地牌照

每个国家和地区，我们数了这 {len(B)} 家券商里，有几家在当地有持牌的散户公司。
''')
    o.append(img('local-licence',t('Local licences by country','各地持牌券商数')))
    o.append(T(t(['Country or region','Brokers with a local retail company','Names'],['国家或地区','当地有散户公司的券商','名称']),[(best(a,z),len(v),J.join(v)) for a,z,v in loc if v]))
    w(f'''In the other {len(nolic)} there is none: {', '.join(c['en'] for c in nolic)}. Traders there choose between local firms, exchanges and the offshore companies in chapter 4.

## 6. What each place requires

This is the part of the map that changed most. For years "offshore" meant no retail rules at all. The Bahamas, Bermuda and, since 2025, Seychelles have now written some.
''',f'''另外 {len(nolic)} 个一家都没有：{'、'.join(c['zh'] for c in nolic)}。那里的交易者，只能在本土公司、交易所和第 4 章那些离岸公司之间选。

## 6. 各地要求什么

这是变化最大的一块。过去很多年，「离岸」等于没有散户规则。现在巴哈马、百慕大，还有 2025 年起的塞舌尔，都写了一些。
''')
    yes,no_,br=t('Required','强制'),t('None found','没有查到'),t('Up to the broker','看券商')
    o.append(T(t(['Where the company is','Highest retail leverage on gold','Negative balance protection','Compensation if the firm fails'],['公司所在地','散户黄金最高杠杆','负余额保护','公司倒闭时的赔偿']),[
      (t('United Kingdom','英国'),'20:1',yes,t('FSCS, up to £85,000','FSCS，最高 8.5 万英镑')),(t('European Union','欧盟'),'20:1',yes,t('National schemes, at least €20,000','各国计划，至少 2 万欧元')),(t('Australia','澳大利亚'),'20:1',yes,no_),
      (t('Bahamas','巴哈马'),'200:1',yes,no_),(t('Bermuda','百慕大'),t('No figure set','没有定数字'),yes,no_),(t('Seychelles','塞舌尔'),t('No figure set','没有定数字'),yes,no_),(t('Mauritius, Vanuatu','毛里求斯、瓦努阿图'),t('No figure set','没有定数字'),br,no_),(t('Belize, British Virgin Islands, Cayman Islands','伯利兹、英属维尔京群岛、开曼群岛'),t('None found','没有查到'),br,no_),(t('Comoros (Mwali), St Vincent and the Grenadines','科摩罗（莫埃利岛）、圣文森特和格林纳丁斯'),t('None','没有'),br,t('None','没有'))]))
    w(f'''Sources: {R['bah']} {R['off']} {R['ber']} and the regulators' own pages.

Negative balance protection means you cannot owe the broker money. It matters most on the days in chapter 12. Many brokers promise it in places that do not require it; the promise is then part of the contract, not the law.

## 7. Country by country
''',f'''来源：{R['bah']} {R['off']} {R['ber']}，以及各监管机构网页。

负余额保护，就是你不会倒欠券商钱。它在第 12 章说的那种日子最要紧。不少券商在没有强制规定的地方也承诺这一条，那时它是合同条款，不是法律。

## 7. 逐国说明
''')
    o.append(T(t(['Country or region','Regulator','How it works'],['国家或地区','监管机构','规则']),[(best(c['en'],c['zh']),c.get('regulator',''),c['ruleZh'] if Z else c['ruleEn']) for c in CT]))
    w(f'''# Part III. Getting it back

## 8. Two clocks

A withdrawal has two parts. The broker handles the request. Then a bank, card network or wallet moves the money. Brokers advertise the first clock; you live by the second. These are the times they state.
''',f'''# 第三部分：怎么拿回来

## 8. 两段时间

出金分两段。先是券商处理申请，然后银行、卡组织或电子钱包转账。广告里说的是第一段，你真正在等的是第二段。下面是券商写明的时间。
''')
    o.append(T(t(['Broker','Broker handles the request','Money arrives'],['券商','券商处理申请','到账']),[(N[s],(b if Z else a),(d if Z else c)) for s,a,b,c,d in WD]))
    w(f'''**The cut-off hour is worth more than the slogan.** Several brokers work on Sydney or Cyprus time. AEST is two hours ahead of Beijing and Singapore and three ahead of Bangkok, Jakarta and Hanoi, so a 13:00 AEST cut-off is 11:00 in Singapore and 10:00 in Bangkok. Ask after lunch and you wait for the next business day. Sydney puts its clocks forward from October to April, which can move the cut-off an hour earlier for you.

**Money goes back the way it came.** Card deposits return to the card first, USDT to the wallet it came from. Profit often takes a different route, usually a bank wire. Choosing a deposit method is choosing a withdrawal method.

## 9. The fees around the account

Most brokers charge nothing to withdraw. These are the exceptions and limits:
''',f'''**截止时间比宣传语值钱。** 好几家券商按悉尼或塞浦路斯时间办公。AEST（澳大利亚东部标准时间）比北京和新加坡早两个小时，比曼谷、雅加达、河内早三个小时。13:00（AEST）截止，就是北京时间上午 11 点、曼谷上午 10 点。午饭后才申请，就要等下一个工作日。悉尼每年 10 月到次年 4 月用夏令时，换算过来可能再早一个小时。

**钱从哪来，回哪去。** 刷卡入的先退回卡上，USDT 入的退回原来的钱包；利润常常走另一条路，多半是银行电汇。选入金方式，其实就是在选出金方式。

## 9. 账户周边的收费

多数券商出金不收费。下面是例外和门槛：
''')
    o.append(T(t(['Broker','Withdrawal fee'],['券商','出金费']),[(N[s],b if Z else a) for s,a,b in FEE]))
    w('An account left alone can cost money too:','账户放着不动，也可能收钱：'); o.append(T(t(['Broker','Charge for an idle account'],['券商','闲置账户收费']),[(N[s],b if Z else a) for s,a,b in IDLE]))
    w(f'''# Part IV. What a trade costs

## 10. Getting in and out

One standard lot is 100 ounces, so a spread of $0.10 costs $10. Two outside tests are shown. They ran on different days and hours, so compare within a table, never across.

**Low-spread accounts.** Live accounts, one reading a second, 30 November to 11 December 2026 {R['cfb']}.
''',f'''# 第四部分：做一手要花多少

## 10. 进场和出场

一标准手是 100 盎司，点差 0.10 美元就是 10 美元。下面两次外部测试，日子和时段都不同，只能在同一张表里比，不能跨表比。

**低点差账户。** 真实账户，每秒一次，2026 年 11 月 30 日至 12 月 11 日 {R['cfb']}。
''')
    o.append(img('entry-cost',t('Entry cost by broker','各家进场成本')))
    o.append(T(t(['Broker','Account','Spread, $ per oz','Commission, $','Total, $ per lot'],['券商','账户','点差（美元/盎司）','来回佣金（美元）','一手合计（美元）']),[(a,k,f'{s:.4f}',c,f'{x:.2f}') for a,k,s,c,x in RAW]))
    w(f'''**Standard accounts, no commission.** Live accounts, the same 511 minutes on 9 July 2026, without the Asian session or the daily close {R['rin']}. The middle value is ${sm:.1f} a lot.
''',f'''**标准账户，不收佣金。** 真实账户，2026 年 7 月 9 日同一段 511 分钟，没有测亚洲时段和每日收盘前后 {R['rin']}。中间值是一手 {sm:.1f} 美元。
''')
    o.append(T(t(['Broker','Spread, $ per oz','Total, $ per lot'],['券商','点差（美元/盎司）','一手合计（美元）']),[(a,f'{s:.3f}',f'{s*100:.1f}') for a,s in STD]))
    cl=sorted(x[4] for x in RAW); 
    w(f'''**The field has closed up.** Seven of the {len(RAW)} low-spread accounts sit between $13.93 and $19.04, a gap of about $5 on a position worth $358,000. Brokers that still advertise "from 0.0" are describing the spread, not the bill.

## 11. Keeping the trade overnight

Most gold traders pay to hold a long position past 17:00 New York time. The charge follows US interest rates and each broker's own margin on top. Wednesday night usually counts three times.
''',f'''**大家已经挨得很近。** {len(RAW)} 个低点差账户里，有 7 个落在 13.93 到 19.04 美元之间，差距约 5 美元，而这笔仓位值 35.8 万美元。还在宣传「0.0 起」的券商，说的是点差，不是账单。

## 11. 把单子拿过夜

多数人做多黄金，拿过纽约时间 17:00 就要付钱。这笔费用跟着美国利率走，再加上券商自己的加价。周三那晚通常算三晚。
''')
    o.append(img('night-cost',t('Overnight cost','过夜费')))
    o.append(T(t(['Broker','One lot long, $ per night','Lowest to highest','Measured'],['券商','一手多单（美元/晚）','最低到最高','数据日期']),[(N[s],f'{v:g}',r,d[Z]) for s,v,r,d,_ in NI]))
    pf=[(t('In and out the same day','当天进出'),40,0),(t('Held three nights','拿三晚'),8,24),(t('Held a month','拿一个月'),1,30)]
    rows=[]
    for a,n,k in pf:
        e=n*rm/10; h=k*nm/10; rows.append((a,n,k,f'{e:.0f}' if e>=10 else f'{e:.1f}',f'{h:.0f}',f'{e+h:.0f}',f'{h/(e+h)*100:.0f}%'))
    w(f'''**Three traders, one month, 0.1 lot.** Using the middle values above, ${rm:.2f} to enter and leave and ${nm:.0f} a night per full lot:
''',f'''**三种做法，同样一个月，都做 0.1 手。** 用上面的中间值算，一手进出 {rm:.2f} 美元，一晚 {nm:.0f} 美元：
''')
    o.append(T(t(['Style','Trades','Nights','Entry, $','Nights, $','Total, $','Share of the nights'],['做法','单数','过夜数','进出（美元）','过夜（美元）','合计（美元）','过夜占比']),rows))
    w(f'''The same account can be the right one for the first trader and the wrong one for the third. Someone who closes every day should look at chapter 10. Someone who holds should look at this chapter first, and at swap-free terms: Exness and HFM, for example, publish swap-free conditions for gold, with limits on how they are used.

# Part V. The big days

## 12. How much room a small account has

The broker starts closing trades when equity falls to a set share of the margin in use. Published levels:
''',f'''同一个账户，对第一种人合适，对第三种人可能就不合适。每天都平仓的人，看第 10 章；拿单的人，先看这一章，再看免隔夜利息的条件。比如 Exness 和 HFM 都公布了黄金的免息条件，同时写明了使用限制。

# 第五部分：大行情那天

## 12. 小账户能扛多远

净值跌到已用保证金的某个比例，券商就开始平仓。各家公布的比例：
''')
    o.append(T(t(['Broker','Stop-out level'],['券商','强平线']),[(a,f'{p}%') for a,p,_ in SO]))
    w(f'''Traders compare these levels a lot. They matter less than the lot size. With $1,000, gold at $3,580 and leverage of 1:500, this is the move against you, in dollars per ounce, that closes the trade:
''',f'''这个比例常被拿来比较，其实没有手数重要。1,000 美元的账户，金价 3,580 美元，杠杆 1:500，金价反着走多少美元会被平仓：
''')
    o.append(T([t('Lots','手数'),*(t(f'Stop-out {s}%',f'强平线 {s}%') for s in(0,20,30,50))],[(f'{l:g}',*(f'${room(l,s):.0f}' if not Z else f'{room(l,s):.0f} 美元' for s in(0,20,30,50))) for l in LOTS]))
    o.append(img('room',t('Room before stop-out','强平前的空间')))
    w(f'''Gold's daily range averaged $102 in the first 14 sessions of December and about $132 from January to July {R['rng']}. At 0.1 lot, one average December day against you uses up the account. At 0.5 lot it takes a fifth of a day. Under the 20:1 cap of the UK, the EU and Australia the same account could not open 0.1 lot at all: the margin would be $1,790.

## 13. What changes around the news

Three brokers publish what they do to gold leverage around major releases. Exness raises the margin, working out at 1:200 to 1:1000 {R['exn']}. EBC caps leverage at 1:100 around US jobs, inflation and Federal Reserve decisions {R['ebc']}. XM states that its leverage stays the same {R['xm']}. A higher margin on an open trade has the same effect as a smaller account, and it arrives shortly before the move.

## 14. Gold at the weekend

In April CMC Markets opened a weekend gold contract. In July Vantage started a round-the-clock one and CME moved its one-ounce future to seven days; VT Markets followed in August {R['wk']}. These are separate contracts with their own price, spread and margin, not longer hours for the usual XAUUSD. A weekend contract can limit a Monday gap. It also gives up the two days on which nothing used to happen to an account.

# Part VI. 2027

## 15. Dates and rules to watch

| When | What |
|---|---|
| 27 Jan, 17 Mar, 28 Apr, 9 Jun, 28 Jul, 15 Sep, 17 Nov | Federal Reserve decisions {R['fomc']} |
| 8 Jan, 5 Feb, 5 Mar, 2 Apr, 7 May, 4 Jun | US jobs report, first half |
| In force since 1 Dec 2026 | New UK rules on who counts as a professional client {R['ps']} |
| Announced, no date | New Polish limits on CFDs {R['knf']} |
| Consultation closed 25 Sep 2026 | Bahamas changes to retail margin rules {R['off']} |

## 16. Eight questions for any broker

1. What is the full name of the company on my agreement?
2. Which regulator supervises that company, and does the register show the same name, number and website?
3. Does it owe me negative balance protection by law or by contract?
4. What hour is the withdrawal cut-off in my time zone?
5. Will my money come back by the method I am about to use?
6. What does one lot cost to open and close, in dollars, at the hours I trade?
7. What does one lot cost to hold for a night, and for how many nights is it free, if at all?
8. What happens to my margin before a big release, and at what level are my trades closed?

The first two take two minutes with the [licence check]({pr}/brokers/check).

# The brokers, one by one

''',f'''12 月前 14 个交易日，黄金平均每天从高到低走 102 美元；1 月到 7 月平均约 132 美元 {R['rng']}。做 0.1 手，12 月里平均一天的反向行情就能把账户用光；做 0.5 手，只要五分之一天。在英国、欧盟、澳大利亚的 20 倍上限下，同样的账户连 0.1 手都开不了：保证金要 1,790 美元。

## 13. 数据公布前后会变什么

有三家写明了大数据前后怎么处理黄金杠杆。Exness 提高保证金，折算下来是 1:200 到 1:1000 {R['exn']}。EBC 在非农、通胀和美联储决议前后，杠杆最高 1:100 {R['ebc']}。XM 写明杠杆不变 {R['xm']}。手里有单的时候提高保证金，效果等于账户变小，而且就发生在行情来之前。

## 14. 周末的黄金

4 月，CMC Markets 开了周末黄金合约。7 月，Vantage 推出全天候合约，CME 也把一盎司期货改成七天交易；8 月 VT Markets 跟进 {R['wk']}。这些是单独的合约，有自己的价格、点差和保证金，不是平常的 XAUUSD 延长了时间。周末合约可以挡一挡周一的跳空，代价是账户没有了那两天什么都不会发生的日子。

# 第六部分：2027 年

## 15. 要留意的日子和规则

| 时间 | 事情 |
|---|---|
| 1 月 27 日、3 月 17 日、4 月 28 日、6 月 9 日、7 月 28 日、9 月 15 日、11 月 17 日 | 美联储决议 {R['fomc']} |
| 1 月 8 日、2 月 5 日、3 月 5 日、4 月 2 日、5 月 7 日、6 月 4 日 | 美国非农，上半年 |
| 2026 年 12 月 1 日起生效 | 英国关于谁算专业客户的新规 {R['ps']} |
| 已宣布，日期未定 | 波兰对差价合约的新限制 {R['knf']} |
| 2026 年 9 月 25 日征求意见结束 | 巴哈马修改散户保证金规则 {R['off']} |

## 16. 问任何一家券商的八个问题

1. 我的协议上，公司全名是什么？
2. 哪个监管机构管这家公司？登记库里的名称、编号、网址是不是一样？
3. 负余额保护，是法律规定的，还是合同里承诺的？
4. 出金截止时间，换成我这里是几点？
5. 我准备用的入金方式，能不能原路出金？
6. 在我交易的时段，做一手一进一出花多少美元？
7. 一手拿一晚多少钱？有没有免息，免几晚？
8. 大数据之前保证金会不会变？跌到多少会被平仓？

前两个问题，用[牌照查询]({pr}/brokers/check)两分钟就能答。

# 逐家档案

''')
    for b in B:
        es=[f"{e['name']} ({code(e['regulator'])}{', '+e['licence'] if e.get('licence') else ''}{t(', professional or non-retail only','，不服务散户') if e.get('retail') is False else ''})" for e in b['entities']]
        m=b.get('minDepositUsd'); pf=J.join(own(0) if p=='Own' else p for p in b['platforms'])
        ln=[]
        if b.get('founded'): ln.append(t(f"Founded {b['founded']}",f"{b['founded']} 年成立"))
        if b.get('hq'): ln.append(HQ[b['hq']] if Z else b['hq'])
        if b.get('listed'): ln.append(t('listed, ','上市公司，')+b['listed'])
        o.append(f"**{link(b)}**"+((t('. ','。')+('，' if Z else ', ').join(ln)) if ln else '')+t('.','。')+(t(f" First deposit from ${m}.",f"首次入金 {m} 美元起。") if m else '')+t(f" Platforms: {pf}.",f"平台：{pf}。")+'  \n'+t('Companies: ','公司：')+'; '.join(es)+t('.','。')+'\n')
    w(f'''# How this paper was made

**Selection.** {len(B)} international brokers with enough public data to check. It is not a list of recommendations, and absence means nothing. Names that appear only in the two cost tests, such as Fintrix or RoboForex, come from those tests.

**Companies and licences.** Taken from the brokers' legal pages and the regulators' registers, mostly on 22 December 2026. For ACY Securities, FBS, FxPro, Octa, PU Prime and TMGM we relied on reviews and press reports; check those numbers on the register before you use them. The data file gives the date and one source for each.

**Withdrawals and fees.** Stated by the brokers or quoted in published reviews. We did not measure them.

**Costs.** From the two tests named above. Both publishers earn money from brokers. We used them because they describe what they did. Overnight charges come from several sources and dates, which is why the table shows the date.

**Calculations.** Middle values are medians. The programs that produce every table and chart are in the repository, so anyone can run them again.

**Who wrote it.** Lin and her team in Singapore trade gold at EBC Financial Group, one of the brokers in this paper. The EBC overnight figure comes from that account. Neither outside test covers EBC spreads, so EBC is missing from both cost tables. Some links on {U[8:]} are affiliate links: if you open an account through them, the site may earn a commission at no extra cost to you.

**What is not here.** This edition does not list complaints, fines or warnings against individual brokers. Missing figures are left out, not estimated.

**Corrections.** Open an issue with a link to the source. Corrections are dated in the change log.

# Words used

| | |
|---|---|
| CFD | A contract that pays the difference between two prices. You never own the gold. |
| Lot | 100 ounces of gold. 0.01 lot is one ounce. |
| Spread | The gap between the buying and the selling price. |
| Overnight charge, swap | What you pay, or sometimes receive, for holding a trade past 17:00 New York time. |
| Margin | The part of your money set aside while a trade is open. |
| Equity | What the account is worth right now, open trades included. |
| Stop-out | The point at which the broker closes your trades for you. |

# Sources

'''+'\n'.join(f'{i}. [{a}]({u})' for i,(a,u) in enumerate(SRC,1))+f'''

# Use and citation

Text, charts and data are free to reuse under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please credit "Lin Trades Gold" with a link to [{U[8:]}]({U}).

> Lin Trades Gold (2027). *Global Gold and Forex Broker White Paper 2027*. Edition 1.0. {U}

This paper is for information. It is not investment advice.
''',f'''# 这份白皮书怎么做的

**选了谁。** {len(B)} 家公开资料够核对的国际券商。这不是推荐名单，没列进来也不说明什么。只在两次费用测试里出现的名字，比如 Fintrix、RoboForex，来自那两次测试。

**公司和牌照。** 来自券商的法律页面和监管机构登记库，多数在 2026 年 12 月 22 日核对。ACY Securities、FBS、FxPro、Octa、PU Prime 和 TMGM 用的是评测和媒体报道，使用前请到登记库再核一次。数据文件里，每一条都写了日期和一个来源。

**出金和收费。** 券商写明的，或公开评测里引用的，不是我们测的。

**费用。** 来自上面两次测试。这两家网站都从券商赚钱；用它们，是因为它们写明了怎么测。过夜费来自几个来源、几个日期，所以表里写了日期。

**计算。** 中间值都是中位数。生成每张表、每张图的程序都在仓库里，谁都可以重跑一遍。

**谁写的。** Lin 和她在新加坡的团队，黄金在 EBC Financial Group 交易，它也是本报告里的一家券商。EBC 的过夜费来自这个账户。两次外部测试都没有测 EBC 的点差，所以两张费用表里没有它。{U[8:]} 上的部分链接是推广链接：你通过这些链接开户，网站可能获得佣金，你不用多付钱。

**没有写什么。** 这一版没有列出针对单家券商的投诉、罚款和警示。没有的数字就不写，不估。

**更正。** 请附上来源链接提交 issue。更正会带日期写进更新记录。

# 用到的词

| | |
|---|---|
| 差价合约（CFD） | 按两个价格的差额结算的合约，你并不拥有黄金。 |
| 手 | 100 盎司黄金。0.01 手是 1 盎司。 |
| 点差 | 买价和卖价之间的差。 |
| 过夜费、隔夜利息 | 单子拿过纽约时间 17:00 要付的钱，有时是收到的钱。 |
| 保证金 | 开着单子时被占用的那部分钱。 |
| 净值 | 账户此刻值多少，包括没平的单子。 |
| 强平 | 券商替你平仓的那个点。 |

# 来源

'''+'\n'.join(f'{i}. [{a}]({u})' for i,(a,u) in enumerate(SRC,1))+f'''

# 引用

文字、图表和数据可以按 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 自由使用，请注明「Lin Trades Gold」并链接到 [{U[8:]}]({pr})。

> Lin Trades Gold（2027），《2027 全球黄金外汇券商白皮书》，1.0 版，{U}

本报告只提供信息，不是投资建议。
''')
    return addnext('\n'.join(o),Z)

def landing(l):
    Z=l=='zh'; t=lambda a,b:b if Z else a; p=U+('/zh-CN' if Z else ''); d='zh-CN' if Z else 'en'; pdf=f'pdf/Gold-Broker-White-Paper-2027-{d}.pdf'; q=f'{24*nm/10/(24*nm/10+8*rm/10)*100:.0f}'
    btn=lambda n,u,a:f'<a href="{u}"><img src="assets/btn-{n}-{l}.png" height="44" alt="{a}"></a>'
    ch=lambda n,a:f'<img src="charts/{n}-{l}.svg" width="100%" alt="{a}">'
    tools=[('brokers/check','Licence check','券商牌照查询','Which company and which regulator stand behind a broker','一家券商背后是哪家公司、谁在管'),('brokers/match','Broker finder','券商匹配','Answer a few questions, see the brokers that fit your country','答几个问题，看哪些券商适合你的国家'),('tools/spread','Spread cost','点差成本','What the spread costs on your lot size','按你的手数，点差折合多少美元'),('tools/swap','Overnight cost','过夜费','What you pay for each night','每晚要付多少'),('tools/margin','Margin','保证金','How much money one trade ties up','一笔单子占用多少钱'),('tools/position-size','Position size','仓位大小','How many lots fit your account','你的账户适合做几手'),('gold-price','Gold price','实时金价','Live price in your currency','按你的货币看金价'),('calendar','Calendar','财经日历','Jobs, inflation and Fed dates','非农、通胀和美联储日期')]
    x=f"""<a href="{p}"><img src="assets/banner-{l}.png" width="100%" alt="{t('Global Gold and Forex Broker White Paper 2027, by Lin Trades Gold','2027 全球黄金外汇券商白皮书，Lin Trades Gold 发布')}"></a>

<p align="center">{btn('read',d+'/README.md',t('Read the paper','在线阅读'))} {btn('pdf',pdf,t('Download the PDF','下载 PDF'))} {btn('site',p,t('Visit xaulx.com','打开 xaulx.com'))}</p>

<p align="center">{t('English · <a href="README.zh-CN.md">简体中文</a>','<a href="README.md">English</a> · 简体中文')}</p>

# {t('Global Gold and Forex Broker White Paper 2027','2027 全球黄金外汇券商白皮书')}

"""
    x+=t(f"""**Who holds the money, how it comes back, and what a gold trade really costs.**

{len(B)} brokers, {nent} companies, {nreg} regulators, {len(CT)} countries and regions. Data as of 31 December 2026. Published by [Lin Trades Gold]({p}).

## What we found

**Gold is now the industry.** Metals made up about 77% of retail CFD volume in 2026.

**The licence is in one place, the contract in another.** {len(strong)} of {len(I)} broker groups run a strictly regulated retail company. International clients sign with a different one, in one of {len(places)} small jurisdictions.

{ch('contract-places','Where the contract company sits')}

**In {len(nolic)} of {len(CT)} countries and regions, none of the {len(B)} brokers has a locally licensed retail company.**

**One night costs more than three entries.** Middle values: ${rm:.2f} to open and close one lot, ${nm:.0f} to hold it overnight. For a trade held three nights, about {q}% of the cost is the nights.

{ch('night-cost','One night costs more than getting in and out')}

**On a $1,000 account, 0.5 lot is closed out when gold moves ${room(.5,30):.0f} against you.** The average day in December 2026 was $102.

[Read the full paper]({d}/README.md)

## Use the tools on xaulx.com
""",f"""**钱放在哪、怎么拿回来、做一手黄金到底花多少钱。**

{len(B)} 家券商，{nent} 家公司，{nreg} 个监管机构，{len(CT)} 个国家和地区。数据截至 2026 年 12 月 31 日。发布方：[Lin Trades Gold]({p})。

## 主要发现

**黄金就是这一行。** 2026 年，金属占散户差价合约成交量的约 77%。

**牌照在一处，合同在另一处。** {len(I)} 家券商集团里，{len(strong)} 家有受严格监管的散户公司；国际客户签的是另一家，开在 {len(places)} 个小型司法管辖区之一。

{ch('contract-places','签约公司开在哪')}

**{len(CT)} 个国家和地区里，有 {len(nolic)} 个，这 {len(B)} 家券商没有一家在当地有持牌的散户公司。**

**拿一晚，比进出三次还贵。** 中间值：一手一进一出 {rm:.2f} 美元，拿一晚 {nm:.0f} 美元。拿三晚的单子，约 {q}% 的成本是过夜费。

{ch('night-cost','拿一晚，比一进一出还贵')}

**1,000 美元的账户做 0.5 手，金价反着走 {room(.5,30):.0f} 美元就被平仓。** 2026 年 12 月平均一天走 102 美元。

[阅读全文]({d}/README.md)

## 在 xaulx.com 上用这些工具
""")
    x+=T(t(['Tool','What it answers'],['工具','能回答什么']),[(f'[{c if Z else b}]({p}/{a})',f if Z else e) for a,b,c,e,f in tools])
    x+=t(f"""
Broker reviews: {' · '.join(f"[{b['name']}]({p}/brokers/{b['slug']})" for b in B if b['slug'] not in NOPAGE)}

By country: {' · '.join(f"[{c['en']}]({p}/brokers/best/{c['slug']})" for c in CT)}

## Files

| | |
|---|---|
| [`en/`](en/README.md), [`zh-CN/`](zh-CN/README.md) | The full paper, English and Chinese |
| [`pdf/`](pdf) | Both versions as PDF |
| [`data/`](data) | Nine CSV files: {nent} companies with licence numbers, local licences by country, withdrawal times, fees, costs, overnight charges, stop-out levels, gold by month |
| [`charts/`](charts) | Charts in both languages, SVG and PNG |
| [`build.py`](build.py), [`charts.py`](charts.py), [`make_pdf.py`](make_pdf.py) | The programs that produce every table, chart and PDF |

Brokers are listed by name. There is no ranking, no score and no price forecast. Found an error? [Open an issue](../../issues/new/choose) with a link to the source.

## Cite

> Lin Trades Gold (2027). *Global Gold and Forex Broker White Paper 2027*. Edition 1.0. {U}

Text, charts and data: [CC BY 4.0](LICENSE). Credit "Lin Trades Gold" with a link to [{U[8:]}]({U}).

<sub>Lin and her team trade gold at EBC Financial Group, one of the brokers in this paper. Some links on {U[8:]} are affiliate links: if you open an account through them, the site may earn a commission at no extra cost to you. This paper is for information and is not investment advice.</sub>
""",f"""
券商评测：{' · '.join(f"[{b['name']}]({p}/brokers/{b['slug']})" for b in B if b['slug'] not in NOPAGE)}

按国家和地区看：{' · '.join(f"[{c['zh']}]({p}/brokers/best/{c['slug']})" for c in CT)}

## 文件

| | |
|---|---|
| [`zh-CN/`](zh-CN/README.md)、[`en/`](en/README.md) | 白皮书全文，中文和英文 |
| [`pdf/`](pdf) | 两个版本的 PDF |
| [`data/`](data) | 九份数据表：{nent} 家公司和牌照号、各国持牌情况、出金时间、收费、成本、过夜费、强平线、逐月金价 |
| [`charts/`](charts) | 中英两套图表，SVG 和 PNG |
| [`build.py`](build.py)、[`charts.py`](charts.py)、[`make_pdf.py`](make_pdf.py) | 生成全部表格、图表和 PDF 的程序 |

券商按名称排列，不排名，不打分，不预测金价。发现错误，请附上来源[提交 issue](../../issues/new/choose)。

## 引用

> Lin Trades Gold（2027），《2027 全球黄金外汇券商白皮书》，1.0 版，{U}

文字、图表和数据按 [CC BY 4.0](LICENSE) 使用，请注明「Lin Trades Gold」并链接到 [{U[8:]}]({p})。

<sub>Lin 和她的团队在 EBC Financial Group 交易黄金，它也是本报告里的一家券商。{U[8:]} 上的部分链接是推广链接：你通过这些链接开户，网站可能获得佣金，你不用多付钱。本报告只提供信息，不是投资建议。</sub>
""")
    return x
open('README.md','w').write(landing('en')); open('README.zh-CN.md','w').write(landing('zh'))
open('en/README.md','w').write(report('en')); open('zh-CN/README.md','w').write(report('zh'))
import re
for p in('en','zh-CN'): print(p,len(re.sub(r'\s+',' ',open(p+'/README.md').read()).split()) if p=='en' else len(re.findall(r'[\u4e00-\u9fff]',open(p+'/README.md').read())))
print(len(B),nent,nreg,len(CT),len(I),len(strong),places,len(nolic),locn,len(fast),len(WD),rm,sm,nm)
