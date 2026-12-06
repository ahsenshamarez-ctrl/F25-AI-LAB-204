# Lab 8: Mid-Term Integrated Practical

**Course:** Artificial Intelligence Lab (CAI601400)  
**Week:** 8  
**Task:** Student Campus Guide  
**Student:** Ahsen Shamarez  
**Repository:** F25-AI-LAB-204

## 1. Objective

The objective is to revise the main concepts from Labs 1-7 by making a small program. The Student Campus Guide takes a student's question, checks its keywords, selects a campus service, and uses Breadth-First Search (BFS) to find a route from the Helpdesk.

## 2. Program overview

The program uses four services:

| Service | Location | Example keywords |
|---|---|---|
| Library | Library | library, books, borrow, reading |
| Registration | Registration Office | registration, enroll, admission, course |
| Finance | Finance Office | fee, payment, scholarship, dues |
| IT Support | IT Office | wifi, internet, password, portal |

The program converts the query to lowercase and extracts words. It then checks those words against the service keywords. If a service is identified, BFS finds a route from the Helpdesk to that service.

## 3. PEAS specification

| PEAS part | Description |
|---|---|
| Performance measure | Correct service selection, valid route, useful guidance, and a safe fallback for unknown queries |
| Environment | A fixed campus map and student queries entered through the keyboard |
| Actuators | Display the service, route, and guidance message |
| Sensors | Read the text typed by the student |

## 4. Environment properties

- **Partially observable:** The program only receives the words entered by the student. It does not know the student's full intention or other campus information.
- **Deterministic:** With the same query, keyword rules, and graph, the program produces the same result.
- **Static:** The campus map does not change while the program is running.
- **Discrete:** Locations, connections, and service categories are separate items.

These classifications are based on the simplified assumptions used in this program.

## 5. Campus graph

The graph contains seven locations: Helpdesk, Main Hall, Admin Block, Library, IT Office, Registration Office, and Finance Office.

Connections:
- Helpdesk — Main Hall
- Helpdesk — Admin Block
- Main Hall — Library
- Main Hall — IT Office
- Admin Block — Registration Office
- Admin Block — Finance Office

All edges are two-way and have equal cost.

## 6. BFS path finding

BFS uses a queue and explores locations level by level. It is suitable because all graph edges have equal cost.

Example: Helpdesk to Registration Office.

1. Start at Helpdesk.
2. Add Main Hall and Admin Block to the queue.
3. Visit Main Hall; add Library and IT Office.
4. Visit Admin Block; add Registration Office and Finance Office.
5. When Registration Office is reached, return the path.

**Returned route:** Helpdesk → Admin Block → Registration Office

This route has two edges. BFS finds a shortest path in an unweighted graph.

## 7. NLP and keyword matching

The clean_and_tokenize() function changes text to lowercase and extracts words, removing punctuation. The identify_service() function checks the tokens against keyword lists in the services dictionary. This is basic rule-based text matching. It does not understand the full meaning of a sentence, so a query using words outside the lists may not be recognized.

## 8. Concepts revised from Labs 1-7

| Previous lab | Concept used in this task |
|---|---|
| Lab 1 | AI basics and a rule-based solution using explicit conditions |
| Lab 2 | Intelligent agent idea and PEAS specification |
| Lab 3 | Uninformed search using BFS |
| Lab 4 | Choosing BFS because all route edges have equal cost; no heuristic is needed |
| Lab 5 | Decision-making revision; this task does not need a competitive game, so Minimax and Alpha-Beta are not used |
| Lab 6 | NLP basics: text cleaning, tokenization, and matching |
| Lab 7 | Combining an agent, keyword rules, a graph, BFS, and a response in one program |

## 9. Test cases

These are expected example results. Run the program locally to capture actual terminal output.

| Query | Expected service | Expected route |
|---|---|---|
| I need help with the library | Library | Helpdesk → Main Hall → Library |
| Where is the registration office? | Registration | Helpdesk → Admin Block → Registration Office |
| I need to pay my fees | Finance | Helpdesk → Admin Block → Finance Office |
| Can you tell me about sports? | Not identified | No route; fallback message |

The unknown query should not crash the program. It should ask the student to try a known service keyword.

## 10. Limitations

This is a small educational program, not an official university information system. It only recognizes the keywords listed in the code. It cannot answer questions outside the four services, and the campus map is fixed. Students should confirm important information with the relevant university office.

## 11. Mid-term revision checklist

- [x] Identify a rule-based AI component.
- [x] Write a PEAS specification.
- [x] Classify the environment using stated assumptions.
- [x] Represent campus locations as a graph.
- [x] Use BFS to find a route.
- [x] Clean and tokenize text.
- [x] Match keywords to a service.
- [x] Include a fallback for unknown input.
- [ ] Run the program locally and capture actual terminal screenshots.
- [ ] Explain the code and BFS trace without reading the report.

## 12. Reflection

The easiest part was making the service dictionary because each service has its own keywords and response. The search part needed more thought because the route had to be stored and returned correctly. Before the mid-term, I would practise tracing BFS by hand and test more types of student questions.
