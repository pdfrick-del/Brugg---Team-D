``` mermaid
flowchart TD

    A[User Logs In] --> B[View Book Details]

    B --> C{Has User Borrowed Book?}

    C -->|No| D["Display Message:<br/>Only users who have borrowed<br/>the book can rate it"]
    D --> E["Show Average Rating<br/>and Total Ratings"]

    C -->|Yes| F["Display Rating Form<br/>1-5 Stars"]

    F --> G[User Submits Rating]

    G --> H{Rating Valid?}

    H -->|No<br/>Below 1, Above 5,<br/>or Non-Integer| I[Display Validation Message]

    H -->|Yes| J{User Already Rated Book?}

    J -->|No| K[Create New Rating]

    J -->|Yes| L[Update Existing Rating]

    K --> M[Recalculate Average Rating]
    L --> M

    M --> N[Update Total Ratings]

    N --> O[Save Rating]

    O --> P[Display Confirmation Message]

    P --> Q[Display Personal Rating]

    Q --> R["Display Average Rating<br/>and Total Number of Ratings"]

``` 
