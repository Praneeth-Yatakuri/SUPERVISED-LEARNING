# from pathlib import Path
# from datetime import date, datetime
# import joblib
# import numpy as np
# import pandas as pd
# import plotly.express as px
# import streamlit as st

# BASE = Path(__file__).resolve().parent
# DATA_FILE = BASE / "data" / "indian_cyclone_cleaned_engineered.csv"
# MODEL_FILE = BASE / "models" / "indian_cyclone_model.joblib"

# st.set_page_config(page_title="Indian Cyclone Intelligence", page_icon="🌀", layout="wide")

# st.markdown("""
# <style>
# :root { color-scheme: dark; }
# .stApp { background: #0B1220; color: #F8FAFC; }
# [data-testid="stSidebar"] { background: #111C30; border-right: 1px solid #263B56; }
# [data-testid="stSidebar"] * { color: #EAF2FA !important; }
# .block-container { padding-top: 1.6rem; padding-bottom: 2rem; max-width: 1500px; }
# h1,h2,h3,h4,p, label, .stMarkdown { color: #F8FAFC; }
# small, .stCaption, [data-testid="stCaptionContainer"] { color: #B8C5D6 !important; }
# div[data-testid="stMetric"] { background: #192840; border: 1px solid #2A405D; padding: 15px 17px; border-radius: 13px; }
# [data-testid="stMetricLabel"] { color: #B8C5D6 !important; }
# [data-testid="stMetricValue"] { color: #22D3EE !important; }
# div[data-testid="stVerticalBlockBorderWrapper"] { border-color: #2A405D !important; }
# .stButton > button { background: #22D3EE; color: #07111F; border: 0; border-radius: 9px; font-weight: 700; }
# .stButton > button:hover { background: #67E8F9; color: #07111F; }
# div[data-baseweb="select"] > div, input, textarea { background-color: #192840 !important; color: #F8FAFC !important; }
# [data-testid="stDataFrame"] { border: 1px solid #2A405D; border-radius: 10px; }
# hr { border-color: #2A405D; }
# .hero { background: linear-gradient(110deg,#14243B,#193B50); border: 1px solid #2A506A; padding: 24px; border-radius: 16px; margin-bottom: 18px; }
# .hero p { color: #C5D5E5; margin-bottom: 0; }
# .pill { display:inline-block; padding:4px 10px; border-radius:20px; background:#123B4A; color:#67E8F9; font-size:12px; font-weight:700; }
# </style>
# """, unsafe_allow_html=True)

# LABEL_NAMES = {
#     "D": "Depression", "DD": "Deep Depression", "CS": "Cyclonic Storm",
#     "SCS": "Severe Cyclonic Storm", "VSCS": "Very Severe Cyclonic Storm",
#     "ESCS": "Extremely Severe Cyclonic Storm", "SuCS": "Super Cyclonic Storm"
# }
# LABEL_ORDER = ["D", "DD", "CS", "SCS", "VSCS", "ESCS", "SuCS"]

# @st.cache_resource
# def load_model():
#     if not MODEL_FILE.exists():
#         return None
#     return joblib.load(MODEL_FILE)

# @st.cache_data
# def load_data():
#     if not DATA_FILE.exists():
#         return None
#     d = pd.read_csv(DATA_FILE)
#     d["time"] = pd.to_datetime(d["time"], errors="coerce")
#     return d

# bundle = load_model()
# data = load_data()
# if bundle is None:
#     st.error("Trained model not found. From the project folder, run: python train_model.py")
#     st.stop()
# if data is None:
#     st.error("Dataset not found. Check data/indian_cyclone_cleaned_engineered.csv")
#     st.stop()

# summary = bundle["summary"]
# st.sidebar.markdown("## 🌀 Indian Cyclone")
# st.sidebar.caption("North Indian Ocean · BOB + ARB")
# page = st.sidebar.radio("NAVIGATION", [
#     "Home Dashboard", "Cyclone Prediction", "Model Performance",
#     "Dataset Analysis", "Indian Cyclone Map"
# ])
# st.sidebar.divider()
# st.sidebar.caption(f"Dataset: {summary['observations']:,} observations")
# st.sidebar.caption(f"Storms: {summary['storms']:,}")
# st.sidebar.caption("Academic decision-support project")

# if page == "Home Dashboard":
#     st.markdown('<div class="hero"><span class="pill">INDIA-SPECIFIC ML PROJECT</span><h1>Indian Cyclone Intelligence</h1><p>Historical analysis and machine-learning classification of cyclone intensity across the Bay of Bengal and Arabian Sea.</p></div>', unsafe_allow_html=True)
#     c1,c2,c3,c4 = st.columns(4)
#     c1.metric("Observations", f"{summary['observations']:,}")
#     c2.metric("Unique cyclones", f"{summary['storms']:,}")
#     c3.metric("Bay of Bengal", f"{summary['bob_records']:,}")
#     c4.metric("Arabian Sea", f"{summary['arb_records']:,}")
#     st.caption(f"Dataset time coverage: {summary['first_year']}–{summary['last_year']}. Counts are based on the supplied CSV.")
#     left,right = st.columns([1.25,1])
#     with left:
#         st.subheader("Intensity category distribution")
#         counts = data["grade"].value_counts().reindex(LABEL_ORDER, fill_value=0).rename_axis("Grade").reset_index(name="Observations")
#         fig = px.bar(counts, x="Grade", y="Observations", color="Grade", text="Observations",
#                      color_discrete_sequence=px.colors.sequential.Teal)
#         fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", showlegend=False)
#         st.plotly_chart(fig, use_container_width=True)
#     with right:
#         st.subheader("Records by basin")
#         basin = data["basin"].value_counts().rename_axis("Basin").reset_index(name="Records")
#         fig = px.pie(basin, names="Basin", values="Records", hole=.58,
#                      color_discrete_sequence=["#22D3EE","#3B82F6"])
#         fig.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)")
#         st.plotly_chart(fig, use_container_width=True)
#     st.info(f"Current deployed classifier: **{bundle['best_name']}**. The model uses observed wind and other inputs, so this is current-intensity classification, not a forecast of future intensity.")

# elif page == "Cyclone Prediction":
#     st.markdown('<div class="hero"><h1> Cyclone Intensity Prediction</h1><p>Enter an observed or hypothetical set of cyclone conditions to classify its intensity grade.</p></div>', unsafe_allow_html=True)
#     defaults = bundle["defaults"]
#     with st.form("prediction_form"):
#         a,b,c = st.columns(3)
#         basin = a.selectbox("Basin", options=["BOB","ARB"], format_func=lambda x: "Bay of Bengal (BOB)" if x=="BOB" else "Arabian Sea (ARB)")
#         lat = b.number_input("Latitude (°)", min_value=-5.0, max_value=35.0, value=float(np.clip(defaults["lat"],-5,35)), step=0.1)
#         lon = c.number_input("Longitude (°)", min_value=40.0, max_value=110.0, value=float(np.clip(defaults["lon"],40,110)), step=0.1)
#         d,e,f = st.columns(3)
#         wind = d.number_input("Maximum sustained wind (knots)", min_value=0.0, max_value=200.0, value=float(defaults["wind"]), step=1.0)
#         pressure = e.number_input("Central pressure (hPa)", min_value=850.0, max_value=1100.0, value=float(defaults["pressure"]) if np.isfinite(defaults["pressure"]) else 1000.0, step=1.0)
#         pressure_drop = f.number_input("Pressure drop (hPa)", min_value=0.0, max_value=200.0, value=float(defaults["pressure_drop"]), step=1.0)
#         g,h = st.columns(2)
#         obs_date = g.date_input("Observation date", value=date.today())
#         hour = h.slider("Observation hour (24-hour clock)", 0, 23, 12)
#         submitted = st.form_submit_button("Classify cyclone intensity", use_container_width=True)
#     if submitted:
#         day_of_year = obs_date.timetuple().tm_yday
#         angle = 2*np.pi*day_of_year/365.25
#         row = pd.DataFrame([{
#             "lat":lat, "lon":lon, "wind":wind, "pressure":pressure,
#             "pressure_drop":pressure_drop, "month":obs_date.month, "hour":hour,
#             "day_of_year_sin":np.sin(angle), "day_of_year_cos":np.cos(angle),
#             "basin":basin
#         }])[bundle["features"]]
#         pred = bundle["model"].predict(row)[0]
#         st.divider()
#         st.success(f"Predicted intensity: {LABEL_NAMES.get(pred, pred)} ({pred})")
#         st.markdown(f"### {LABEL_NAMES.get(pred, pred)}")
#         st.write(f"Category code: **{pred}**")
#         st.write(f"Model: **{bundle['best_name']}**")
#         st.write(f"Input basin: **{'Bay of Bengal' if basin=='BOB' else 'Arabian Sea'}**")
#         st.caption("No confidence percentage is displayed because prediction probabilities have not been calibrated and validated for this project.")

# elif page == "Model Performance":
#     st.markdown('<div class="hero"><h1>Model Performance</h1><p>Storm-aware evaluation with two feature experiments. Metrics below are calculated on a held-out set of complete cyclones.</p></div>', unsafe_allow_html=True)
#     a = bundle["experiments"]["with_wind"]
#     b = bundle["experiments"]["without_wind"]
#     st.subheader("Experiment A · With wind")
#     st.caption(f"Selected model by grouped cross-validation macro F1: {a['best_name']}")
#     m = a["metrics"]
#     cols=st.columns(4)
#     for col,(label,key) in zip(cols,[("Accuracy","accuracy"),("Macro F1","f1_macro"),("Weighted F1","f1_weighted"),("Balanced accuracy","balanced_accuracy")]):
#         col.metric(label, f"{m[key]:.3f}")
#     st.subheader("Experiment B · Without wind")
#     st.caption(f"Selected model by grouped cross-validation macro F1: {b['best_name']}")
#     mb=b["metrics"]
#     cols=st.columns(4)
#     for col,(label,key) in zip(cols,[("Accuracy","accuracy"),("Macro F1","f1_macro"),("Weighted F1","f1_weighted"),("Balanced accuracy","balanced_accuracy")]):
#         col.metric(label, f"{mb[key]:.3f}")
#     st.info("Wind is strongly related to the cyclone intensity grade. Experiment A is therefore a current-intensity classification experiment when wind is observed. Experiment B shows performance without wind. Neither experiment should be described as future forecasting.")
#     comp_path = BASE/"reports"/"model_comparison.csv"
#     if comp_path.exists():
#         st.subheader("Model comparison (training-only grouped CV)")
#         comp=pd.read_csv(comp_path)
#         st.dataframe(comp[["Experiment","Model","CV Macro F1"]].sort_values(["Experiment","CV Macro F1"],ascending=[True,False]), use_container_width=True, hide_index=True)
#     st.caption(f"Storm-aware split: {summary['train_storms']} training storms and {summary['test_storms']} test storms; no storm is shared between partitions.")
#     st.caption("Detailed classification reports and confusion matrices are saved in the reports/ folder.")

# elif page == "Dataset Analysis":
#     st.markdown('<div class="hero"><h1>Dataset Analysis</h1><p>Explore the supplied cleaned and engineered Indian cyclone observations.</p></div>', unsafe_allow_html=True)
#     c1,c2,c3=st.columns(3)
#     c1.metric("Rows",f"{len(data):,}"); c2.metric("Columns",len(data.columns)); c3.metric("Unique storms",f"{data['storm_id'].nunique():,}")
#     st.subheader("Dataset preview")
#     st.dataframe(data.head(30),use_container_width=True,hide_index=True)
#     left,right=st.columns(2)
#     with left:
#         st.subheader("Missing values")
#         miss=data.isna().sum().rename("Missing").to_frame()
#         miss["Percent"]=100*miss["Missing"]/len(data)
#         st.dataframe(miss,use_container_width=True)
#     with right:
#         st.subheader("Intensity by basin")
#         cross=pd.crosstab(data["grade"],data["basin"]).reindex(LABEL_ORDER).fillna(0)
#         st.dataframe(cross,use_container_width=True)
#     left,right=st.columns(2)
#     with left:
#         st.subheader("Wind distribution by intensity")
#         fig=px.box(data,x="grade",y="wind",category_orders={"grade":LABEL_ORDER},color="grade",color_discrete_sequence=px.colors.sequential.Teal)
#         fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",showlegend=False)
#         st.plotly_chart(fig,use_container_width=True)
#     with right:
#         st.subheader("Historical observations by year")
#         yearly=data.groupby("year").size().rename("Records").reset_index()
#         fig=px.line(yearly,x="year",y="Records",markers=True)
#         fig.update_traces(line_color="#22D3EE")
#         fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)")
#         st.plotly_chart(fig,use_container_width=True)
#     st.subheader("Pressure distribution")
#     fig=px.box(data,x="grade",y="pressure",category_orders={"grade":LABEL_ORDER},color="grade",color_discrete_sequence=px.colors.sequential.Teal)
#     fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",showlegend=False)
#     st.plotly_chart(fig,use_container_width=True)

# else:
#     st.markdown('<div class="hero"><h1>Indian Cyclone Map</h1><p>Recorded historical positions from the uploaded dataset. Points are observations, not interpolated storm tracks.</p></div>', unsafe_allow_html=True)
#     map_data=data.dropna(subset=["lat","lon"]).copy()
#     basin_filter=st.multiselect("Show basin",["BOB","ARB"],default=["BOB","ARB"],format_func=lambda x:"Bay of Bengal" if x=="BOB" else "Arabian Sea")
#     map_data=map_data[map_data["basin"].isin(basin_filter)]
#     fig=px.scatter_geo(map_data,lat="lat",lon="lon",color="basin",hover_name="storm_id",
#         hover_data={"time":True,"grade":True,"wind":True,"basin":True,"lat":False,"lon":False},
#         color_discrete_map={"BOB":"#22D3EE","ARB":"#F59E0B"})
#     fig.update_geos(projection_type="natural earth", showcountries=True, countrycolor="#58708B",
#         showland=True, landcolor="#17283D", showocean=True, oceancolor="#0B192B",
#         lataxis_range=[-5,35], lonaxis_range=[40,110])
#     fig.update_layout(template="plotly_dark",paper_bgcolor="rgba(0,0,0,0)",geo_bgcolor="#0B1220",height=620,legend_title_text="Basin")
#     st.plotly_chart(fig,use_container_width=True)
#     st.caption(f"Showing {len(map_data):,} actual coordinate observations. The map does not create missing coordinates or infer a path between observations.")



from pathlib import Path
from datetime import datetime
import calendar

import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Indian Cyclone Intelligence",
    page_icon="🌀",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# FILE PATHS
# --------------------------------------------------

BASE = Path(__file__).resolve().parent

DATA_FILE = BASE / "data" / "indian_cyclone_cleaned_engineered.csv"
MODEL_FILE = BASE / "models" / "indian_cyclone_model.joblib"


# --------------------------------------------------
# CONSTANTS
# --------------------------------------------------

NUMERIC_FEATURES = [
    "lat",
    "lon",
    "wind",
    "pressure",
    "pressure_drop",
    "month",
    "hour",
    "day_of_year_sin",
    "day_of_year_cos"
]

CYCLONE_LABELS = [
    "D",
    "DD",
    "CS",
    "SCS",
    "VSCS",
    "ESCS",
    "SuCS"
]

LABEL_DESCRIPTIONS = {
    "D": "Depression",
    "DD": "Deep Depression",
    "CS": "Cyclonic Storm",
    "SCS": "Severe Cyclonic Storm",
    "VSCS": "Very Severe Cyclonic Storm",
    "ESCS": "Extremely Severe Cyclonic Storm",
    "SuCS": "Super Cyclonic Storm"
}


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown(
    """
    <style>
    .main {
        background-color: #f7f9fc;
    }

    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        color: #14213d;
        margin-bottom: 0;
    }

    .sub-title {
        color: #64748b;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }

    .section-title {
        font-size: 1.4rem;
        font-weight: 700;
        color: #14213d;
    }

    .info-card {
        background-color: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #e5e7eb;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# LOAD MODEL
# --------------------------------------------------

@st.cache_resource
def load_model():
    if not MODEL_FILE.exists():
        raise FileNotFoundError(
            f"Model file not found: {MODEL_FILE}"
        )

    return joblib.load(MODEL_FILE)


# --------------------------------------------------
# LOAD DATASET
# --------------------------------------------------

@st.cache_data
def load_data():
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset file not found: {DATA_FILE}"
        )

    df = pd.read_csv(DATA_FILE)

    if "time" in df.columns:
        df["time"] = pd.to_datetime(
            df["time"],
            errors="coerce"
        )

    return df


# --------------------------------------------------
# INITIALIZE APPLICATION
# --------------------------------------------------

try:
    bundle = load_model()
    data = load_data()

except Exception as error:
    st.error(f"Application initialization failed: {error}")
    st.stop()


model = bundle["model"]
best_model_name = bundle.get("best_name", "Unknown")
features = bundle.get("features", NUMERIC_FEATURES)
labels = bundle.get("labels", CYCLONE_LABELS)
label_names = bundle.get("label_names", LABEL_DESCRIPTIONS)


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def get_label_name(label):
    """Convert cyclone label into its full description."""

    if isinstance(label_names, dict):
        return label_names.get(
            str(label),
            LABEL_DESCRIPTIONS.get(str(label), str(label))
        )

    if isinstance(label_names, (list, tuple)):
        try:
            index = list(labels).index(label)
            return label_names[index]
        except (ValueError, IndexError):
            return str(label)

    return LABEL_DESCRIPTIONS.get(str(label), str(label))


def get_default_value(feature, fallback):
    """Get default values saved during model training."""

    defaults = bundle.get("defaults", {})

    if isinstance(defaults, dict):
        value = defaults.get(feature, fallback)

        try:
            return float(value)
        except (TypeError, ValueError):
            return fallback

    return fallback


def get_data_column(column):
    """Return a numeric dataset column when available."""

    if column not in data.columns:
        return pd.Series(dtype=float)

    return pd.to_numeric(
        data[column],
        errors="coerce"
    ).dropna()


def get_metric_values(summary):
    """Extract model evaluation metrics."""

    if isinstance(summary, dict):
        return summary

    if isinstance(summary, pd.DataFrame):
        return summary

    return None


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("🌀 Cyclone Intelligence")

st.sidebar.caption(
    "Indian Cyclone Structural Stage Classification"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Home Dashboard",
        "Cyclone Prediction",
        "Model Performance",
        "Dataset Analysis",
        "Indian Cyclone Map"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### Model Information")

st.sidebar.write(
    f"**Selected Model:** {best_model_name}"
)

st.sidebar.write(
    f"**Features:** {len(features)}"
)

st.sidebar.write(
    f"**Dataset Records:** {len(data):,}"
)

st.sidebar.caption(
    "This application classifies the current cyclone intensity "
    "based on the supplied meteorological observations."
)


# ==================================================
# PAGE 1: HOME DASHBOARD
# ==================================================

if page == "Home Dashboard":

    st.markdown(
        '<div class="main-title">Indian Cyclone Intelligence</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sub-title">'
        'Machine Learning Based Cyclone Structural Stage Classification'
        '</div>',
        unsafe_allow_html=True
    )

    total_records = len(data)

    if "storm_id" in data.columns:
        total_storms = data["storm_id"].nunique()
    else:
        total_storms = "N/A"

    total_features = len(features)

    metric1, metric2, metric3, metric4 = st.columns(4)

    metric1.metric(
        "Total Observations",
        f"{total_records:,}"
    )

    metric2.metric(
        "Unique Cyclones",
        total_storms
    )

    metric3.metric(
        "Model Features",
        total_features
    )

    metric4.metric(
        "Selected Algorithm",
        best_model_name
    )

    st.divider()

    st.subheader("Project Overview")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            This project uses machine learning to classify
            Indian cyclone intensity into seven structural stages.

            The model analyses meteorological parameters such as:

            - Latitude and longitude
            - Wind speed
            - Atmospheric pressure
            - Pressure drop
            - Month and hour
            - Seasonal time features
            """
        )

    with col2:
        st.markdown(
            """
            **Project Objectives**

            - Classify cyclone intensity.
            - Analyse historical cyclone observations.
            - Compare machine learning algorithms.
            - Visualize cyclone patterns.
            - Understand the relationship between
              meteorological features and cyclone intensity.
            """
        )

    st.divider()

    st.subheader("Cyclone Stage Distribution")

    possible_stage_column = next(
        (
            column for column in [
                "stage",
                "label",
                "intensity",
                "structural_stage"
            ]
            if column in data.columns
        ),
        None
    )

    if possible_stage_column:

        stage_counts = (
            data[possible_stage_column]
            .astype(str)
            .value_counts()
            .reset_index()
        )

        stage_counts.columns = ["Stage", "Observations"]

        fig = px.bar(
            stage_counts,
            x="Stage",
            y="Observations",
            color="Stage",
            title="Distribution of Cyclone Stages"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    else:
        st.info(
            "A cyclone stage column was not found in the dataset."
        )


# ==================================================
# PAGE 2: CYCLONE PREDICTION
# ==================================================

elif page == "Cyclone Prediction":

    st.title("🌀 Cyclone Intensity Classification")

    st.write(
        "Enter the meteorological observations to classify "
        "the cyclone's current structural stage."
    )

    st.divider()

    basin_options = bundle.get("basins", [])

    if not isinstance(basin_options, (list, tuple)):
        basin_options = []

    if not basin_options and "basin" in data.columns:
        basin_options = sorted(
            data["basin"].dropna().astype(str).unique().tolist()
        )

    if not basin_options:
        basin_options = ["Unknown"]

    defaults = bundle.get("defaults", {})

    lat_default = get_default_value("lat", 15.0)
    lon_default = get_default_value("lon", 85.0)
    wind_default = get_default_value("wind", 50.0)
    pressure_default = get_default_value("pressure", 990.0)
    pressure_drop_default = get_default_value(
        "pressure_drop",
        5.0
    )

    with st.form("prediction_form"):

        st.subheader("Meteorological Parameters")

        col1, col2, col3 = st.columns(3)

        with col1:
            latitude = st.number_input(
                "Latitude",
                min_value=-90.0,
                max_value=90.0,
                value=float(np.clip(lat_default, -90, 90)),
                step=0.1
            )

            longitude = st.number_input(
                "Longitude",
                min_value=-180.0,
                max_value=180.0,
                value=float(np.clip(lon_default, -180, 180)),
                step=0.1
            )

            wind = st.number_input(
                "Wind Speed (knots)",
                min_value=0.0,
                max_value=300.0,
                value=float(np.clip(wind_default, 0, 300)),
                step=1.0
            )

        with col2:
            pressure = st.number_input(
                "Atmospheric Pressure (hPa)",
                min_value=800.0,
                max_value=1100.0,
                value=float(np.clip(pressure_default, 800, 1100)),
                step=1.0
            )

            pressure_drop = st.number_input(
                "Pressure Drop",
                min_value=-100.0,
                max_value=100.0,
                value=float(
                    np.clip(
                        pressure_drop_default,
                        -100,
                        100
                    )
                ),
                step=0.5
            )

            month = st.selectbox(
                "Month",
                options=list(range(1, 13)),
                format_func=lambda x: calendar.month_name[x],
                index=datetime.now().month - 1
            )

        with col3:
            hour = st.slider(
                "Hour",
                min_value=0,
                max_value=23,
                value=datetime.now().hour
            )

            basin = st.selectbox(
                "Cyclone Basin",
                options=basin_options
            )

            day_of_year = st.number_input(
                "Day of Year",
                min_value=1,
                max_value=366,
                value=datetime.now().timetuple().tm_yday
            )

        submitted = st.form_submit_button(
            "Classify Cyclone Intensity",
            width="stretch"
        )

    if submitted:

        day_sin = np.sin(
            2 * np.pi * day_of_year / 365.25
        )

        day_cos = np.cos(
            2 * np.pi * day_of_year / 365.25
        )

        input_values = {
            "lat": latitude,
            "lon": longitude,
            "wind": wind,
            "pressure": pressure,
            "pressure_drop": pressure_drop,
            "month": month,
            "hour": hour,
            "day_of_year_sin": day_sin,
            "day_of_year_cos": day_cos,
            "basin": basin
        }

        input_df = pd.DataFrame(
            [[input_values.get(feature, np.nan) for feature in features]],
            columns=features
        )

        try:
            prediction = model.predict(input_df)[0]

            prediction_name = get_label_name(prediction)

            st.divider()

            st.subheader("Classification Result")

            st.success(
                f"Predicted Cyclone Stage: {prediction_name} ({prediction})"
            )

            st.info(
                "This result represents a machine learning classification "
                "of the supplied observations, not a future cyclone forecast."
            )

            if hasattr(model, "predict_proba"):

                probabilities = model.predict_proba(input_df)[0]

                classes = model.classes_

                probability_df = pd.DataFrame({
                    "Cyclone Stage": [
                        get_label_name(label)
                        for label in classes
                    ],
                    "Probability": probabilities
                })

                probability_df["Probability"] *= 100

                probability_df = probability_df.sort_values(
                    "Probability",
                    ascending=False
                )

                st.subheader("Prediction Confidence")

                fig = px.bar(
                    probability_df,
                    x="Probability",
                    y="Cyclone Stage",
                    orientation="h",
                    text_auto=".2f",
                    title="Predicted Probability by Cyclone Stage"
                )

                st.plotly_chart(
                    fig,
                    width="stretch"
                )

        except Exception as error:
            st.error(
                f"Prediction failed: {error}"
            )


# ==================================================
# PAGE 3: MODEL PERFORMANCE
# ==================================================

elif page == "Model Performance":

    st.title("📊 Model Performance")

    st.write(
        "Evaluation results from the cyclone classification experiments."
    )

    st.divider()

    st.subheader("Selected Model")

    st.success(
        f"Best Performing Model: {best_model_name}"
    )

    summary = get_metric_values(
        bundle.get("summary", {})
    )

    if isinstance(summary, dict):

        metric_columns = st.columns(3)

        metrics_to_show = [
            "accuracy",
            "precision_macro",
            "recall_macro",
            "f1_macro",
            "f1_weighted",
            "balanced_accuracy"
        ]

        for index, metric in enumerate(metrics_to_show):

            if metric in summary:

                value = summary[metric]

                try:
                    value = float(value)
                    display_value = f"{value * 100:.2f}%"
                except (TypeError, ValueError):
                    display_value = str(value)

                metric_columns[index % 3].metric(
                    metric.replace("_", " ").title(),
                    display_value
                )

    elif isinstance(summary, pd.DataFrame):
        st.dataframe(
            summary,
            width="stretch"
        )

    experiments = bundle.get("experiments", {})

    st.divider()

    st.subheader("Experiment Comparison")

    if isinstance(experiments, dict):

        experiment_rows = []

        for experiment_name, experiment_result in experiments.items():

            if isinstance(experiment_result, dict):

                row = {
                    "Experiment": experiment_name
                }

                row.update(experiment_result)

                experiment_rows.append(row)

        if experiment_rows:

            experiment_df = pd.DataFrame(experiment_rows)

            st.dataframe(
                experiment_df,
                width="stretch"
            )

            numeric_columns = experiment_df.select_dtypes(
                include=np.number
            ).columns.tolist()

            if numeric_columns:

                metric_column = st.selectbox(
                    "Select Metric",
                    options=numeric_columns
                )

                fig = px.bar(
                    experiment_df,
                    x="Experiment",
                    y=metric_column,
                    color="Experiment",
                    title=f"Experiment Comparison: {metric_column}"
                )

                st.plotly_chart(
                    fig,
                    width="stretch"
                )

    elif isinstance(experiments, (list, tuple)):
        st.write(experiments)

    else:
        st.info(
            "Experiment comparison data is unavailable."
        )


# ==================================================
# PAGE 4: DATASET ANALYSIS
# ==================================================

elif page == "Dataset Analysis":

    st.title("📁 Dataset Analysis")

    st.write(
        "Explore the historical cyclone observations used by the project."
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Rows",
        f"{len(data):,}"
    )

    col2.metric(
        "Total Columns",
        len(data.columns)
    )

    col3.metric(
        "Missing Values",
        int(data.isnull().sum().sum())
    )

    st.subheader("Dataset Preview")

    st.dataframe(
        data.head(100),
        width="stretch"
    )

    st.divider()

    st.subheader("Dataset Information")

    information_df = pd.DataFrame({
        "Column": data.columns,
        "Data Type": data.dtypes.astype(str).values,
        "Missing Values": data.isnull().sum().values
    })

    st.dataframe(
        information_df,
        width="stretch"
    )

    st.divider()

    st.subheader("Feature Distribution")

    available_numeric = data.select_dtypes(
        include=np.number
    ).columns.tolist()

    if available_numeric:

        selected_feature = st.selectbox(
            "Select Feature",
            available_numeric
        )

        fig = px.histogram(
            data,
            x=selected_feature,
            nbins=40,
            title=f"Distribution of {selected_feature}"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )

    st.divider()

    st.subheader("Correlation Analysis")

    numeric_data = data.select_dtypes(
        include=np.number
    )

    if numeric_data.shape[1] >= 2:

        correlation = numeric_data.corr()

        fig = px.imshow(
            correlation,
            text_auto=".2f",
            aspect="auto",
            title="Feature Correlation Heatmap"
        )

        st.plotly_chart(
            fig,
            width="stretch"
        )


# ==================================================
# PAGE 5: INDIAN CYCLONE MAP
# ==================================================

elif page == "Indian Cyclone Map":

    st.title("🗺️ Indian Cyclone Map")

    st.write(
        "Geographical visualization of cyclone observations."
    )

    st.divider()

    if "lat" in data.columns and "lon" in data.columns:

        map_data = data.copy()

        map_data["lat"] = pd.to_numeric(
            map_data["lat"],
            errors="coerce"
        )

        map_data["lon"] = pd.to_numeric(
            map_data["lon"],
            errors="coerce"
        )

        map_data = map_data.dropna(
            subset=["lat", "lon"]
        )

        map_data = map_data[
            map_data["lat"].between(-90, 90)
            & map_data["lon"].between(-180, 180)
        ]

        color_column = next(
            (
                column for column in [
                    "stage",
                    "label",
                    "intensity",
                    "structural_stage"
                ]
                if column in map_data.columns
            ),
            None
        )

        if not map_data.empty:

            fig = px.scatter_geo(
                map_data,
                lat="lat",
                lon="lon",
                color=color_column,
                hover_name="basin" if "basin" in map_data.columns else None,
                projection="natural earth",
                title="Historical Cyclone Observation Locations"
            )

            fig.update_geos(
                showcountries=True,
                showcoastlines=True,
                lataxis_range=[-40, 40],
                lonaxis_range=[40, 130]
            )

            fig.update_layout(
                height=600
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

            st.caption(
                "Map points represent historical observations in the dataset."
            )

        else:
            st.warning(
                "No valid latitude and longitude observations are available."
            )

    else:
        st.warning(
            "Latitude and longitude columns are required for map visualization."
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.sidebar.divider()

st.sidebar.caption(
    "Indian Cyclone Intelligence | Machine Learning Project"
)

st.sidebar.caption(
    "Current Cyclone Structural Stage Classification"
)
