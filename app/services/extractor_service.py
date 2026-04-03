import os
from groq import Groq
import json

from config import MODEL_NAME

from pipeline.formatter import aggregate_results
from pipeline.formatter import safe_json_loads

client = Groq(
    api_key=os.environ.get("GROQ_API_KEY"),
)


SYSTEM_PROMPT = """
You are a financial data extractor.

Extract the following fields:
- nama_perusahaan
- tahun
- asset
- pendapatan
- laba_bersih
- currency

Choose the latest year from the data if multiple data are found.
Return ONLY valid JSON.
If a value is not found, return null.
"""


def call_groq(messages):
    completion = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        temperature=0,  # untuk konsistensi
        max_completion_tokens=100,
        stream=False  # tidak butuh streaming
    )

    return completion.choices[0].message.content

def extract_from_pages(pages):

    results = []

    for i, page in enumerate(pages):

        print(f"Processing page {i+1}")

        user_prompt = f"""
Here is part of a financial report:

{page['text'][:4000]}

Extract the data.
"""

        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt}
        ]

        response = call_groq(messages)

        data = safe_json_loads(response)

        if data:
            results.append(data)
        else:
            print("JSON ERROR:", response)

        print("Response:", response)  # debugging


    return results



def extract_pipeline(pages):

    raw_results = extract_from_pages(pages)

    final = aggregate_results(raw_results)

    return final