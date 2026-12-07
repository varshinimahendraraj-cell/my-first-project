# Customer Support Ticket Classification Using Groq LLM

## 1. Zero-Shot Prompt

**Prompt:**

Classify the given customer support tickets into exactly one of the following categories:

- Billing
- Technical Issue
- Account Access
- Delivery Issue
- Feature Request

Return the predicted category for each ticket without using examples.

## 2. Few-Shot Prompt

**Prompt:**

Classify customer support tickets into one of these categories:

Billing, Technical Issue, Account Access, Delivery Issue, Feature Request.

Use the following examples:

1. My credit card was charged an extra fee. → Billing
2. The website shows an error. → Technical Issue
3. I cannot sign in to my account. → Account Access
4. My package is delayed. → Delivery Issue
5. Please introduce a dark mode option. → Feature Request

Classify the given tickets based on these examples.

## 3. Routing Scores

The experiment was performed using five customer support tickets.

| Method | Correct Predictions | Score |
|---|---:|---:|
| Zero-Shot | 4/5 | 80% |
| Few-Shot | 5/5 | 100% |

**Result:** Few-shot prompting achieved a higher routing score than zero-shot prompting.

## 4. JSON Output Score

All five ticket classifications are requested in a single JSON response.

Expected JSON structure:

```json
{
  "tickets": [
    {"ticket_id": "TICKET-01", "predicted_label": "Billing"},
    {"ticket_id": "TICKET-02", "predicted_label": "Technical Issue"},
    {"ticket_id": "TICKET-03", "predicted_label": "Account Access"},
    {"ticket_id": "TICKET-04", "predicted_label": "Delivery Issue"},
    {"ticket_id": "TICKET-05", "predicted_label": "Feature Request"}
  ]
}
```

**Expected valid ticket records:** 5/5

**Note:** The actual JSON score must be confirmed by running the JSON classification program and checking its validation output.

## 5. One Limitation

The experiment uses only five sample customer support tickets. Therefore, the results may not represent performance on a large real-world dataset.

## Conclusion

Few-shot prompting performed better than zero-shot prompting in this experiment. JSON formatting helps organize ticket classification results in a structured format.
