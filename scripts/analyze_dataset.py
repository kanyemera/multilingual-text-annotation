
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# Locate the dataset relative to the project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = PROJECT_DIR / "data" / "sample_annotations.csv"


def analyze_dataset():
    # Load dataset
    df = pd.read_csv(DATASET_PATH)

    print("DATASET OVERVIEW")
    print(f"Total records: {len(df)}")
    print(f"Total columns: {len(df.columns)}")

    # 1. Examples per language
    language_counts = df["language"].value_counts()

    print("\nEXAMPLES PER LANGUAGE")
    print(language_counts)

    # 2. Intent distribution
    intent_counts = df["intent"].value_counts()

    print("\nINTENT DISTRIBUTION")
    print(intent_counts)

    # 3. Sentiment distribution
    sentiment_counts = df["sentiment"].value_counts()

    print("\nSENTIMENT DISTRIBUTION")
    print(sentiment_counts)

    # Generate charts
    charts_dir = PROJECT_DIR / "reports" / "charts"
    charts_dir.mkdir(parents=True, exist_ok=True)

    charts = {
        "language_distribution.png": (
            language_counts,
            "Examples per Language",
            "Language"
        ),
        "intent_distribution.png": (
            intent_counts,
            "Intent Distribution",
            "Intent"
        ),
        "sentiment_distribution.png": (
            sentiment_counts,
            "Sentiment Distribution",
            "Sentiment"
        ),
    }

    for filename, (counts, title, xlabel) in charts.items():
        ax = counts.plot(kind="bar", title=title)
        ax.set_xlabel(xlabel)
        ax.set_ylabel("Number of Examples")
        plt.xticks(rotation=30, ha="right")
        plt.tight_layout()
        plt.savefig(charts_dir / filename)
        plt.close()

    print("\nAnalysis charts saved to:", charts_dir)


if __name__ == "__main__":
    analyze_dataset()
