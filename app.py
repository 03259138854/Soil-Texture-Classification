
# ==========================================================
# SOIL TEXTURE CLASSIFICATION SYSTEM
# AE-201 COMPUTER PROGRAMMING LAB
# DEPARTMENT OF AGRICULTURAL ENGINEERING
# UET PESHAWAR
# ==========================================================

import streamlit as st
import csv
import os
import matplotlib.pyplot as plt
from datetime import datetime

# ----------------------------------------------------------
# 1. PAGE CONFIGURATION
# ----------------------------------------------------------

st.set_page_config(
    page_title="Soil Texture Classification System",
    page_icon="🌱",
    layout="centered"
)

st.title("🌱 Soil Texture Classification System")

st.subheader("USDA Soil Texture Calculator")

st.write(
    "A Python-based system for classifying soil "
    "using sand, silt and clay percentages."
)

st.info(
    "Enter the percentages of sand, silt and clay. "
    "Their total must equal 100%."
)

# ----------------------------------------------------------
# 2. SOIL CLASSIFICATION FUNCTION
# ----------------------------------------------------------

def classify_soil(sand, silt, clay):

    # Sand
    if (silt + 1.5 * clay) < 15:
        return "Sand"

    # Loamy Sand
    elif (silt + 1.5 * clay) >= 15 and (
        silt + 2 * clay
    ) < 30:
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
    elif 20 <= clay < 35 and sand > 45 and silt < 28:
        return "Sandy Clay Loam"

    # Clay Loam
    elif 27 <= clay < 40 and 20 < sand <= 45:
        return "Clay Loam"

    # Silty Clay Loam
    elif 27 <= clay < 40 and sand <= 20:
        return "Silty Clay Loam"

    # Silt
    elif silt >= 80 and clay < 12:
        return "Silt"

    # Silt Loam
    elif silt >= 50 and clay < 27:
        return "Silt Loam"

    # Loam
    elif 7 <= clay < 27 and 28 <= silt < 50:
        return "Loam"

    # Sandy Loam
    elif clay < 20 and sand > 52:
        return "Sandy Loam"

    else:
        return "Boundary Case - Verify with USDA Calculator"


# ----------------------------------------------------------
# 3. USDA TEXTURAL TRIANGLE VISUALIZATION
# ----------------------------------------------------------

def draw_triangle(sand=None, silt=None, clay=None):

    fig, ax = plt.subplots(figsize=(8, 7))

    height = 0.866

    # Triangle vertices:
    # Sand = bottom left
    # Silt = bottom right
    # Clay = top

    ax.plot(
        [0, 1, 0.5, 0],
        [0, 0, height, 0],
        color="black",
        linewidth=2
    )

    # Draw percentage grid lines
    for value in range(10, 100, 10):

        p = value / 100

        # Clay grid
        ax.plot(
            [0.5 * p, 1 - 0.5 * p],
            [height * p, height * p],
            color="gray",
            alpha=0.4
        )

        # Sand grid
        ax.plot(
            [p, 0.5 + 0.5 * p],
            [0, height * (1 - p)],
            color="gray",
            alpha=0.4
        )

        # Silt grid
        ax.plot(
            [1 - p, 0.5 * (1 - p)],
            [0, height * (1 - p)],
            color="gray",
            alpha=0.4
        )

    # Class labels (illustrative positions)
    labels = {
        "Clay": (0.50, 0.76),
        "Sandy Clay": (0.27, 0.57),
        "Silty Clay": (0.73, 0.57),
        "Clay Loam": (0.50, 0.43),
        "Sandy Clay Loam": (0.25, 0.37),
        "Silty Clay Loam": (0.75, 0.37),
        "Loam": (0.50, 0.27),
        "Sandy Loam": (0.23, 0.19),
        "Silt Loam": (0.77, 0.19),
        "Loamy Sand": (0.13, 0.07),
        "Sand": (0.04, 0.025),
        "Silt": (0.96, 0.025)
    }

    for name, position in labels.items():
        ax.text(
            position[0],
            position[1],
            name,
            fontsize=7,
            ha="center",
            color="darkgreen"
        )

    # Plot entered sample
    if sand is not None:

        x = (silt + 0.5 * clay) / 100
        y = height * clay / 100

        ax.scatter(
            x,
            y,
            color="red",
            s=100,
            marker="o",
            label="Your Soil Sample",
            zorder=5
        )

        ax.legend(loc="upper right")

    ax.text(-0.04, -0.04, "100% Sand", fontsize=9)
    ax.text(0.88, -0.04, "100% Silt", fontsize=9)
    ax.text(0.43, height + 0.04, "100% Clay", fontsize=9)

    ax.set_title(
        "USDA Soil Textural Triangle",
        fontsize=14,
        fontweight="bold"
    )

    ax.set_xlim(-0.1, 1.1)
    ax.set_ylim(-0.1, 1.0)
    ax.set_aspect("equal")
    ax.axis("off")

    return fig


# ----------------------------------------------------------
# 4. DISPLAY TEXTURAL TRIANGLE
# ----------------------------------------------------------

st.divider()

st.header("📐 USDA Soil Textural Triangle")

st.write(
    "The triangle represents the relationship "
    "between sand, silt and clay percentages."
)

triangle = draw_triangle()

st.pyplot(triangle)

st.caption(
    "Class labels are illustrative. Use the official "
    "USDA triangle for exact boundary verification."
)

# ----------------------------------------------------------
# 5. INPUT SECTION
# ----------------------------------------------------------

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

# ----------------------------------------------------------
# 6. CLASSIFICATION AND VALIDATION
# ----------------------------------------------------------

if st.button("Classify Soil", type="primary"):

    if abs(total - 100) > 0.01:

        st.error(
            "Invalid Input! Sand, silt and clay "
            "must add up to 100%."
        )

    else:

        result = classify_soil(sand, silt, clay)

        st.subheader("Classification Result")

        st.success(f"Soil Texture: {result}")

        st.write(f"Sand: {sand}%")
        st.write(f"Silt: {silt}%")
        st.write(f"Clay: {clay}%")

        # Display triangle with sample point
        st.subheader("Your Sample on the Triangle")

        sample_triangle = draw_triangle(
            sand, silt, clay
        )

        st.pyplot(sample_triangle)

        # Save result
        if result != "Boundary Case - Verify with USDA Calculator":

            filename = "soil_results.csv"
            file_exists = os.path.exists(filename)

            try:

                with open(
                    filename,
                    "a",
                    newline=""
                ) as file:

                    writer = csv.writer(file)

                    if not file_exists:
                        writer.writerow([
                            "Date and Time",
                            "Sand",
                            "Silt",
                            "Clay",
                            "Soil Texture"
                        ])

                    writer.writerow([
                        datetime.now().strftime(
                            "%Y-%m-%d %H:%M:%S"
                        ),
                        sand,
                        silt,
                        clay,
                        result
                    ])

                st.success("Result saved successfully!")

            except OSError:

                st.warning(
                    "Could not save the result."
                )

        else:

            st.warning(
                "Please verify this boundary case "
                "using the official USDA calculator."
            )


# ----------------------------------------------------------
# 7. SAMPLE TESTING
# ----------------------------------------------------------

st.divider()

st.header("🧪 Test Soil Samples")

samples = [
    (90, 5, 5),
    (40, 40, 20),
    (20, 60, 20),
    (55, 15, 30),
    (10, 10, 80),
    (30, 30, 40)
]

if st.button("Run Sample Tests"):

    for index, sample in enumerate(samples, 1):

        s, si, c = sample

        result = classify_soil(s, si, c)

        st.write(
            f"Sample {index}: Sand={s}%, "
            f"Silt={si}%, Clay={c}%"
        )

        st.write(f"Result: {result}")

        st.divider()


# ----------------------------------------------------------
# 8. DOWNLOAD RESULTS
# ----------------------------------------------------------

st.header("📥 Download Soil Records")

if os.path.exists("soil_results.csv"):

    with open("soil_results.csv", "rb") as file:

        st.download_button(
            label="Download CSV Results",
            data=file,
            file_name="soil_results.csv",
            mime="text/csv"
        )

else:

    st.info(
        "No saved results available yet. "
        "Classify a soil sample first."
    )


# ----------------------------------------------------------
# 9. PROJECT INFORMATION
# ----------------------------------------------------------

st.divider()

st.header("About This Project")

st.write(
    "This project is developed for the AE-201 "
    "Computer Programming Lab at the Department "
    "of Agricultural Engineering, UET Peshawar."
)

st.write(
    "It demonstrates Python variables, conditional "
    "statements, functions, loops, lists, file handling "
    "and input validation."
)

st.caption(
    "Developed by: Kashif Ali | UET Peshawar | Fall 2026"
)
