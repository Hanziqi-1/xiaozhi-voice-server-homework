async def chat_answer(question: str) -> str:
    if "你好" in question:
        return "你好！很高兴为你服务。"
    elif "测试" in question:
        return "接口测试成功，语音问答服务运行正常。"
    else:
        return f"已收到你的问题：{question}，我会尽力为你解答。"