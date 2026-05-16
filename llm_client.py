import os

from openai import OpenAI

from dotenv import load_dotenv


load_dotenv()


class LLMClient:

    def __init__(self):

        self.client = OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )

    def generate(
        self,
        query: str,
        contexts: list[dict]
    ) -> str:

        formatted_context = ""

        for item in contexts:

            formatted_context += (
                f"Q: {item['payload']['question']}\n"
            )

            formatted_context += (
                f"A: {item['payload']['answer']}\n\n"
            )

        prompt = f"""
You are a helpful SQL migration assistant.

User Query:
{query}

Context:
{formatted_context}
"""

        response = self.client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content