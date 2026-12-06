"""
Week 7 - Integrated Campus Helpdesk Assistant
Course: CAI601400 - Artificial Intelligence Lab
Student: Rasikh Ali - 42365

PEAS specification
Performance: correct service classification, valid shortest route in the
             unweighted support graph, clear response, safe fallback.
Environment: a small simulated campus support network and student text queries.
Actuators: print the detected service, route, and guidance message.
Sensors: the text query entered by the student.

Environment assumptions:
- Partially observable: the program sees only the query, not student records,
  office schedules, staff availability, or the student's full situation.
- Deterministic in this simulation: the same query and fixed graph produce
  the same classification and route. A real campus may be stochastic.
"""

from collections import deque
import re


# The graph is undirected. Each edge represents a direct campus connection.
CAMPUS_MAP = {
    "Helpdesk": ["Admin Block", "IT Center", "Library"],
    "Admin Block": ["Helpdesk", "Registration Office", "Finance Office",
                    "Student Affairs"],
    "IT Center": ["Helpdesk"],
    "Library": ["Helpdesk"],
    "Registration Office": ["Admin Block"],
    "Finance Office": ["Admin Block"],
    "Student Affairs": ["Admin Block"],
}

# Each service has keywords and a simple guidance response.
SERVICE_RULES = {
    "Registration Office": {
        "keywords": {"registration", "register", "enrollment", "enrolment",
                     "admission", "course"},
        "response": "Visit the Registration Office for enrollment and course-registration guidance."
    },
    "Finance Office": {
        "keywords": {"fee", "fees", "payment", "tuition", "scholarship", "challan"},
        "response": "Visit the Finance Office for fee, payment, or scholarship-related guidance."
    },
    "IT Center": {
        "keywords": {"password", "login", "wifi", "internet", "account", "portal"},
        "response": "Visit the IT Center for account, password, portal, or network support."
    },
    "Library": {
        "keywords": {"library", "book", "books", "borrow", "journal"},
        "response": "Visit the Library desk for books, borrowing, and library-access guidance."
    },
    "Student Affairs": {
        "keywords": {"complaint", "complaints", "conduct", "student", "card",
                     "identity", "id"},
        "response": "Visit Student Affairs for student-card, conduct, or general student-service guidance."
    },
}


def clean_and_tokenize(text):
    """Lowercase text and return word tokens, keeping simple apostrophe words."""
    return re.findall(r"[a-z0-9]+(?:'[a-z0-9]+)?", text.lower())


def classify_query(tokens):
    """Apply transparent keyword rules and return the best matching service."""
    token_set = set(tokens)
    best_service = None
    best_score = 0

    # In a tie, the first service in SERVICE_RULES is selected.
    for service, details in SERVICE_RULES.items():
        score = len(token_set.intersection(details["keywords"]))
        if score > best_score:
            best_score = score
            best_service = service

    return best_service


def breadth_first_search(graph, start, goal):
    """Return the shortest path in an unweighted graph, or an empty list."""
    queue = deque([[start]])
    visited = {start}
    trace = []

    while queue:
        path = queue.popleft()
        current = path[-1]
        trace.append(current)

        if current == goal:
            return path, trace

        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(path + [neighbor])

    return [], trace


def answer_query(query):
    """Classify a query, find a route, and prepare a safe response."""
    tokens = clean_and_tokenize(query)
    service = classify_query(tokens)

    result = {
        "query": query,
        "tokens": tokens,
        "service": service,
        "path": [],
        "trace": [],
        "response": "",
    }

    if service is None:
        result["response"] = (
            "Sorry, I could not identify the correct service. "
            "Please contact the campus helpdesk staff for assistance."
        )
        return result

    path, trace = breadth_first_search(CAMPUS_MAP, "Helpdesk", service)
    result["path"] = path
    result["trace"] = trace
    result["response"] = SERVICE_RULES[service]["response"]
    return result


def main():
    print("CAMPUS HELPDESK ASSISTANT")
    print("Type a question, or enter 'quit' to stop.")

    while True:
        query = input("\nStudent query: ").strip()
        if query.lower() == "quit":
            print("Goodbye.")
            break

        result = answer_query(query)
        print("Clean tokens:", result["tokens"])

        if result["service"] is None:
            print("Detected service: Unknown")
            print("Guidance:", result["response"])
            continue

        print("Detected service:", result["service"])
        print("BFS route:", " -> ".join(result["path"]))
        print("BFS visit trace:", " -> ".join(result["trace"]))
        print("Guidance:", result["response"])
        print("Note: This is a simple demonstration, not official university advice.")


if __name__ == "__main__":
    main()
