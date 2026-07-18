import os
import re
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_pandas_code(question, df):

    columns = list(df.columns)

    prompt = f"""
You are an expert Python Pandas programmer.

The dataframe name is df.

Columns:

{columns}

User Question:

{question}

Rules:

1. Return ONLY executable pandas code.

2. Do NOT include ```.

3. The last line MUST assign the answer to a variable named result.

Example:

result = df["Sales"].sum()

Another example:

result = df.groupby("Region")["Sales"].sum()

Only return Python code.
"""

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],

        temperature=0

    )

    code = response.choices[0].message.content

    code = re.sub(r"```python", "", code)
    code = re.sub(r"```", "", code)

    return code.strip()