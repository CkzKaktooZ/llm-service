from functools import lru_cache
from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM
import logging
from app.core.config import MODEL_NAME

logger = logging.getLogger(__name__)

class LLMEngine:
    def __init__(self, model_name: str):
        logger.info(f"Loading model: {model_name}...")
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name)
        # Using a pipeline simplifies the generation logic
        self.generator = pipeline("text-generation", model=self.model, tokenizer=self.tokenizer)
        logger.info("Model loaded successfully.")

    def generate(self, prompt: str, max_new_tokens: int) -> str:
        # pad_token_id ensures the model stops cleanly
        output = self.generator(
            prompt, 
            max_new_tokens=max_new_tokens, 
            num_return_sequences=1,
            pad_token_id=self.tokenizer.eos_token_id
        )
        return output[0]['generated_text']

    def encode(self, text: str) -> list[int]:
        return self.tokenizer.encode(text)

    def decode(self, tokens: list[int]) -> str:
        return self.tokenizer.decode(tokens)

# Singleton pattern using lru_cache
@lru_cache()
def get_llm_engine():
    return LLMEngine(MODEL_NAME)