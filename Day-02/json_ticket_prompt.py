
import llm
import json
import re

# Existing Groq model
model = llm.get_model("groq/openai/gpt-oss-120b")

# Fixed system instruction
system_prompt = """
You are a customer support ticket classifier.
Classify each ticket into exactly one category.
Return only valid JSON.
Do not include Markdown or explanations.
Use this exact structure:
{
  "tickets": [
    {
      "ticket_id": "TICKET-01",
      "predicted_label": "Billing"
    }
  ]
}
"""

# Five fictional tickets
tickets = [
    {"ticket_id": "TICKET-01",
     "message": "I was charged twice for my subscription."},

    {"ticket_id": "TICKET-02",
     "message": "The application crashes when I log in."},

    {"ticket_id": "TICKET-03",
     "message": "I forgot my password and cannot access my account."},

    {"ticket_id": "TICKET-04",
     "message": "My order has not been delivered."},

    {"ticket_id": "TICKET-05",
     "message": "Please add a dark mode feature."}
]

expected_labels = {
    "TICKET-01": "Billing",
    "TICKET-02": "Technical Issue",
    "TICKET-03": "Account Access",
    "TICKET-04": "Delivery Issue",
    "TICKET-05": "Feature Request"
}

allowed_labels = list(expected_labels.values())

# One prompt template for all five tickets
prompt_template = """
Classify all five customer support tickets.

Return exactly one JSON object containing a "tickets" array.
Include all five ticket IDs exactly once.
Use only these labels:
Billing, Technical Issue, Account Access,
Delivery Issue, Feature Request.

Tickets:
""" + json.dumps(tickets, indent=2)

print("Sending all five tickets in one model request...")

try:
    response = model.prompt(
        prompt_template,
        system=system_prompt
    )

    raw_output = response.text().strip()

    # Remove optional Markdown code fences
    cleaned_output = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        raw_output,
        flags=re.IGNORECASE
    ).strip()

    # Parse JSON
    data = json.loads(cleaned_output)

    print("\nMODEL JSON RESPONSE:")
    print(json.dumps(data, indent=4))

    # Validate response structure
    valid_structure = (
        isinstance(data, dict)
        and isinstance(data.get("tickets"), list)
    )

    valid_records = 0
    correct_predictions = 0
    seen_ids = set()

    if valid_structure:
        for item in data["tickets"]:
            if not isinstance(item, dict):
                continue

            ticket_id = item.get("ticket_id")
            label = item.get("predicted_label")

            if (
                ticket_id in expected_labels
                and ticket_id not in seen_ids
                and label in allowed_labels
            ):
                valid_records += 1
                seen_ids.add(ticket_id)

                if label == expected_labels[ticket_id]:
                    correct_predictions += 1

    valid_json_responses = 1
    total_tickets = len(tickets)

    print("\nRESULT SUMMARY")
    print("=" * 40)
    print("Valid JSON responses:", valid_json_responses, "/ 1")
    print("Valid ticket records:", valid_records, "/", total_tickets)
    print("Correct predictions:", correct_predictions, "/", total_tickets)

    accuracy = correct_predictions / total_tickets * 100
    print("Accuracy:", accuracy, "%")

    if valid_structure and valid_records == total_tickets:
        print("JSON validation: PASSED")
    else:
        print("JSON validation: INCOMPLETE")

except json.JSONDecodeError:
    print("\nInvalid JSON response received.")
    print("Valid JSON responses: 0 / 1")
    print("Raw response:", raw_output)

except Exception as error:
    print("\nError:", error)
    print("Valid JSON responses: 0 / 1")
