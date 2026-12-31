
# AEGIS

### Financial Risk Intelligence & Optimization Platform

![Version](https://img.shields.io/badge/Version-0.1.0-blue)
![Python](https://img.shields.io/badge/Python-3.13-3776AB)
![Tests](https://img.shields.io/badge/Tests-40%2F40%20Passed-success)
![CI](https://github.com/iamSubhasis/AEGIS/actions/workflows/ci.yml/badge.svg)
![Status](https://img.shields.io/badge/Status-Active%20Development-orange)

---

## Introduction

AEGIS is a modular financial risk intelligence and optimization platform exploring the intersection of quantitative finance, computational mathematics, software engineering and quantum computing.

The project aims to evolve from a fundamental financial computation engine into a comprehensive research platform capable of analysing financial markets, evaluating portfolio risks, simulating economic scenarios and optimizing investment strategies.

Version 0.1.0 establishes the mathematical and engineering foundation for subsequent analytical, optimization and research capabilities.

## Problem Statement

Financial information is widely accessible, but interpreting financial risk requires considerable mathematical, statistical and computational knowledge.

AEGIS aims to bridge this gap through structured financial analysis, explainable mathematical models, computational simulations and risk assessment tools within a unified platform.

## Objectives

- Develop a reliable and reusable financial computation engine.
- Analyse financial and economic datasets.
- Evaluate portfolio performance and financial risk.
- Simulate market conditions and economic scenarios.
- Implement constrained portfolio optimization.
- Explore machine learning in financial analysis.
- Experimentally compare classical and quantum financial algorithms.

## Current Capabilities

| Feature | Status |
|---|---|
| Simple Interest | Implemented |
| Compound Interest | Implemented |
| Future Value | Implemented |
| Present Value | Implemented |
| Inflation-Adjusted Purchasing Power | Implemented |
| Real Return | Implemented |
| Recurring Contributions | Implemented |
| Year-by-Year Investment Growth | Implemented |
| Input Validation | Implemented |
| Numerical Stability Safeguards | Implemented |
| Interactive CLI | Implemented |
| Streamlit Dashboard | Implemented |
| Investment Growth Visualization | Implemented |
| CSV Report Export | Implemented |
| Automated Unit Testing | Implemented |
| Continuous Integration | Implemented |

## Technology Stack

### Current Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Core computation and application logic |
| Python math | Mathematical operations and numerical stability |
| Streamlit | Interactive financial dashboard |
| pandas | Tabular data processing and CSV export |
| Altair | Interactive financial visualization |
| unittest | Automated mathematical verification |
| Git | Version control |
| GitHub | Repository hosting |
| GitHub Actions | Continuous integration |
| VS Code | Development environment |

### Planned Technologies

| Domain | Technologies |
|---|---|
| Numerical Computing | NumPy |
| Visualization | Matplotlib, Plotly |
| Frontend | React, TypeScript |
| Backend | FastAPI |
| Database | SQLite, PostgreSQL |
| Quantitative Finance | QuantLib |
| Optimization | SciPy, CVXPY, OR-Tools |
| Machine Learning | scikit-learn, PyTorch |
| Quantum Computing | Qiskit, PennyLane |
| Infrastructure | Docker, Cloud Computing |

Technologies will be introduced according to actual project requirements.

## System Architecture

```mermaid
flowchart TD
    U[User] --> CLI[Command Line Interface]
    U --> UI[Streamlit Dashboard]

    CLI --> FE[Financial Computation Engine]
    UI --> FE

    FE --> IV[Input Validation]
    IV --> MC[Mathematical Computation]
    MC --> NS[Numerical Stability Checks]

    NS --> CLI
    NS --> UI

    UI --> VIS[Investment Visualization]
    UI --> CSV[CSV Report Export]

    UT[Unit Tests] --> FE
    CI[GitHub Actions] --> UT
```

The financial engine operates independently of the user interface, allowing its functions to be reused by future analytical modules, APIs and research applications.

## Project Structure

```text
AEGIS/
├── .github/
│   └── workflows/
│       └── ci.yml
├── tests/
│   └── test_finance.py
├── app.py
├── finance.py
├── main.py
├── requirements.txt
├── CHANGELOG.md
├── README.md
└── .gitignore
```

| Component | Responsibility |
|---|---|
| finance.py | Core financial computation engine |
| main.py | Interactive command-line interface |
| app.py | Streamlit dashboard and visualization |
| tests/ | Automated mathematical and boundary testing |
| requirements.txt | Pinned Python dependencies |
| ci.yml | Automated integration workflow |
| CHANGELOG.md | Version history |
| README.md | Project documentation |

## Installation and Execution

### Prerequisites

- Python 3.13
- Git

### Clone the Repository

```bash
git clone https://github.com/iamSubhasis/AEGIS.git
cd AEGIS
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activate on Linux or macOS:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Launch the Dashboard

```bash
python -m streamlit run app.py
```

Open the local application:

http://localhost:8501

### Launch the Command-Line Interface

```bash
python main.py
```

## Example Calculation

Investment growth under constant interest and inflation assumptions:

| Parameter | Value |
|---|---:|
| Initial Investment | 10,000 |
| Annual Interest Rate | 8% |
| Investment Duration | 5 years |
| Annual Inflation Rate | 5% |
| Compounding Frequency | Annual |

### Results

| Metric | Value |
|---|---:|
| Final Nominal Value | 14,693.28 |
| Investment Earnings | 4,693.28 |
| Inflation-Adjusted Value | 11,512.57 |
| Inflation Impact | 3,180.71 |
| Real Annual Return | 2.86% |

These results illustrate the difference between nominal investment growth and actual purchasing power.

## Testing and Quality Assurance

AEGIS uses automated unit tests to verify financial calculations, invalid inputs, numerical stability and boundary conditions.

```bash
python -m unittest discover -s tests -v
```

### V0.1.0 Test Results

| Metric | Result |
|---|---:|
| Total Tests | 40 |
| Passed | 40 |
| Failed | 0 |
| Success Rate | 100% |

Test coverage includes:

- Financial formula verification.
- Invalid input rejection.
- Zero and negative return scenarios.
- Fractional contribution periods.
- Numerical overflow handling.
- Small interest rate precision.
- Investment growth duration limits.
- Future and present value consistency.

The test success rate represents executed test cases, not source code coverage.

## Continuous Integration

GitHub Actions automatically validates the repository on pushes and pull requests targeting the main and develop branches.

The workflow performs:

1. Repository checkout.
2. Python environment configuration.
3. Dependency installation.
4. Python syntax validation.
5. Automated unit testing.

Development takes place locally on Windows, while continuous integration runs on Linux.

## Branching Strategy

| Branch | Purpose |
|---|---|
| main | Stable releases |
| develop | Active development |

Version tags identify significant project milestones.

## Development Roadmap

| Version | Milestone | Status |
|---|---|---|
| V0.1 | Financial Computation Engine | Implemented |
| V0.2 | Financial Data Explorer | Next |
| V0.3 | Portfolio Analysis | Planned |
| V0.4 | Financial Risk Engine | Planned |
| V0.5 | Economic Simulation Engine | Planned |
| V0.6 | Portfolio Optimization | Planned |
| V0.7 | Strategy Backtesting | Planned |
| V0.8 | Research Infrastructure | Planned |
| V0.9 | Financial Intelligence | Planned |
| V1.0 | Quantum Portfolio Optimization | Planned |
| V2.0 | Hybrid Quantum-Classical Research | Planned |

## Development Philosophy

**Learn → Implement → Test → Improve**

AEGIS follows a concept-driven engineering approach.

Every component is developed through an understanding of its financial principles, mathematical foundations and computational requirements.

The project prioritizes:

- Mathematical correctness.
- Modular architecture.
- Reproducibility.
- Explainability.
- Numerical reliability.
- Incremental development.

## Current Limitations

- Financial models assume constant interest and inflation rates.
- Taxes, transaction costs and market fluctuations are not modelled.
- Live financial market data is not yet integrated.
- Floating-point arithmetic introduces numerical limitations.
- Dashboard interaction testing is currently manual.
- Dependency security has not been independently audited.
- Portfolio risk analysis and optimization remain future capabilities.
- Practical quantum advantage remains an open research question.

## Project Status

AEGIS V0.1.0 establishes the initial financial computation foundation.

Future versions will progressively introduce market data analysis, portfolio evaluation, financial risk modelling, economic simulations and computational optimization.

See [CHANGELOG.md](CHANGELOG.md) for version history.

## Disclaimer

AEGIS is an educational and experimental financial research project.

Its calculations, simulations and analytical outputs are not intended to constitute financial advice or support real-money trading decisions.

---

**AEGIS — Financial Risk Intelligence & Optimization Platform**
