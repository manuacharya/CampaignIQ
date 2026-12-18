# CampaignIQ

### AI-Powered Marketing Intelligence Platform

CampaignIQ is an end-to-end marketing intelligence platform
that combines conversational AI, business intelligence,
predictive analytics and explainable machine learning.

The platform enables marketing teams to explore campaign
performance, estimate customer conversion probabilities
and evaluate campaign scenarios through a unified interface.

Users can interact with the platform using natural language
or traditional analytical tools.

---

## Application Showcase

### AI Assistant

![AI Assistant](screenshots/01_ai_assistant.png)

### Conversational Marketing Intelligence

![AI Conversation](screenshots/02_ai_conversation.png)

### Marketing Overview

![Overview](screenshots/03_overview.png)

### Campaign Analytics

![Campaign Analytics](screenshots/04_campaign_analytics.png)

### Customer Conversion Prediction

![Customer Prediction](screenshots/05_customer_prediction.png)

### Campaign Simulator

![Campaign Simulator](screenshots/06_campaign_simulator.png)

### Model Intelligence

![Model Intelligence](screenshots/07_model_intelligence.png)

### Batch Prediction

![Batch Prediction](screenshots/08_batch_prediction.png)

---

## Features

| Module | Description |
|---|---|
| AI Assistant | Explore marketing data and request predictions using natural language. |
| Overview | Monitor key marketing performance indicators. |
| Campaign Analytics | Explore customer behaviour and campaign performance. |
| Customer Prediction | Estimate an individual customer's conversion probability. |
| Campaign Simulator | Explore hypothetical changes in campaign parameters. |
| Model Intelligence | Understand predictions and evaluate model performance. |
| Batch Prediction | Generate predictions for multiple customers using CSV uploads. |
| Reports | Access existing business intelligence reports and Power BI assets. |

---

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI, Uvicorn |
| Machine Learning | Scikit-learn, Gradient Boosting |
| Generative AI | Google Gemini |
| Agent Framework | LangChain |
| Explainable AI | SHAP |
| Data Processing | Pandas, NumPy |
| Data Visualization | Plotly |
| Business Intelligence | Microsoft Power BI |
| Containerization | Docker, Docker Compose |
| Version Control | Git, GitHub |
| Programming Language | Python 3.12 |

---

## System Architecture

```mermaid
flowchart TD
    U[User] --> F[Streamlit Interface]
    F --> A[AI Assistant]
    F --> D[Marketing Analytics]
    F --> P[Prediction Modules]

    A --> API[FastAPI Backend]
    P --> API

    API --> L[Gemini and LangChain Agent]
    L --> T[Analytics and Prediction Tools]

    T --> M[Machine Learning Pipeline]
    T --> DS[Marketing Dataset]

    API --> M
    API --> X[SHAP Explanation Engine]

    D --> DS
    X --> M
```

Both the frontend and backend can be packaged and
executed together using Docker.

---

## Dataset

The project uses a digital marketing campaign dataset
containing 8,000 customer records.

| Metric | Value |
|---|---:|
| Total customer records | 8,000 |
| Converted customers | 7,012 |
| Non-converted customers | 988 |
| Observed conversion proportion | 87.65% |
| Model input features | 16 |

The dataset contains demographic, marketing,
engagement and historical purchasing information.

### Feature Categories

- Customer demographics
- Campaign channel and campaign type
- Advertising expenditure
- Click-through rate
- Website engagement
- Email engagement
- Social media engagement
- Historical purchases
- Customer loyalty

---

## Machine Learning

The original machine learning project evaluated several
classification algorithms:

- Logistic Regression
- Decision Tree
- Random Forest
- K-Nearest Neighbors
- Gradient Boosting

Gradient Boosting was selected for the original
conversion prediction pipeline.

The application uses a serialized Scikit-learn pipeline
containing preprocessing and classification components.

---

## Model Performance

### Original Capstone Model

| Metric | Result |
|---|---:|
| Accuracy | Approximately 91% |
| F1 Score | 95.08% |
| Average Precision | Approximately 0.951 |

### Extended Model Evaluation

An additional evaluation compared the original feature
set with a reduced feature set that excludes the
ConversionRate variable.

| Model configuration | Accuracy | Balanced Accuracy | F1 Score |
|---|---:|---:|---:|
| Majority baseline | 87.62% | 50.00% | 93.40% |
| Full features - default threshold | 91.88% | 68.47% | 95.55% |
| Full features - tuned threshold | 92.38% | 83.94% | 95.63% |
| Reduced features - default threshold | 90.88% | 65.52% | 95.01% |
| Reduced features - tuned threshold | 83.88% | 81.26% | 90.21% |

The extended evaluation used separate training,
validation and testing partitions.

Threshold selection was performed using the validation
partition, followed by evaluation on the test partition.

Balanced accuracy was included because of the
imbalanced target distribution.

These experimental results are separate from the
original model currently used by the application.

---

## Conversational AI

CampaignIQ provides a Gemini-powered marketing assistant
supported by LangChain tools.

The assistant can:

- Summarize marketing performance.
- Compare campaign channels and campaign types.
- Retrieve customer conversion predictions.
- Request missing customer information.
- Estimate conversion for new customer scenarios.
- Simulate hypothetical campaign changes.

Example questions:

> Which marketing channel has the highest observed
> conversion proportion?

> Compare the performance of email and social media
> campaigns.

> Predict whether customer 8000 is likely to convert.

> What happens to the predicted conversion probability
> if advertising spend increases for customer 8000?

The assistant uses application tools to retrieve data
and generate predictions rather than relying exclusively
on language model knowledge.

---

## Explainable AI

CampaignIQ uses SHAP to help users understand
individual model predictions.

The Model Intelligence module provides insights
into feature-level contributions and model evaluation.

This improves transparency by explaining which
customer attributes influence the model's output.

Feature contributions describe model behaviour and
should not be interpreted as causal relationships.

---

## Campaign Simulation

The Campaign Simulator enables users to modify selected
campaign parameters and compare the resulting predicted
conversion probability against a baseline scenario.

Possible adjustments include:

- Advertising expenditure
- Click-through rate
- Time spent on the website

Simulation results represent hypothetical
model-based estimates, not guaranteed improvements
in real-world marketing performance.

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API information |
| GET | /health | Backend health check |
| POST | /predict | Individual conversion prediction |
| POST | /predict-batch | Batch conversion predictions |
| POST | /chat | Conversational AI assistant |
| GET | /explain/{customer_id} | Customer prediction explanation |

Interactive API documentation is available at:

http://localhost:8000/docs

---

## Project Structure

```text
CampaignIQ/
├── ai/                 # AI assistant and agent tools
├── backend/            # FastAPI and prediction services
├── data/               # Marketing dataset
├── frontend/           # Streamlit application
├── models/             # Serialized ML models
├── notebooks/          # Original ML experimentation
├── reports/            # Evaluation and Power BI reports
├── tests/              # Application tests
├── training/           # Model evaluation scripts
├── .streamlit/         # Interface configuration
├── .env.example        # Environment variable template
├── .gitignore
├── .dockerignore
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── start.sh
└── README.md
```

---

## Installation

### Prerequisites

- Python 3.12
- Git
- Google Gemini API key
- Docker and Docker Compose (optional)

### Required Project Assets

The following assets must be available locally:

```text
data/digital_marketing_campaign_dataset.csv
models/final_model.pkl
reports/capstone_project_manu.pbix
reports/model_evaluation.csv
```

The repository excludes certain datasets, serialized
models and reports pending redistribution permission.

The Power BI file is required for the downloadable
original report.

Only load serialized model files from trusted sources.

### Local Setup

Clone the repository and enter the project directory.

Create a Python virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create the environment configuration:

```bash
cp .env.example .env
```

Enter a valid Google API key in the `.env` file
and configure an available Gemini model.

Do not commit API keys to version control.

### Start the Application

```bash
chmod +x start.sh
./start.sh
```

Application:

http://localhost:8501

Backend:

http://localhost:8000

---

## Docker Deployment

With Docker and Docker Compose installed, and the
required project assets and environment configuration
available, run:

```bash
docker compose build
docker compose up
```

Open the application:

http://localhost:8501

Check the backend health:

```bash
curl http://localhost:8000/health
```

Stop and remove the application container:

```bash
docker compose down
```

Docker packages the required Python dependencies,
frontend and backend into a reproducible local
application environment.

---

## Testing

Automated tests cover backend endpoints, input
validation, batch prediction and conversational tools.

Run the release tests:

```bash
PYTHONPATH=. python tests/test_release.py
```

Run the conversational tool tests:

```bash
PYTHONPATH=. python tests/test_conversational_tools.py
```

The application has also been manually tested
inside its Docker environment.

---

## Limitations

- The dataset has a highly imbalanced target distribution.
- The ConversionRate feature has an unverified definition
  and may introduce information leakage.
- Model evaluation uses partitions of an existing
  dataset rather than independently collected
  real-world validation data.
- Predicted probabilities are model estimates and
  should not be treated as guarantees.
- Campaign simulations do not establish causation.
- AI assistant functionality requires a valid API key
  and internet connectivity.
- The application is a portfolio prototype rather
  than a production-hardened marketing system.

---

## Project Evolution

CampaignIQ originated as a Data Science and AI
capstone project focused on digital marketing
campaign conversion prediction.

The original project included machine learning
experimentation and a Power BI dashboard.

It was subsequently expanded into an integrated
application incorporating:

- REST API development
- Interactive frontend development
- LLM-powered conversational assistance
- Agent tool integration
- Explainable artificial intelligence
- Batch prediction
- Campaign simulation
- Automated testing
- Docker containerization

---

## Author

**Manu V**

Bachelor of Engineering - Computer Science and Engineering

Master of Business Administration

Interests: Data Analytics, Business Intelligence,
Machine Learning and Generative AI.

---

**Version:** 1.0.0

**Project Status:** Functional portfolio application