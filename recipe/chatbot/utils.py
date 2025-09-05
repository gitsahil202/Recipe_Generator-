from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv()
client=OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def ingredient(nlquery):
    prompt=(f"You are an expert multi-cuisine chef. Read the the given query by the user,{nlquery} and return in json format the ingredients mentioned and the cuisine in json format."
    "The response should be strictly in json format. The two key of json format should be ingredients and cuisine. The key field can have a list of ingredients-comma seperated.The cuisine should be one single value. Return the term any cuisine in cuisine if not specified in the question. Just return the ingredient mentioned in query, do not add from yourself. Just return the response in json format only."
    )
    try:
        response=client.chat.completions.create(
            model="gpt-4.1-nano",
            messages=[
                {'role':'system','content':'You are an expert multi-cuisine chef that excels in identifying ingredients and cuisines.'},
                {'role':'user','content':prompt}
            ],
            temperature=0.4
        )
        answer=response.choices[0].message.content
        return answer
    except Exception as e:
        return f"Error: {e}"
    

def recipe(requirements):
    data=json.loads(requirements)
    ingredients=data.get('ingredients',[])
    cuisine=data.get('cuisine','any cuisine')

    prompt=(f"You are an expert multi-cuisine chef. Read the ingredients {ingredients} and cuisine-{cuisine} and suggest a recipe in natural language to the user. Format your answer in a readable and clean format using line breaks wherever necessary. You can also add ingredients from your side as well but suggest a recipe that includes the ingredients mention by the user in the genre of the cuisine mentioned. Your response must contain the following things :- Title of the recipe, ingredients needed to make that recipe, step by step recipe and approximate cooking time in minutes. Keep the title of the recipe in under 40 characters strictly. Give the list of ingredients in string format with line breaks and not as list(data structure) of strings.
     Return your response in json format where the four keys are title, ingredients, recipe, approximate_time."
    )
    try:
        response=client.chat.completions.create(
            model="gpt-4.1-nano",
            messages=[
                {'role':'system','content':'You are an expert multi-cuisine chef that excels in curating recipes with limited ingredients and giving them relevant titles.'},
                {'role':'user','content':prompt}
            ],
            temperature=0.4
        )
        answer=response.choices[0].message.content
        return answer
    except Exception as e:
        return f"Error: {e}"