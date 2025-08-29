# BFHL REST API using FastAPI (Python)
# To run locally: uvicorn main:app --reload
# Replace the user details below with your own

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Any
import re

app = FastAPI()

# === USER DETAILS (EDIT THESE) ===
FULL_NAME = "param_singh"  # lowercase, underscores
DOB = "29082025"           # ddmmyyyy
EMAIL = "param@xyz.com"
ROLL_NUMBER = "ABCD123"
USER_ID = f"{FULL_NAME}_{DOB}"

# === REQUEST MODEL ===
class DataRequest(BaseModel):
    data: List[Any]

# === HELPERS ===
def is_number(s):
    try:
        int(s)
        return True
    except:
        return False

def is_alpha(s):
    return s.isalpha()

def is_special(s):
    return not s.isalnum()

@app.post("/bfhl")
async def bfhl_endpoint(req: DataRequest):
    try:
        data = req.data
        even_numbers = []
        odd_numbers = []
        alphabets = []
        special_characters = []
        sum_numbers = 0
        alpha_concat = []

        for item in data:
            item_str = str(item)
            if is_number(item_str):
                num = int(item_str)
                if num % 2 == 0:
                    even_numbers.append(item_str)
                else:
                    odd_numbers.append(item_str)
                sum_numbers += num
            elif is_alpha(item_str):
                alphabets.append(item_str.upper())
                alpha_concat.append(item_str)
            elif is_special(item_str):
                special_characters.append(item_str)

        # Concatenate all alpha chars in reverse, alternating caps
        concat_string = ''.join(alpha_concat)[::-1]
        alt_caps = ''
        for i, c in enumerate(concat_string):
            alt_caps += c.upper() if i % 2 == 0 else c.lower()

        response = {
            "is_success": True,
            "user_id": USER_ID,
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(sum_numbers),
            "concat_string": alt_caps
        }
        return JSONResponse(status_code=200, content=response)
    except Exception as e:
        return JSONResponse(status_code=200, content={
            "is_success": False,
            "user_id": USER_ID,
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "odd_numbers": [],
            "even_numbers": [],
            "alphabets": [],
            "special_characters": [],
            "sum": "0",
            "concat_string": "",
            "error": str(e)
        })
