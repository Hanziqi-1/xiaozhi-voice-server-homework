from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.responses import FileResponse
import os
import traceback

# 新的导入：全部使用简化后的模拟模块，切断老providers导入链
from core.common.utils import clean_user_text, get_temp_audio_path, TMP_AUDIO_DIR
from core.asr.asr_service import audio_to_text
from core.tts.tts_service import text_to_audio
from core.chat.chat_service import chat_answer

app = FastAPI(
    title="语音问答服务接口文档",
    description="ASR+TTS+问答 一体化服务，支持文本/语音输入，文本/语音输出",
    version="1.0.0"
)

@app.post("/ask", summary="统一问答接口（支持文本/语音输入）")
async def ask(
    text: str | None = Form(None, description="文本提问，二选一：text / audio_file"),
    audio_file: UploadFile | None = File(None, description="语音音频文件，支持wav/mp3，二选一：text / audio_file")
):
    try:
        if not text and not audio_file:
            raise HTTPException(status_code=400, detail="请求失败，请传入 文本 或 音频文件")
        
        user_text = ""
        if audio_file and audio_file.filename:
            audio_bytes = await audio_file.read()
            user_text = await audio_to_text(audio_bytes)
        elif text and text.strip():
            user_text = clean_user_text(text.strip())
        else:
            raise HTTPException(status_code=400, detail="有效输入不能为空")

        reply_text = await chat_answer(user_text)
        temp_audio_path = get_temp_audio_path()
        await text_to_audio(reply_text, temp_audio_path)

        return {
            "code": 200,
            "msg": "请求成功",
            "user_input_text": user_text,
            "reply_text": reply_text,
            "audio_download_url": f"http://192.168.0.166:8000/audio?path={temp_audio_path}"
        }
    except HTTPException as he:
        raise he
    except Exception as e:
        err_stack = traceback.format_exc()
        print(f"接口异常堆栈：{err_stack}")
        raise HTTPException(status_code=500, detail=f"服务内部错误：{str(e)}")

@app.get("/audio", summary="下载合成后的语音音频")
async def get_audio(path: str):
    if not os.path.exists(path):
        raise HTTPException(status_code=404, detail="音频文件不存在")
    return FileResponse(path, media_type="audio/mpeg")

from fastapi import BackgroundTasks

@app.get("/xiaozhi/tts", summary="纯语音合成接口（兼容旧测试）")
async def old_tts(text: str, background_tasks: BackgroundTasks):
    try:
        if not text.strip():
            raise HTTPException(status_code=400, detail="合成文本不能为空")
        path = get_temp_audio_path()
        # 只生成文件，不接收返回值
        await text_to_audio(text.strip(), path)
        # 使用标准BackgroundTasks，兼容所有FastAPI版本
        def clean_temp_file():
            if os.path.exists(path):
                os.remove(path)
        background_tasks.add_task(clean_temp_file)
        return FileResponse(path, media_type="audio/mpeg")
    except Exception as e:
        err_stack = traceback.format_exc()
        print(f"TTS接口异常堆栈：{err_stack}")
        raise HTTPException(status_code=500, detail=f"语音合成失败：{str(e)}")