``` mermaid 
flowchart TD

    A([Start]) --> B[User Login]

    B --> C{Valid User Account?}

    C -- No --> D["Display: User not found"]
    D --> Z([End])

    C -- Yes --> E[Search Book by Title, Author, or ISBN]

    E --> F{Book Exists?}

    F -- No --> G["Display: E-book not found"]
    G --> Z

    F -- Yes --> H[Select Book]

    H --> I{Book Available?}

    I -- No --> J["Display: Book currently unavailable"]
    J --> Z

    I -- Yes --> K[Create Borrowing Record]

    K --> L[Set Issue Date]

    L --> M[Set Return Date = Issue Date + 7 Days]

    M --> N[Save Borrowing Record]

    N --> O[Mark Book as Issued]

    O --> P["Display: Book issued successfully"]

    P --> Q[User Can View Issued Books]

    Q --> R[Book Automatically Marked Returned After 7 Days]

    R --> Z([End])
```
