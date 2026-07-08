from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import yaml
import os

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

config = {
    "port": 8000,
    "workers": 1,
    "debug": False,
    "log_level": "info",
    "api_key": "default-secret-000",
}

# YAML
with open("config.development.yaml") as f:
    config.update(yaml.safe_load(f))

# .env
if os.getenv("NUM_WORKERS"):
    config["workers"] = int(os.getenv("NUM_WORKERS"))

if os.getenv("APP_DEBUG"):
    config["debug"] = os.getenv("APP_DEBUG").lower() in ["true","1","yes","on"]

if os.getenv("APP_LOG_LEVEL"):
    config["log_level"] = os.getenv("APP_LOG_LEVEL")

if os.getenv("APP_API_KEY"):
    config["api_key"] = os.getenv("APP_API_KEY")

# OS Environment
if os.getenv("APP_WORKERS"):
    config["workers"] = int(os.getenv("APP_WORKERS"))

if os.getenv("APP_LOG_LEVEL"):
    config["log_level"] = os.getenv("APP_LOG_LEVEL")


def convert(k,v):
    if k in ["port","workers"]:
        return int(v)
    if k=="debug":
        return str(v).lower() in ["true","1","yes","on"]
    return str(v)


@app.get("/effective-config")
def effective_config(set: list[str] = Query(default=[])):

    result = config.copy()

    for item in set:
        if "=" in item:
            k,v = item.split("=",1)
            result[k]=convert(k,v)

    result["api_key"]="****"

    return result