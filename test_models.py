from google.generativeai import list_models

import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY")

models = list_models()

for m in models:
    print(m.name)