``` mermaid
flowchart TD

    A([Start]) --> B{Is Catalog Empty?}

    B -- Yes --> C["Display: No books available"]
    C --> Z([End])

    B -- No --> D["Display Book Catalog"]

    D --> E["Select Filter Type"]

    E --> F["Filter by Title"]
    E --> G["Filter by Author"]
    E --> H["Filter by Publication Year"]
    E --> I["Filter by Genre"]

    F --> J["Apply Title Filter"]
    G --> J
    H --> J
    I --> J

    J --> K{Any Matching Books?}

    K -- No --> L["Display: No matching books found"]
    L --> Z

    K -- Yes --> M["Display Filtered Results"]

    M --> N{Apply Sorting?}

    N -- No --> Z

    N -- Yes --> O["Select Sort Option"]

    O --> P["Sort by Title (A-Z)"]
    O --> Q["Sort by Author (A-Z)"]
    O --> R["Sort by Publication Year (Oldest-Newest)"]
    O --> S["Sort by Genre (A-Z)"]

    P --> T["Display Sorted Results"]
    Q --> T
    R --> T
    S --> T

    T --> Z([End])
``` 
