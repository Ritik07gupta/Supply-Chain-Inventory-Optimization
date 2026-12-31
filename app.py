import pandas as pd
import plotly.express as px
import streamlit as st
from analytics import load_data, metrics, grouped, filter_data

st.set_page_config(page_title="Supply Chain & Inventory Optimization", page_icon="📦", layout="wide")
NAVY="#101827"; PANEL="#1e293b"; TEAL="#15b8a6"; TEXT="#e4edf8"; MUTED="#a6b6cb"
STATUS={"Normal Stock":TEAL,"High Stock":"#38bdf8","Low Stock":"#fbbf24","Out of Stock":"#f87171"}
INSPECTION={"Pass":TEAL,"Pending":"#fbbf24","Fail":"#f87171"}
st.markdown("""
<style>
.stApp {background:#101827;color:#e4edf8}
[data-testid="stSidebar"] {background:#172235}
[data-testid="stHeader"] {background:#101827}
[data-testid="stMetric"] {background:#1e293b;border-radius:10px;padding:14px}
[data-testid="stMetricValue"] {color:#4ed9c6;font-weight:700}
[data-testid="stMetricLabel"] {color:#d7e3f1}
.block-container {padding-top:2.1rem;padding-bottom:2rem;max-width:1600px}
</style>
""",unsafe_allow_html=True)

@st.cache_data
def data():
    return load_data()

df=data()
PAGES=["Executive Overview","Inventory & Risk","Supplier & Logistics"]
page=st.sidebar.radio("Report page",PAGES,key="page")
FILTERS={"product_type":"Product category","supplier_name":"Supplier","location":"Location",
         "abc_category":"ABC class","inventory_status":"Stock status",
         "transportation_modes":"Transport mode","shipping_carriers":"Carrier",
         "inspection_results":"Inspection result"}
def reset():
    for field in FILTERS:
        st.session_state["filter_"+field]=[]
st.sidebar.markdown("### Filters")
st.sidebar.button("Clear all filters",on_click=reset,width="stretch")
selected={}
for field,label in FILTERS.items():
    selected[field]=st.sidebar.multiselect(label,sorted(df[field].unique()),key="filter_"+field,
                                          placeholder="All")
view=filter_data(df,selected)
st.sidebar.divider()
st.sidebar.caption("Source: SQL-processed SKU snapshot. Filter selections apply to every page.")
st.sidebar.markdown("[SQL scripts & native Power BI report](https://github.com/Ritik07gupta/Supply-Chain-Inventory-Optimization)")

st.caption("SUPPLY CHAIN / INVENTORY INTELLIGENCE")
st.title(page)
st.caption(f"{len(view):,} of {len(df):,} SKU records  •  Portfolio dashboard by Ritik Gupta")
if view.empty:
    st.warning("No SKUs match these filters. Clear a filter or use Clear all filters.")
    st.stop()
m=metrics(view)

def kpis(spec):
    for c,(key,label,fmt) in zip(st.columns(len(spec)),spec):
        val=m[key]
        c.metric(label,fmt.format(val) if pd.notna(val) else "—",border=True)

def bar(dimension,measure,title,*,horizontal=True,colors=None,percent=False,source=None):
    g=grouped(view if source is None else source,dimension,measure).sort_values("value",ascending=horizontal)
    if percent: g["value"]*=100
    f=px.bar(g,x="value" if horizontal else dimension,y=dimension if horizontal else "value",
             orientation="h" if horizontal else "v",color=dimension if colors else None,
             color_discrete_map=colors or {},color_discrete_sequence=[TEAL],text="value")
    f.update_traces(texttemplate="%{text:.2f}%" if percent else "%{text:,.3s}",
                    textposition="auto",cliponaxis=False)
    f.update_layout(showlegend=False,xaxis_title=None,yaxis_title=None)
    if percent:
        f.update_xaxes(ticksuffix="%") if horizontal else f.update_yaxes(ticksuffix="%")
    return style(f,title)

def donut(dimension,title,colors):
    g=grouped(view,dimension,"Total SKUs")
    f=px.pie(g,values="value",names=dimension,hole=.64,color=dimension,color_discrete_map=colors)
    f.update_traces(textinfo="percent",textposition="inside")
    f.add_annotation(text=f"<b>{len(view)}</b><br>SKUs",showarrow=False,x=.5,y=.5,font=dict(size=18,color=TEXT))
    return style(f,title)

def style(fig,title):
    fig.update_layout(title=dict(text=title,font=dict(size=17,color=TEXT)),
        paper_bgcolor=PANEL,plot_bgcolor=PANEL,font=dict(color=TEXT,size=12),
        margin=dict(l=20,r=25,t=54,b=20),height=315,
        legend=dict(orientation="h",y=-.12,x=0),hoverlabel=dict(bgcolor=NAVY))
    fig.update_xaxes(gridcolor="#334155",zeroline=False,automargin=True)
    fig.update_yaxes(gridcolor="#334155",zeroline=False,automargin=True)
    return fig

def chart(col,fig):
    with col:
        st.plotly_chart(fig,width="stretch",config={"displaylogo":False,"displayModeBar":False})

if page==PAGES[0]:
    kpis([("Total Revenue","Recorded revenue","{:,.2f}"),("Total Products Sold","Units sold","{:,}"),
          ("Total SKUs","Unique SKUs","{:,}"),("Total Stock","Stock units","{:,}"),
          ("Total Suppliers","Suppliers","{:,}"),("Average Defect Rate","Avg. defect rate","{:.2%}")])
    a,b=st.columns(2)
    chart(a,bar("product_type","Total Revenue","Recorded revenue by category"))
    chart(b,donut("inventory_status","Stock status • SKU count",STATUS))
    a,b=st.columns(2)
    chart(a,bar("supplier_name","Total Revenue","Recorded revenue by supplier",horizontal=False))
    chart(b,bar("abc_category","Total Revenue","Recorded revenue by ABC class",horizontal=False))
    st.info(f"{m['At Risk SKUs']:,} selected SKUs need stock review ({m['Inventory Risk Percentage']:.1%}); "
            f"ABC class A contributes {m['ABC A Revenue']:,.2f} in recorded revenue.")
elif page==PAGES[1]:
    kpis([("Stock Retail Value","Stock retail value","{:,.2f}"),("At Risk SKUs","SKUs for review","{:,}"),
          ("Low Stock SKUs","Low stock","{:,}"),("Out of Stock SKUs","Out of stock","{:,}"),
          ("Inventory Risk Percentage","Share for review","{:.2%}"),("High Stock SKUs","High stock","{:,}")])
    a,b,c=st.columns(3)
    chart(a,bar("inventory_status","Total SKUs","SKU distribution by stock status",colors=STATUS))
    chart(b,bar("abc_category","Revenue of Review SKUs","Review SKU revenue by ABC class"))
    chart(c,bar("product_type","Stock Retail Value","Retail stock value by category",horizontal=False))
    st.subheader("SKU action list")
    only=st.toggle("Show only SKUs requiring review")
    action=view[view.inventory_action.eq("Review Required")] if only else view
    action=action.sort_values(["stock_levels","sku"])
    cols={"sku":"SKU","product_type":"Category","abc_category":"ABC","supplier_name":"Supplier",
          "inventory_status":"Stock status","inventory_action":"Action","stock_levels":"Stock units",
          "products_sold":"Units sold","revenue_generated":"Recorded revenue","stock_retail_value":"Retail stock value"}
    tbl=action[list(cols)].rename(columns=cols)
    def stock_style(v):
        return "background-color:#991b1b;color:white" if v==0 else ("background-color:#854d0e;color:white" if v<=20 else "")
    st.dataframe(tbl.style.map(stock_style,subset=["Stock units"]).format({"Recorded revenue":"{:,.2f}","Retail stock value":"{:,.2f}"}),
                 hide_index=True,width="stretch",height=300)
    st.download_button("Download SKU action list",action.to_csv(index=False),"sku_action_list.csv","text/csv")
    st.caption("Low stock: 1–20 units; out of stock: 0; high stock: >70. These are illustrative review thresholds, not forecast stockout probabilities or validated reorder points.")
else:
    kpis([("Total Shipping Cost","Shipping cost","{:,.2f}"),("Average Shipping Time","Avg. shipping time","{:.2f}"),
          ("Average Lead Time","Avg. lead time","{:.2f}"),("Average Defect Rate","Avg. defect rate","{:.2%}"),
          ("Inspection Pass Rate","Inspection pass share","{:.2%}")])
    a,b=st.columns(2)
    chart(a,bar("supplier_name","Average Defect Rate","Avg. defect rate by supplier",percent=True))
    chart(b,bar("transportation_modes","Average Shipping Time","Avg. shipping time by mode"))
    a,b=st.columns(2)
    chart(a,bar("shipping_carriers","Total Shipping Cost","Shipping cost by carrier",horizontal=False))
    chart(b,donut("inspection_results","Inspection result mix",INSPECTION))
    st.subheader("Supplier comparison")
    keys=["Total SKUs","Average Lead Time","Average Defect Rate","Inspection Pass Rate","Total Shipping Cost"]
    comparison=pd.DataFrame([{"Supplier":s,**{k:metrics(g)[k] for k in keys}}
                             for s,g in view.groupby("supplier_name")]).sort_values("Average Defect Rate")
    st.dataframe(comparison.style.format({"Average Lead Time":"{:.2f}","Average Defect Rate":"{:.2%}",
                "Inspection Pass Rate":"{:.2%}","Total Shipping Cost":"{:,.2f}"}),hide_index=True,width="stretch")
    st.caption("Unweighted SKU-level averages. Inspection pass share includes pending records in the denominator. Promised delivery dates are unavailable; no on-time delivery rate is calculated.")

st.divider()
st.download_button("Download filtered data",view.to_csv(index=False),"supply_chain_filtered.csv","text/csv")
st.caption("SQL-processed snapshot • No date series; currency and time units are unspecified. Retail stock value is not inventory acquisition cost.")
