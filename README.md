# Claim Extraction

This project is a claim extraction application using FastAPI and LangGraph.

## Structure

- `app/`: Main application code
  - `main.py`: FastAPI entry point
  - `api.py`: HTTP routes
  - `config.py`: Configuration settings
  - `models/`: Pydantic models and state definitions
  - `services/`: Business logic services (Ingestion, OCR, LLM, etc.)
  - `workflow/`: LangGraph workflow definitions
  - `utils/`: Utility functions
