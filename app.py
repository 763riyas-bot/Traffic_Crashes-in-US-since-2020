import mysql.connector
import pandas as pd
import streamlit as st
from pathlib import Path


# Step 1: Connect to MySQL
connection = mysql.connector.connect(
    host='localhost',
    user='root',
    password='Puchib763@',   # replace with your password
    port=3307,                # adjust if needed
    database='traffic_crashes' # confirmed to exist
)

# Step 2: Verify connection
if connection.is_connected():
    print("Connected to MySQL!")

# Step 3: Create a cursor
cursor = connection.cursor()



# Relative path (file inside project_1 folder)
rel_path = Path("Traffic_CrashesData.csv")

# Load into pandas
df = pd.read_csv(rel_path)

print(df.head())

# Step 4: Define the SQL query
create_table_query = """
CREATE TABLE IF NOT EXISTS crash_data (
    CRASH_RECORD_ID VARCHAR(50),
    CRASH_DATE DATETIME,
        POSTED_SPEED_LIMIT INT,
        TRAFFIC_CONTROL_DEVICE VARCHAR(100),
        DEVICE_CONDITION VARCHAR(100),
        WEATHER_CONDITION VARCHAR(100),
        LIGHTING_CONDITION VARCHAR(100),
        FIRST_CRASH_TYPE VARCHAR(100),
        TRAFFICWAY_TYPE VARCHAR(100),
        ALIGNMENT VARCHAR(100),
        ROADWAY_SURFACE_COND VARCHAR(100),
        ROAD_DEFECT VARCHAR(100),
        REPORT_TYPE VARCHAR(100),
        CRASH_TYPE VARCHAR(100),
        DAMAGE VARCHAR(100),
        DATE_POLICE_NOTIFIED DATETIME,
        PRIM_CONTRIBUTORY_CAUSE VARCHAR(255),
        SEC_CONTRIBUTORY_CAUSE VARCHAR(255),
        STREET_NO INT,
        STREET_DIRECTION VARCHAR(10),
        STREET_NAME VARCHAR(255),
        BEAT_OF_OCCURRENCE VARCHAR(50),
        NUM_UNITS INT,
        MOST_SEVERE_INJURY VARCHAR(100),
        INJURIES_TOTAL INT,
        INJURIES_FATAL INT,
        INJURIES_INCAPACITATING INT,
        INJURIES_NON_INCAPACITATING INT,
        INJURIES_REPORTED_NOT_EVIDENT INT,
        INJURIES_NO_INDICATION INT,
        INJURIES_UNKNOWN INT,
        CRASH_HOUR INT,
        CRASH_DAY_OF_WEEK VARCHAR(20),
        CRASH_MONTH VARCHAR(20),
        LATITUDE DECIMAL(9,6),
        LONGITUDE DECIMAL(9,6),
        LOCATION VARCHAR(100),
        date DATE,
        year INT
    );
    """

if connection.is_connected():
    print("Connected to MySQL!")

    cursor = connection.cursor()
    # your SQL + CSV work here
    cursor.close()
    connection.close()
else:
    print("Connection failed!")


# Load your CSV file
df = pd.read_csv("Traffic_CrashesData.csv")

# Show the shape (rows, columns)
print("DataFrame shape:", df.shape)

# Show the first 10 rows
print("\nFirst 10 rows:")
print(df.head(10))

# Show column names
print("\nColumn names:")
print(df.columns.tolist())
import streamlit as st
import pandas as pd
import altair as alt

# --- Show the question at the top ---
st.title("Find the top 5 most dangerous combinations of weather and crash type based on TOTAL_CRASHES")

# Load your crash dataset
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Group by WEATHER_CONDITION + CRASH_TYPE and count crashes ---
combo_counts = (
    df.groupby(["WEATHER_CONDITION", "CRASH_TYPE"])["CRASH_RECORD_ID"]
    .count()
    .reset_index(name="TOTAL_CRASHES")
)

# --- Sort and pick top 5 ---
top5 = combo_counts.sort_values("TOTAL_CRASHES", ascending=False).head(5)

# --- Create a combined label for plotting ---
top5["COMBO"] = top5["WEATHER_CONDITION"] + " + " + top5["CRASH_TYPE"]

# --- Altair chart with labels ---
chart = (
    alt.Chart(top5)
    .mark_bar(color="steelblue")
    .encode(
        x=alt.X("COMBO", sort="-y", title="Weather + Crash Type"),
        y=alt.Y("TOTAL_CRASHES", title="TOTAL_CRASHES")
    )
    .properties(width=600, height=400)
)

# Add text labels on bars
text = chart.mark_text(
    align="center",
    baseline="bottom",
    dy=-5,
    color="black"
).encode(
    text="TOTAL_CRASHES"
)

# Show chart
st.altair_chart(chart + text, use_container_width=True)

# --- Show the top 5 data table ---
st.dataframe(top5[["WEATHER_CONDITION", "CRASH_TYPE", "TOTAL_CRASHES"]])


import streamlit as st
import pandas as pd
import altair as alt

# --- Show the question at the top ---
st.title("Identify the top 10 streets with the highest number of injury crashes")

# Load your crash dataset
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Filter only injury crashes ---
injury_crashes = df[df["MOST_SEVERE_INJURY"].str.contains("INJURY", case=False, na=False)]

# --- Group by STREET_NAME and count crashes ---
street_counts = (
    injury_crashes.groupby("STREET_NAME")["CRASH_RECORD_ID"]
    .count()
    .reset_index(name="TOTAL_INJURY_CRASHES")
)

# --- Sort and pick top 10 ---
top10 = street_counts.sort_values("TOTAL_INJURY_CRASHES", ascending=False).head(10)

# --- Display the table in Streamlit ---
st.subheader("Top 10 Streets with Injury Crashes (Table)")
st.dataframe(top10)

# --- Visualization (Bar Chart) ---
st.subheader("Top 10 Streets with Injury Crashes (Visualization)")
chart = (
    alt.Chart(top10)
    .mark_bar(color="darkred")
    .encode(
        x=alt.X("STREET_NAME", sort="-y", title="Street"),
        y=alt.Y("TOTAL_INJURY_CRASHES", title="Number of Injury Crashes")
    )
    .properties(width=700, height=400)
)

# Add text labels on bars
text = chart.mark_text(
    align="center",
    baseline="bottom",
    dy=-5,
    color="black"
).encode(
    text="TOTAL_INJURY_CRASHES"
)

# Show chart in Streamlit
st.altair_chart(chart + text, use_container_width=True)



import streamlit as st
import pandas as pd
import altair as alt

# --- Show the question at the top ---
st.title("Find the percentage of crashes that resulted in injuries for each crash type.")

# Load crash dataset
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Calculate injury percentage for each crash type ---
injury_percentage = (
    df.groupby("CRASH_TYPE")
    .apply(lambda g: (g[g["INJURIES_TOTAL"] > 0].shape[0] * 100.0) / g.shape[0])
    .reset_index(name="injury_percentage")
)

# --- Display the table in Streamlit ---
st.subheader("Injury Percentage by Crash Type (Table)")
st.dataframe(injury_percentage)

# --- Altair chart ---
st.subheader("Injury Percentage by Crash Type (Visualization)")
chart = (
    alt.Chart(injury_percentage)
    .mark_bar(color="steelblue")
    .encode(
        x=alt.X("CRASH_TYPE", sort="-y", title="Crash Type"),
        y=alt.Y("injury_percentage", title="Injury Percentage (%)")
    )
    .properties(width=700, height=400)
)

# Add text labels on bars
text = chart.mark_text(
    align="center",
    baseline="bottom",
    dy=-5,
    color="black"
).encode(
    text=alt.Text("injury_percentage", format=".1f")
)

# Show chart in Streamlit
st.altair_chart(chart + text, use_container_width=True)

import streamlit as st
import pandas as pd
import altair as alt

# --- Show the question at the top ---
st.title("Determine the peak crash hour for each month.")

# Load crash dataset
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Ensure CRASH_DATE is datetime ---
df['CRASH_DATE'] = pd.to_datetime(df['CRASH_DATE'], errors='coerce')

# --- Extract month ---
df['month'] = df['CRASH_DATE'].dt.month

# --- Use CRASH_HOUR directly ---
df['hour'] = df['CRASH_HOUR']

# --- Count crashes per month-hour ---
counts = (
    df.groupby(['month', 'hour'])
    .size()
    .reset_index(name='crash_count')
)

# --- For each month, select the peak crash hour ---
peak_hours = counts.loc[counts.groupby('month')['crash_count'].idxmax()]

# --- Display the table in Streamlit ---
st.subheader("Peak Crash Hour for Each Month (Table)")
st.dataframe(peak_hours)

# --- Altair chart ---
st.subheader("Peak Crash Hour for Each Month (Visualization)")
chart = (
    alt.Chart(peak_hours)
    .mark_bar(color="darkblue")
    .encode(
        x=alt.X("month:O", title="Month"),
        y=alt.Y("crash_count:Q", title="Peak Crash Count"),
        color=alt.Color("hour:N", title="Peak Hour"),
        tooltip=["month", "hour", "crash_count"]
    )
    .properties(width=700, height=400)
)

# Add text labels (show peak hour on each bar)
text = chart.mark_text(
    align="center",
    baseline="bottom",
    dy=-5,
    color="black"
).encode(
    text="hour"
)

# Show chart in Streamlit
st.altair_chart(chart + text, use_container_width=True)

import streamlit as st
import pandas as pd
import altair as alt

# --- Show the question at the top ---
st.title("Find the top 5 primary causes of crashes during night time (CRASH_HOUR ≥ 18).")

# Load crash dataset
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Filter for night time crashes (CRASH_HOUR >= 18) ---
night_df = df[df["CRASH_HOUR"] >= 18]

# --- Group by PRIM_CONTRIBUTORY_CAUSE and count ---
cause_counts = (
    night_df.groupby("PRIM_CONTRIBUTORY_CAUSE")
    .size()
    .reset_index(name="crash_count")
)

# --- Sort and pick top 5 ---
top5 = cause_counts.sort_values("crash_count", ascending=False).head(5)

# --- Display the table in Streamlit ---
st.subheader("Top 5 Primary Causes of Night-Time Crashes (Table)")
st.dataframe(top5)

# --- Altair chart with labels ---
st.subheader("Top 5 Primary Causes of Night-Time Crashes (Visualization)")
chart = (
    alt.Chart(top5)
    .mark_bar(color="purple")
    .encode(
        y=alt.Y("PRIM_CONTRIBUTORY_CAUSE", sort="-x", title="Primary Contributory Cause"),
        x=alt.X("crash_count", title="Crash Count")
    )
    .properties(width=700, height=400)
)

# Add text labels on bars
text = chart.mark_text(
    align="left",
    baseline="middle",
    dx=3,
    color="black"
).encode(
    text="crash_count"
)

# Show chart in Streamlit
st.altair_chart(chart + text, use_container_width=True)
import streamlit as st
import pandas as pd
import altair as alt

# --- Show the question at the top ---
st.title("Compare average number of injuries in daylight vs darkness conditions.")

# Load crash dataset
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Filter only daylight and darkness conditions ---
filtered_df = df[df["LIGHTING_CONDITION"].isin(["Daylight", "Darkness"])]

# --- Calculate average injuries ---
avg_injuries = (
    filtered_df.groupby("LIGHTING_CONDITION")["INJURIES_TOTAL"]
    .mean()
    .reset_index(name="avg_injuries")
)

# --- Display the table in Streamlit ---
st.subheader("Average Injuries by Lighting Condition (Table)")
st.dataframe(avg_injuries)

# --- Altair chart ---
st.subheader("Average Injuries by Lighting Condition (Visualization)")
chart = (
    alt.Chart(avg_injuries)
    .mark_bar(color="orange")
    .encode(
        x=alt.X("LIGHTING_CONDITION", title="Lighting Condition"),
        y=alt.Y("avg_injuries", title="Average Injuries")
    )
    .properties(width=700, height=400)
)

# Add text labels on bars
text = chart.mark_text(
    align="center",
    baseline="bottom",
    dy=-5,
    color="black"
).encode(
    text=alt.Text("avg_injuries", format=".2f")
)

# Show chart in Streamlit
st.altair_chart(chart + text, use_container_width=True)
import streamlit as st
import pandas as pd
import altair as alt

# --- Show the question at the top ---
st.title("Find which traffic control device type has the highest average injuries per crash.")

# Load crash dataset
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Group by TRAFFIC_CONTROL_DEVICE and calculate average injuries ---
avg_injuries = (
    df.groupby("TRAFFIC_CONTROL_DEVICE")["INJURIES_TOTAL"]
    .mean()
    .reset_index(name="avg_injuries_per_crash")
)

# --- Sort and pick the top device ---
top_device = avg_injuries.sort_values("avg_injuries_per_crash", ascending=False).head(1)

# --- Display the table in Streamlit ---
st.subheader("Traffic Control Device with Highest Average Injuries (Table)")
st.dataframe(top_device)

# --- Altair chart (show all devices for comparison) ---
st.subheader("Average Injuries per Crash by Traffic Control Device (Visualization)")
chart = (
    alt.Chart(avg_injuries)
    .mark_bar(color="teal")
    .encode(
        x=alt.X("TRAFFIC_CONTROL_DEVICE", sort="-y", title="Traffic Control Device"),
        y=alt.Y("avg_injuries_per_crash", title="Average Injuries per Crash")
    )
    .properties(width=700, height=400)
)

# Add text labels on bars
text = chart.mark_text(
    align="center",
    baseline="bottom",
    dy=-5,
    color="black"
).encode(
    text=alt.Text("avg_injuries_per_crash", format=".2f")
)

# Show chart in Streamlit
st.altair_chart(chart + text, use_container_width=True)
import streamlit as st
import pandas as pd
import altair as alt

# --- Title and Question ---
st.title("Crash Data Analysis")
st.subheader("Question:")
st.write("Identify the top 5 locations (latitude/longitude) with the highest crash frequency.")

# --- Load Dataset ---
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Group by Latitude + Longitude and count crashes ---
location_counts = (
    df.groupby(["LATITUDE", "LONGITUDE"])
    .size()
    .reset_index(name="total_crashes")
)

# --- Sort and pick top 5 ---
top5_locations = location_counts.sort_values("total_crashes", ascending=False).head(5)

# --- Display Data Table ---
st.subheader("Top 5 Locations with Highest Crash Frequency (Data)")
st.dataframe(top5_locations)

# --- Create combined label for plotting ---
top5_locations["location"] = (
    top5_locations["LATITUDE"].astype(str) + ", " + top5_locations["LONGITUDE"].astype(str)
)

# --- Altair chart ---
chart = (
    alt.Chart(top5_locations)
    .mark_bar(color="darkorange")
    .encode(
        x=alt.X("location", sort="-y", title="Latitude, Longitude"),
        y=alt.Y("total_crashes", title="Total Crashes")
    )
    .properties(width=600, height=400)
)

# Add text labels on bars
text = chart.mark_text(
    align="center",
    baseline="bottom",
    dy=-5,
    color="black"
).encode(
    text="total_crashes"
)

# --- Show Chart ---
st.subheader("Visualization")
st.altair_chart(chart + text, use_container_width=True)
import streamlit as st
import pandas as pd
import altair as alt

# --- Title and Question ---
st.title("Crash Data Analysis")
st.subheader("Question:")
st.write("Find the top 5 streets with the highest injury rate, considering only streets with more than 100 crashes.")

# --- Load Dataset ---
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Calculate total crashes per street ---
street_totals = (
    df.groupby("STREET_NAME")["CRASH_RECORD_ID"]
    .count()
    .reset_index(name="total_crashes")
)

# --- Calculate injury crashes per street ---
injury_crashes = df[df["MOST_SEVERE_INJURY"].str.contains("INJURY", case=False, na=False)]
street_injuries = (
    injury_crashes.groupby("STREET_NAME")["CRASH_RECORD_ID"]
    .count()
    .reset_index(name="injury_crashes")
)

# --- Merge totals and injuries ---
street_stats = pd.merge(street_totals, street_injuries, on="STREET_NAME", how="left").fillna(0)

# --- Compute injury rate ---
street_stats["injury_rate"] = street_stats["injury_crashes"] / street_stats["total_crashes"]

# --- Filter streets with more than 100 crashes ---
filtered = street_stats[street_stats["total_crashes"] > 100]

# --- Sort by injury rate and pick top 5 ---
top5 = filtered.sort_values("injury_rate", ascending=False).head(5)

# --- Display Data Table ---
st.subheader("Top 5 Streets with Highest Injury Rate (Data)")
st.dataframe(top5)

# --- Altair chart ---
chart = (
    alt.Chart(top5)
    .mark_bar(color="darkred")
    .encode(
        x=alt.X("STREET_NAME", sort="-y", title="Street"),
        y=alt.Y("injury_rate", title="Injury Rate"),
        tooltip=["total_crashes", "injury_crashes", "injury_rate"]
    )
    .properties(width=600, height=400)
)

# ✅ FIXED: formatting moved into alt.Text
text = chart.mark_text(
    align="center",
    baseline="bottom",
    dy=-5,
    color="black"
).encode(
    text=alt.Text("injury_rate", format=".2f")
)

# --- Show Chart ---
st.subheader("Visualization")
st.altair_chart(chart + text, use_container_width=True)
import streamlit as st
import pandas as pd
import altair as alt

# --- Title and Question ---
st.title("Crash Data Analysis")
st.subheader("Question:")
st.write("For each year, identify the most common crash type.")

# --- Load Dataset ---
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Extract Year from CRASH_DATE (assuming column exists) ---
# If CRASH_DATE is already datetime, skip the conversion
df["CRASH_DATE"] = pd.to_datetime(df["CRASH_DATE"], errors="coerce")
df["YEAR"] = df["CRASH_DATE"].dt.year

# --- Count crashes per Year + Crash Type ---
yearly_counts = (
    df.groupby(["YEAR", "CRASH_TYPE"])
    .size()
    .reset_index(name="total_crashes")
)

# --- Find most common crash type per year ---
idx = yearly_counts.groupby("YEAR")["total_crashes"].idxmax()
most_common = yearly_counts.loc[idx].reset_index(drop=True)

# --- Display Data Table ---
st.subheader("Most Common Crash Type per Year (Data)")
st.dataframe(most_common)

# --- Altair chart ---
chart = (
    alt.Chart(most_common)
    .mark_bar(color="steelblue")
    .encode(
        x=alt.X("YEAR:O", title="Year"),
        y=alt.Y("total_crashes", title="Total Crashes"),
        tooltip=["CRASH_TYPE", "total_crashes"]
    )
    .properties(width=700, height=400)
)

# Add text labels on bars
text = chart.mark_text(
    align="center",
    baseline="bottom",
    dy=-5,
    color="black"
).encode(
    text=alt.Text("CRASH_TYPE")
)

# --- Show Chart ---
st.subheader("Visualization")
st.altair_chart(chart + text, use_container_width=True)
import streamlit as st
import pandas as pd
import altair as alt

# --- Title and Question ---
st.title("Crash Data Analysis")
st.subheader("Question:")
st.write("Find the day of the week with the highest average crashes per hour.")

# --- Load Dataset ---
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Ensure datetime parsing ---
df["CRASH_DATE"] = pd.to_datetime(df["CRASH_DATE"], errors="coerce")

# --- Extract day of week and hour ---
df["day_of_week"] = df["CRASH_DATE"].dt.day_name()
df["hour"] = df["CRASH_HOUR"] if "CRASH_HOUR" in df.columns else pd.to_datetime(df["CRASH_TIME"], errors="coerce").dt.hour

# --- Count crashes per day-hour ---
counts = (
    df.groupby(["day_of_week", "hour"])
    .size()
    .reset_index(name="crash_count")
)

# --- Compute average crashes per hour for each day ---
avg_per_day = (
    counts.groupby("day_of_week")["crash_count"]
    .mean()
    .reset_index(name="avg_crashes_per_hour")
)

# --- Find day with highest average ---
top_day = avg_per_day.sort_values("avg_crashes_per_hour", ascending=False).head(1)

# --- Display Data Table ---
st.subheader("Day of Week with Highest Average Crashes per Hour (Data)")
st.dataframe(avg_per_day)

# --- Altair chart ---
chart = (
    alt.Chart(avg_per_day)
    .mark_bar(color="darkgreen")
    .encode(
        x=alt.X("day_of_week", sort="-y", title="Day of Week"),
        y=alt.Y("avg_crashes_per_hour", title="Average Crashes per Hour"),
        tooltip=["day_of_week", "avg_crashes_per_hour"]
    )
    .properties(width=700, height=400)
)

# Add text labels on bars
text = chart.mark_text(
    align="center",
    baseline="bottom",
    dy=-5,
    color="black"
).encode(
    text=alt.Text("avg_crashes_per_hour", format=".2f")
)

# --- Show Chart ---
st.subheader("Visualization")
st.altair_chart(chart + text, use_container_width=True)
import streamlit as st
import pandas as pd
import altair as alt

# --- Title and Question ---
st.title("Crash Data Analysis")
st.subheader("Question:")
st.write("Identify high-risk time slots: Group hours into buckets (Morning, Afternoon, Evening, Night) and find which bucket has the highest injury crashes.")

# --- Load Dataset ---
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Ensure CRASH_HOUR column exists ---
# If CRASH_HOUR is not present, extract from CRASH_TIME
if "CRASH_HOUR" in df.columns:
    df["hour"] = df["CRASH_HOUR"]
else:
    df["hour"] = pd.to_datetime(df["CRASH_TIME"], errors="coerce").dt.hour

# --- Define time buckets ---
def assign_bucket(hour):
    if 6 <= hour < 12:
        return "Morning"
    elif 12 <= hour < 18:
        return "Afternoon"
    elif 18 <= hour < 24:
        return "Evening"
    else:
        return "Night"

df["time_bucket"] = df["hour"].apply(assign_bucket)

# --- Filter injury crashes ---
injury_crashes = df[df["MOST_SEVERE_INJURY"].str.contains("INJURY", case=False, na=False)]

# --- Count injury crashes per bucket ---
bucket_counts = (
    injury_crashes.groupby("time_bucket")
    .size()
    .reset_index(name="injury_crashes")
    .sort_values("injury_crashes", ascending=False)
)

# --- Display Data Table ---
st.subheader("Injury Crashes by Time Bucket (Data)")
st.dataframe(bucket_counts)

# --- Altair chart ---
chart = (
    alt.Chart(bucket_counts)
    .mark_bar(color="purple")
    .encode(
        x=alt.X("time_bucket", sort="-y", title="Time Bucket"),
        y=alt.Y("injury_crashes", title="Injury Crashes"),
        tooltip=["time_bucket", "injury_crashes"]
    )
    .properties(width=700, height=400)
)

# Add text labels on bars
text = chart.mark_text(
    align="center",
    baseline="bottom",
    dy=-5,
    color="black"
).encode(
    text=alt.Text("injury_crashes")
)

# --- Show Chart ---
st.subheader("Visualization")
st.altair_chart(chart + text, use_container_width=True)
import streamlit as st
import pandas as pd
import altair as alt

# --- Title and Question ---
st.title("Crash Data Analysis")
st.subheader("Question:")
st.write("Find the top 3 contributing causes for each crash type (using window functions like ROW_NUMBER or RANK).")

# --- Load Dataset ---
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Combine primary and secondary causes into one column ---
df_long = pd.melt(
    df,
    id_vars=["CRASH_TYPE"],
    value_vars=["PRIM_CONTRIBUTORY_CAUSE", "SEC_CONTRIBUTORY_CAUSE"],
    var_name="Cause_Type",
    value_name="Contributory_Cause"
)

# --- Group by Crash Type + Cause ---
cause_counts = (
    df_long.groupby(["CRASH_TYPE", "Contributory_Cause"])
    .size()
    .reset_index(name="total_crashes")
)

# --- Rank causes within each crash type ---
cause_counts["rank"] = (
    cause_counts.groupby("CRASH_TYPE")["total_crashes"]
    .rank(method="first", ascending=False)
)

# --- Filter top 3 per crash type ---
top3_causes = cause_counts[cause_counts["rank"] <= 3].sort_values(["CRASH_TYPE", "rank"])

# --- Display Data Table ---
st.subheader("Top 3 Contributing Causes per Crash Type (Data)")
st.dataframe(top3_causes)

# --- Altair chart ---
bars = alt.Chart(top3_causes).mark_bar().encode(
    x=alt.X("Contributory_Cause:N", title="Contributing Cause"),
    y=alt.Y("total_crashes:Q", title="Total Crashes"),
    color="CRASH_TYPE:N",
    column=alt.Column("CRASH_TYPE:N", title="Crash Type"),
    tooltip=["CRASH_TYPE", "Contributory_Cause", "total_crashes", "rank"]
)

labels = bars.mark_text(
    align="center",
    baseline="middle",
    dy=-10,
    color="black"
).encode(
    text="total_crashes:Q"
)

# --- Show Chart ---
st.subheader("Visualization")
st.altair_chart(bars + labels, use_container_width=True)
import streamlit as st
import pandas as pd
import altair as alt

# --- Title and Question ---
st.title("Crash Data Analysis")
st.subheader("Question:")
st.write("Calculate the year-over-year growth rate of crashes (using LAG() window function).")

# --- Load Dataset ---
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Extract Year from crash date ---
# Adjust column name if your dataset uses a different one (e.g., CRASH_DATE)
df["CRASH_DATE"] = pd.to_datetime(df["CRASH_DATE"])
df["Year"] = df["CRASH_DATE"].dt.year

# --- Count crashes per year ---
yearly_counts = df.groupby("Year").size().reset_index(name="total_crashes")

# --- Use LAG (shift) to get previous year's crashes ---
yearly_counts["prev_year_crashes"] = yearly_counts["total_crashes"].shift(1)

# --- Calculate growth rate ---
yearly_counts["growth_rate_%"] = (
    (yearly_counts["total_crashes"] - yearly_counts["prev_year_crashes"])
    / yearly_counts["prev_year_crashes"]
) * 100

# --- Display Data Table ---
st.subheader("Year-over-Year Growth Rate (Data)")
st.dataframe(yearly_counts)

# --- Visualization ---
line = alt.Chart(yearly_counts).mark_line(point=True).encode(
    x=alt.X("Year:O", title="Year"),
    y=alt.Y("growth_rate_%:Q", title="Growth Rate (%)"),
    tooltip=["Year", "total_crashes", "prev_year_crashes", "growth_rate_%"]
)

labels = line.mark_text(
    align="center",
    baseline="bottom",
    dy=-10,
    color="black"
).encode(
    text=alt.Text("growth_rate_%:Q", format=".1f")
)

# --- Show Chart ---
st.subheader("Visualization")
st.altair_chart(line + labels, use_container_width=True)
import streamlit as st
import pandas as pd
import altair as alt

# --- Title and Question ---
st.title("Crash Data Analysis")
st.subheader("Question:")
st.write("Identify hotspot zones: Group nearby locations (round latitude & longitude to 2 decimal places) and find top 10 zones with highest crashes.")

# --- Load Dataset ---
df = pd.read_csv("Traffic_CrashesData.csv")

# --- Round latitude and longitude to 2 decimal places ---
df["lat_round"] = df["LATITUDE"].round(2)
df["lon_round"] = df["LONGITUDE"].round(2)

# --- Group by rounded coordinates ---
zone_counts = (
    df.groupby(["lat_round", "lon_round"])
    .size()
    .reset_index(name="total_crashes")
)

# --- Find top 10 zones ---
top10_zones = zone_counts.sort_values("total_crashes", ascending=False).head(10)

# --- Display Data Table ---
st.subheader("Top 10 Hotspot Zones (Data)")
st.dataframe(top10_zones)

# --- Visualization ---
chart = alt.Chart(top10_zones).mark_circle(size=200).encode(
    x=alt.X("lon_round:Q", title="Longitude (rounded)"),
    y=alt.Y("lat_round:Q", title="Latitude (rounded)"),
    size=alt.Size("total_crashes:Q", title="Crash Count", scale=alt.Scale(range=[100, 1000])),
    color=alt.Color("total_crashes:Q", scale=alt.Scale(scheme="reds")),
    tooltip=["lat_round", "lon_round", "total_crashes"]
)

labels = chart.mark_text(
    align="center",
    baseline="middle",
    dy=-10,
    color="black"
).encode(
    text="total_crashes:Q"
)

# --- Show Chart ---
st.subheader("Visualization")
st.altair_chart(chart + labels, use_container_width=True)

















































































