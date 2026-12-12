import requests

API_KEY = 'sk-782639d906a14261b86c7511f055d011'


def deepseek_chat(prompt):
    url = "https://api.deepseek.com/v1/chat/completions"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    data = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.7
    }

    try:
        response = requests.post(url, json=data, headers=headers)
        response.raise_for_status()  # 检查HTTP错误
        result = response.json()
        return result['choices'][0]['message']['content']
    except requests.exceptions.RequestException as e:
        return f"Request Error: {e}"
    except KeyError:
        return "Error parsing response"


# 使用示例

if __name__ == '__main__':
    user_prompt = "hello"
    response = deepseek_chat(user_prompt)
    print(response)
