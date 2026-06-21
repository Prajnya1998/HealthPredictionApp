import google.generativeai as genai

genai.configure(
    api_key="YOUR_API_KEY"
)

def get_health_remark(glucose, haemoglobin, cholesterol):

    prompt = f"""
    Patient Health Data

    Glucose: {glucose}
    Haemoglobin: {haemoglobin}
    Cholesterol: {cholesterol}

    Give a short health risk remark in one sentence.
    """

    response = genai.GenerativeModel(
        "gemini-2.5-flash"
    ).generate_content(prompt)

    return response.text
