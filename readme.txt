# 语音问答FastAPI独立服务
## 项目说明
本项目为 ASR+TTS+问答一体化语音服务，已完成代码分层改造：
1. 完全移除原ESP32硬件、WebSocket、OTA通信相关所有依赖代码；
2. 业务解耦拆分：ASR语音识别、TTS语音合成、智能问答分为独立模块；
3. 使用FastAPI重构接口，统一复合接口 `/ask` 支持文本/音频双输入；
4. 自动生成标准OpenAPI接口文档，支持在线调试。

## 项目目录结构
xiaozhi-voice-server/
├─ main.py # FastAPI 服务入口，定义全部接口路由
├─ core/
│ ├─ asr_service.py # 语音转文字 ASR 模块
│ ├─ tts_service.py # 文字转语音 TTS 模块
│ └─ chat_service.py # 问答逻辑模块
├─ temp_audio/ # 存储临时生成音频文件
└─ requirements.txt # 项目 Python 依赖清单
plaintext

## 环境部署启动
### 1. 环境准备
Python 3.9~3.10，推荐使用conda虚拟环境
```bash
conda create -n a2 python=3.10
conda activate a2
# 安装全部依赖
pip install -r requirements.txt
2. 启动服务
bash
运行
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
访问接口文档
交互式调试文档：http://127.0.0.1:8000/docs
标准化静态文档：http://127.0.0.1:8000/redoc
核心接口
POST /ask 统一问答接口
请求格式：multipart/form-data，text文本 / audio_file音频文件 二选一
返回：用户输入文本、AI 回复文本、合成音频下载链接
GET /xiaozhi/tts 兼容式语音合成接口
传入 text 参数，直接返回 mp3 音频流
GET /audio 音频文件下载接口
测试工具
支持 Swagger 在线调试、Apifox/Postman 接口调用测试