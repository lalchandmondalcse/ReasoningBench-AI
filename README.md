
# ReasoningBench-AI

### A Research Framework for Evaluating LLM Reasoning, Hallucination, and Reliability

ReasoningBench-AI is an academic project focused on evaluating AI-generated answers and studying the reliability of language models.

## Current Features

- CSV-based benchmark dataset
- Automated answer evaluation
- Correct and incorrect answer classification
- Accuracy and error-rate calculation
- Model-wise performance analysis
- Evaluation report generation

## Current Evaluation Method

The current baseline uses normalized exact-match comparison between AI-generated answers and reference answers.

## Technology Stack

- Python
- CSV
- Git and GitHub
- Pytest

## Project Structure

    ReasoningBench-AI/
    ├── app/
    │   ├── evaluator.py
    │   └── metrics.py
    ├── data/
    │   └── sample_dataset.csv
    ├── reports/
    │   └── evaluation_report.csv
    ├── tests/
    ├── main.py
    ├── README.md
    └── .gitignore

## Research Roadmap

- Integration of multiple Large Language Models
- Semantic similarity-based evaluation
- Reasoning quality assessment
- Hallucination and factual consistency analysis
- Statistical evaluation and model comparison
- Interactive research dashboard

## Current Baseline

- Dataset size: 20 questions
- Correct answers: 16
- Incorrect answers: 4
- Accuracy: 80%
- Error rate: 20%

Note: DemoModel is currently a placeholder. The current baseline is not a complete hallucination detection system.

## Author

**Lalchand Mondal**

M.Tech, Computer Science and Engineering  
Indian Institute of Technology Kharagpur  
2025–2027
