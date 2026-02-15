# LLM Inference Service (GPT-2)

A production-ready FastAPI service that provides an interface for text generation and tokenization using the GPT-2 model. This service is designed to be containerized and deployed on OpenShift/Kubernetes.

## 🚀 Features

* **Text Generation**: Generate human-like text based on a prompt.
* **Tokenization**: Utilities to `encode` text into tokens and `decode` tokens back to text.
* **Production Optimized**: 
    * Uses **PyTorch CPU** specifically to keep container images lightweight.
    * Implements **Singleton pattern** for model loading to prevent memory leaks.
    * **Lifespan handlers** to ensure the model is pre-loaded before the first request.
* **Validation**: Strict input validation using Pydantic V2.
* **Testing**: Comprehensive test suite with mocked LLM engine for fast CI/CD execution.

---

## 🛠 Project Structure

```text
├── app/
│   ├── api/            # Route definitions (v1)
│   ├── core/           # Global configuration and logging
│   ├── models/         # Pydantic schemas (Request/Response)
│   ├── services/       # Business logic (Hugging Face Transformers)
│   └── main.py         # App entry point & lifespan management
├── deploy/             # OpenShift/Kubernetes manifests 
├── tests/              # Pytest suite
├── Dockerfile          # Multi-stage build for OpenShift
└── pyproject.toml      # Poetry dependency management
```
---

## 💻 Local Development
**Prerequisites**
* Python 3.9+
* Poetry

**Installation**
  
  1. Install dependencies:
  ```bash
  poetry install
  ``` 
  2. Run commands via Poetry:
```
# To run tests
poetry run pytest

# To start the server
poetry run uvicorn app.main:app --reload
```
The API will be available at http://localhost:8000.
Explore the interactive docs at http://localhost:8000/docs.

---
## 🧪 Testing

The project uses pytest with a Mocked LLM Engine. This allows you to verify API logic without needing a GPU or downloading the model.
```
poetry run pytest -v
```
---
## 🐳 Containerization & Deployment
**Docker Build**

The Dockerfile uses a multi-stage build to ensure the final image is as small as possible and contains the pre-downloaded model.
```
docker build -t llm-service:latest .
```
**Run Container**
```
docker run --name poalim-llm-app -p 8080:8080 llm-service:latest
```
**OpenShift Deployment Notes**
* The service listens on port 8080 (standard for non-root containers).
* It includes a `/health` endpoint for Liveness and Readiness probes.
* The model cache is stored in `/app/model_cache`.

---

## ⚙️ Design Decisions & Future Readiness

* **CI/CD Integration**: The project is architected for easy integration into CI/CD pipelines (e.g., GitHub Actions, GitLab CI). The testing suite uses mocking to ensure pipelines remain fast and don't require heavy GPU resources for verification.
* **Separation of Concerns**: The directory structure follows a "Clean Architecture" pattern, separating the API layer from the ML service logic to allow for independent scaling and testing.
* **OpenShift Ready**: Includes Liveness and Readiness probe configurations (located in the `deploy/` directory manifests) to support zero-downtime deployments and automated self-healing in Kubernetes environments.