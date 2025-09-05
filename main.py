from fastapi import FastAPI, Query
from pydantic import BaseModel
import requests
import json
import uvicorn
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 允许所有源
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API URL
api_url = "https://api.dify.ai/v1/chat-messages"

# API Key
api_key = "app-4WukDUiMb5HwYV3eJP5HGWkI"

# Request headers
headers = {
    'Authorization': f'Bearer {api_key}',
    'Content-Type': 'application/json',
}

conversation_id = ''


# 定义 请求体 中的数据结构
class DataObject(BaseModel):
    job_name: str = None
    query: str = None
    client_id: str = None


@app.post("/chat")
def chat_assistant(data: DataObject):
    global conversation_id
    print('conversation_id', conversation_id)
    print('data', data)
    # 请求题
    chat_data = {
        "inputs": {"jobName": data.job_name},
        "query": data.query,
        "response_mode": "blocking",
        "conversation_id": conversation_id,
        "user": data.client_id
    }

    # 发送请求
    response = requests.post(api_url, headers=headers, data=json.dumps(chat_data))

    print('response:', response)

    # 处理响应状态
    if response.status_code == 200:
        conversation_id = response.json()['conversation_id']
        print("Request successful")
        print("Response:", response.json())
        result = {
            'code': 2000,
            'message': 'success',
            'data': response.json()['answer']
        }
        json_content = jsonable_encoder(result)
        return JSONResponse(json_content, status_code=200)
    else:
        print(f"Request failed with status code: {response.status_code}")
        print("Error:", response.text)


if __name__ == '__main__':
    uvicorn.run(app=app, host='127.0.0.1', port=8000)
