# AI Lab — Week 7 Report
## Integrated Revision: Campus Helpdesk Assistant

**Student:** Rasikh Ali — 42365  
**Course:** CAI601400 — Artificial Intelligence Lab  
**Week:** 7  
**Focus:** Revision of Labs 1–6 | CLO1–CLO3

## 1. Aim
Build a small command-line campus helpdesk assistant that accepts a student query, cleans and tokenizes the text, identifies a support service with keyword rules, finds a route using Breadth-First Search (BFS), and prints a short guidance message.

## 2. Problem and assumptions
The program uses a small simulated campus map. It does not connect to university databases, student records, office schedules, or live campus maps. The graph is undirected and unweighted, so each edge is treated as one step. The same graph and query produce the same result.

## 3. PEAS specification

| PEAS component | Description |
|---|---|
| Performance measure | Correct service classification, valid shortest route in the unweighted graph, useful response, and safe fallback for unknown queries |
| Environment | Student query and a predefined campus support map |
| Actuators | Display detected service, route, visit trace, and guidance |
| Sensors | Text entered by the student |

### Environment properties
- **Partially observable:** the assistant receives only the written query. It cannot observe student records, the full reason for the request, office opening status, or staff availability.
- **Deterministic under the program's assumptions:** keyword rules and the fixed graph give repeatable results. A real campus environment may be stochastic because staff availability, queues, and office conditions can change.

## 4. Campus support graph
The graph contains seven locations:

- Helpdesk
- Admin Block
- IT Center
- Library
- Registration Office
- Finance Office
- Student Affairs

Edges:
- Helpdesk — Admin Block
- Helpdesk — IT Center
- Helpdesk — Library
- Admin Block — Registration Office
- Admin Block — Finance Office
- Admin Block — Student Affairs

The program uses BFS from **Helpdesk** to the detected service. BFS uses a FIFO queue and explores nodes level by level. In an unweighted graph, the first path found is a path with the fewest edges.

## 5. Text processing and classification
The cleaning function converts text to lowercase and uses a regular expression to extract simple word tokens. The classifier compares the token set with predefined keyword sets. It selects the service with the largest number of matching keywords. If no keyword matches, it returns an unknown result and prints a safe fallback message.

This is a rule-based system. It does not train a machine-learning model and does not understand every possible meaning or spelling.

## 6. Sample tests and outputs

### Test 1 — Registration query
**Input:** Where can I get help with registration?  
**Tokens:** where, can, i, get, help, with, registration  
**Detected service:** Registration Office  
**BFS route:** Helpdesk → Admin Block → Registration Office  
**BFS visit trace:** Helpdesk → Admin Block → IT Center → Library → Registration Office  
**Guidance:** Visit the Registration Office for enrollment and course-registration guidance.

### Test 2 — Fee query
**Input:** I need help with my tuition fee payment.  
**Tokens:** i, need, help, with, my, tuition, fee, payment  
**Detected service:** Finance Office  
**BFS route:** Helpdesk → Admin Block → Finance Office  
**BFS visit trace:** Helpdesk → Admin Block → IT Center → Library → Registration Office → Finance Office  
**Guidance:** Visit the Finance Office for fee, payment, or scholarship-related guidance.

### Test 3 — IT query
**Input:** I forgot my portal password.  
**Tokens:** i, forgot, my, portal, password  
**Detected service:** IT Center  
**BFS route:** Helpdesk → IT Center  
**BFS visit trace:** Helpdesk → Admin Block → IT Center  
**Guidance:** Visit the IT Center for account, password, portal, or network support.

### Test 4 — Unknown query
**Input:** What is the best place to relax?  
**Tokens:** what, is, the, best, place, to, relax  
**Detected service:** Unknown  
**Guidance:** Sorry, I could not identify the correct service. Please contact the campus helpdesk staff for assistance.

## 7. BFS path trace explanation
For the registration query, BFS starts at Helpdesk and adds its neighbors to a FIFO queue in the order stored in the graph: Admin Block, IT Center, and Library. It removes Admin Block next and discovers Registration Office. The shortest route is therefore Helpdesk → Admin Block → Registration Office.

The trace lists nodes removed from the queue until the goal is reached. It is not the same as the final path; the final path contains only the route to the destination.

## 8. Mapping to Labs 1–6

| Previous lab | Concept reused in Week 7 |
|---|---|
| Lab 1 — AI introduction and rule-based systems | Explicit keyword rules make the service-classification component rule-based. |
| Lab 2 — Intelligent agents and PEAS | The helpdesk is described using Performance, Environment, Actuators, and Sensors. |
| Lab 3 — Uninformed search | BFS finds a route through the unweighted campus graph. |
| Lab 4 — Informed search | A* is not needed here because the small graph has no heuristic or edge costs; BFS is sufficient for equal-cost edges. |
| Lab 5 — Adversarial search | Minimax and Alpha-Beta are not required because this is not a competitive game with opposing agents. |
| Lab 6 — NLP and retrieval | Text is lowercased, tokenized, and matched against keywords. This is basic text processing, not semantic retrieval. |

## 9. Limitations and responsible use
The assistant uses a small fixed vocabulary. It may fail when a student uses an unexpected word, misspelling, or a query containing keywords from more than one service. It cannot verify official procedures, office hours, or whether a service is currently available. Its output is only a demonstration and must not be presented as authoritative university advice. Students should confirm important information with university staff.

## 10. Reflection
This integrated task shows how simple AI components can work together: an agent receives a query, rule-based logic identifies a topic, BFS finds a route, and basic NLP prepares the text for matching. A useful next improvement would be to expand and test the keyword list using real, approved examples, while keeping a human helpdesk fallback.

## 11. How to run
From the Week 7 folder:
```bash
python campus_helpdesk.py
```

No third-party packages are required. The implementation uses Python's standard library.
