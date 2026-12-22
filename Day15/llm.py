import time

from openai import OpenAI
from config import *
from logger import logger

client = OpenAI(
    base_url=BASE_URL,
    api_key=API_KEY,
    timeout=TIMEOUT
)

def call_llm(message):

     for attempt in range(
            1, MAX_RETRIES+1):
           
        logger.info(f"LLM request attemps: {attempt}")
        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=message
            )

            return response.choices[0].message.content
        
        except Exception as e:
            logger.error(f"LLM request fails: {attempt}")
            logger.error(f"LLM error: {str(e)}")

            if attempt == MAX_RETRIES:
                logger.error(f"MAX attempts limit reached")
                raise RuntimeError (
                    "LLM request failed: "+ str(e)
                )

            wait_time = attempt * 2
            logger.info(f"Retrying is {wait_time} seconds")
            time.sleep(wait_time)