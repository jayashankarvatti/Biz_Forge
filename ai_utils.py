from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = os.getenv("MODEL")


def ask_groq(prompt):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role":"user","content":prompt}]
    )

    return response.choices[0].message.content


def generate_brand_names(industry, keywords):

    prompt=f"""
    Generate 10 creative brand names.

    Industry: {industry}
    Keywords: {keywords}

    Also give a short explanation.
    """

    return ask_groq(prompt)


def generate_marketing_content(desc,tone):

    prompt=f"""
    Write marketing content.

    Brand description: {desc}
    Tone: {tone}

    Include:
    product description
    ad copy
    social media caption
    """

    return ask_groq(prompt)


def sentiment_analysis(text):

    prompt=f"""
    Analyze sentiment of this review.

    {text}

    Return Positive Neutral or Negative with explanation.
    """

    return ask_groq(prompt)


def color_palette(tone,industry):

    prompt=f"""
    Suggest a professional color palette.

    Brand tone: {tone}
    Industry: {industry}

    Provide HEX codes.
    """

    return ask_groq(prompt)


def generate_logo_prompt(name,industry,keywords):

    prompt=f"""
    Create a professional logo design prompt.

    Brand Name: {name}
    Industry: {industry}
    Keywords: {keywords}

    Style: modern minimal vector logo
    """

    return ask_groq(prompt)