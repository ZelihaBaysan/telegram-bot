"""
Yardımcı fonksiyonlar.

Şimdilik send_to_ollama() sadece demo amaçlı sabit bir cevap döndürür.
İleride gerçek Ollama API çağrısı yapılacaktır.
"""

from __future__ import annotations

import os
from typing import Final

from dotenv import load_dotenv

# .env değişkenlerini yükle
load_dotenv()

OLLAMA_API_URL: Final[str] = os.getenv(
    "OLLAMA_API_URL", "http://localhost:11434/api/generate"
)
OLLAMA_MODEL: Final[str] = os.getenv("OLLAMA_MODEL", "llama2")


def send_to_ollama(prompt: str) -> str:
    """
    Verilen prompt'u Ollama'ya göndermek için yardımcı fonksiyon.

    Not: Şimdilik sadece örnek bir metin döndürür. Daha sonra,
    OLLAMA_API_URL ve OLLAMA_MODEL kullanılarak gerçek HTTP isteği
    yapılacak.

    Args:
        prompt: Kullanıcı girdisi.

    Returns:
        Basit bir demo cevabı.
    """
    # Örn. gelecekte:
    # import requests
    # resp = requests.post(
    #     OLLAMA_API_URL,
    #     json={"model": OLLAMA_MODEL, "prompt": prompt, "stream": False},
    #     timeout=60,
    # )
    # resp.raise_for_status()
    # data = resp.json()
    # return data.get("response", "")

    return f"AI cevabı: {prompt}"
