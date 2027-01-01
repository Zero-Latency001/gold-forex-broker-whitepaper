import json,matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'font.family':['Noto Sans CJK SC'],'svg.fonttype':'path','font.size':10.5,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#c9d3e3','xtick.color':'#33415c','ytick.color':'#33415c','text.color':'#16233b','axes.labelcolor':'#33415c'})
D,M,L='#0b3d91','#2f7de1','#a9c8f5'; INK='#16233b'
def fin(f,ax,n,l,t,src,grid='x'):
    ax.set_title(t,loc='left',fontsize=13,fontweight='bold',color=INK,pad=14); ax.grid(axis=grid,color='#e6ecf5',lw=.8); ax.set_axisbelow(True); ax.tick_params(length=0)
    f.text(.01,.005,src,fontsize=8.5,color='#5b6880'); f.tight_layout(rect=(0,.035,1,1)); f.savefig(f'charts/{n}-{l}.svg'); f.savefig(f'charts/{n}-{l}.png',dpi=170); plt.close(f)
def run(x):
  for l in('en','zh'):
    Z=l=='zh'; T=lambda a,b:b if Z else a
    g=x['gold']; f,ax=plt.subplots(figsize=(9,4.6)); m=[r[0] for r in g]; n=len(g)
    ax.bar(range(n),[r[2]-r[3] for r in g],bottom=[r[3] for r in g],width=.5,color=L); ax.plot(range(n),[r[4] for r in g],color=D,lw=2,marker='o',ms=6)
    ax.set_xticks(range(n),[f'{i+1} 月' if Z else m[i][:3] for i in range(n)]); ax.set_ylim(3200,5800); ax.yaxis.set_major_formatter(lambda v,_:f'{v:,.0f}')
    for i in(0,1,10): ax.annotate(f'{g[i][4]:,.0f}',(i,g[i][4]),xytext=(13,4),textcoords='offset points',fontsize=9.5,color=D,fontweight='bold')
    ax.legend([plt.Line2D([],[],color=D,marker='o',lw=2),plt.Rectangle((0,0),1,1,color=L)],[T('Month-end close','月末收盘'),T('High to low of the month','当月最高到最低')],frameon=False,loc='upper right')
    fin(f,ax,'gold-2026',l,T('Gold in 2026: a record in January, a third lower by November','2026 年黄金：1 月创纪录，到 11 月跌掉三分之一'),T('COMEX gold futures, US dollars per ounce, January to November. Source: goldoilprice.com','COMEX 黄金期货，美元/盎司，1 月到 11 月。来源：goldoilprice.com'),'y')
    p=x['places']; f,ax=plt.subplots(figsize=(9,4.4)); y=range(len(p))[::-1]; ax.barh(list(y),[v for *_,v in p],color=M,height=.55); ax.set_yticks(list(y),[T(a,b) for a,b,_ in p]); ax.set_xticks([])
    for i,(a,b,v) in zip(y,p): ax.text(v+.1,i,str(v),va='center',fontweight='bold')
    ax.spines['bottom'].set_visible(False); fin(f,ax,'contract-places',l,T('Where the company that signs international clients is based','给国际客户签约的公司开在哪'),T(f'Number of brokers, {sum(v for *_,v in p)} in total. Saxo has no such company. Source: this report’s data',f'券商数量，共 {sum(v for *_,v in p)} 家；盛宝没有这样的公司。来源：本报告数据'))
    c=x['local']; f,ax=plt.subplots(figsize=(9,7)); y=list(range(len(c)))[::-1]; ax.barh(y,[v for *_,v in c],color=M,height=.55); ax.set_yticks(y,[T(a,b) for a,b,_ in c]); ax.set_xticks([])
    for i,(a,b,v) in zip(y,c): ax.text(v+.15,i,str(v),va='center',fontweight='bold')
    ax.spines['bottom'].set_visible(False); fin(f,ax,'local-licence',l,T('Brokers with a retail company licensed in the country','在当地有持牌散户公司的券商数'),T('Out of 27 brokers. Source: this report’s data','共 27 家券商。来源：本报告数据'))
    r=x['raw']; f,ax=plt.subplots(figsize=(9,5)); y=list(range(len(r)))[::-1]; s=[q[2]*100 for q in r]; k=[q[3] for q in r]
    ax.barh(y,s,color=D,height=.55,edgecolor='white',lw=1.5); ax.barh(y,k,left=s,color=L,height=.55,edgecolor='white',lw=1.5); ax.set_yticks(y,[q[0] for q in r]); ax.set_xticks([])
    for i,q in zip(y,r): ax.text(q[4]+.5,i,f'${q[4]:.2f}',va='center',fontweight='bold')
    ax.spines['bottom'].set_visible(False); ax.legend([T('Spread','点差'),T('Commission','佣金')],frameon=False,ncol=2,loc='lower right'); fin(f,ax,'entry-cost',l,T('What one lot of gold costs to open and close','做一手黄金，一进一出花多少'),T('Low-spread accounts, US dollars per 100 oz, in name order. Source: CompareForexBrokers, 30 Nov – 11 Dec 2026','低点差账户，美元/100 盎司，按名称排列。来源：CompareForexBrokers，2026-11-30 至 12-11'))
    n_=x['night']; f,ax=plt.subplots(figsize=(9,4.8)); y=list(range(len(n_)))[::-1]; ax.barh(y,[v for _,v in n_],color=M,height=.55); ax.set_yticks(y,[a for a,_ in n_]); ax.set_xticks([])
    for i,(a,v) in zip(y,n_): ax.text(v+1,i,f'${v:.0f}',va='center',fontweight='bold')
    ax.axvline(x['rawmed'],color=D,lw=2,ls=(0,(4,3))); ax.text(x['rawmed']+1,len(n_)-.35,T(f'One entry and exit: ${x["rawmed"]:.0f}',f'一进一出：{x["rawmed"]:.0f} 美元'),color=D,fontsize=9.5,fontweight='bold'); ax.set_ylim(-.6,len(n_)+.1)
    ax.spines['bottom'].set_visible(False); fin(f,ax,'night-cost',l,T('One night costs more than getting in and out','拿一晚，比一进一出还贵'),T('One lot long, US dollars per night, in name order; dates differ. Dashed line: middle value of the low-spread test','一手多单，美元/晚，按名称排列，日期不同。虚线：低点差测试的中间值'))
    o=x['room']; f,ax=plt.subplots(figsize=(9,4.2)); y=list(range(len(o)))[::-1]; ax.barh(y,[v for _,v in o],color=M,height=.5); ax.set_yticks(y,[T(f'{a} lot',f'{a} 手') for a,_ in o]); ax.set_xticks([])
    for i,(a,v) in zip(y,o): ax.text(*((v-3,i) if 80<v<102 else (v+2,i)),f'${v:.0f}',va='center',ha='right' if 80<v<102 else 'left',color='white' if 80<v<102 else INK,fontweight='bold')
    ax.axvline(102,color=D,lw=2,ls=(0,(4,3))); ax.text(104,-.42,T('Average day in December: $102','12 月平均一天：102 美元'),color=D,fontsize=9.5,fontweight='bold'); ax.set_ylim(-.65,len(o)-.4); ax.set_xlim(0,max(v for _,v in o)*1.12)
    ax.spines['bottom'].set_visible(False); fin(f,ax,'room',l,T('How far gold can move before a $1,000 account is closed out','1,000 美元的账户，金价走多远会被强平'),T('US dollars per ounce against the trade. Price 3,580, leverage 1:500, stop-out level 30%. Source: our calculation','每盎司不利变动（美元）。金价 3,580，杠杆 1:500，强平线 30%。来源：本报告计算'))
