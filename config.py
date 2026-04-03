import os
import openai

# Config
LLM_BASE_URL: str = "http://localhost:8000/v1"
LLM_KEY: str = "fake-key"
LLM_MODEL: str = "Qwen3-Next-80B-A3B-Instruct-AWQ-4bit"
LLM_MODEL: str = "Qwen3-30B-A3B-Instruct-2507-AWQ-4bit"
LLM_MODEL: str = "Qwen3-Coder-30B-A3B-Instruct"
LLM_MODEL: str = "gpt-oss-120b"
SPLIT_BATCH_SIZE: int = 3
SPLIT_MAX_RETRIES: int = 5
RULES_BATCH_SIZE: int = 1
RULES_MAX_RETRIES: int = 5
FILE_NAME: str = "Full_SEPTA" # "M9A Spec Extract 1"# "Full_AMTRAK_2" # Full_AMTRAK_2  Full_PRIIA_SL  Full_VIA_RAIL_2
TEST_MODIFIER: str = "_test_DS_cache"
MAX_WORKERS: int = 500
MAX_LINES: int = 50  # Set to None for no limit
INPUT_PATH: str = "./data/input/"
OUTPUT_PATH: str = "./data/output/"

# Initialize OpenAI client
client = openai.OpenAI(
    base_url=LLM_BASE_URL,
    api_key=LLM_KEY,
    max_retries=2,
)
