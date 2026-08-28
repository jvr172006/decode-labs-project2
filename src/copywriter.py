import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError(
        "OPENAI_API_KEY not found. Please add it to your .env file."
    )

client = OpenAI(api_key=api_key)


def generate_copy(
    product_name,
    platform,
    tone,
    description,
    temperature=0.7,
    top_p=0.9
):
    prompt = f"""
You are a professional marketing copywriter.

Create marketing content for the following product.

Product Name:
{product_name}

Platform:
{platform}

Tone:
{tone}

Product Description:
{description}

Instructions:
- Write content specifically for {platform}.
- Maintain a {tone} tone.
- Make the content engaging and professional.
- Highlight the important benefits of the product.
- Do not invent technical specifications.
- Use an appropriate length for the selected platform.
- Return only the final marketing copy.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are an expert marketing copywriter."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=temperature,
        top_p=top_p
    )

    return response.choices[0].message.content