# Student Campus Guide
# Week 8 - Mid-Term Integrated Practical

from collections import deque
import re

# PEAS:
# Performance: correct service, valid route, clear response, safe fallback.
# Environment: fixed campus map and a student's typed query.
# Actuators: print the service, route, and guidance.
# Sensors: read the text entered by the student.
#
# The environment is partially observable because the program only sees
# the words entered by the student. It is deterministic because the same
# input and fixed map produce the same result.

campus_map = {
    "Helpdesk": ["Main Hall", "Admin Block"],
    "Main Hall": ["Helpdesk", "Library", "IT Office"],
    "Admin Block": ["Helpdesk", "Registration Office", "Finance Office"],
    "Library": ["Main Hall"],
    "IT Office": ["Main Hall"],
    "Registration Office": ["Admin Block"],
    "Finance Office": ["Admin Block"]
}

services = {
    "Library": {
        "location": "Library",
        "keywords": ["library", "books", "borrow", "reading"],
        "response": "You can visit the Library for books, study space, and reading facilities."
    },
    "Registration": {
        "location": "Registration Office",
        "keywords": ["registration", "enroll", "enrollment", "admission", "course"],
        "response": "The Registration Office can guide you about enrollment and course registration."
    },
    "Finance": {
        "location": "Finance Office",
        "keywords": ["fee", "fees", "payment", "scholarship", "dues"],
        "response": "The Finance Office can help with fee payments and related questions."
    },
    "IT Support": {
        "location": "IT Office",
        "keywords": ["wifi", "internet", "password", "computer", "portal", "login"],
        "response": "The IT Office can help with campus internet, accounts, and computer issues."
    }
}


def clean_and_tokenize(query):
    query = query.lower()
    return re.findall(r"[a-z0-9]+", query)


def identify_service(words):
    for service_name, details in services.items():
        for keyword in details["keywords"]:
            if keyword in words:
                return service_name
    return None


def bfs(graph, start, goal):
    queue = deque([[start]])
    visited = [start]

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == goal:
            return path

        for neighbour in graph[current]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(path + [neighbour])

    return None


def answer_query(query):
    print("\nStudent query:", query)
    words = clean_and_tokenize(query)
    print("Cleaned tokens:", words)

    service_name = identify_service(words)

    if service_name is None:
        print("Service: Not identified")
        print("Route: Not available")
        print("Sorry, I could not understand your request. Please try using words such as library, registration, fees, or Wi-Fi.")
        return

    details = services[service_name]
    route = bfs(campus_map, "Helpdesk", details["location"])

    print("Selected service:", service_name)
    if route:
        print("Route:", " -> ".join(route))
    else:
        print("Route: No route was found.")

    print("Guidance:", details["response"])
    print("Note: This is a basic guide. Confirm important information with the relevant university office.")


def main():
    print("STUDENT CAMPUS GUIDE")
    print("Type a question, or type 'exit' to close the program.")

    while True:
        query = input("\nHow can I help you? ")
        if query.lower().strip() == "exit":
            print("Goodbye!")
            break
        answer_query(query)


if __name__ == "__main__":
    main()
