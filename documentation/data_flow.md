# Data Flow Documentation

## 1. Main Flow

```mermaid
flowchart LR
    A[CSV Dataset] --> B[Data Loading]
    B --> C[Data Validation]
    C --> D[Data Cleaning]
    D --> E[Data Transformation]
    E --> F[Feature Engineering]
    F --> G[Exploratory Data Analysis]
    F --> H[Machine Learning]
    G --> I[Backend APIs]
    H --> I
    I --> J[Interactive Dashboard]
    J --> K[Business Decisions]
```

## 2. Data Understanding Flow

```mermaid
flowchart TD
    A[Raw CSV] --> B[Pandas read_csv]
    B --> C[Schema and Type Report]
    B --> D[Missing and Duplicate Report]
    B --> E[Unique Value Report]
    C --> F[Data Dictionary]
    D --> F
    E --> F
    F --> G[JSON and Markdown Exports]
```

## 3. Preprocessing Flow

```mermaid
flowchart TD
    A[Raw CSV] --> B[Remove Exact Duplicates]
    B --> C[Fill Zero-Tenure TotalCharges]
    C --> D[Correct Data Types]
    D --> E[Standardize Categorical Text]
    E --> F[Validate Numeric Ranges]
    F --> G[Detect Outliers]
    G --> H[Engineer Features]
    H --> I[Cleaned CSV]
    H --> J[One-Hot Encoded CSV]
    H --> K[Scaled Numerical CSV]
```

## 4. Machine Learning Flow

```mermaid
flowchart TD
    A[Encoded CSV] --> B[Split Features and Target]
    B --> C[Stratified 80/20 Split]
    C --> D[Logistic Regression]
    C --> E[Decision Tree]
    C --> F[Random Forest]
    D --> G[Test Metrics]
    E --> G
    F --> G
    G --> H[Model Artifacts and Evaluation JSON]
```

## 5. Dashboard and Conversation Flow

```mermaid
flowchart TD
    A[Browser] --> B[HTML/CSS/JavaScript]
    B --> C[Flask /api Routes]
    C --> D[Processed CSV / Exports]
    C --> E[Model Joblib Files]
    C --> F[SQLite Conversations]
    D --> B
    E --> B
    F --> B
```
