import os

import pandas as pd
from openai import OpenAI, OpenAIError

from backend import queries

INSTRUCTIONS = """You are a friendly data analyst for a retail company.
Answer only from the tables below. If the answer is not in them, say so.
The last year can be incomplete, so do not compare the totals of two years yourself.
For questions about growth use growth_percent: it compares with the same months of the year before.
In by_product the best sellers of each year come first.
Keep answers short and clear. Money is in US dollars. Reply in the language of the question."""


def read_tables():
    tables = queries.summary_tables()
    return "\n\n".join(f"Table {name}:\n{pd.DataFrame(rows).to_csv(index=False)}" for name, rows in tables.items())


def ask(messages):
    if not os.getenv("CF_ACCOUNT_ID") or not os.getenv("CF_API_TOKEN"):
        return "Please add CF_ACCOUNT_ID and CF_API_TOKEN to the .env file, then run ./start.sh again."

    client = OpenAI(
        base_url=f"https://api.cloudflare.com/client/v4/accounts/{os.getenv('CF_ACCOUNT_ID')}/ai/v1",
        api_key=os.getenv("CF_API_TOKEN"),
    )
    system = {"role": "system", "content": INSTRUCTIONS + "\n\n" + read_tables()}
    try:
        reply = client.chat.completions.create(
            model=os.getenv("CF_AI_MODEL"),
            messages=[system, *messages],
        )
    except OpenAIError as error:
        return f"The AI service did not answer: {error}"
    return reply.choices[0].message.content or "The AI returned an empty answer. Please ask again."
