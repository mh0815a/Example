import os 
import glob 
import requests 

API_URL = "https://ollama.com/api/chat"
HEADERS = {"Authorization": "Bearer " + os.environ["OLLAMA_API_KEY"]}

read_file_schema = {
    "type": "function",
    "function": {
        "name": "read_file",
        "description": "Use this when the user wants to read a file.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "the path of the file to read"},
            },
            "required": ["path"]
        }
    }
}

list_files_schema = {
    "type": "function",
    "function": {
        "name": "list_files",
        "description": "Use this when the user wants to list files in the current working directory.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "the path of the directory to list the files."}
            },
            "required": []
        }
    }
}

def agent(messages):
    tools = [
        read_file_schema, 
        list_files_schema
    ]

    payload = {
        "model": "gpt-oss:20b",
        "messages": messages,
        "stream": False,
        "tools": tools
    }

    response = requests.post(
        API_URL,
        headers=HEADERS,
        json=payload,
        timeout=300,
    )
    
    response.raise_for_status()
    data = response.json()
    message = data["message"]
    
    return message 

tool_called = True 
counter = 0
messages = [ 
    {
        "role": "user",
        "content": """
       
        Review the citations in the legal memo, located in the files.
        List the files in the file folder.
        Read the memo file. 
        Read the case files.
        Compare every case citation in the legal memo againts the actual law in the case files.
        
        Check if:
        1. The case citations are accurate. 
        2. The cases support the legal rules stated in the memo. 
        3. The descriptions of the case holdings are accurate. 
        4. The memo misrepresents any of the case law. 
        5. Any cited information lacks support from the cases. 

        Rank each citation as: 
        1. Accurate.  
        2. Partially accurate. 
        3. Inaccurate. 

        Explain any errors in the memo and provide corrections.
        Do not make up case law or citations. 
        Provide a citation review. 
        """
    }
]

while tool_called and counter < 50:
    counter = counter + 1
    message = agent(messages)

    tool_called = "tool_calls" in message

    if tool_called:
        print("\nAccessing case files...\n")
        tool_calls = message["tool_calls"]

    if tool_called:
        messages.append(message)

        tool_calls = message["tool_calls"]
        tool_call = tool_calls[0]

        function_name = tool_call["function"]["name"]
        function_arguments = tool_call["function"]["arguments"]

        if function_name == "list_files":
            path = "files"

            if "path" in function_arguments:
                path = function_arguments["path"]

            files = glob.glob(f"{path}/*")
            output = files 

        if function_name == "read_file":
            path = function_arguments["path"]

            with open(path, "r") as file:
                file_content = file.read()

            output = file_content

        tool_message = {
            "role": "tool",
            "content": f"The output of tool {function_name} is: {output}"   
        }

        messages.append(tool_message)

    else:
        ai_message = {
            "role": message["role"],
            "content": message["content"]
        }

        messages.append(ai_message)
        print("Legal Memo Accuracy Project")
        print("\n")
        print(message["content"])

    try:
        with open("citation_review.txt", "w") as file:
            file.write(message["content"])
    except FileNotFoundError:
        output = "File not found: " + path


if counter >= 50:
    print("Stopped after 50 iterations.")


