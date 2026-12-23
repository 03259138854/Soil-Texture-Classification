
# ============================================================
# SOIL TEXTURE CLASSIFICATION SYSTEM
# AE-201 COMPUTER PROGRAMMING LAB
# DEPARTMENT OF AGRICULTURAL ENGINEERING
# UET PESHAWAR
# ============================================================

import streamlit as st
import matplotlib.pyplot as plt
import csv
import io
from datetime import datetime

# ------------------------------------------------------------
# 1. PAGE CONFIGURATION
# ------------------------------------------------------------

st.set_page_config(
    page_title="Soil Texture Classification System",
    page_icon="🌱",
    layout="centered"
)

st.title("🌱 Soil Texture Classification System")
st.subheader("USDA Soil Texture Calculator")

st.write(
    "A Python-based system to determine soil texture "
    "using sand, silt and clay percentages."
)

st.info(
    "Enter the percentages of sand, silt and clay. "
    "Their total must equal 100%."
)

# ------------------------------------------------------------
# 2. SOIL CLASSIFICATION FUNCTION
# ------------------------------------------------------------

def classify_soil(sand, silt, clay):
    """
    Classify soil using USDA major textural class rules.

    Input:
        Sand percentage
        Silt percentage
        Clay percentage

    Output:
        Soil texture class
    """

    if sand + silt + clay < 99.99 or sand + silt + clay > 100.01:
        return "Invalid Total"

    if min(sand, silt, clay) < 0:
        return "Invalid Input"

    # Sand
    if silt + 1.5 * clay < 15:
        return "Sand"

    # Loamy Sand
    elif silt + 1.5 * clay >= 15 and silt + 2 * clay < 30:
        return "Loamy Sand"

    # Sandy Loam
    elif (
        (7 <= clay < 20 and sand > 52)
        or
        (clay < 7 and silt < 50 and silt + 2 * clay >= 30)
    ):
        return "Sandy Loam"

    # Loam
    elif 7 <= clay < 27 and 28 <= silt < 50 and sand <= 52:
        return "Loam"

    # Silt Loam
    elif (
        (silt >= 50 and 12 <= clay < 27)
        or
        (50 <= silt < 80 and clay < 12)
    ):
        return "Silt Loam"

    # Silt
    elif silt >= 80 and clay < 12:
        return "Silt"

    # Sandy Clay Loam
    elif 20 <= clay < 35 and silt < 28 and sand > 45:
        return "Sandy Clay Loam"

    # Clay Loam
    elif 27 <= clay < 40 and 20 < sand <= 45:
        return "Clay Loam"

    # Silty Clay Loam
    elif 27 <= clay < 40 and sand <= 20:
        return "Silty Clay Loam"

    # Sandy Clay
    elif clay >= 35 and sand > 45:
        return "Sandy Clay"

    # Silty Clay
    elif clay >= 40 and silt >= 40:
        return "Silty Clay"

    # Clay
    elif clay >= 40 and sand <= 45 and silt < 40:
        return "Clay"

    else:
        return "Boundary Case - Verify with USDA"


# ------------------------------------------------------------
# 3. USDA SOIL TEXTURAL TRIANGLE
# ------------------------------------------------------------

def draw_triangle(sand=None, silt=None, clay=None):

    height = 0.8660254

    fig, ax = plt.subplots(figsize=(8, 7))

    # Triangle coordinates
    sand_point = (0, 0)
    silt_point = (1, 0)
    clay_point = (0.5, height)

    # Draw outer triangle
    ax.plot(
        [sand_point[0], silt_point[0], clay_point[0],
         sand_point[0]],
        [sand_point[1], silt_point[1], clay_point[1],
         sand_point[1]],
        color="black",
        linewidth=2
    )

    # Draw percentage grid lines
    for value in range(10, 100, 10):

        p = value / 100

        # Constant clay lines
        x1 = 0.5 * p
        x2 = 1 - 0.5 * p
        y = height * p

        ax.plot(
            [x1, x2],
            [y, y],
            color="gray",
            linewidth=0.6,
            alpha=0.6
        )

        # Constant sand lines
        ax.plot(
            [1 - p, 0.5 * (1 - p)],
            [0, height * (1 - p)],
            color="gray",
            linewidth=0.6,
            alpha=0.6
        )

        # Constant silt lines
        ax.plot(
            [p, 0.5 * (1 - p)],
            [0, height * (1 - p)],
            color="gray",
            linewidth=0.6,
            alpha=0.6
        )

    # Add percentage labels
    for value in range(10, 100, 10):

        p = value / 100

        ax.text(
            0.5 * p - 0.045,
            height * p,
            str(value),
            fontsize=7
        )

        ax.text(
            1 - 0.5 * p + 0.01,
            height * p,
            str(100 - value),
            fontsize=7
        )

        ax.text(
            1 - p,
            -0.035,
            str(100 - value),
            fontsize=7,
            ha="center"
        )

    # Plot soil sample
    if sand is not None:

        x = (silt + 0.5 * clay) / 100
        y = height * clay / 100

        ax.scatter(
            x,
            y,
            color="red",
            edgecolors="black",
            s=110,
            zorder=5,
            label="Your Soil Sample"
        )

        ax.legend(loc="upper right")

    # Axis labels
    ax.text(
        -0.08, 0.42,
        "Clay (%)",
        rotation=60,
        fontsize=10,
        fontweight="bold"
    )

    ax.text(
        0.78, 0.42,
        "Silt (%)",
        rotation=-60,
        fontsize=10,
        fontweight="bold"
    )

    ax.text(
        0.5, -0.09,
        "Sand (%)",
        ha="center",
        fontsize=10,
        fontweight="bold"
    )

    ax.text(
        0.5, height + 0.035,
        "100% Clay",
        ha="center",
        fontsize=9
    )

    ax.text(
        -0.03, -0.04,
        "100% Sand",
        fontsize=9
    )

    ax.text(
        0.85, -0.04,
        "100% Silt",
        fontsize=9
    )

    ax.set_title(
        "USDA Soil Textural Triangle",
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlim(-0.16, 1.16)
    ax.set_ylim(-0.13, 1.0)
    ax.set_aspect("equal")
    ax.axis("off")

    return fig


# ------------------------------------------------------------
# 4. DISPLAY TRIANGLE
# ------------------------------------------------------------

st.divider()

st.header("📐 USDA Soil Textural Triangle")

st.write(
    "The soil textural triangle represents the "
    "relationship between sand, silt and clay."
)

st.caption(
    "The triangular grid shows percentage relationships. "
    "The red point represents the entered soil sample."
)

triangle = draw_triangle()

st.pyplot(triangle)

# Official reference
st.markdown(
    "[Open official USDA-NRCS Soil Texture Calculator]"
    "(https://www.nrcs.usda.gov/resources/"
    "education-and-teaching-materials/soil-texture-calculator)"
)

# ------------------------------------------------------------
# 5. USER INPUT SECTION
# ------------------------------------------------------------

st.divider()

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

total = sand + silt + clay

st.metric(
    "Total Soil Percentage",
    f"{total:.2f}%"
)

# ------------------------------------------------------------
# 6. CLASSIFY SOIL
# ------------------------------------------------------------

if st.button("Classify Soil", type="primary"):

    if abs(total - 100) > 0.01:

        st.error(
            "Invalid Input! The total of sand, silt "
            "and clay must equal 100%."
        )

    else:

        result = classify_soil(sand, silt, clay)

        st.subheader("Classification Result")

        if result.startswith("Boundary Case"):

            st.warning(result)

        else:

            st.success(
                f"Your Soil Texture Class: {result}"
            )

        st.write("Sand:", sand, "%")
        st.write("Silt:", silt, "%")
        st.write("Clay:", clay, "%")

        # Display sample point on triangle
        st.subheader("Your Soil Sample on Triangle")

        sample_fig = draw_triangle(
            sand, silt, clay
        )

        st.pyplot(sample_fig)

        plt.close(sample_fig)

        # Save successful classification
        if not result.startswith("Boundary Case"):

            if "records" not in st.session_state:
                st.session_state.records = []

            record = [
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                sand,
                silt,
                clay,
                result
            ]

            st.session_state.records.append(record)

            st.success("Result saved in this session!")


# ------------------------------------------------------------
# 7. SAMPLE TESTING
# ------------------------------------------------------------

st.divider()

st.header("🧪 Test Different Soil Samples")

samples = [
    [90, 5, 5],
    [80, 15, 5],
    [40, 40, 20],
    [5, 90, 5],
    [55, 15, 30],
    [20, 20, 60]
]

if st.button("Run Sample Tests"):

    for index, sample in enumerate(samples, 1):

        s = sample[0]
        si = sample[1]
        c = sample[2]

        result = classify_soil(s, si, c)

        st.write(
            f"Sample {index}: "
            f"Sand={s}%, Silt={si}%, Clay={c}%"
        )

        st.write(f"Classification: {result}")

        st.divider()


# ------------------------------------------------------------
# 8. DOWNLOAD RESULTS
# ------------------------------------------------------------

st.header("📥 Download Soil Records")

if (
    "records" in st.session_state
    and len(st.session_state.records) > 0
):

    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow([
        "Date and Time",
        "Sand (%)",
        "Silt (%)",
        "Clay (%)",
        "Soil Texture"
    ])

    writer.writerows(st.session_state.records)

    st.download_button(
        label="Download Soil Results (CSV)",
        data=output.getvalue(),
        file_name="soil_results.csv",
        mime="text/csv"
    )

else:

    st.info(
        "No records available. Classify a soil sample first."
    )


# ------------------------------------------------------------
# 9. PROJECT INFORMATION
# ------------------------------------------------------------

st.divider()

st.header("About This Project")

st.write(
    "This project is developed for AE-201 "
    "Computer Programming Lab."
)

st.write(
    "Department of Agricultural Engineering, "
    "University of Engineering and Technology, Peshawar."
)

st.write(
    "Programming concepts used:"
)

st.write(
    "1. Variables and data types\n"
    "2. Conditional statements\n"
    "3. Functions\n"
    "4. Loops\n"
    "5. Lists\n"
    "6. File handling"
)

st.caption(
    "Developed by Kashif Ali | UET Peshawar | Fall 2026"
)
