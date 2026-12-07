
import llm

# Same model for both experiments
model = llm.get_model("groq/openai/gpt-oss-120b")

SYSTEM = (
    "You are a customer support ticket classifier. "
    "Classify each ticket into exactly one category. "
    "Return only the category name."
)

labels = [
    "Billing",
    "Technical Issue",
    "Account Access",
    "Delivery Issue",
    "Feature Request"
]

# Five fictional test tickets
tickets = [
    ("TICKET-01", "I was charged twice for my subscription.", "Billing"),
    ("TICKET-02", "The application crashes when I log in.", "Technical Issue"),
    ("TICKET-03", "I forgot my password and cannot access my account.", "Account Access"),
    ("TICKET-04", "My order has not been delivered.", "Delivery Issue"),
    ("TICKET-05", "Please add a dark mode feature.", "Feature Request")
]

# Few-shot examples
examples = """
Ticket: My credit card was charged an extra fee.
Label: Billing

Ticket: The website shows an error.
Label: Technical Issue

Ticket: I cannot sign in to my account.
Label: Account Access

Ticket: My package is delayed.
Label: Delivery Issue

Ticket: Please introduce dark mode.
Label: Feature Request
"""

zero_correct = 0
few_correct = 0

print("=" * 55)
print("ZERO-SHOT VS FEW-SHOT PROMPT COMPARISON")
print("=" * 55)

for ticket_id, message, expected in tickets:

    # Zero-shot prediction
    zero_prompt = f"Classify this ticket:\n{message}"
    zero_response = model.prompt(zero_prompt, system=SYSTEM)
    zero_raw = zero_response.text().strip()

    zero_pred = next(
        (x for x in labels if x.lower() in zero_raw.lower()),
        "Invalid"
    )

    # Few-shot prediction
    few_prompt = (
        examples +
        f"\nClassify this new ticket:\n{message}\nLabel:"
    )
    few_response = model.prompt(few_prompt, system=SYSTEM)
    few_raw = few_response.text().strip()

    few_pred = next(
        (x for x in labels if x.lower() in few_raw.lower()),
        "Invalid"
    )

    if zero_pred == expected:
        zero_correct += 1

    if few_pred == expected:
        few_correct += 1

    print("\nTicket ID:", ticket_id)
    print("Expected:", expected)
    print("Zero-Shot:", zero_pred)
    print("Few-Shot:", few_pred)

# Accuracy calculation
total = len(tickets)
zero_accuracy = zero_correct / total * 100
few_accuracy = few_correct / total * 100

print("\n" + "=" * 55)
print("FINAL RESULTS")
print("=" * 55)

print("Zero-Shot:", zero_correct, "/", total,
      "Accuracy:", zero_accuracy, "%")

print("Few-Shot:", few_correct, "/", total,
      "Accuracy:", few_accuracy, "%")

if few_accuracy > zero_accuracy:
    print("Few-Shot performed better.")
elif zero_accuracy > few_accuracy:
    print("Zero-Shot performed better.")
else:
    print("Both performed equally.")
