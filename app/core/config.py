import logging
import sys

# Configure logging to show up in Docker/OpenShift logs
logging.basicConfig(
    stream=sys.stdout,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)

PROJECT_NAME = "LLM Inference Service"
VERSION = "1.0.0"
MODEL_NAME = "gpt2"