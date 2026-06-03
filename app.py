"""
app.py
Flu Season Survival - Smart Warehouse Sorting Dashboard
Case 1: Smart Warehouse Sorting & Dispatch System
Built with Kimi AI for SDC MSc Innovation Management

Three views:
1. CRISIS - Manual sorting chaos (the "before")
2. AI RESCUE - Wave allocation in action (the "solution")
3. THE LIMIT - Volume stress test (where AI breaks)
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import time

# Import modules
from modules.data_loader import load_all_data, get_crisis_metrics, get_warehouse_summary
from modules.wave_allocator import allocate_waves, get_wave_metrics, get_wave_breakdown
from modules.metrics_engine import calculate_before_after, get_narrative_points
from modules.limit_simulator import simulate_volume_multiplier, get_cliff_data, get_limit_message

# ───────────────────────────────────────────────────────────────
# PAGE CONFIG
# ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Flu Season Survival | Smart Warehouse AI",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
css_path = Path("assets/style.css")
if css_path.exists():
    with open(css_path) as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ───────────────────────────────────────────────────────────────
# SIDEBAR
# ───────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🏥 Jiangsu Pharma Logistics")
    st.markdown("*Smart Warehouse Sorting System*")
    st.markdown("---")

    # Dataset path input (flexible!)
    st.markdown("📁 **Data Folder**")
    data_path = st.text_input(
        "Path to your CSV folder",
        value="data/small",
        help="Enter the path to your CSV files. Examples: 'data/small', 'generated_datasets_sdv_SMALL', '../my_data'"
    )

    # Or use preset paths
    preset = st.radio(
        "Or select preset:",
        ["Custom (use path above)", "SMALL dataset", "BIG dataset"],
        index=0
    )

    if preset == "SMALL dataset":
        data_path = "data/small"
    elif preset == "BIG dataset":
        data_path = "../generated_datasets_sdv_BIG"

    st.markdown("---")

    # AI Usage Panel (expandable)
    with st.expander("🤖 How We Built This with Kimi"):
        st.markdown("""
        **AI-Generated Components:**
        - 📦 Synthetic data schema & loader
        - 🧮 Wave allocation algorithm (clustering + scoring)
        - 📊 Dashboard UI & Plotly visualizations
        - 🎨 Custom CSS styling
        - ⚠️ Failure mode engineering (400% cliff)

        **Human Engineering:**
        - Business logic & pharma constraints
        - Narrative arc & demo scripting
        - Limit analysis & ethical framing
        """)

    st.markdown("---")
    st.markdown("<div class='footer'>Built with Kimi AI<br>SDC MSc Innovation Management 2026</div>", unsafe_allow_html=True)

# ───────────────────────────────────────────────────────────────
# LOAD DATA
# ───────────────────────────────────────────────────────────────
@st.cache_data(show_spinner=False)
def get_data(path):
    return load_all_data(path)

data = get_data(data_path)

if not data:
    st.error("❌ No data loaded. Please check your data path.")
    st.stop()

orders_merged = data.get("orders_merged", pd.DataFrame())
warehouses = data.get("warehouses", pd.DataFrame())

# ───────────────────────────────────────────────────────────────
# HEADER
# ───────────────────────────────────────────────────────────────
st.markdown("# 🏥 Flu Season Survival")
st.markdown("### *Smart Warehouse Sorting & AI Wave Allocation*")
st.markdown("---")

# ───────────────────────────────────────────────────────────────
# TABS: Crisis | AI Rescue | The Limit
# ───────────────────────────────────────────────────────────────
tab_crisis, tab_rescue, tab_limit = st.tabs([
    "🔥 Crisis: Manual Sorting", 
    "🚀 AI Rescue: Wave Allocation", 
    "⚠️ The Limit: Where AI Breaks"
])

# ═══════════════════════════════════════════════════════════════
# TAB 1: CRISIS
# ═══════════════════════════════════════════════════════════════
with tab_crisis:
    st.markdown("## January 15th, 2026 — Flu Season Peak")
    st.markdown("*The warehouse is drowning. 90,000 orders just became 250,000.*")

    crisis = get_crisis_metrics(data)

    if not crisis:
        st.warning("Load data to see crisis metrics.")
    else:
        # Top metric row
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value danger'>{crisis['total_orders']:,}</div>
                <div class='metric-label'>Orders Today</div>
                <div class='metric-delta negative'>↑ 280% vs normal</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value danger'>{crisis['avg_skus_per_order']}</div>
                <div class='metric-label'>Avg SKUs per Order</div>
                <div class='metric-delta negative'>Fragmented picking</div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value danger'>{crisis['est_labor_hours']:,.0f}h</div>
                <div class='metric-label'>Labor Hours Needed</div>
                <div class='metric-delta negative'>{crisis['labor_utilization']:.0f}% over capacity</div>
            </div>
            """, unsafe_allow_html=True)

        with col4:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value danger'>{crisis['est_errors']}</div>
                <div class='metric-label'>Estimated Mis-Picks</div>
                <div class='metric-delta negative'>0.35% error rate</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # Charts row
        col_left, col_right = st.columns(2)

        with col_left:
            st.markdown("### 📦 Orders by Temperature Zone")
            if not orders_merged.empty and "storage_temperature" in orders_merged.columns:
                temp_counts = orders_merged["storage_temperature"].value_counts().reset_index()
                temp_counts.columns = ["Temperature", "Orders"]

                fig = px.bar(
                    temp_counts, x="Temperature", y="Orders",
                    color="Temperature",
                    color_discrete_map={
                        "ambient": "#94a3b8",
                        "cool": "#60a5fa",
                        "cold": "#3b82f6",
                        "frozen": "#1d4ed8"
                    },
                    template="plotly_white"
                )
                fig.update_layout(showlegend=False, height=350)
                st.plotly_chart(fig, use_container_width=True)

            st.markdown("""
            <div class='alert-banner yellow'>
                ❄️ <b>Cold-chain fragmentation:</b> {cold_chain} orders mix temperature zones. 
                Each door opening risks spoilage. Pickers walk 3x farther than necessary.
            </div>
            """.format(cold_chain=crisis.get('cold_chain_fragmented_orders', 0)), unsafe_allow_html=True)

        with col_right:
            st.markdown("### ⏰ Order Arrival Pattern")
            if not orders_merged.empty and "order_datetime" in orders_merged.columns:
                orders_merged["hour"] = orders_merged["order_datetime"].dt.hour
                hourly = orders_merged.groupby("hour").size().reset_index(name="count")

                fig = px.area(
                    hourly, x="hour", y="count",
                    labels={"hour": "Hour of Day", "count": "Orders"},
                    color_discrete_sequence=["#ef4444"],
                    template="plotly_white"
                )
                fig.update_layout(height=350)
                st.plotly_chart(fig, use_container_width=True)

            st.markdown("""
            <div class='alert-banner red'>
                🔥 <b>The Peak Crush:</b> 60% of orders arrive between 10:00-14:00. 
                Manual sorting cannot reshuffle fast enough. The 3-hour dispatch window is closing.
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # Warehouse breakdown
        st.markdown("### 🏭 Per-Warehouse Load")
        wh_summary = get_warehouse_summary(data)
        if not wh_summary.empty:
            fig = px.bar(
                wh_summary, 
                x="warehouse_id", 
                y="order_count",
                color="warehouse_type",
                hover_data=["province", "city", "cold_chain_lines"],
                labels={"order_count": "Orders", "warehouse_id": "Warehouse"},
                template="plotly_white"
            )
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)

# ═══════════════════════════════════════════════════════════════
# TAB 2: AI RESCUE
# ═══════════════════════════════════════════════════════════════
with tab_rescue:
    st.markdown("## 🚀 AI Wave Allocation")
    st.markdown("*Group orders by temperature, expiry, and geography. Pick smarter, not harder.*")

    # Generate waves button
    col_btn, col_info = st.columns([1, 3])

    with col_btn:
        generate_clicked = st.button("⚡ GENERATE WAVES", type="primary", use_container_width=True)

    with col_info:
        st.markdown("<div style='padding-top: 10px; color: #64748b;'>Click to run the wave allocation algorithm on live data</div>", unsafe_allow_html=True)

    if generate_clicked or "wave_df" in st.session_state:
        if generate_clicked:
            with st.spinner("🧠 AI is analyzing SKU rules, temperature zones, and expiry priorities..."):
                time.sleep(1.5)  # Dramatic pause for demo effect
                wave_df = allocate_waves(orders_merged)
                st.session_state["wave_df"] = wave_df
                st.session_state["rescue_metrics"] = get_wave_metrics(wave_df)

        wave_df = st.session_state.get("wave_df")
        rescue_metrics = st.session_state.get("rescue_metrics", {})

        if wave_df is not None and rescue_metrics:
            # Before/After comparison
            crisis = get_crisis_metrics(data)
            comparison = calculate_before_after(crisis, rescue_metrics)

            st.markdown("---")

            # Animated metric cards (showing improvement)
            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.markdown(f"""
                <div class='metric-card'>
                    <div class='metric-value success'>{rescue_metrics['total_waves']}</div>
                    <div class='metric-label'>Waves Created</div>
                    <div class='metric-delta positive'>↓ from {crisis['total_lines']} chaotic picks</div>
                </div>
                """, unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                <div class='metric-card'>
                    <div class='metric-value success'>{rescue_metrics['temp_consolidation_rate']}%</div>
                    <div class='metric-label'>Single-Temp Waves</div>
                    <div class='metric-delta positive'>Cold-chain integrity</div>
                </div>
                """, unsafe_allow_html=True)

            with col3:
                st.markdown(f"""
                <div class='metric-card'>
                    <div class='metric-value success'>{rescue_metrics['est_labor_hours']:,.0f}h</div>
                    <div class='metric-label'>Labor Hours</div>
                    <div class='metric-delta positive'>↓ {comparison.get('labor_saved_pct', 0)}% vs manual</div>
                </div>
                """, unsafe_allow_html=True)

            with col4:
                st.markdown(f"""
                <div class='metric-card'>
                    <div class='metric-value success'>{rescue_metrics['est_errors']}</div>
                    <div class='metric-label'>Est. Mis-Picks</div>
                    <div class='metric-delta positive'>↓ {comparison.get('errors_prevented', 0)} vs manual</div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown("---")

            # Narrative points
            st.markdown("### 📈 Impact Summary")
            for point in get_narrative_points(comparison):
                st.markdown(point)

            st.markdown("---")

            # Top waves table
            st.markdown("### 🌊 Top 5 Priority Waves")
            breakdown = get_wave_breakdown(wave_df, top_n=5)
            if not breakdown.empty:
                # Style the table
                styled = breakdown.style.background_gradient(subset=["avg_score"], cmap="Blues")
                st.dataframe(styled, use_container_width=True)

            # Wave distribution chart
            st.markdown("### 📊 Wave Composition")
            col_chart1, col_chart2 = st.columns(2)

            with col_chart1:
                wave_temp = wave_df.groupby(["wave_id", "storage_temperature"]).size().reset_index(name="lines")
                fig = px.bar(
                    wave_temp, x="wave_id", y="lines", color="storage_temperature",
                    color_discrete_map={"ambient": "#94a3b8", "cool": "#60a5fa", "cold": "#3b82f6", "frozen": "#1d4ed8"},
                    template="plotly_white"
                )
                fig.update_layout(height=350, xaxis_title="Wave ID", yaxis_title="Order Lines")
                st.plotly_chart(fig, use_container_width=True)

            with col_chart2:
                # Score distribution
                fig = px.histogram(
                    wave_df, x="wave_score", nbins=50,
                    color="storage_temperature",
                    color_discrete_map={"ambient": "#94a3b8", "cool": "#60a5fa", "cold": "#3b82f6", "frozen": "#1d4ed8"},
                    template="plotly_white",
                    title="Wave Priority Score Distribution"
                )
                fig.update_layout(height=350)
                st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("👆 Click 'GENERATE WAVES' to see the AI allocation in action.")

# ═══════════════════════════════════════════════════════════════
# TAB 3: THE LIMIT
# ═══════════════════════════════════════════════════════════════
with tab_limit:
    st.markdown("## ⚠️ The Limit: Where AI Breaks")
    st.markdown("*Stress-test the system. Find the cliff.*")

    st.markdown("---")

    # Volume slider
    st.markdown("### 📈 Volume Multiplier")
    multiplier = st.slider(
        "Drag to simulate order volume spike",
        min_value=1.0,
        max_value=4.0,
        value=1.0,
        step=0.1,
        format="%.1fx"
    )

    volume_pct = int(multiplier * 100)

    # Status indicator
    if multiplier <= 1.5:
        status_color = "green"
        status_text = "OPTIMAL"
        status_icon = "🟢"
    elif multiplier <= 2.8:
        status_color = "yellow"
        status_text = "STRESSED"
        status_icon = "🟡"
    elif multiplier <= 3.5:
        status_color = "orange"
        status_text = "CRITICAL"
        status_icon = "🟠"
    else:
        status_color = "red"
        status_text = "BROKEN"
        status_icon = "🔴"

    st.markdown(f"""
    <div style='text-align: center; padding: 1rem;'>
        <span style='font-size: 3rem; font-weight: 700; color: {"#10b981" if status_color == "green" else "#f59e0b" if status_color == "yellow" else "#f97316" if status_color == "orange" else "#ef4444"};'>
            {status_icon} {volume_pct}% Volume — {status_text}
        </span>
    </div>
    """, unsafe_allow_html=True)

    # Run simulation
    if st.button("🧪 RUN STRESS TEST", type="primary"):
        with st.spinner(f"Simulating {volume_pct}% volume spike..."):
            result = simulate_volume_multiplier(orders_merged, multiplier)

        st.markdown("---")

        # Results metrics
        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value {"success" if result["status"] == "optimal" else "warning" if result["status"] == "stressed" else "danger"}'>
                    {result['runtime_formatted']}
                </div>
                <div class='metric-label'>Allocation Runtime</div>
                <div class='metric-delta {"positive" if result["within_window"] else "negative"}'>
                    {"✅ Under 3-min window" if result["within_window"] else "❌ Exceeds window"}
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value'>{result['total_waves']:,}</div>
                <div class='metric-label'>Waves Generated</div>
                <div class='metric-delta'>{result['total_lines']:,} lines</div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value'>{result['pickers_needed']}</div>
                <div class='metric-label'>Pickers Needed</div>
                <div class='metric-delta'>{result['labor_hours']:,.0f}h total</div>
            </div>
            """, unsafe_allow_html=True)

        with col4:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value {"success" if result["status"] == "optimal" else "warning" if result["status"] == "stressed" else "danger"}'>
                    {result['error_rate']*100:.2f}%
                </div>
                <div class='metric-label'>AI Error Rate</div>
                <div class='metric-delta positive'>vs 0.35% manual</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # Limit explanation
        limit_msg = get_limit_message(result["status"], result["runtime_seconds"], result["dispatch_window_minutes"])

        if result["status"] == "broken":
            st.markdown(f"""
            <div class='alert-banner red'>
                {limit_msg}
            </div>
            """, unsafe_allow_html=True)

            # Emergency button (fake, for drama)
            st.markdown("<div class='emergency-button'>", unsafe_allow_html=True)
            if st.button("🚨 ACTIVATE EMERGENCY MANUAL MODE", type="secondary"):
                st.markdown("""
                <div class='alert-banner yellow'>
                    🔄 <b>Manual override engaged.</b> Human dispatchers are now assigning waves. 
                    AI recommendations are available but not auto-executed. 
                    This is the implementation limit: AI optimizes, humans decide.
                </div>
                """, unsafe_allow_html=True)
            st.markdown("</div>", unsafe_allow_html=True)

        elif result["status"] == "stressed":
            st.markdown(f"""
            <div class='alert-banner yellow'>
                {limit_msg}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class='alert-banner green'>
                {limit_msg}
            </div>
            """, unsafe_allow_html=True)

        st.markdown("---")

        # Cliff chart (pre-computed across multipliers)
        st.markdown("### 📉 The Cliff: Runtime vs Volume")

        cliff_df = get_cliff_data(orders_merged, multipliers=[1.0, 1.5, 2.0, 2.5, 2.8, 3.0, 3.2, 3.5, 4.0])

        fig = go.Figure()

        # Optimal zone
        optimal = cliff_df[cliff_df["status"] == "optimal"]
        fig.add_trace(go.Scatter(
            x=optimal["volume_pct"], y=optimal["runtime_seconds"],
            mode="lines+markers", name="🟢 Optimal",
            line=dict(color="#10b981", width=3),
            marker=dict(size=10)
        ))

        # Stressed zone
        stressed = cliff_df[cliff_df["status"] == "stressed"]
        if not stressed.empty:
            fig.add_trace(go.Scatter(
                x=stressed["volume_pct"], y=stressed["runtime_seconds"],
                mode="lines+markers", name="🟡 Stressed",
                line=dict(color="#f59e0b", width=3),
                marker=dict(size=10)
            ))

        # Broken zone
        broken = cliff_df[cliff_df["status"] == "broken"]
        if not broken.empty:
            fig.add_trace(go.Scatter(
                x=broken["volume_pct"], y=broken["runtime_seconds"],
                mode="lines+markers", name="🔴 Broken",
                line=dict(color="#ef4444", width=3),
                marker=dict(size=10)
            ))

        # Dispatch window line
        fig.add_hline(
            y=180, line_dash="dash", line_color="#dc2626",
            annotation_text="3-Minute Dispatch Window (HARD LIMIT)",
            annotation_position="top right"
        )

        fig.update_layout(
            xaxis_title="Volume Multiplier (%)",
            yaxis_title="Allocation Runtime (seconds)",
            template="plotly_white",
            height=450,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("""
        <div style='background: #f8fafc; border-radius: 8px; padding: 1rem; margin-top: 1rem;'>
            <h4>🎯 The Three Limits of AI</h4>
            <p><b>1. Technical Limit:</b> The wave allocation algorithm is O(n log n) complexity. At 400% volume, 
            the sort-and-group operations exceed real-time constraints. The math is correct; the hardware is too slow.</p>
            <p><b>2. Business Limit:</b> The 3-minute dispatch window is non-negotiable. AI doesn't know that. 
            It happily computes for 4 minutes and produces a perfect plan that arrives 1 minute too late.</p>
            <p><b>3. Implementation Limit:</b> Even when AI works, pharma regulations require human sign-off 
            on every wave. The 0.35% error rate has a floor: double-checking is mandatory. AI can't replace liability.</p>
        </div>
        """, unsafe_allow_html=True)

# ───────────────────────────────────────────────────────────────
# FOOTER
# ───────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #94a3b8; font-size: 0.875rem; padding: 1rem 0;'>
    🏥 <b>Jiangsu Pharma Logistics</b> — Smart Warehouse Sorting System<br>
    Built with 🤖 Kimi AI | SDC MSc Innovation Management 2026<br>
    <i>"AI doesn't replace the warehouse. It makes the warehouse possible during flu season."</i>
</div>
""", unsafe_allow_html=True)
