
from dataclasses import dataclass
from datetime import datetime
from collections import Counter, defaultdict
from operator import attrgetter
import heapq
import json
from pathlib import Path


@dataclass
class Ticket:
    ticket_no: str
    user: str
    summary: str
    priority: int
    created_at: datetime
    category: str
    status: str


def load_tickets(filename="tickets.json"):
    """Load ticket records from JSON."""
    file_path = Path(__file__).with_name(filename)

    with file_path.open("r", encoding="utf-8") as file:
        records = json.load(file)

    return [
        Ticket(
            ticket_no=row["ticket_no"],
            user=row["user"],
            summary=row["summary"],
            priority=row["priority"],
            created_at=datetime.fromisoformat(row["created_at"]),
            category=row["category"],
            status=row["status"],
        )
        for row in records
    ]


# TASK 1: Remove duplicate tickets using set
def remove_duplicates(tickets):
    seen = set()
    unique_tickets = []

    # Sort by creation time to keep the earliest ticket
    for ticket in sorted(
        tickets,
        key=attrgetter("created_at", "ticket_no")
    ):
        duplicate_key = (
            ticket.user.casefold(),
            ticket.summary.casefold()
        )

        if duplicate_key not in seen:
            seen.add(duplicate_key)
            unique_tickets.append(ticket)

    return unique_tickets


# TASK 2: Sort tickets using key and attrgetter
def sort_tickets(tickets):
    time_and_number = attrgetter("created_at", "ticket_no")

    return sorted(
        tickets,
        key=lambda ticket: (
            -ticket.priority,
            time_and_number(ticket)
        )
    )


# TASK 3: Implement priority queue using heapq
def build_priority_queue(tickets):
    queue = []

    for ticket in tickets:
        heapq.heappush(
            queue,
            (
                -ticket.priority,
                ticket.created_at,
                ticket.ticket_no,
                ticket
            )
        )

    return queue


# TASK 4: Reports using Counter and defaultdict
def ticket_reports(tickets):

    # Count tickets per category
    category_counts = Counter(
        ticket.category for ticket in tickets
    )

    # Group tickets per user
    user_tickets = defaultdict(list)

    for ticket in tickets:
        user_tickets[ticket.user].append(ticket.ticket_no)

    return category_counts, user_tickets


# TASK 5: Custom iterator for unresolved tickets
class UnresolvedTicketIterator:

    def __init__(self, tickets):
        self.tickets = tickets
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):

        while self.index < len(self.tickets):

            ticket = self.tickets[self.index]
            self.index += 1

            if ticket.status.casefold() != "resolved":
                return ticket

        raise StopIteration


def print_ticket_list(title, tickets):

    print(f"\n{title}")
    print("-" * 72)

    for ticket in tickets:
        print(
            f"{ticket.ticket_no} | "
            f"Priority: {ticket.priority} | "
            f"{ticket.created_at:%H:%M} | "
            f"{ticket.user:<8} | "
            f"{ticket.category:<9} | "
            f"{ticket.status:<8} | "
            f"{ticket.summary}"
        )


def main():

    original_tickets = load_tickets()

    print("=" * 72)
    print("SET 1: SUPPORT TICKET QUEUE")
    print("=" * 72)

    print(
        f"STEP 0 - Original tickets loaded: "
        f"{len(original_tickets)}"
    )

    # TASK 1
    unique_tickets = remove_duplicates(original_tickets)

    removed_count = (
        len(original_tickets) - len(unique_tickets)
    )

    print("\nSTEP 1 - DUPLICATE REMOVAL")

    print(f"Original ticket count: {len(original_tickets)}")
    print(f"Unique ticket count: {len(unique_tickets)}")
    print(f"Duplicate tickets removed: {removed_count}")

    print_ticket_list(
        "Tickets after duplicate removal",
        unique_tickets
    )

    # TASK 2
    sorted_tickets = sort_tickets(unique_tickets)

    print_ticket_list(
        "STEP 2 - SORTED BY PRIORITY DESC, CREATED TIME, TICKET NUMBER",
        sorted_tickets
    )

    # TASK 3
    print("\nSTEP 3 - PRIORITY QUEUE (heapq)")

    queue = build_priority_queue(unique_tickets)

    print("Serving order:")

    while queue:

        negative_priority, created_at, ticket_no, ticket = (
            heapq.heappop(queue)
        )

        print(
            f"Serving {ticket_no} | "
            f"Priority: {-negative_priority} | "
            f"Created: {created_at:%H:%M} | "
            f"User: {ticket.user}"
        )

    # TASK 4
    category_counts, user_tickets = ticket_reports(
        unique_tickets
    )

    print("\nSTEP 4 - TICKETS PER CATEGORY (Counter)")

    for category, count in sorted(category_counts.items()):
        print(f"{category:<12}: {count}")

    print("\nTICKETS PER USER (defaultdict)")

    for user, ticket_numbers in sorted(user_tickets.items()):
        print(
            f"{user:<10}: {', '.join(ticket_numbers)}"
        )

    # TASK 5
    print("\nSTEP 5 - UNRESOLVED TICKETS (custom iterator)")

    unresolved_iterator = UnresolvedTicketIterator(
        unique_tickets
    )

    unresolved_count = 0

    for ticket in unresolved_iterator:

        unresolved_count += 1

        print(
            f"{ticket.ticket_no} | "
            f"{ticket.user} | "
            f"{ticket.summary}"
        )

    print(
        f"Total unresolved tickets: {unresolved_count}"
    )


if __name__ == "__main__":
    main()
