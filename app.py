import streamlit as st
import plotly.express as px
import pandas as pd
import os
import warnings
warnings.filterwarnings('ignore')

#PAGE CONFIGURATION
st.set_page_config(
    page_title="Nassau Candy Distributor",
    page_icon=":truck:",
    layout="wide",
    initial_sidebar_state="expanded"
    )

#TITLE
st.title(" :bar_chart: Nassau Candy Shipping Analysis  ")
st.markdown('<style>div.block-container{padding-top:2.5rem;}</style>',unsafe_allow_html=True
)
st.markdown("""This dynamic dashboard offers an extensive perspective on the organization's shipping activities by converting unprocessed order and shipment information into practical business insights. 
The goal of this dashboard is to facilitate proactive, data-informed logistics enhancement by consistently tracking shipping performance across production facilities, customer sites, and transportation options.""")

#LOAD DATA
#file_path = "candy.xlsx"

#Load specific sheets
#df_candy = pd.read_excel(file_path, sheet_name="candy")
#df_product = pd.read_excel(file_path, sheet_name="product")

#Merge on a shared column 
#merged_df = df_candy.merge(df_product, on="Product Name", how="left")

#Export to a new Excel file
#merged_df.to_excel("nassau candy.xlsx", index=False)

#READ DATA
df = pd.read_excel("nassau candy.xlsx")
df2 = pd.read_excel(
    "nassau candy.xlsx",
    sheet_name="factories_coordinates")
df = df.merge(
    df2,
    on="Factory",
    how="left"
)
df["Month"] = df["Order Date"].dt.to_period("M").astype(str)

#SHIPPING LEAD TIME (DAYS)
df["Lead_Time"] = (df["Ship Date"] - df["Order Date"]).dt.days

#ROUTES BY FACTORY TO CUSTOMER STATE 
df["Route_State"] = (df["Factory"].astype(str)+ " → "
    + df["State/Province"].astype(str)
)

#ROUTES BY FACTORY TO CUSTOMER REGION 
df["Route_Region"] = (
    df["Factory"].astype(str)
    + " → "
    + df["Country/Region"].astype(str)
)
fdf = df.copy()

#SIDEBAR SECTION
st.sidebar.title(":pushpin: Filters Panel")
st.sidebar.markdown('<style>div.block-container{padding-top:2rem;}</style>',unsafe_allow_html=True)

#DATE RANGE FITLER
startdate, enddate = st.sidebar.date_input(
    "Choose Date",
    [
        df["Order Date"].min(),
        df["Order Date"].max()
    ]
)

#COUNTRY/REGION SELECTOR
region = st.sidebar.multiselect("Choose Region to viualise", 
                                df["Country/Region"].unique(),
                                default= df["Country/Region"].unique()
                                )

#STATE SELECTOR
state = st.sidebar.multiselect("Choose State to visualise", 
                               df["State/Province"].unique(),
                               default=df["State/Province"].unique()
                               )

#Ship mode filter
shipmode = st.sidebar.multiselect("Choose Ship Mode",
                             df["Ship Mode"].unique(),
                              default=df["Ship Mode"].unique()
                            )


#Lead-time threshold slider
lead_threshold = st.sidebar.slider(
    "Choose Lead Time Threshold Days",
    int(df["Lead_Time"].min()),
    int(df["Lead_Time"].max()),
    int(df["Lead_Time"].median())
)

#FILTER DATA
fdf = df[
    (fdf["Order Date"] >= pd.to_datetime(startdate))
    &
    (fdf["Order Date"] <= pd.to_datetime(enddate))
    & 
    (df["Country/Region"].isin(region))
    &
    (df["Ship Mode"].isin(shipmode))
    &
    (df["State/Province"].isin(state))
].copy()

#GROUP SHIPMENTS BY SHIP MODE 

ship_mode_analysis = fdf.groupby(
    "Ship Mode"
).agg(
    Orders=("Order ID", "count"),
    Avg_Lead_Time=("Lead_Time", "mean"),
    Sales=("Sales", "sum"),
    Profit=("Gross Profit", "sum")
).reset_index()

# Region Analysis
region_analysis = fdf.groupby(
    "Region"
).agg(
    Orders=("Order ID","count"),
    Avg_Lead_Time=("Lead_Time","mean")
).reset_index()

# State Analysis
state_analysis = fdf.groupby(
    "State/Province"
).agg(
    Orders=("Order ID","count"),
    Avg_Lead_Time=("Lead_Time","mean")
).reset_index()

# Route Definition & Aggregation

route_summary = fdf.groupby(
    "Route_State"
).agg(
    Total_Shipments=("Order ID","count"),
    Avg_Lead_Time=("Lead_Time","mean"),
    Lead_Time_STD=("Lead_Time","std")
).reset_index()

# DELAY ANALYSIS
threshold = lead_threshold

fdf["Delayed"] = (
    fdf["Lead_Time"] > threshold
).astype(int)

#Delay Frequency by Route
delay_routes = fdf.groupby(
    "Route_State"
).agg(
    Total_Shipments=("Order ID", "count"),
    Delay_Frequency=("Delayed", "mean")
).reset_index()

delay_routes = delay_routes[
    delay_routes["Total_Shipments"] >= 5
]

delay_routes["Delay_Frequency"] = (
    delay_routes["Delay_Frequency"] * 100
)

# ROUTE EFFICIENCY SCORE
max_lt = route_summary["Avg_Lead_Time"].max()
min_lt = route_summary["Avg_Lead_Time"].min()

route_summary["Route_Efficiency_Score"] = (
    (max_lt - route_summary["Avg_Lead_Time"])
    /
    (max_lt - min_lt)
) * 100

# KPI CARDS
st.markdown("## 📈 Key Performance Indicators")

col1, col2, col3, col4,col5 = st.columns(5)

col1.metric(
    "Orders",
    f"{len(fdf):,}"
)

col3.metric(
    "Avg Lead Time",
    f"{fdf['Lead_Time'].mean():.2f} Days"
)

col2.metric(
    "Active Routes",
    f"{route_summary['Route_State'].nunique():,}"
)

col4.metric(
    "Delay Frequency",
    f"{fdf['Delayed'].mean()*100:.1f}%"
)

col5.metric(
    "Route Efficiency Score",
    f"{route_summary['Route_Efficiency_Score'].mean():.1f}"
)

st.markdown("<br>", unsafe_allow_html=True)

cbtn1, cbtn2 = st.columns([1, 1])
with cbtn1:
    st.download_button(
        "📥 Download Filtered Data",
        data=fdf.to_csv(index=False),
        file_name="nassau_candy_filtered_shipments.csv",
        mime="text/csv"
    )
with cbtn2:
    st.caption(f"Showing data from **{startdate}** to **{enddate}** across **{fdf['State/Province'].nunique()} states**.")

st.markdown("---")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Overview",
    "Route Benchmark",
    "Bottleneck Analysis",
    "Ship Mode Analysis",
    "Summary"
])

with tab1:
    st.header(":bookmark: Business Overview")
    col1, col2 = st.columns([1.1, 1])

    with col1:
        monthly = fdf.groupby("Month").agg(
            Avg_Lead_Time=("Lead_Time", "mean"),
            Shipments=("Lead_Time", "count")
        ).reset_index()

        fig = px.line(
            monthly,
            x="Month",
            y="Avg_Lead_Time",
            #markers=True,
            title="Monthly Average Lead Time Trend",
            labels={"Avg_Lead_Time": "Avg Lead Time Days", "Month": "Order Month"}
        )
        fig.add_hline(
            y=threshold,
            line_dash="dash",
            annotation_text=f"Delay Threshold: {threshold}d"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
            top_products = fdf.groupby("Product Name")["Sales"].sum().sort_values(ascending=False).head(10).reset_index()
            fig = px.bar(
                 top_products,
                 x="Sales",
                  y="Product Name",
                  orientation="h",
                title="Top 10 Products by Sales",
                color="Sales",
                color_continuous_scale="Plasma"
             )
            fig.update_layout(yaxis={"categoryorder": "total ascending"})
            st.plotly_chart(fig, use_container_width=True)
    col3, col4 = st.columns(2)
    with col3:
        fig = px.pie(
                   fdf,
                   names="Region",
                   values="Sales",
                   hole=0.55,
                   title="Sales Contribution by Region",
                   color_discrete_sequence=px.colors.qualitative.Set3
               )
        fig.update_traces(textposition="inside", textinfo="percent+label")
        st.plotly_chart(fig, use_container_width=True)
       
    with col4:
        fig = px.histogram(
            fdf,
            x="Lead_Time",
            nbins=25,
            title="Lead Time Distribution",
            labels={"Lead Time": "Lead Time Days"},
            color_discrete_sequence=["#a855f7"]
        )
        fig.add_vline(x=threshold, line_dash="dash", annotation_text="Delay Threshold")
        st.plotly_chart(fig, use_container_width=True)
with tab2:

         #Ignore routes with very few shipments
         route_summary = route_summary[ route_summary
                                       ["Total_Shipments"] >= 5]

         # Top 10 Efficient Routes
         top_routes = route_summary.sort_values( "Avg_Lead_Time").head(10)
         st.header("📍 Most Consistently Efficient Factory-to-Customer Routes!!!")
         st.write( "Routes with the lowest average shipping lead time are considered the most efficient.")

         fig = px.funnel(
            top_routes,
            y="Route_State",
            x="Avg_Lead_Time",
            orientation="h",
            text="Avg_Lead_Time",
            color="Avg_Lead_Time",
            title="Top 10 Efficient Routes")
         fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
         st.plotly_chart(fig, use_container_width=True)

         #Route Performance Leaderboard"
         st.markdown("### 📋 Route Performance Leaderboard")
         st.dataframe( top_routes,use_container_width=True
)        
         st.success(
         f"✅ Insight: The most consistently efficient factory-to-customer route is "
         f"'{top_routes.iloc[0]['Route_State']}', with an average shipping lead time of "
         f"{top_routes.iloc[0]['Avg_Lead_Time']:.2f} days. "
         f"This indicates a highly optimized logistics flow and reliable delivery performance."
)

        #Bottom 10 least efficient routes 
         st.markdown("## 🚨 Bottom 10 Least Efficient Routes")
         bottom_routes = route_summary.sort_values(
    "Avg_Lead_Time",
    ascending=False
).head(10)

         fig = px.funnel(
    bottom_routes,
    y="Route_State",
    x="Avg_Lead_Time",
    orientation="h",
    text="Avg_Lead_Time",
    color="Avg_Lead_Time",
    title="Bottom 10 Least Efficient Routes"
)

         fig.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside"
)

         st.plotly_chart(
    fig,
    use_container_width=True)
         st.markdown("### 📋 Least Efficient Route Leaderboard")

         st.dataframe(
    bottom_routes,
    use_container_width=True
)

         st.warning(
    f"⚠️ Insight: The route '{bottom_routes.iloc[0]['Route_State']}' "
    f"records the poorest shipping performance with an average lead time of "
    f"{bottom_routes.iloc[0]['Avg_Lead_Time']:.2f} days. "
    f"This route may require further investigation to identify operational "
    f"inefficiencies, transportation delays, or distribution bottlenecks."
)

        #Worst Delay Routes
         st.markdown("## ⏰ Routes Experiencing Frequent Delays")

         worst_routes = delay_routes.sort_values(
    "Delay_Frequency",
    ascending=False
).head(10)

         fig = px.bar(
    worst_routes,
    x="Route_State",
    y="Delay_Frequency",
    text="Delay_Frequency",
    color="Delay_Frequency",
    title="Top 10 Routes with Highest Delay Frequency (%)"
)

         fig.update_traces(
    texttemplate="%{text:.1f}%",
    textposition="outside"
)

         st.plotly_chart(
    fig,
    use_container_width=True
)

         st.dataframe(
    worst_routes,
    use_container_width=True
)

         st.info(
    f"📌 Insight: The route '{worst_routes.iloc[0]['Route_State']}' "
    f"shows the highest delay frequency of "
    f"{worst_routes.iloc[0]['Delay_Frequency']:.1f}%, "
    "indicating a potential logistics bottleneck."
)
with tab3:
    factory_map = df.groupby(
    ["Factory","Latitude","Longitude"]
).agg(
    Orders=("Order ID","count"),
    Avg_Lead_Time=("Lead_Time","mean")
).reset_index()

    st.markdown("## 🗺 Geographic Shipping Map")

    fig = px.scatter_geo(
    factory_map,
    lat="Latitude",
    lon="Longitude",
    hover_name="Factory",
    size="Orders",
    color="Avg_Lead_Time",
    scope="usa",
    title="Factory Shipping Performance Across the US"
)

    st.plotly_chart(
    fig,
    use_container_width=True
)

    best_factory = factory_map.loc[
    factory_map["Avg_Lead_Time"].idxmin(),
    "Factory"
]

    best_time = factory_map["Avg_Lead_Time"].min()

    busiest_factory = factory_map.loc[
    factory_map["Orders"].idxmax(),
    "Factory"
]

    busiest_orders = factory_map["Orders"].max()

    st.info(
    f"📌 Business Insight: {busiest_factory} handles the highest shipment "
    f"volume ({busiest_orders} orders), while {best_factory} demonstrates "
    f"the best shipping efficiency with an average lead time of "
    f"{best_time:.2f} days."
)
    st.markdown("## 🌎 Shipping Performance by Region")
    
    fig = px.funnel(
        region_analysis,
        x="Region",
        y="Avg_Lead_Time",
        #orientation="h",
        text="Avg_Lead_Time",
        color="Avg_Lead_Time",
        title="Average Lead Time by Region"
    )
    
    fig.update_traces(
        texttemplate="%{text:.2f}",
        textposition="outside"
    )
    
    st.plotly_chart(
        fig,
        use_container_width=True
    )
    
    best_region = region_analysis.loc[
        region_analysis["Avg_Lead_Time"].idxmin(),
        "Region"
    ]
    
    best_region_time = region_analysis["Avg_Lead_Time"].min()
    
    st.info(
        f"📌 Business Insight: {best_region} demonstrates the most efficient shipping "
        f"performance with an average lead time of {best_region_time:.2f} days. "
        f"Regions with higher lead times may require logistics optimization."
    )
    
    #Shipping Performance by State
    st.markdown("## 📍 State-Level Shipping Performance & Geographic Bottlenecks")
    
    fig = px.scatter(
        state_analysis,
        x="Orders",
        y="Avg_Lead_Time",
        size="Orders",
        color="Avg_Lead_Time",
        text="State/Province",
        title="State-wise Shipping Performance & Bottlenecks",
        labels={
            "Orders":"Shipment Volume",
            "Avg_Lead_Time":"Average Lead Time (Days)"
        }
    )
    
    fig.update_traces(
        textposition="top center"
    )
    
    st.plotly_chart(
        fig,
        use_container_width=True
    )
    
    st.dataframe(
        state_analysis.sort_values(
            ["Avg_Lead_Time", "Orders"],
            ascending=[False, False]
        ).head(10),
        use_container_width=True
    )
    
    worst_state = state_analysis.loc[
        state_analysis["Avg_Lead_Time"].idxmax(),
        "State/Province"
    ]
    
    worst_time = state_analysis["Avg_Lead_Time"].max()
    
    worst_orders = state_analysis.loc[
        state_analysis["Avg_Lead_Time"].idxmax(),
        "Orders"
    ]
    
    st.info(
        f"📌 Business Insight: {worst_state} records the highest average "
        f"lead time of {worst_time:.2f} days across {worst_orders} shipments, "
        f"suggesting a potential geographic bottleneck that may require "
        f"logistics optimization."
    )
with tab4:
#Shipping Performance by Ship Mode
    st.markdown("## 🚚 Shipping Performance by Ship Mode")

    fig = px.bar(
    ship_mode_analysis,
    x="Ship Mode",
    y="Avg_Lead_Time",
    text="Avg_Lead_Time",
    color="Ship Mode",
    title="Average Lead Time by Ship Mode"
)

    fig.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside"
)

    st.plotly_chart(
    fig,
    use_container_width=True
)

    best_mode = ship_mode_analysis.loc[
    ship_mode_analysis["Avg_Lead_Time"].idxmin(),
    "Ship Mode"
]

    best_mode_time = ship_mode_analysis["Avg_Lead_Time"].min()

    st.info(
    f"📌 Business Insight: {best_mode} is currently the fastest shipping method, "
    f"with an average lead time of {best_mode_time:.2f} days. "
    f"This suggests that this shipping mode provides the highest delivery efficiency."
)
    st.markdown("## 🔍 Route Drill-Down")
    
    selected_state = st.selectbox(
        "Select State",
        sorted(df["State/Province"].unique())
    )
    
    drill_df = df[
        df["State/Province"] == selected_state
    ].sort_values("Order Date")
    
    fig = px.line(
        drill_df,
        x="Order Date",
        y="Lead_Time",
        markers=True,
        title=f"Shipment Timeline for {selected_state}"
    )
    
    st.plotly_chart(
        fig,
        use_container_width=True
    )
    
    st.dataframe(
        drill_df[
            [
                "Order ID",
                "Factory",
                "Ship Mode",
                "Order Date",
                "Ship Date",
                "Lead_Time"
            ]
        ],
        use_container_width=True
    )
    
    st.info(
        f"📌 Route Drill-Down Insight: The selected state, {selected_state}, "
        f"contains {len(drill_df)} shipments with an average lead time of "
        f"{drill_df['Lead_Time'].mean():.2f} days. "
        f"This detailed view helps monitor state-level shipping performance "
        f"and identify route-specific operational patterns."
    )
with tab5:

    st.markdown("## 🎯 Conclusion")

    st.info(
    "Overall, the dashboard successfully transforms shipment " \
    "data into actionable business insights, enabling logistics performance to be monitored in a " \
    "proactive and data-driven manner. By identifying efficient routes, delay-prone corridors, "
    "and geographic bottlenecks, the organization can make more informed decisions to optimize " \
    "transportation planning, improve delivery reliability, and enhance overall supply chain performance."
)

    st.success(
    "Overall, the dashboard successfully transforms shipment " \
    "data into actionable business insights, enabling logistics performance " \
    "to be monitored in a proactive and data-driven manner. By identifying " \
    "efficient routes, delay-prone corridors, and geographic bottlenecks, " \
    "the organization can make more informed decisions to optimize transportation " \
    "planning, improve delivery reliability, and enhance overall supply chain performance."
)