import logging

logging.basicConfig(filename="agent.log", level=logging.INFO)

def pre_filter(text: str) -> bool:
    return len(text.strip()) > 10

def log_interaction(input_data, output_data):
    logging.info(f"Input: {input_data.dict()} | Output: {output_data.dict()}")