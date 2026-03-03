import logging
import dotenv
import os
import asyncio

from dataclasses import dataclass
from mistralai import MistralAI
from src.logger import setup_logging

setup_logging()

dotenv.load_dotenv()

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

@dataclass
class LLMProvider:
    model: str = "mistral-medium-latest"
    timeout: int = 3
    max_tokens: int = 150

    def __post_init__(self):
        logger.info(f"Initializing LLMProvider with model: {self.model}")
        self.api_key = os.environ.get("mistral_api_key")
        if not self.api_key:
            logger.error("Mistral API key not found in environment variables.")
            raise ValueError("Mistral API key is required.")
        try:
            self.client = MistralAI(api_key=self.api_key)
        except Exception as e:
            logger.error(f"Failed to initialize MistralAI client: {e}")
            raise

    async def generate(self, prompt: str) -> str:
        logger.info(f"Generating response for prompt: {prompt}")
        try:
            response = await asyncio.wait_for(self.client.generate(prompt, self.model, max_tokens=self.max_tokens), timeout=self.timeout)
            return response
        except asyncio.TimeoutError:
            logger.warning(f"Generation timed out for prompt: {prompt}")
            raise


def main():
    logger.info("Log depuis src")


if __name__ == "__main__":
    main()