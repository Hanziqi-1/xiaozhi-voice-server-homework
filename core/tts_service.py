import os
import uuid

TMP_AUDIO_DIR = "tmp_audio"
os.makedirs(TMP_AUDIO_DIR, exist_ok=True)

def get_temp_audio_path() -> str:
    return os.path.join(TMP_AUDIO_DIR, f"{uuid.uuid4()}.mp3")

# 仅生成音频文件，不再读取返回bytes，消除返回值冲突
async def text_to_audio(text: str, output_path: str):
    mock_audio = b"fake_mp3_audio_test_content"
    with open(output_path, "wb") as f:
        f.write(mock_audio)