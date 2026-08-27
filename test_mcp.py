import requests
import json
from openai import OpenAI

# 1. دریافت اسکیما از Bridge
response = requests.get("http://127.0.0.1:8000/spec")
mcp_specs = response.json()

# تبدیل فرمت MCP به فرمت OpenAI Function Calling
tools_for_ai = []
for tool in mcp_specs["tools"]:
    tools_for_ai.append({
        "type": "function",
        "function": {
            "name": tool["name"],
            "description": tool["description"],
            "parameters": tool["inputSchema"]
        }
    })

# 2. تنظیمات کلاینت
client = OpenAI(
    api_key="aa-qSfwyd4ZKwS4DebDFXmTkA4UeZXcQBCC5xortKBy2JiGjXkQ",
    base_url="https://api.avalai.ir/v1",
)

def execute_mcp_tool(name, args):
    url = f"http://127.0.0.1:8000/tool/{name}"
    resp = requests.post(url, json=args)
    return resp.json()

# user_prompt = "لطفا دو رکورد آخر جدول managebar_bank را به من بده"
user_prompt = "حسابهایی که نام بانک آنها ملت هست را به من بده"

# 3. شروع حلقه ایجنت (Agent Loop)
messages = [
    {"role": "system", "content": "You are a helpful assistant that helps with database tasks."},
    {"role": "user", "content": user_prompt},
]

while True:
    completion = client.chat.completions.create(
        model="gpt-5.5", 
        messages=messages,
        tools=tools_for_ai,
        tool_choice="auto",
    )
    # this is  a test
    
    message = completion.choices[0].message
    
    # اگر مدل خواست ابزاری را صدا بزند
    if message.tool_calls:
        messages.append(message) # اضافه کردن درخواست مدل به تاریخچه
        
        for tool_call in message.tool_calls:
            tool_name = tool_call.function.name
            tool_args = json.loads(tool_call.function.arguments)
            
            print(f"--- Calling tool: {tool_name} with {tool_args} ---")
            
            # اجرای واقعی ابزار از طریق Bridge
            result = execute_mcp_tool(tool_name, tool_args)
            
            # برگرداندن نتیجه به مدل
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result, ensure_ascii=False)
            })
            
    else:
        # اگر ابزاری صدا زده نشد، یعنی مدل به جواب نهایی رسیده است
        print("\nAI Response:")
        print(message.content)
        break # خروج از حلقه
