import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def get_ai_response(user_message):

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[

            {
                "role": "system",
                "content": (
                    "You are a helpful AI Voice Assistant. "
                    "Give short and clear answers in 3 to 5 lines."
                )
            },

            {
                "role": "user",
                "content": user_message
            }

        ],

        temperature=0.7,
        max_tokens=250

    )

    return response.choices[0].message.content.strip()