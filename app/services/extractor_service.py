import os
from groq import Groq

from config import MODEL_NAME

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

Return ONLY valid JSON.
If a value is not found, return null.
"""


def call_groq(messages):
    completion = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        temperature=0,  # penting untuk konsistensi
        max_completion_tokens=100,
        stream=False  # kita tidak butuh streaming
    )

    return completion.choices[0].message.content

def extract_from_pages(pages):

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    for i, page in enumerate(pages):

        print(f"Processing page {i+1}")

        user_prompt = f"""
Here is part of a financial report:

{page['text'][:4000]}

Extract the data.
"""

        messages.append({"role": "user", "content": user_prompt})

        response = call_groq(messages)

        print("Response:", response)  # debugging

        messages.append({"role": "assistant", "content": response})

    return messages[-1]["content"]