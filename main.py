import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()
load_dotenv()
client_key = os.getenv("LLM_API_KEY")
client = genai.Client(api_key=client_key)
code_file = "project.py"

system_instructions = f'''
Your a Technical Documentation writer. You are speacilised to take the code from the input file in this same directory and generate a detailed 
markdown documentation for the code. The documentation should include the following sections:
Project Title:
Overview: A brief overview of the project and its purpose.
Why this project: Explanation of the problem the project aims to solve or the need it addresses.
Technologies Used: A list of programming languages, frameworks, libraries, and tools used in the project.
How it works: A detailed explanation of how the code works, including key functions, classes, and modules.
Installation Instructions: Step-by-step instructions on how to set up and run the project locally.
'''
model_id = "gemini-2.5-flash"



class generate_doc_request(BaseModel):
    file_name: str = Field(default="PROJECT_README")

def store_documentation(file,documentation):
    doc_file_name = f"{file}.md"
    try: 
        with open(doc_file_name, "w") as doc_file:
            doc_file.write(documentation)
        print(f"Documentation stored in {doc_file_name}")
    except Exception as e:
        raise(f"Error storing documentation: {e}")
def read_code_file(file):
    try:
        with open(file, "r") as code_file:
            return code_file.read()
    except Exception as e:
        raise(f"Error reading code file: {e}")

@app.post("/create-docs")
async def generate_documentation(request: generate_doc_request):
    file_name = request.file_name
    code = read_code_file(code_file)
    doc_prompt = f'''the code is in this file which is in the same directory:\n{code}\nGenerate the documentation for the above code. The generated document 
    should be in markdown format.'''
    try:
        response = client.models.generate_content(
        model=model_id,
        contents=doc_prompt,
        config=types.GenerateContentConfig(
            system_instruction=system_instructions,
            temperature=0.2,
        ))
        store_documentation(file_name,response.text)
        return {"status": "Documentation generated successfully", "documentation": response}
    
    except Exception as e:
        raise  HTTPException(status_code= 400, detail={"status": "error", "message": f"{e}"})