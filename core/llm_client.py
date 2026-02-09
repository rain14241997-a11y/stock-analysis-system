import requests
from config.settings import DOUBAO_SEED_TOKEN, DOUBAO_API_URL, DOUBAO_MODEL, DOUBAO_TEMPERATURE, DOUBAO_MAX_TOKENS

def call_doubao_api(prompt):
    """
    通用Doubao-Seed-1.8接口调用函数
    prompt: 定制化提示词
    返回：分析报告字符串 | 错误信息字符串
    """
    headers = {
        "Authorization": f"Bearer {DOUBAO_SEED_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": DOUBAO_MODEL,
        "messages": [
            {"role": "system", "content": "你是专业股票分析师，输出结构化分析报告，语言简洁、数据真实，无数据标注「暂无公开数据」，禁止编造内容"},
            {"role": "user", "content": prompt}
        ],
        "temperature": DOUBAO_TEMPERATURE,
        "max_tokens": DOUBAO_MAX_TOKENS
    }
    try:
        res = requests.post(DOUBAO_API_URL, headers=headers, json=payload, timeout=10)
        res.raise_for_status()
        return res.json()["choices"][0]["message"]["content"].strip()
    except requests.exceptions.Timeout:
        return "接口调用超时，请检查网络后重试"
    except Exception as e:
        return f"LLM接口调用失败：{str(e)}"