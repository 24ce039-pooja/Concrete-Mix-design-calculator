import pandas as pd
import matplotlib.pyplot as plt


def load_data():
    data = pd.read_excel("concrete_mix_data.xlsx")
    return data


def calculate_materials(data):
    """
    Calculate material quantities required for 1 cubic meter of concrete
    """
    data["Total Parts"] = data["Cement"] + data["Sand"] + data["Aggregate"]

    data["Cement_kg"] = (data["Cement"] / data["Total Parts"]) * 1440
    data["Sand_kg"] = (data["Sand"] / data["Total Parts"]) * 1600
    data["Aggregate_kg"] = (data["Aggregate"] / data["Total Parts"]) * 1550

    return data


def plot_mix(data):
    grades = data["Grade"]

    plt.figure(figsize=(8,5))
    plt.plot(grades, data["Cement_kg"], marker='o', label="Cement")
    plt.plot(grades, data["Sand_kg"], marker='o', label="Sand")
    plt.plot(grades, data["Aggregate_kg"], marker='o', label="Aggregate")

    plt.title("Concrete Mix Material Comparison")
    plt.xlabel("Concrete Grade")
    plt.ylabel("Material Quantity (kg)")
    plt.legend()
    plt.grid(True)

    plt.show()


def main():
    data = load_data()

    result = calculate_materials(data)

    print("\nConcrete Mix Material Requirement (per m³)\n")
    print(result[["Grade","Cement_kg","Sand_kg","Aggregate_kg"]])

    plot_mix(result)


if __name__ == "__main__":
    main()