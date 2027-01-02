python3 -m venv /home/claude/work/vv && . /home/claude/work/vv/bin/activate
python3 --version
pip install -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu && pip install -q chatterbox-tts --no-deps && pip install -q "numpy<2.5" librosa s3tokenizer==0.3.0 --no-deps; pip install -q librosa transformers diffusers safetensors conformer pyloudnorm omegaconf einops onnx spacy-pkuseg pykakasi soundfile faster-whisper kokoro-onnx resemble-perth setuptools huggingface_hub
python3 -c "import chatterbox; print('CHATTER OK')"
