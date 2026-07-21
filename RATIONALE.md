# ASSIGNMENT RATIONALE
## Student Result Management Terminal System (SRMTS)

**Student Name:** James Mohamed Borboh
**Student ID:** 905006074
**Course:** PROG103 - Principles of Structured Programming
**Assignment:** Student Result Management Terminal System (SRMTS)

---

## 1. Problem Description

Many schools in Sierra Leone, particularly smaller institutions, still rely on manual, paper-based methods to record and calculate student results. This approach is slow, prone to human error (especially in calculating averages and assigning grades), and makes it difficult to quickly retrieve or update a student's record when needed.

There is a need for a simple, reliable, and low-cost digital tool that allows teachers or administrators to record student scores, automatically calculate averages, assign grades, and retrieve records without requiring expensive software or advanced technical training.

The Student Result Management Terminal System (SRMTS) was developed to address this problem. It is a lightweight, terminal-based Python application that can run on any basic computer without needing internet access or specialized hardware — making it practical and accessible for schools with limited resources.

## 2. System Explanation

The SRMTS allows a user (teacher or administrator) to:

- **Add** a new student record by entering a Student ID, name, and scores for three subjects (Math, English, Science)
- **View** all stored student records in a clearly formatted table, including each student's calculated average and letter grade
- **Search** for a specific student's record using their Student ID
- **Delete** a student's record when no longer needed
- **Exit** the system safely

When a student's scores are entered, the system automatically calculates the average of the three subject scores and assigns a letter grade (A, B, C, D, or F) based on defined grade boundaries. This removes the possibility of manual calculation errors and speeds up the record-keeping process significantly compared to paper-based methods.

The system runs entirely in the terminal (command line), with no graphical interface, in line with the assignment's requirement that the application be terminal-based and focused on logic and structure rather than visual design.

## 3. Structured Programming Application

The SRMTS was built strictly according to structured programming principles, as required by the assignment:

**Variables and Constants**
Constants such as `PASS_MARK`, `MAX_SCORE`, and `SUBJECTS` are defined at the top of the program to avoid "magic numbers" and make the code easier to maintain. Variables are used throughout to store user input, scores, and calculated results.

**Data Types**
The program uses multiple data types: strings (names, IDs), floats (scores, averages), lists (subject lists, score lists), dictionaries (individual student records), and booleans (search/found flags).

**Decision Structures**
`if / elif / else` statements are used in several places — most importantly in the `assign_grade()` function, which determines a student's letter grade based on their average score, and in the main menu, which directs the program based on the user's choice.

**Iteration (Loops)**
`while` loops are used for input validation (ensuring scores stay within 0–100) and for the main menu loop (so the system keeps running until the user chooses to exit). `for` loops are used to iterate through the list of subjects when collecting scores and to loop through all stored student records when displaying or searching them.

**Functions (Modularity)**
The program is broken into eight separate functions, each handling one specific task: `display_menu()`, `get_valid_score()`, `calculate_average()`, `assign_grade()`, `add_student()`, `view_students()`, `search_student()`, and `delete_student()`. This modular design makes the code easier to read, test, and maintain — well exceeding the assignment's minimum requirement of two functions.

## 4. SDG Relevance

This project supports **Sustainable Development Goal 4: Quality Education**.

SDG 4 aims to ensure inclusive and equitable quality education and promote lifelong learning opportunities for all. Accurate and efficient management of student results is a foundational part of delivering quality education — teachers need reliable systems to track student progress, identify students who need extra support, and report results accurately to parents and school administration.

By automating score calculation and record management, the SRMTS reduces human error, saves teachers time that would otherwise be spent on manual calculations, and provides a simple digital foundation that schools in Sierra Leone — even those with limited resources — can adopt without needing costly software or internet connectivity. This directly supports the broader goal of improving the quality and efficiency of education delivery.

---

*End of Rationale*