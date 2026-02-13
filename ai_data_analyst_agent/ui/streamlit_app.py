import os
import streamlit as st
import requests
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="DataVision Pro",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Session state initialization
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "analysis_data" not in st.session_state:
    st.session_state.analysis_data = None
if "df_cache" not in st.session_state:
    st.session_state.df_cache = None
if "file_bytes" not in st.session_state:
    st.session_state.file_bytes = None

# Helper function for chart styling
def style_chart(fig, title="", x_label="", y_label="", height=450):
    fig.update_layout(
        title=dict(text=title, font=dict(size=16, color="white"), x=0.5),
        xaxis=dict(
            title=dict(text=x_label, font=dict(size=13, color="#aaa")),
            tickfont=dict(size=11, color="#888"),
            gridcolor="rgba(255,255,255,0.1)"
        ),
        yaxis=dict(
            title=dict(text=y_label, font=dict(size=13, color="#aaa")),
            tickfont=dict(size=11, color="#888"),
            gridcolor="rgba(255,255,255,0.1)"
        ),
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="white"),
        height=height,
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#aaa"))
    )
    return fig

# Sidebar
with st.sidebar:
    st.title("📊 DataVision Pro")
    st.caption("Analytics Platform v2.0")
    st.divider()
    
    if st.session_state.logged_in:
        st.success(f"✅ Logged in as {st.session_state.get('user_email', 'User')}")
        
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.token = None
            st.session_state.analysis_data = None
            st.session_state.df_cache = None
            st.session_state.file_bytes = None
            st.rerun()
        
        st.divider()
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📁 New", use_container_width=True):
                st.session_state.analysis_data = None
                st.session_state.df_cache = None
                st.session_state.file_bytes = None
                st.rerun()
        with col2:
            if st.button("🔄 Refresh", use_container_width=True):
                st.rerun()
    
    st.divider()
    st.caption("© 2026 DataVision")

# ========== LOGIN PAGE ==========
if not st.session_state.logged_in:
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("# 📊 DataVision Pro")
        st.markdown("### Enterprise Data Analytics Platform")
        
        st.markdown("")
        
        # Stats using native Streamlit
        stat1, stat2, stat3 = st.columns(3)
        with stat1:
            st.metric("Analyses", "50K+")
        with stat2:
            st.metric("Uptime", "99.9%")
        with stat3:
            st.metric("Processed", "10M+ rows")
        
        st.markdown("")
        st.divider()
        
        # Features
        st.markdown("### ✨ Features")
        
        f1, f2, f3 = st.columns(3)
        with f1:
            st.markdown("**🔬 Deep Analysis**")
            st.caption("Statistical analysis & pattern detection")
        with f2:
            st.markdown("**📈 3D Charts**")
            st.caption("Interactive 3D visualizations")
        with f3:
            st.markdown("**🗺️ Geo Maps**")
            st.caption("World map visualizations")
        
        f4, f5, f6 = st.columns(3)
        with f4:
            st.markdown("**🤖 AI Insights**")
            st.caption("Automated data insights")
        with f5:
            st.markdown("**📊 Chart Builder**")
            st.caption("Custom chart creation")
        with f6:
            st.markdown("**📥 Export**")
            st.caption("CSV, Excel, Reports")
        
        st.markdown("")
        st.divider()
        
        # Login form
        st.markdown("### 🔐 Sign In")
        
        with st.form("login_form"):
            email = st.text_input("Email", placeholder="your@email.com")
            password = st.text_input("Password", type="password", placeholder="••••••••")
            
            submitted = st.form_submit_button("Sign In", use_container_width=True, type="primary")
            
            if submitted:
                if email and password:
                    try:
                        r = requests.post(
                            "http://127.0.0.1:8000/login",
                            data={"username": email, "password": password},
                            timeout=10
                        )
                        if r.ok and "access_token" in r.json():
                            st.session_state.token = r.json()["access_token"]
                            st.session_state.logged_in = True
                            st.session_state.user_email = email
                            st.rerun()
                        else:
                            st.error("Invalid credentials")
                    except requests.exceptions.ConnectionError:
                        st.error("Server unavailable. Start the API server first.")
                    except Exception as e:
                        st.error(f"Error: {str(e)}")
                else:
                    st.warning("Enter email and password")
        
        st.info("**Demo:** admin@example.com / admin123")

# ========== DASHBOARD ==========
else:
    st.title("📊 Analytics Dashboard")
    st.caption("Upload, analyze, and visualize your data")
    
    st.divider()
    
    # File Upload
    st.markdown("### 📁 Upload Data")
    
    uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])
    
    if uploaded_file is not None:
        # Cache the file bytes and dataframe
        if st.session_state.file_bytes is None:
            st.session_state.file_bytes = uploaded_file.getvalue()
            st.session_state.df_cache = pd.read_csv(uploaded_file)
        
        df = st.session_state.df_cache
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        
        # Quick stats
        st.markdown("### 📈 Quick Stats")
        
        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("Rows", f"{len(df):,}")
        c2.metric("Columns", len(df.columns))
        c3.metric("Missing", f"{df.isnull().sum().sum():,}")
        c4.metric("Numeric", len(numeric_cols))
        c5.metric("Text", len(df.select_dtypes(include=['object']).columns))
        
        st.markdown("")
        
        # Action buttons
        btn1, btn2, btn3, btn4 = st.columns(4)
        
        with btn1:
            analyze_btn = st.button("🚀 Run Analysis", use_container_width=True, type="primary")
        with btn2:
            preview_btn = st.button("👁️ Preview Data", use_container_width=True)
        with btn3:
            st.download_button("📥 Export CSV", df.to_csv(index=False), "data.csv", "text/csv", use_container_width=True)
        with btn4:
            if st.button("🗑️ Clear", use_container_width=True):
                st.session_state.analysis_data = None
                st.session_state.df_cache = None
                st.session_state.file_bytes = None
                st.rerun()
        
        # Preview
        if preview_btn:
            st.dataframe(df.head(100), use_container_width=True)
        
        # Run Analysis
        if analyze_btn:
            with st.spinner("Analyzing..."):
                try:
                    from io import BytesIO
                    res = requests.post(
                        "http://127.0.0.1:8000/analyze",
                        headers={"Authorization": f"Bearer {st.session_state.token}"},
                        files={"file": ("data.csv", BytesIO(st.session_state.file_bytes), "text/csv")},
                        timeout=120
                    )
                    if res.ok:
                        st.session_state.analysis_data = res.json()
                        st.success("✅ Analysis complete!")
                        st.rerun()
                    else:
                        st.error(f"Failed: {res.json().get('detail', 'Error')}")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        
        # Show results
        if st.session_state.analysis_data:
            data = st.session_state.analysis_data
            analysis = data.get("analysis", {})
            insights = data.get("insights", "")
            charts = data.get("charts", [])
            
            st.divider()
            
            # Tabs
            tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
                "📊 Overview", "📈 Charts", "🎯 3D View", "🗺️ Map", "💡 Insights", "📥 Export"
            ])
            
            # TAB 1: Overview
            with tab1:
                st.markdown("#### Statistical Summary")
                stats = analysis.get("statistics", {})
                if stats:
                    st.dataframe(pd.DataFrame(stats).round(2), use_container_width=True)
                
                # Distributions
                if len(numeric_cols) >= 1:
                    st.markdown("#### Distributions")
                    col1, col2 = st.columns(2)
                    
                    for i, col_name in enumerate(numeric_cols[:2]):
                        with [col1, col2][i]:
                            fig = px.histogram(df, x=col_name, nbins=30, color_discrete_sequence=["#667eea"])
                            fig = style_chart(fig, f"Distribution: {col_name}", col_name, "Count")
                            st.plotly_chart(fig, use_container_width=True)
                
                # Correlation
                if len(numeric_cols) >= 2:
                    st.markdown("#### Correlation Heatmap")
                    corr = df[numeric_cols].corr()
                    fig = px.imshow(corr, text_auto=".2f", color_continuous_scale="RdBu_r", aspect="auto")
                    fig = style_chart(fig, "Correlation Matrix", "Variables", "Variables", 500)
                    st.plotly_chart(fig, use_container_width=True)
            
            # TAB 2: Chart Builder
            with tab2:
                st.markdown("#### Custom Chart Builder")
                
                col_set, col_chart = st.columns([1, 2])
                
                with col_set:
                    chart_type = st.selectbox("Chart Type", ["Bar", "Line", "Scatter", "Pie", "Box"])
                    x_col = st.selectbox("X-Axis", df.columns.tolist())
                    
                    if chart_type != "Pie":
                        y_col = st.selectbox("Y-Axis", numeric_cols if numeric_cols else df.columns.tolist())
                    else:
                        y_col = None
                    
                    color_col = st.selectbox("Color By", ["None"] + df.columns.tolist())
                    
                    make_chart = st.button("🎨 Create Chart", use_container_width=True, type="primary")
                
                with col_chart:
                    if make_chart:
                        try:
                            color = None if color_col == "None" else color_col
                            
                            if chart_type == "Bar":
                                agg = df.groupby(x_col)[y_col].mean().reset_index()
                                fig = px.bar(agg, x=x_col, y=y_col, color=color, color_discrete_sequence=["#667eea"])
                                fig = style_chart(fig, f"Bar Chart: {y_col} by {x_col}", x_col, f"Average {y_col}")
                            
                            elif chart_type == "Line":
                                fig = px.line(df, x=x_col, y=y_col, color=color)
                                fig = style_chart(fig, f"Line Chart: {y_col} vs {x_col}", x_col, y_col)
                            
                            elif chart_type == "Scatter":
                                fig = px.scatter(df, x=x_col, y=y_col, color=color)
                                fig = style_chart(fig, f"Scatter: {y_col} vs {x_col}", x_col, y_col)
                            
                            elif chart_type == "Pie":
                                counts = df[x_col].value_counts().head(10)
                                fig = px.pie(values=counts.values, names=counts.index)
                                fig = style_chart(fig, f"Pie Chart: {x_col}", "", "")
                            
                            elif chart_type == "Box":
                                fig = px.box(df, x=x_col if x_col in df.select_dtypes(include=['object']).columns else None, y=y_col)
                                fig = style_chart(fig, f"Box Plot: {y_col}", x_col, y_col)
                            
                            st.plotly_chart(fig, use_container_width=True)
                        except Exception as e:
                            st.error(f"Error: {str(e)}")
                    else:
                        st.info("Configure settings and click 'Create Chart'")
            
            # TAB 3: 3D
            with tab3:
                st.markdown("#### 3D Visualization")
                
                if len(numeric_cols) >= 3:
                    col_set, col_3d = st.columns([1, 2])
                    
                    with col_set:
                        x_3d = st.selectbox("X Axis", numeric_cols, key="x3d")
                        y_3d = st.selectbox("Y Axis", numeric_cols, index=min(1, len(numeric_cols)-1), key="y3d")
                        z_3d = st.selectbox("Z Axis", numeric_cols, index=min(2, len(numeric_cols)-1), key="z3d")
                        color_3d = st.selectbox("Color", ["None"] + df.columns.tolist(), key="c3d")
                        
                        make_3d = st.button("🎯 Create 3D Chart", use_container_width=True, type="primary")
                    
                    with col_3d:
                        if make_3d:
                            sample = df.sample(min(500, len(df)))
                            color = None if color_3d == "None" else color_3d
                            
                            fig = px.scatter_3d(sample, x=x_3d, y=y_3d, z=z_3d, color=color, opacity=0.7)
                            fig.update_layout(
                                scene=dict(
                                    xaxis=dict(title=x_3d, backgroundcolor='rgba(0,0,0,0)', gridcolor='rgba(255,255,255,0.2)'),
                                    yaxis=dict(title=y_3d, backgroundcolor='rgba(0,0,0,0)', gridcolor='rgba(255,255,255,0.2)'),
                                    zaxis=dict(title=z_3d, backgroundcolor='rgba(0,0,0,0)', gridcolor='rgba(255,255,255,0.2)'),
                                ),
                                paper_bgcolor='rgba(0,0,0,0)',
                                height=550
                            )
                            st.plotly_chart(fig, use_container_width=True)
                            st.caption("💡 Drag to rotate, scroll to zoom")
                        else:
                            st.info("Select axes and click 'Create 3D Chart'")
                else:
                    st.warning("Need at least 3 numeric columns for 3D visualization")
            
            # TAB 4: Map
            with tab4:
                st.markdown("#### Geographic Map")
                
                country_cols = [c for c in df.columns if any(x in c.lower() for x in ["country", "nation", "region", "manufacturing"])]
                
                if country_cols:
                    col_set, col_map = st.columns([1, 2])
                    
                    with col_set:
                        geo_col = st.selectbox("Location Column", country_cols)
                        val_col = st.selectbox("Value", ["Count"] + numeric_cols)
                        
                        if val_col != "Count":
                            agg_type = st.radio("Aggregation", ["Sum", "Average"], horizontal=True)
                        else:
                            agg_type = "Count"
                        
                        make_map = st.button("🌍 Create Map", use_container_width=True, type="primary")
                    
                    with col_map:
                        if make_map:
                            if val_col == "Count":
                                map_df = df[geo_col].value_counts().reset_index()
                                map_df.columns = ["Country", "Value"]
                                label = "Count"
                            elif agg_type == "Sum":
                                map_df = df.groupby(geo_col)[val_col].sum().reset_index()
                                map_df.columns = ["Country", "Value"]
                                label = f"Sum of {val_col}"
                            else:
                                map_df = df.groupby(geo_col)[val_col].mean().reset_index()
                                map_df.columns = ["Country", "Value"]
                                label = f"Avg {val_col}"
                            
                            fig = px.choropleth(
                                map_df, locations="Country", locationmode="country names",
                                color="Value", hover_name="Country", color_continuous_scale="Viridis",
                                labels={"Value": label}
                            )
                            fig.update_layout(
                                paper_bgcolor='rgba(0,0,0,0)',
                                geo=dict(bgcolor='rgba(0,0,0,0)', showframe=False, landcolor='#1e3a5f', oceancolor='#0f1a2e'),
                                height=500
                            )
                            st.plotly_chart(fig, use_container_width=True)
                            
                            st.dataframe(map_df.sort_values("Value", ascending=False), use_container_width=True)
                        else:
                            st.info("Select options and click 'Create Map'")
                else:
                    st.info("No country/region columns found in data")
            
            # TAB 5: Insights
            with tab5:
                st.markdown("#### AI Insights")
                
                if insights:
                    st.success(insights)
                else:
                    st.info("No insights generated")
                
                st.markdown("#### Data Quality")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("**Missing Values**")
                    missing = df.isnull().sum()
                    missing_df = pd.DataFrame({"Column": missing.index, "Missing": missing.values})
                    missing_df = missing_df[missing_df["Missing"] > 0]
                    if len(missing_df) > 0:
                        st.dataframe(missing_df, use_container_width=True)
                    else:
                        st.success("No missing values!")
                
                with col2:
                    st.markdown("**Column Types**")
                    types_df = pd.DataFrame({"Column": df.columns, "Type": df.dtypes.astype(str)})
                    st.dataframe(types_df, use_container_width=True)
                
                # Findings
                st.markdown("#### Key Findings")
                
                findings = []
                
                if len(numeric_cols) >= 2:
                    corr = df[numeric_cols].corr()
                    for i in range(len(corr.columns)):
                        for j in range(i+1, len(corr.columns)):
                            if abs(corr.iloc[i, j]) > 0.7:
                                findings.append(f"📈 High correlation ({corr.iloc[i, j]:.2f}): **{corr.columns[i]}** ↔ **{corr.columns[j]}**")
                
                for col in numeric_cols[:3]:
                    q1, q3 = df[col].quantile([0.25, 0.75])
                    iqr = q3 - q1
                    outliers = ((df[col] < q1 - 1.5*iqr) | (df[col] > q3 + 1.5*iqr)).sum()
                    if outliers > len(df) * 0.05:
                        findings.append(f"⚠️ **{col}** has {outliers} potential outliers ({outliers/len(df)*100:.1f}%)")
                
                if findings:
                    for f in findings:
                        st.markdown(f)
                else:
                    st.success("✅ No issues found")
            
            # TAB 6: Export
            with tab6:
                st.markdown("#### Export Options")
                
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.markdown("**📊 Data**")
                    st.download_button("Download CSV", df.to_csv(index=False), "data.csv", "text/csv", use_container_width=True)
                
                with col2:
                    st.markdown("**📋 Statistics**")
                    st.download_button("Download Stats", df.describe().to_csv(), "stats.csv", "text/csv", use_container_width=True)
                
                with col3:
                    st.markdown("**📝 Report**")
                    report = f"""# Analysis Report
Generated: {pd.Timestamp.now()}

## Overview
- Rows: {len(df):,}
- Columns: {len(df.columns)}
- Missing: {df.isnull().sum().sum():,}

## Columns
{chr(10).join([f"- {c}: {df[c].dtype}" for c in df.columns])}

## Insights
{insights}
"""
                    st.download_button("Download Report", report, "report.md", "text/markdown", use_container_width=True)
        
        else:
            st.info("👆 Click **Run Analysis** to analyze your data")
    
    else:
        st.info("📁 Upload a CSV file to get started")
