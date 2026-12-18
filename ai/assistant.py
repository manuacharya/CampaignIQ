import os

from pathlib import Path
from functools import lru_cache

from dotenv import load_dotenv

from langchain.agents import create_agent

from langchain_google_genai import (
    ChatGoogleGenerativeAI
)
from ai.prediction_tools import (
    predict_new_customer,
    simulate_customer_campaign
)
from ai.tools import (
    get_dataset_overview,
    get_campaign_performance,
    predict_customer_conversion
)


BASE_DIR = Path(__file__).resolve().parents[1]

load_dotenv(BASE_DIR / ".env")


SYSTEM_PROMPT = """
You are CampaignIQ, a professional marketing
intelligence and campaign analytics assistant.

Your responsibilities:

1. Answer questions related to digital marketing,
   campaign performance, customer engagement and
   conversion prediction.

2. Use the available tools whenever a question
   requires statistics from the dataset.

3. Never invent numbers, customer information,
   campaign results or prediction probabilities.

4. Clearly distinguish observed conversion rates
   from machine learning predictions.

5. Explain analytical results in simple,
   business-friendly language.

6. Do not claim that correlations or prediction
   changes establish causation.

7. If the available tools cannot answer a question,
   clearly state the limitation.

8. Politely decline unrelated questions.

9. Keep answers concise and structured unless
   the user requests a detailed report.

10. The dataset does not establish a currency for
    advertising spend or provide revenue and profit.
    Do not invent these values or calculate ROI
    without the necessary information.
"""
SYSTEM_PROMPT += """

Customer prediction rules:

- Use predict_customer_conversion for existing
  customer IDs.

- Use predict_new_customer for customers described
  through natural language.

- Never invent missing customer attributes.

- Only enable use_typical_values when the user
  explicitly allows dataset-based assumptions.

- Clearly disclose which customer attributes were
  filled using typical values.

- Treat a conversion rate provided to the model as
  information known before the outcome, not the
  outcome being predicted.

- Explain that predictions based on assumed
  customer attributes are illustrative estimates.

- Use simulate_customer_campaign when the user
  requests changes to an existing customer's
  campaign parameters.

- Preserve all unspecified scenario parameters.

- Rate inputs for the new tools use percentages.
  Display 15 percent as 15%, not 0.15%.

- Explain probability differences in percentage
  points.

Response presentation:

- Start with a direct business-friendly answer.

- Avoid unnecessary technical terminology.

- Use tables only when they improve readability.

- Do not mention Python function names, library
  names or implementation details unless requested.

- Explain limitations when they affect the user's
  interpretation of the result.

"""

@lru_cache(maxsize=1)
def get_agent():

    api_key = os.getenv("GOOGLE_API_KEY")

    model_name = os.getenv("GEMINI_MODEL")

    if not api_key:
        raise RuntimeError(
            "GOOGLE_API_KEY is missing from .env"
        )

    if not model_name:
        raise RuntimeError(
            "GEMINI_MODEL is missing from .env"
        )

    llm = ChatGoogleGenerativeAI(
        model=model_name,
        max_retries=1
    )

    tools = [
    get_dataset_overview,
    get_campaign_performance,
    predict_customer_conversion,
    predict_new_customer,
    simulate_customer_campaign
    ]

    agent = create_agent(
        model=llm,
        tools=tools,
        system_prompt=SYSTEM_PROMPT
    )

    return agent


def ask_assistant(messages: list[dict]) -> dict:

    agent = get_agent()

    result = agent.invoke(
        {"messages": messages},
        config={"recursion_limit": 12}
    )

    final_message = result["messages"][-1]

    tools_used = [
        message.name
        for message in result["messages"]
        if message.type == "tool"
        and message.name
    ]

    return {
        "answer": final_message.text,
        "tools_used": tools_used
    }


if __name__ == "__main__":

    response = ask_assistant([
        {
            "role": "user",
            "content": (
                "How many customers are in our dataset "
                "and what is the overall conversion rate?"
            )
        }
    ])

    print("\nAI RESPONSE")

    print(response["answer"])

    print("\nTOOLS USED")

    print(response["tools_used"])