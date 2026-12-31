import csv
from pathlib import Path

DATASET_PATH = Path("data/sample_annotations.csv")

VALID_LANGUAGES = {"Kinyarwanda", "French", "English"}
VALID_INTENTS = {
    "Information Request",
    "Service Request",
    "Complaint",
    "Positive Feedback",
}
VALID_SENTIMENTS = {"Positive", "Negative", "Neutral"}


def validate_dataset():
    if not DATASET_PATH.exists():
        print(f"Dataset not found: {DATASET_PATH}")
        return

    with DATASET_PATH.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        required_columns = {
            "id", "text", "language", "intent", "sentiment", "rationale"
        }

        if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
            print("Validation failed: Missing required columns.")
            return

        records = list(reader)

    errors = []
    seen_ids = set()

    for row_number, row in enumerate(records, start=2):
        record_id = row["id"].strip()

        if not record_id:
            errors.append(f"Row {row_number}: Missing ID.")
        elif record_id in seen_ids:
            errors.append(f"Row {row_number}: Duplicate ID {record_id}.")
        else:
            seen_ids.add(record_id)

        for field in ("text", "language", "intent", "sentiment", "rationale"):
            if not row[field].strip():
                errors.append(f"Row {row_number}: Missing {field}.")

        if row["language"] not in VALID_LANGUAGES:
            errors.append(f"Row {row_number}: Invalid language.")

        if row["intent"] not in VALID_INTENTS:
            errors.append(f"Row {row_number}: Invalid intent.")

        if row["sentiment"] not in VALID_SENTIMENTS:
            errors.append(f"Row {row_number}: Invalid sentiment.")

    if errors:
        print("Dataset validation failed:")
        for error in errors:
            print(f"- {error}")
    else:
        print("Dataset validation passed!")
        print(f"Total records: {len(records)}")
        print("All required fields and labels are valid.")


if __name__ == "__main__":
    validate_dataset()
