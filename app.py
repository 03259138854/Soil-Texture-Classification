
# =====================================================
# SOIL TEXTURE CLASSIFICATION SYSTEM
# AE-201 COMPUTER PROGRAMMING LAB
# UET PESHAWAR
# =====================================================

import streamlit as st
import csv
import os
from datetime import datetime

# PAGE SETTINGS

st.set_page_config(
    page_title="Soil Texture Classification",
    page_icon="🌱",
    layout="centered"
)

# USDA CLASSIFICATION FUNCTION

def classify_soil(sand, silt, clay):

    # Sand
    if silt + 1.5 * clay < 15:
        return "Sand"

    # Loamy Sand
    elif silt + 2 * clay < 30:
        return "Loamy Sand"

    # Sandy Clay
    elif clay >= 35 and sand > 45:
        return "Sandy Clay"

    # Silty Clay
    elif clay >= 40 and silt >= 40:
        return "Silty Clay"

    # Clay
    elif clay >= 40:
        return "Clay"

    # Sandy Clay Loam
    elif (20 <= clay < 35 and
          silt < 28 and sand > 45):
        return "Sandy Clay Loam"

    # Clay Loam
    elif (27 <= clay < 40 and
          20 < sand <= 45):
        return "Clay Loam"

    # Silty Clay Loam
    elif (27 <= clay < 40 and sand <= 20):
        return "Silty Clay Loam"

    # Silt
    elif silt >= 80 and clay < 12:
        return "Silt"

    # Silt Loam
    elif ((50 <= silt < 80 and clay < 12) or
          (silt >= 50 and 12 <= clay < 27)):
        return "Silt Loam"

    # Loam
    elif (7 <= clay < 27 and
          28 <= silt < 50 and sand <= 52):
        return "Loam"

    # Sandy Loam
    elif ((7 <= clay < 20 and sand > 52) or
          (clay < 7 and silt < 50)):
        return "Sandy Loam"

    else:
        return "Classification Not Found"


# SAVE RESULTS FUNCTION

def save_result(sand, silt, clay, result):

    filename = "soil_results.csv"
    file_exists = os.path.exists(filename)

    with open(filename, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Date and Time",
                "Sand (%)",
                "Silt (%)",
                "Clay (%)",
                "Soil Texture"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            sand,
            silt,
            clay,
            result
        ])


# WEBSITE DESIGN

st.title("🌱 Soil Texture Classification System")

st.subheader("USDA Soil Texture Calculator")

st.write(
    "Enter the percentages of sand, silt and clay "
    "to determine the soil texture class."
)

st.info(
    "The total percentage of sand, silt and clay "
    "must equal 100%."
)

# INPUT SECTION

st.header("Enter Soil Particle Percentages")

sand = st.number_input(
    "Sand Percentage (%)",
    min_value=0.0,
    max_value=100.0,
    value=40.0,
    step=1.0
)

silt = st.number_input(
    "Silt Percentage (%)",
    min_value=0.0,
    max_value=100.0,
    value=40.0,
    step=1.0
)

clay = st.number_input(
    "Clay Percentage (%)",
    min_value=0.0,
    max_value=100.0,
    value=20.0,
    step=1.0
)

# CALCULATION

total = sand + silt + clay

st.write("**Total Percentage:**", round(total, 2), "%")

if st.button("Classify Soil", type="primary"):

    if abs(total - 100) > 0.01:

        st.error(
            "Invalid input! The total must equal 100%."
        )

    else:

        result = classify_soil(sand, silt, clay)

        st.success("Soil Classification Completed!")

        st.subheader("Classification Result")

        st.metric(
            label="Soil Texture Class",
            value=result
        )

        st.write("**Sand:**", sand, "%")
        st.write("**Silt:**", silt, "%")
        st.write("**Clay:**", clay, "%")

        if result != "Classification Not Found":

            try:
                save_result(sand, silt, clay, result)
                st.success("Result saved successfully!")

            except OSError:
                st.warning("Unable to save the result.")

        else:
            st.warning(
                "This sample needs further boundary verification."
            )


# SAMPLE TESTING

st.divider()

st.header("Test Different Soil Samples")

samples = [
    [90, 5, 5],
    [80, 15, 5],
    [40, 40, 20],
    [5, 90, 5],
    [55, 15, 30],
    [30, 30, 40]
]

if st.button("Run Sample Tests"):

    for sample in samples:

        sand_value = sample[0]
        silt_value = sample[1]
        clay_value = sample[2]

        soil_class = classify_soil(
            sand_value,
            silt_value,
            clay_value
        )

        st.write(
            str(sample) + " = " + soil_class
        )


# DOWNLOAD SAVED RESULTS

st.divider()

st.header("Download Soil Records")

if os.path.exists("soil_results.csv"):

    with open("soil_results.csv", "rb") as file:

        st.download_button(
            label="Download Results (CSV)",
            data=file,
            file_name="soil_results.csv",
            mime="text/csv"
        )

else:
    st.write("No saved soil records yet.")


# FOOTER

st.divider()

st.caption(
    "AE-201 Computer Programming Lab | "
    "Department of Agricultural Engineering | UET Peshawar"
)
