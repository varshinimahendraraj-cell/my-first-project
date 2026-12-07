
# 5 Fictional Customer Support Test Tickets

test_tickets = [
    {
        "ticket_id": "TICKET-01",
        "ticket": "I was charged twice for my monthly subscription.",
        "expected_label": "Billing"
    },
    {
        "ticket_id": "TICKET-02",
        "ticket": "The application crashes whenever I log in.",
        "expected_label": "Technical Issue"
    },
    {
        "ticket_id": "TICKET-03",
        "ticket": "I forgot my password and cannot access my account.",
        "expected_label": "Account Access"
    },
    {
        "ticket_id": "TICKET-04",
        "ticket": "My order has not been delivered.",
        "expected_label": "Delivery Issue"
    },
    {
        "ticket_id": "TICKET-05",
        "ticket": "Please add a dark mode feature.",
        "expected_label": "Feature Request"
    }
]

print("CUSTOMER SUPPORT TEST TICKETS")
print("=" * 45)

for item in test_tickets:
    print("\nTicket ID:", item["ticket_id"])
    print("Message:", item["ticket"])
    print("Expected Label:", item["expected_label"])
    print("-" * 45)
