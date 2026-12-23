
# =====================================================
# SOIL TEXTURE CLASSIFICATION SYSTEM USING PYTHON
# AE-201 COMPUTER PROGRAMMING LAB
# DEPARTMENT OF AGRICULTURAL ENGINEERING
# UET PESHAWAR
# =====================================================

# FUNCTION 1: USDA SOIL TEXTURE CLASSIFICATION

def classify_soil(sand, silt, clay):

    # Sand
    if sand >= 85 and (silt + 1.5 * clay) < 15:
        return "Sand"

    # Loamy Sand
    elif ((silt + 1.5 * clay) >= 15 and
          (silt + 2 * clay) < 30):
        return "Loamy Sand"

    # Sandy Clay
    elif clay >= 35 and sand > 45:
        return "Sandy Clay"

    # Silty Clay
    elif clay >= 40 and silt >= 40:
        return "Silty Clay"

    # Clay
    elif clay >= 40 and sand <= 45 and silt < 40:
        return "Clay"

    # Sandy Clay Loam
    elif (20 <= clay < 35 and
          sand > 45 and silt < 28):
        return "Sandy Clay Loam"

    # Clay Loam
    elif (27 <= clay < 40 and
          20 <= sand <= 45):
        return "Clay Loam"

    # Silty Clay Loam
    elif (27 <= clay < 40 and sand < 20):
        return "Silty Clay Loam"

    # Silt
    elif silt >= 80 and clay < 12:
        return "Silt"

    # Silt Loam
    elif ((50 <= silt < 80 and clay < 12) or
          (50 <= silt and 12 <= clay < 27)):
        return "Silt Loam"

    # Loam
    elif (7 <= clay < 27 and
          28 <= silt < 50 and
          23 <= sand <= 52):
        return "Loam"

    # Sandy Loam
    elif clay < 20 and sand > 43 and silt < 50:
        return "Sandy Loam"

    else:
        return "Classification Not Found"


# FUNCTION 2: INPUT VALIDATION

def get_percentage(name):

    while True:
        try:
            value = float(input("Enter " + name + ": "))

            if 0 <= value <= 100:
                return value

            else:
                print("Enter a value between 0 and 100.")

        except ValueError:
            print("Invalid input! Enter a number.")


# FUNCTION 3: PROCESS SOIL SAMPLE

def process_sample():

    sand = get_percentage("Sand percentage")
    silt = get_percentage("Silt percentage")
    clay = get_percentage("Clay percentage")

    soil_data = [sand, silt, clay]

    total = sum(soil_data)

    print("\nTotal Percentage:", total)

    if abs(total - 100) > 0.01:
        print("Invalid sample!")
        print("Total must equal 100%.")
        return

    result = classify_soil(sand, silt, clay)

    print("\n===== SOIL CLASSIFICATION RESULT =====")
    print("Sand:", sand, "%")
    print("Silt:", silt, "%")
    print("Clay:", clay, "%")
    print("Soil Texture Class:", result)
    print("=====================================")

    # Save result in a text file

    try:
        with open("soil_results.txt", "a") as file:

            file.write(
                "Sand: " + str(sand) +
                ", Silt: " + str(silt) +
                ", Clay: " + str(clay) +
                ", Class: " + result + "\n"
            )

        print("Result saved successfully.")

    except OSError:
        print("Unable to save the result.")


# FUNCTION 4: TEST DIFFERENT SOIL SAMPLES

def test_program():

    samples = [
        [90, 5, 5],
        [80, 15, 5],
        [70, 20, 10],
        [40, 40, 20],
        [10, 70, 20],
        [5, 90, 5],
        [55, 15, 30],
        [35, 35, 30],
        [10, 55, 35],
        [50, 10, 40],
        [10, 45, 45],
        [30, 30, 40]
    ]

    print("\n===== SOIL SAMPLE TESTING =====")

    for sample in samples:

        sand = sample[0]
        silt = sample[1]
        clay = sample[2]

        result = classify_soil(sand, silt, clay)

        print(
            "Sand:", sand,
            "Silt:", silt,
            "Clay:", clay,
            "Result:", result
        )


# FUNCTION 5: MAIN MENU

def main():

    print("====================================")
    print(" SOIL TEXTURE CLASSIFICATION SYSTEM")
    print(" USDA SOIL TEXTURE CLASSIFICATION")
    print(" UET PESHAWAR - AE-201")
    print("====================================")

    while True:

        print("\n1. Classify Soil Sample")
        print("2. Test Different Samples")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            process_sample()

        elif choice == "2":
            test_program()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Select 1, 2 or 3.")


# START PROGRAM

main()
