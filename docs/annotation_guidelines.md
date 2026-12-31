# Annotation Guidelines

## 1. Purpose

This document defines the guidelines for annotating short text messages in Kinyarwanda, French, and English.

The goal is to classify each message consistently according to its language, intent, and sentiment.

## 2. Supported Languages

- Kinyarwanda
- French
- English

## 3. Annotation Tasks

Each text message should receive the following annotations.

### 3.1 Language Identification

Identify the primary language used in the message.

Labels:
- `Kinyarwanda`
- `French`
- `English`
- `Other`

If a message contains multiple languages, select the language that is used most prominently.

### 3.2 Intent Classification

Identify the main purpose of the message.

Labels:

| Label | Description |
|---|---|
| Information Request | The user is asking for information or clarification. |
| Service Request | The user is requesting a service or assistance. |
| Complaint | The user is expressing dissatisfaction or reporting a problem. |
| Positive Feedback | The user is expressing satisfaction, appreciation, or praise. |

Assign only one primary intent label to each message.

### 3.3 Sentiment Analysis

Identify the overall emotional tone of the message.

Labels:

| Label | Description |
|---|---|
| Positive | The message expresses satisfaction, happiness, or appreciation. |
| Negative | The message expresses dissatisfaction, frustration, or disappointment. |
| Neutral | The message does not express a clearly positive or negative emotion. |

Consider the overall meaning rather than relying on individual words.

## 4. Annotation Principles

Annotators should:

1. Read the entire message before assigning labels.
2. Focus on the meaning and context of the message.
3. Apply the same criteria consistently across all supported languages.
4. Avoid making assumptions that are not supported by the text.
5. Select the most appropriate label when a message contains multiple ideas.
6. Use the `Other` language label only when the primary language is outside the supported languages.

## 5. Quality Assurance

Before submitting annotations, verify that:

- Every message has a language label.
- Every message has one intent label.
- Every message has one sentiment label.
- Labels follow the definitions in this document.
- The annotation rationale is consistent with the message.
- No unnecessary assumptions have been introduced.

## 6. Annotation Rationale

Each annotated message should include a short explanation supporting the assigned labels.

The rationale should be concise, objective, and based on the content of the message.

## 7. Scope and Limitations

This is a small portfolio demonstration using sample messages. It is intended to demonstrate multilingual text annotation, classification, consistency, and attention to detail.

The dataset does not represent production-scale annotation work or professional annotation experience.
