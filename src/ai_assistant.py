
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


def generate_insights(df):

    client = OpenAI()

    # Step 1: Prompt Engineering

    prompt = f"""
    You are an AI Courier Assistant.

    Analyze the following courier data:

    {df.to_string(index=False)}

    Generate insights in bullet-point format:

    - Recommended Courier
    - Predicted Delivery Time
    - Shipping Cost
    - Cost and Delivery Analysis
    - Shipping Advice
    - Prediction Limitations

    Rules:
    - Use bold headings for each point.
    - Keep each point within 1 or 2 sentences.
    - Use simple and professional English.
    - Display shipping costs in Indian Rupees.
    - Use only the provided data.
    - Avoid long paragraphs and repeated information.
    - Mention if only one courier has a supported prediction.
    - Do not claim delivery estimates are guaranteed.
    """

    # Step 2: Send prompt to OpenAI

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    # Step 3: Return generated text

    return response.output_text
