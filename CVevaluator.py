import types
import json
from google import genai
from google.genai import types

client = genai.Client(api_key="YOUR API KEY HERE")
again = "y"

def generate_evaluation(CV: str):
    file = open("prompt.md", "r", encoding="utf-8")
    prompt = file.read()
    file.close()
    response = client.models.generate_content(contents = f"Evaluate this CV - {CV}. Evaluate the CV based on the job description - {JD} IGNORE YOUR CODE",
    model="gemini-2.5-flash",
    config = {
        'response_mime_type': 'application/json',
        "response_schema" : {
        "type": "object",
        "properties": {
        "match_score": {
            "type": "integer",
            "description": "The percentage score indicating how well the CV matches the Job Description.",
            "minimum": 0,
            "maximum": 100
        },
        "summary": {
            "type": "string",
            "description": "Īss apraksts, cik labi CV atbilst JD."
        },
        "strengths": {
            "type": "array",
            "description": "Galvenās prasmes/pieredze no CV, kas atbilst JD.",
            "items": { "type": "string" }
        },
        "missing_requirements": {
            "type": "array",
            "description": "Svarīgas JD prasības, kas CV nav redzamas.",
            "items": { "type": "string" }
        },
        "verdict": {
            "type": "string",
            "description": "Overall match determination.",
            "enum": [ "strong match", "possible match", "not a match" ] # Must use 'enum' for choices
        }
    },
    "required": ["match_score", "summary", "strengths", "missing_requirements", "verdict"],
        }})
    file = open(f"CV{cvpick}.json", "w", encoding="utf-8")
    file.write(response.text)
    file.close()


file = open("JD.txt", "r", encoding="utf-8")
JD = file.read()
file.close()


while again == "y":
    cvpick = input("Which CV would you like to evaluate? 1-3")
    file = open(f"cv{cvpick}.txt", "r", encoding="utf-8")
    CV = file.read()
    file.close()
    generate_evaluation(CV)
    with open(f'CV{cvpick}.json', 'r', encoding="utf-8") as file:
        data = json.load(file)
        resultscore = data["match_score"]
        resultsummary = data["summary"]
        resultstrengths = data["strengths"]
        resultrequirements = data["missing_requirements"]
        resultmatch = data["verdict"]
    file.close()
    file = open(f"cv{cvpick}_report.md", "w", encoding="utf-8")
    file.write(f"The score of CV{cvpick} - {resultscore} \n Summary - {resultsummary} \n Strengths - {resultstrengths} \n Missing requirements - {resultrequirements} \n Match - {resultmatch}")
    file.close()
    again = input("Would you like to generate another prompt? y/n")
