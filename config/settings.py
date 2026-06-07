import os
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv(dotenv_path=r"D:\Langchain\.env")


HF_TOKEN = os.getenv("HUGGINGFACEHUB_API_TOKEN")



EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL = "meta-llama/Llama-3.1-8B-Instruct"

CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

TOP_K = 4
