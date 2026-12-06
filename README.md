![Digital Library Management System](assets/project_banner.png)
# Brugg – Team D – Digital Library Management System 📚

Programming Foundations · FHNW · Autumn Semester 2026

## Project Overview 🕵️

The Digital Library Management System is a Python-based console application developed during the Programming Foundations module. It provides a centralized management system for a fictional digital library, covering library accounts, membership fees, book inventory, book borrowing and ratings.

Further information about the project is provided in the sections below.

## Authors 👥

|Name|E-mail|
|:---:|:---:|
|Amreen Anis Ahmed Khan|<amreenanisahmed.khan@students.fhnw.ch>|
|Patrick Frick|<patrick.frick@students.fhnw.ch>|

---

> [!NOTE]
> Click on any section heading to expand or collapse its content.

---

<details>
<summary><h2>Statement of Integrity 📜</h2></summary>

We hereby commit:

- To clearly document the use of generative AI and other tools
- To divide the work fairly and contribute equally to the project
- To cite external sources when necessary
- To develop the project independently, using only permitted and acknowledged sources and assistance

</details>

---

<details>
<summary><h2>Declaration of Used Aids 🛠️</h2></summary>

|Aid|Purpose|Area|
|:---:|:---|:---|
|ChatGPT, <br>Co-Pilot|Explanation of programming concepts and features|Learning and development to apply knowledge in the project|
|ChatGPT, <br>Co-Pilot|Testing, debugging and discovering potential errors|Source code|
|ChatGPT, <br>Co-Pilot|Coaching, feedback, code suggestions and assistance with improvements|Source code review and project planning|
|ChatGPT, <br>Co-Pilot|Generating fictional datasets|CSV data files|
|ChatGPT, <br>Co-Pilot|Linguistic, grammatical and structural review|Project documentation and presentation|
|ChatGPT, <br>Co-Pilot|Assistance with the use of Mermaid|Visualizing program flow logic|
|ChatGPT|Creation of the project banner|README|

</details>

---

<details>
<summary><h2>Tools and Technologies 🛠️</h2></summary>

|Tool / Technology|Purpose|
:---:|:---|
|Python|Programming language|
|Visual Studio Code|Development environment|
|Git|Version control|
|GitHub|Repository hosting and collaboration|
|Mermaid|Visualization of program flow logic|
|Markdown|Project documentation|
|CSV|Data storage and file processing|
|pycodestyle |Checking compliance with PEP 8|
|PowerPoint|Project presentation|
|Canva|Sourcing animations and visuals for the PowerPoint presentation|

</details>

---

<details>
<summary><h2>Analysis 📝</h2></summary>

### Problem ❗
- Managing and using a digital library without a centralized system can be time-consuming and can lead to errors and inaccurate information.

- Library users need a centralized system where they can view their personal data, keep track of their borrowed books and membership fees, and search for books to borrow and rate.

- Librarians require a centralized system where they can view and manage the library's book inventory, add new books, update book information and remove books.

---

### Scenario 💡
- The Digital Library Management System addresses these problems by providing a centralized platform. 

- Library users can select their role, register or log in, manage their account information, view membership fees, and borrow and rate books. 

- Librarians can select their role and log in to manage and maintain the library's book inventory.

---

### User Roles 🎭

| Role | Description |
|:---:|:---|
|Librarian|An employee of the library who is responsible for managing and maintaining the library's book inventory, including searching by book title, author, or ISBN.|
|Library user|A registered member of the library who can manage their personal information, view their membership fees, and search for, borrow, and rate books.|

---

### User Stories 📖

### User Story 1: Library User Login and Account Information – Patrick

As a library user, I want to select my user role and log in to my account so that I can access the system's library user features and view my personal information.

#### Acceptance Criteria:

- **AC1 – Selecting the Library User role:** Given the program has started, when the user selects “Library User” as their user role, then the system starts the corresponding login process.

- **AC2 – Creating a new account:** Given a library user is in the login process, when they select the option to create a new account, then the system allows them to enter their name, username, email address, password, and payment information. If all required information is valid, the system creates and saves the new account.

- **AC3 – Entering login credentials:** Given a library user is in the login process, when they select the option to log in, then the system allows them to enter their email address and password.

- **AC4 – Verification of login credentials:** Given a library user is entering their login credentials, when they submit their email address and password, then the system verifies these credentials. If the credentials are correct, the user is logged in. Otherwise, they receive an error message and return to the library user login menu, where they can choose between logging in and creating an account.

- **AC5 – Displaying menu options:** Given a library user has successfully logged in, then the system displays a menu with the following options: viewing account information, viewing membership fees, viewing issued books, issuing a book, rating a book, and logging out.

- **AC6 – Viewing and editing account information:** Given a library user is successfully logged in, when they select the option “view account”, then the system displays their user ID, name, masked password, username, email address, and saved payment information. The user can edit and save all this information except their user ID. To change their password, the user must first enter their current password.

- **AC7 – Forgotten login credentials:** Given a library user is in the login process, when they select the option “forgot login credentials”, then the system displays the message “Please contact your admin.”

### User Story 2: Librarian Login – Patrick

As a librarian, I want to select my user role and log in to my account so that I can access the system's librarian features. The librarian account is already set up before the application starts.

#### Acceptance Criteria:

- **AC1 – Selecting the Librarian role:** Given the program has started, when the user selects “Librarian” as their user role, then the system starts the corresponding login process.

- **AC2 – Forgotten or missing account information or new account:** Given a librarian is in the login process, when they select the option “Forgot your account information or don't have an account?”, then the system displays the message “Please contact your admin.”

- **AC3 – Entering login credentials:** Given a librarian is in the login process, when they select the option to log in, then the system allows them to enter their ID and password.

- **AC4 – Verification of login credentials:** Given a librarian is entering their login credentials, when they submit their ID and password, then the system verifies these credentials. If the credentials are correct, the user is logged in. Otherwise, they receive an error message and return to the librarian login menu.

### User Story 3: Manage Books – Amreen

As a librarian, I want to add, update, and delete book records so that the library catalog remains accurate and up to date.

#### Acceptance Criteria:

#### Feature A: Add Book

- **AC1 – Adding a new book:** Given the librarian wants to add a new book to the catalog, when they enter the mandatory information (title, author, ISBN, genre/category, publication year, page count/duration minutes, and book type) and submit the book details, then the system successfully adds the book to the catalog.

- **AC2 – Validating required fields:** Given the librarian is adding a new book, when one or more mandatory fields are empty, then the system displays the validation message "Field/s is empty" and the book is not added to the catalog.

- **AC3 – Preventing duplicate ISBNs:** Given a book with the same ISBN already exists in the catalog, when the librarian attempts to add another book using that ISBN, then the system rejects the request and displays the message "ISBN already exists."

- **AC4 – Confirming successful addition:** Given valid book information is provided, when the book is successfully saved, then the system displays the message "Book added successfully" and the book appears in the catalog.

#### Feature B: Update Book

- **AC5 – Updating existing book details:** Given a book exists in the catalog, when the librarian selects the book and enters the updated information (title, author, genre, publication year, page count/duration minutes, and book type), then the system successfully updates the book information.

- **AC6 – Checking book existence before updating:** Given the librarian wants to update a book, when the specified book cannot be found in the catalog, then the system displays the message "Book not found" and does not make any changes.

- **AC7 – Confirming successful update:** Given a valid book exists in the catalog, when the librarian saves the updated information, then the system displays the message "Book updated successfully".

#### Feature C: Delete Book

- **AC8 – Deleting an existing book:** Given a book exists in the catalog, when the librarian selects the delete option, then the system removes the book from the catalog and displays the message "Book has been deleted".

- **AC9 – Checking book existence before deletion:** Given the librarian wants to delete a book, when the specified book cannot be found in the catalog, then the system displays the message "Book not found" and does not make any changes.

- **AC10 – Updating the catalog after deletion:** Given a book has been deleted successfully, when the librarian views the catalog, then the deleted book is no longer displayed.

### User Story 4: Filter and Sort Books – Amreen

As a librarian, I want to filter books by title, author, publication year, and genre and sort the filtered results by these attributes so that I can quickly locate specific books and organize the displayed catalog without changing the stored book information.

#### Acceptance Criteria:

- **AC1 – Filtering by title:** Given a list of books exists in the catalog, when the librarian enters a title or part of a title as a filter, then only books with matching titles are displayed.

- **AC2 – Filtering by author:** Given books with different authors exist, when the librarian enters an author name or part of an author name as a filter, then only books with matching author names are displayed.

- **AC3 – Filtering by publication year:** Given books have publication years, when the librarian enters a publication year as a filter, then only books published in that year are displayed.

- **AC4 – Filtering by genre:** Given books belong to multiple genres, when the librarian selects a genre filter, then only books belonging to that genre are displayed.
 
- **AC5 – Sorting by title:** Given one or more books are displayed, when the librarian selects the option "Sort by Title", then the displayed books are ordered alphabetically from A to Z by title.

- **AC6 – Sorting by author:** Given one or more books are displayed, when the librarian selects the option "Sort by Author", then the displayed books are ordered alphabetically from A to Z by author name.

- **AC7 – Sorting by publication year:** Given one or more books are displayed, when the librarian selects the option "Sort by Publication Year", then the displayed books are ordered from oldest to newest.

- **AC8 – Sorting by genre:** Given one or more books are displayed, when the librarian selects the option "Sort by Genre", then the displayed books are ordered alphabetically from A to Z by genre.

- **AC9 – Combining filtering and sorting:** Given a filter has been applied, when the librarian selects a sorting option, then only the filtered books are displayed in the order determined by the selected sorting attribute.

- **AC10 – Handling no matching results:** Given books exist in the catalog, when the applied filter does not match any books, then the system displays the message "No matching books found".

- **AC11 – Handling an empty catalog:** Given no books exist in the catalog, when the librarian requests filtering or sorting, then the system displays the message "No books available".

### User Story 5: Issue Books – Amreen

As a registered library user, I want to borrow an available book from the digital library system so that I can access books from the library's catalog. The system must authenticate the user, verify the existence and availability of the selected book, create a borrowing record, and provide clear confirmation or error messages based on the outcome of the request.

#### Acceptance Criteria:

- **AC1 – Verifying user registration and login:** Given the user wants to borrow a book, when the user logs in using valid credentials, then the system verifies the user's account and allows the book issuing process to continue.

- **AC2 – Checking book existence:** Given the user wants to borrow a book, when the user selects or searches for a book by title, author, or ISBN, then the system verifies that the book exists in the catalog and allows the issuing process to continue.

- **AC3 – Checking book availability:** Given the user has selected a book, when the user requests to borrow the book, then the system checks whether the book is available and allows the issue request to proceed if the book is available; otherwise, the system displays the message "Book currently unavailable".

- **AC4 – Confirming successful book issuance:** Given all validation checks have passed, when the book is issued successfully, then the system displays the message "Book issued successfully".

- **AC5 – Handling missing users or books:** Given the user initiates a book issue request, when the user account or book does not exist, then the system rejects the request and displays one of the following messages: "User not found" or "E-book not found".

- **AC6 – Creating and savings a borrowing record:** Given the user initiates a book issue request,when a borrowing record is created and then it is saved.

- **AC7 – 7 day Borrowing period:** Given the user initiates a book issue request, when the user issues a book, then a 7 day borrowing record is created and the book is automatically marked as returned after 7 days.

- **AC8 – View Issued books:** Given the user initiates a book issue request, when the user account wants to view issued books then he can view the same with View Issued books function.

### User Story 6: Membership Fees – Patrick

As a library user, I want to view my membership fees so that I know which fees are still outstanding.

#### Acceptance Criteria:

- **AC1 – Viewing membership fees:** Given a library user is logged in, when they select the option "membership fees", then the system displays their outstanding amount and annual fee.

- **AC2 – Activating or deactivating fee notifications:** Given a library user has selected the option "membership fees", when they select the option "notifications", then the system allows them to activate or deactivate notifications for outstanding fees. If notifications are activated and fees are outstanding, the system displays a notification when the user logs in.

- **AC3 – Displaying fee notifications:** Given a library user has activated notifications for membership fees, when they log in and the system detects an outstanding amount for their account, then the system immediately displays a reminder message.

- **AC4 – Applying late fees:** Given a library user has outstanding membership fees, when they log in and the annual fee review date (the first day of their registration month) has been reached, then the system adds a late fee of 10% to the outstanding amount from previous years, provided the late fee for that year has not already been applied.

- **AC5 – Applying membership fee discounts:** Given a library user has an account with a recorded creation date, when the user logs in and the annual membership fee is due, then the system applies a discount of CHF 5 for accounts at least five years old or CHF 10 for accounts at least ten years old, ensuring that each annual fee receives the discount only once.

### User Story 7: Rate Books – Amreen

As a library user, I want to rate books that I have read so that I can share my opinion and help other users choose books.

#### Acceptance Criteria:

- **AC1 – Rating a borrowed book:** Given a library user is logged in and has borrowed a book, when they view its details, then they can submit a rating from 1 to 5 stars.

- **AC2 – Submitting a rating:** Given a library user is viewing a book's details, when they submit a rating from 1 to 5 stars, then the system saves the rating and displays a confirmation message.

- **AC3 – Ensuring one rating per user per book:** Given a library user has already rated a book, when they submit another rating for the same book, then the system updates their existing rating instead of creating a duplicate.

- **AC4 – Displaying the average rating:** Given a book has ratings, when a library user views its details, then the system displays the book's average rating and total number of ratings.

- **AC5 – Restricting ratings to eligible users:** Given a library user has never borrowed a particular book, when they view its details, then the system prevents them from submitting a rating and informs them that only users who have borrowed the book can rate it.

- **AC6 – Validating the rating value:** Given a library user is eligible to rate a book, when they submit a rating below 1, above 5, or a non-integer value, then the system rejects the submission and displays a validation message.

- **AC7 – Viewing the personal rating:** Given a library user has rated a book, when they return to the book's details, then the system displays their personal rating.

- **AC8 – Updating rating statistics:** Given a library user is eligible to rate a book, when they submit or update a rating, then the system recalculates the book's average rating and total number of ratings based on the saved ratings.

</details>

---

<details>
<summary><h2>Project Requirements ✅</h2></summary>

### 1. Interactive App (Console Input)
The application interacts with the user via the console. Users can:

- Choose their role
- Register a new library user account
- Log in using their credentials
- View and manage information based on their role
- View membership fees and manage fee notifications
- Search for, borrow, and rate books
- Access role-specific book management features

---

### 2. Data Validation

The application validates user input to ensure data integrity and a smooth user experience. Data validation is implemented in the main program and the corresponding modules. The following examples demonstrate how user input is validated:

#### Main Program (`main.py`)

- **Role Selection:** When the user enters 1 or 2, the system accepts the role selection; otherwise, it displays an error message and prompts the user to try again:

```python
role = input("Choose 1 or 2: ").strip()

if role in ("1", "2"):
    break

print("Error; return to user role")
```
#### Librarian Functions (`librarian.py`)

- **Function Selection:** When the librarian logs in they can enter choices between 1 and 9 to access and use the corresponding functionalities. If any other input is given an error message is displayed "Error; return to options."
```python
choice_options = input("Choose 1 to 9: ").strip()

if choice_options in (
 "1", "2", "3", "4", "5", "6", "7", "8", "9" ):
break

print("Error; return to options.")

```
#### User Data (`user_data.py`)

- **Username Validation:** When a new library user registers or a library user wants to change their username, the new username must be entered. The system checks whether the username is already assigned to another user in the file `Library_User_Login_data.csv`. If the username is already taken, it displays an error and prompts the user to try again; otherwise, it displays “Username is available” and accepts it.

```python
for user in users:
    if (
        new_user_name == user["Username"]
        and user["UserID"] != current_user_id
    ):
        print(
            "Username already exists\nError; return to new user name"
        )
        break
else:
    print("Username is available")
    return new_user_name
```

- **Password Validation:** When a new library user registers or a library user wants to change their password, the new password must be entered. The system checks whether the password is at least 8 characters long, contains no spaces, and contains at least one digit and one special character. If the password does not meet these criteria, it displays an error and prompts the user to try again; otherwise, it displays a confirmation message.

```python
if (
    len(new_password) >= 8
    and " " not in new_password
    and any(char.isdigit() for char in new_password)
    and any(char in string.punctuation for char in new_password)
):
    print("The password meets the requirements.")
    return new_password

print("Error; the password does not meet the requirements.")
```

#### Books Rating (`Books_Ratings.py`)

- **Ratings Validation:** When a library user logs in successfully and wishes to rate an already issued book, they can do so by entering a whole number between 1-5. All other inputs will return the following prompt: "Rating must be a whole number between 1 and 5." The user would be asked again to rate the book until a valid input is entered or if the user logs out.
  
```python
def submit_rating(user_id, isbn, rating):
    """Save or replace one user's rating for a catalog book."""
    if isinstance(rating, bool):
        return False, "Rating must be a whole number between 1 and 5."
    if isinstance(rating, str):
        normalized_rating = rating.strip()
        if not normalized_rating.isdigit():
            return False, "Rating must be a whole number between 1 and 5."
        rating_value = int(normalized_rating)
    elif isinstance(rating, int):
        rating_value = rating
    else:
        return False, "Rating must be a whole number between 1 and 5."
    if rating_value < 1 or rating_value > 5:
        return False, "Rating must be a whole number between 1 and 5."

```

#### Books Inventory (`Books_Inventory.py`)

-**Search validation:** As a logged in librarian I can search any books in the fictional_books_catalog.csv by entering one of the following details:Book name, author, or ISBN. If no input is given the prompt would be "Search term cannot be empty" or if the book doesn't exist it would display "No matching books found".

```python
def search_book():
    """Prompt for a book name, author, or ISBN and display matches."""
    search_text = input("Enter a book name, author, or ISBN: ").strip()
    if not search_text:
        print("Search term cannot be empty")
        return

    books = search_books(search_text)
    if not books:
        print("No matching books found")
        return
```
---

### 3. File Processing

- The application reads, writes, and updates data using CSV files.
- These files provide persistent data storage across program sessions.
- All initial datasets contain fictional data created for demonstration and testing purposes.

#### Data Storage

All CSV files are stored in the `data` directory. They contain the following information:

- Library user and librarian account information
- Membership fees, discounts, and fee notifications
- Book catalog and inventory information
- Book borrowing records and issued books
- Book ratings

#### File Structure

Each CSV file contains a header row defining the column names, followed by individual data records. Values within each record are separated by commas.

#### Example – Extract from `Librarian_Login_data.csv`

```csv
LibrarianID,Name,Username,Password,Role
LIB001,Emma Carter,ecarter,Lib@123,Head Librarian
LIB002,Daniel Brooks,dbrooks,Lib@234,Catalog Librarian
LIB003,Sophia Reed,sreed,Lib@345,Reference Librarian
```

#### File Operations

- Reading data: The application reads stored data when required.
- Writing data: New records are saved to the corresponding CSV files.
- Updating data: Existing records are modified and saved when data changes.
- Deleting data: Records are removed from the corresponding CSV files when required.

</details>

---

<details>
<summary><h2>Implementation ⚙️</h2></summary>

---

### Technology 🚀

- Python 3.14
- Environment: Visual Studio Code
- No external libraries

---

### Repository Structure 📂

```text
Brugg---Team-D/
├── .vscode/				# VS Code configuration files
├── Mermaid_Flow_Chart/			# Illustration of the program flow
│   ├── User Story 1 and 2.md		# Illustration of US-1 and US-2
│   ├── User Story 3.md			# Illustration of US-3
│   ├── User Story 4.md			# Illustration of US-4
│   ├── User Story 5.md			# Illustration of US-5
│   ├── User Story 6.md			# Illustration of US-6
│   └── User Story 7.md			# Illustration of US-7
├── assets/                             # Folder for project assets
├── data/				# Folder for CSV files
│   ├── Book_Borrowing_records.csv	# Book borrowing records
│   ├── Book_Ratings.csv		# Book rating data
│   ├── Librarian_Login_data.csv	# Librarian login data
│   ├── Library_User_Fees_data.csv	# Library user fees data
│   ├── Library_User_Login_data.csv	# Library user login data
│   └── fictional_books_catalog.csv	# Fictional books catalog data
├── modules/				# Python modules used by main.py
│   ├── Books_Inventory.py		# Code for books inventory
│   ├── Books_Rating.py			# Code for books rating
│   ├── Sort_and_Filter.py		# Code for sorting and filtering books
│   ├── books_Issue.py			# Code for issuing books
│   ├── librarian.py			# Code for librarian login and menu
│   ├── library_user.py			# Code for libary user login and menu
│   ├── membership_fees.py		# Code for calculating membership fees
│   └── user_data.py			# Code for user data administration
├── planning/				# Folder for planning and brainstorming during the project
├── presentation/			# Folder where the final presentation is saved
├── .gitignore				# Files excluded from version control
├── README.md				# Project description and milestones
└── main.py				# Execution of the program (console application)
```

---

### How to Run 🏃‍➡️

**Requirement:** Python 3.14 or higher

1. Open the project folder in **Visual Studio Code**.
2. Open the **Terminal**.
3. Run: **python main.py**

---

### Libraries Used

|Library|Purpose|
|:---:|:---|
|csv|Reading and writing CSV files|
|pathlib|Handling file and directory paths|
|datetime|Date handling and calculations|
|getpass|Masked passwort input|
|string|Password validation using special characters|

- All libraries are part of the Python Standard Library.
- No external libraries are required to run the application.

</details>

---

<details>
<summary><h2>Team & Contributions 👥</h2></summary>

|Name|Contribution|
|:---|:---|
|Amreen Anis Ahmed Khan|User Stories 3, 4, 5 and 7|
|Patrick Frick|User Stories 1, 2 and 6, presentation design|
|Joint responsibilities|Project planning, documentation, code structuring and testing|

</details>
