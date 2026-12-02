"""Adapter 준비 (실습 100 · 110).

기본 : 실습 080이 Google Drive에 저장한 out/qlora-qwen3을 사용
use_instructor=True : 강사가 GitHub Release에 올린 Adapter(qlora-qwen3.zip)를 내려받아 사용
"""
import os
import urllib.request
import zipfile

INSTRUCTOR_ADAPTER_URL = (
    "https://github.com/ironmanciti/llm-finetuning-lab/releases/download/adapter/qlora-qwen3.zip")


def prepare_adapter(path: str = "out/qlora-qwen3", use_instructor: bool = False,
                    url: str = INSTRUCTOR_ADAPTER_URL) -> str:
    if use_instructor:
        path = "out/qlora-qwen3-instructor"
        if not os.path.exists(os.path.join(path, "adapter_config.json")):
            os.makedirs(path, exist_ok=True)
            zip_path = path + ".zip"
            urllib.request.urlretrieve(url, zip_path)
            with zipfile.ZipFile(zip_path) as z:
                z.extractall(path)
    if not os.path.exists(os.path.join(path, "adapter_config.json")):
        raise FileNotFoundError(
            f"{path}에 Adapter가 없음.  실습 080을 먼저 실행하거나 USE_INSTRUCTOR = True로 바꿈")
    print("Adapter :", path, sorted(os.listdir(path)))
    return path
