# Multilingual Text Annotation and Classification

## Project Overview

This project demonstrates a structured approach to multilingual text annotation and classification using three languages: Kinyarwanda, French and English.

It showcases practical approaches to identifying the language, classifying user intent, analyzing sentiment and documenting annotation decisions consistently across different languages.

The project is designed to demonstrate skills relevant to AI data annotation, multilingual Natural Language Processing (NLP), text classification and data quality assurance.

## Project Objectives

- Demonstrate multilingual text understanding and classification.
- Apply consistent annotation guidelines across different languages.
- Identify the intent and sentiment expressed in short text messages.
- Provide clear explanations supporting annotation decisions.
- Promote accuracy, consistency and quality in labeled datasets.

## Languages Covered

- Kinyarwanda
- French
- English

## Annotation Tasks

### 1. Language Identification

Identify the language in which each text sample is written.

### 2. Intent Classification

Classify each message according to its primary communicative purpose:

- Information Request
- Service Request
- Complaint
- Positive Feedback

### 3. Sentiment Analysis

Identify the sentiment expressed in each message:

- Positive
- Negative
- Neutral

### 4. Annotation Rationale

Provide a brief explanation supporting each classification to promote transparency and consistency.

## Repository Structure

```text
multilingual-text-annotation/
│
├── README.md
│
├── data/
│   └── sample_annotations.csv
│
└── docs/
    └── annotation_guidelines.md
```

## Annotation Methodology

Each text sample is reviewed individually using the following process:

1. Read and understand the original message.
2. Identify its language.
3. Determine its primary communicative intent.
4. Assess the sentiment expressed in the message.
5. Document the reasoning behind the assigned labels.
6. Review annotations for consistency and accuracy.

The same annotation principles are applied across all three languages.

## Quality Assurance

The annotation process emphasizes:

- Accurate interpretation of the original text.
- Consistent application of annotation guidelines.
- Clear and evidence-based classification decisions.
- Avoidance of assumptions or unsupported interpretations.
- Identification of ambiguous examples requiring further review.

## Tools and Technologies

- Microsoft Excel / CSV
- Python (where applicable)
- Structured annotation guidelines

## Project Scope and Limitations

This is a small demonstration project using synthetic text samples created for portfolio and learning purposes.

It is not intended to represent a production-scale dataset or claim professional annotation experience. Language-specific examples and interpretations should be reviewed for linguistic accuracy before being used in larger datasets.

## Skills Demonstrated

- Multilingual text understanding
- Text annotation and labeling
- Intent classification
- Sentiment analysis
- Annotation guideline development
- Data quality awareness
- Analytical reasoning and attention to detail


## Dataset Validation

The sample dataset was validated using a Python script (`scripts/validate_dataset.py`).

Validation checks include:
- Required columns are present.
- No missing values in required fields.
- No duplicate record IDs.
- Language labels belong to the supported languages.
- Intent and sentiment labels follow the defined categories.

**Validation result:** Passed

- Total records: 24
- Missing required values: 0
- Duplicate IDs: 0
- Invalid labels: 0

---

**Purpose:** Demonstrate practical readiness for multilingual AI data annotation, text classification and data quality tasks.
