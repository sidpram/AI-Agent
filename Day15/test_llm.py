from llm import call_llm
from logger import logger

message = [{
    "role": "user",
    "content" :( 
        "Explain in two sentence"
         "what an AI agent is?"
        )
    }]

try:
    logger.info("Called llm with message.")
    result = call_llm(message)
    print("Result: ", result)
except RuntimeError as e:
    logger.error(f"Agent error: {e}")
