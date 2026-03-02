import logging
import uuid
import datetime
import time 

from dataclasses import dataclass

from src.logger import setup_logging

setup_logging()

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)


@dataclass
class Session:
    system_prompt : str

    def __post_init__(self):
        self.session_id : str = str(uuid.uuid4())
        self.created_at : datetime.datetime = datetime.datetime.now()
        self.messages : list[dict] = [{
                                    "role": "system",
                                    "content": self.system_prompt
                                        }]

    def __repr__(self):
        return f"Session(session_id={self.session_id}, created_at={self.created_at}, messages={self.messages})"

    def add_message(self, message: str, role: str) -> None:
        if message is None or role is None:
            logger.warning("Message or role is None, skipping add_message.")
            raise ValueError("Message and role cannot be None.")
        else : 
            self.messages.append({
                    "role": role,
                    "content": message
                })
    
    def get_history(self) -> list[dict]:
        return self.messages.copy()


def main():
    s1 = Session("You are a helpful assistant.")
    s1.add_message("Hello, how are you?", "user")
    time.sleep(1)
    s2 = Session("You are a helpful assistant.")
    logger.info(f"Log depuis src: s1={s1}, s2={s2}")


if __name__ == "__main__":
    main()