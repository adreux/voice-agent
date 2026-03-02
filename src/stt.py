import logging
import asyncio

from dataclasses import dataclass
from pathlib import Path

from src.logger import setup_logging

setup_logging()

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


@dataclass
class STT:
    model: str = "whisper-1"
    timeout: int = 3

    async def _mock_api_call(self) -> str:
        await asyncio.sleep(1)
        return "got a problem with my sink which is leaking and I need to fix it"

    async def transcribe(self, audio_path: str) -> str:
        if not Path(audio_path).exists():
            logging.error(f"Audio file not found: {audio_path}")
            raise FileNotFoundError(f"Audio file not found: {audio_path}")
        else: 
            logger.info(f"Transcribing audio file: {audio_path} with model: {self.model}")
            try:
                transcription = await asyncio.wait_for(self._mock_api_call(), timeout=self.timeout)
            except asyncio.TimeoutError:
                logger.warning(f"Transcription timed out for audio file: {audio_path}")
                raise
            return transcription

async def main():
    stt = STT()
    
    results = await asyncio.gather(
        stt.transcribe("data/call_a.mp3"),
        stt.transcribe("data/call_b.mp3"),
        stt.transcribe("data/call_c.mp3"),
    )
    
    for r in results:
        logger.info(r)


if __name__ == "__main__":
    asyncio.run(main())
