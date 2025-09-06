#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
客户端模块

包含各种服务的客户端实现，如聊天、语音识别和TTS。
"""

# 导入所有客户端类
try:
    from .chat_client import ChatClient
except ImportError:
    ChatClient = None

try:
    from .voice_to_text import RealtimeVoiceToText
except ImportError:
    RealtimeVoiceToText = None

try:
    from .tts_client import TTSClient
except ImportError:
    TTSClient = None

__all__ = ['ChatClient', 'RealtimeVoiceToText', 'TTSClient']