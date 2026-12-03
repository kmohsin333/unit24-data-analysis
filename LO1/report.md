# Unit 24 – Advanced Programming for Data Analysis
## LO1: Exploring the Tools for Manipulating Large Data Sets

**Student name:** ____________________  **Student ID:** ______________
**Unit:** Unit 24: Advanced Programming for Data Analysis (H/618/5723)
**Learning outcome:** LO1 – Explore the tools a programmer can use to manipulate large data sets for data analysis
**Assignment:** Part 1 of 4 (Weeks 1–2)

---

## Introduction

This report investigates the programming languages and tools available for manipulating large data sets, examines how general-purpose languages can interact with data analysis languages at run time, summarises good coding practice for the forthcoming project, and proposes a project built on a large public UK road-accident data set. The proposal will be carried through the design, development and testing assignments (LO2–LO4).

---

## Task 1 – Data analysis languages

### R
R is a free, open-source language and environment created for statistical computing and graphics (R Core Team, 2024). It is designed around vectorised operations and a rich ecosystem of packages (e.g. `dplyr`, `data.table`, `ggplot2`) that make it highly effective for cleaning, transforming and visualising large tabular data. Strengths with large data sets include lazy evaluation, memory-efficient data frames via `data.table`, and parallel back-ends. Typical use cases are exploratory data analysis, statistical modelling, hypothesis testing and reporting. Limitations: R is single-threaded by default for many operations, can be slow for very large (multi-gigabyte) in-memory work, and its package ecosystem can suffer from version incompatibilities.

```r
library(data.table)
d <- fread("stats19_2024.csv")
d[, .N, by = .(Weather_Conditions, Accident_Severity)]
```

### SAS
SAS (Statistical Analysis System) is a commercial, enterprise-grade analytics platform widely used in government, healthcare and finance. It is designed for high-volume data processing, with a SQL-like DATA step and procedures (PROC SQL, PROC MEANS) that handle data sets far larger than memory through disk-based processing. Strengths include robustness, regulatory compliance tooling and strong support for clinical/financial standards. Use cases: clinical trials, credit scoring, large-scale ETL. Limitations: high licensing cost, proprietary closed source, and a steep learning curve; less suited to modern open, reproducible workflows.

```sas
proc means data=accidents n mean maxdec=2;
  class Weather_Conditions;
  var Number_of_Casualties;
run;
```

### SQL
SQL (Structured Query Language) is the standard language for querying and manipulating relational databases. It is designed to operate on large, persistent data sets stored on disk, using set-based operations and indexes rather than row-by-row processing. Strengths: scalability to terabytes, declarative syntax, ACID transactions and mature optimisers. Use cases: data warehousing, aggregation, joining large tables, feeding analysis tools. Limitations: SQL is not a full programming language (limited control flow, weak string/numerical libraries) and complex analytics (machine learning) are awkward; vendor dialects differ.

```sql
SELECT Weather_Conditions, COUNT(*) AS n,
       AVG(Number_of_Casualties) AS avg_cas
FROM accidents
GROUP BY Weather_Conditions
ORDER BY n DESC;
```

### Julia
Julia is a high-level, high-performance language designed for numerical and scientific computing. It is designed to solve the "two-language problem": readable high-level syntax that compiles to fast machine code via LLVM, making it suitable for large-scale numerical work without dropping to C. Strengths: speed comparable to C/Fortran, multiple dispatch, good for simulations and large matrix operations. Use cases: numerical modelling, optimisation, scientific research. Limitations: smaller package ecosystem than R/Python, longer first-run (JIT) latency, and fewer mature data-analysis libraries.

```julia
using CSV, DataFrames
df = CSV.read("stats19_2024.csv", DataFrame)
combine(groupby(df, :Weather_Conditions), :Number_of_Casualties => mean)
```

### MATLAB
MATLAB is a commercial numerical computing environment with a matrix-oriented language. It is designed for engineering and scientific analysis, with built-in toolboxes for statistics, signal processing and machine learning. Strengths: excellent for matrix/vector operations, strong visualisation and rapid prototyping. Use cases: engineering analytics, image/signal processing, academic research. Limitations: costly licences, interpreted performance for non-vectorised code, and weaker general-purpose programming support.

```matlab
T = readtable('stats19_2024.csv');
grp = groupsummary(T, 'Weather_Conditions', 'mean', 'Number_of_Casualties');
```

### Comparison table

| Language | Type | Best suited to | Strengths with large data | Key limitations |
|---|---|---|---|---|
| R | Open-source analysis | EDA, statistics, visualisation | Vectorised, rich packages, memory-efficient frames | Single-threaded defaults, slow on huge data |
| SAS | Commercial analytics | Enterprise/regulated industries | Disk-based, robust, compliant | Costly, proprietary, steep learning curve |
| SQL | Query language | Warehousing, aggregation, joins | Scales to TB, indexed, ACID | Not a full language, weak analytics |
| Julia | High-performance numeric | Simulation, optimisation | Near-C speed, multiple dispatch | Smaller ecosystem, JIT latency |
| MATLAB | Commercial numeric | Engineering, matrices | Matrix ops, toolboxes, visualisation | Costly, weak general programming |

For this project (large CSV, mixed fields, statistical questions) **R** is the primary analysis language, with SQL for initial filtering if the data is later loaded into a database.

---

## Task 2 – General-purpose languages and how they interact

### Comparing general-purpose languages
Two general-purpose languages commonly paired with data analysis work are **Python** and **C#**.

- **Python** is interpreted, dynamically typed and has the richest data-science ecosystem (`pandas`, `numpy`, `scikit-learn`). It is excellent for scripting, ETL and exploratory work, and interoperates with R via `rpy2`. Weaknesses: slower raw execution than compiled languages and the GIL limits true parallelism.
- **C#** is compiled, statically typed and runs on the .NET runtime. It is better suited to building robust applications, user interfaces and services, and integrates with R through **R.NET**. Weaknesses: smaller native data-science ecosystem than Python.

For a tool with a user-facing interface and background analysis, Python is preferable for the analysis scripts, while C# excels for the application shell; a mixed solution leverages both.

### Interaction methods
Three mechanisms allow a general-purpose language to work with a data analysis language:

1. **R.NET** – a .NET library that embeds an R engine inside a .NET process, letting C# create R data frames, call R functions and read results as .NET objects without separate processes.
2. **Linking at runtime** – loading a shared library (e.g. an R or C routine) into the host process at run time via FFI/interop, calling native functions directly. In Python this is done with `ctypes`/`cffi`; in .NET via P/Invoke.
3. **Direct manipulation of objects** – operating on the analysis language's objects (data frames, vectors) directly from the host language through a bridge, rather than serialising to files. `rpy2` lets Python hold R objects and call R methods on them in place.

### Linking and calling at run time
Code in different languages can be linked at run time to extend functionality, speed up computationally intensive tasks and manipulate data analysis objects directly. For example, a Python script can prototype an analysis, then move a hot loop into a compiled C routine loaded via `ctypes` for speed, while still passing data frames by reference. Similarly, a C# application can call R's statistical routines through R.NET to avoid rewriting them, and manipulate the resulting R data frames directly as .NET collections. This avoids file-based hand-offs, reduces latency and keeps each language doing what it does best.

### Worked example / diagram

```
  +----------------+        in-process bridge        +----------------+
  |  C# application|  <---  R.NET / rpy2  --->       |  R engine      |
  |  (UI, logic)   |   data frames passed by ref     | (analysis,     |
  |                |   R functions called directly   |  statistics)   |
  +----------------+                                 +----------------+
        |                                                   |
        |  P/Invoke / ctypes (runtime linking)              |
        v                                                   v
  +-------------------------------------------------------------+
  |  Compiled C routine (hot loop) loaded at run time            |
  +-------------------------------------------------------------+
```

Figure 1 – Two languages exchanging data in process (no file hand-off).

---

## Task 3 – Good coding practice

The following techniques will be followed throughout the project:

- **Configuration at a high level:** keep configurable data (file paths, thresholds, column names) in constants/parameters at the top of the code; use consistent methods and meaningful variable and constant names.
- **Small, focused functions:** each function performs a single action, takes minimal parameters, has a descriptive name and clear comments.
- **Logical structure:** structure code logically, declare local variables close to where they are used, keep lines short, and document any global variables.
- **Readable, effective tests:** design tests that are readable and cover boundary conditions; avoid over-complex, repetitive tests or tests that miss conditions.

These practices keep the analysis reproducible and make the code easy for the tutor to review.

---

## Task 4 – Project proposal (one page)

**Dataset:** `stats19_2024.csv` – UK road safety (STATS19) collision data from data.gov.uk. Tens of thousands of records, mixing numerical fields (speed limit, number of vehicles/casualties, coordinates) with categorical fields (weather, road type, severity, vehicle type, day of week). Contains missing values and inconsistent categories, providing realistic cleaning work. Released under the Open Government Licence, legal for educational use. (Tutor approval pending.)

**Languages:** R for statistical analysis and visualisation; Python for data handling and scripting. C# is discussed for application-level work via R.NET where a user interface is needed.

**Outcomes (questions the tool will answer):**
1. How does accident severity vary by weather condition?
2. Which road types have the highest casualty rates?
3. Is there a link between speed limit and accident severity?
4. At what times of day and days of week do most accidents occur?

**Method:** Load the CSV into R/Python; clean missing values and standardise categories; perform exploratory analysis; apply statistical tests (chi-square for categorical associations, correlation for numeric links); produce visualisations (bar charts, heatmaps); report answers with evidence.

---

## Bibliography (Harvard)

- Clarke, J. (2020) *Software Developer*. BCS.
- Fishpool, B. and Fishpool, M. (2020) *Software Development in Practice*. BCS.
- Martin, R. C. (2017) *Clean Architecture*. London: Pearson, Addison-Wesley.
- R Core Team (2024) *R: A Language and Environment for Statistical Computing*. Vienna: R Foundation for Statistical Computing. Available at: https://www.R-project.org/ (Accessed: 22 November 2026).
- SAS Institute (2024) *SAS Documentation*. Available at: https://documentation.sas.com/ (Accessed: 22 November 2026).
- UK Government (2024) *Road Safety Data (STATS19)*. data.gov.uk. Available at: https://data.gov.uk/dataset/road-accidents-safety-data (Accessed: 22 November 2026).
- The Julia Project (2024) *The Julia Programming Language*. Available at: https://julialang.org/ (Accessed: 22 November 2026).
- MathWorks (2024) *MATLAB Documentation*. Available at: https://www.mathworks.com/help/matlab/ (Accessed: 22 November 2026).
- Microsoft (2024) *C# Documentation*. Available at: https://learn.microsoft.com/dotnet/csharp/ (Accessed: 22 November 2026).
- Python Software Foundation (2024) *Python Documentation*. Available at: https://docs.python.org/ (Accessed: 22 November 2026).

---

## Cover sheet (declaration of authenticity)

I confirm that this work is my own and that all sources have been fully acknowledged.

Student name: ______________________  Student ID: ______________
Signature: ______________________  Date: ______________
