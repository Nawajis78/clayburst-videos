#!/bin/bash
# bash unsolved-ink/setup.sh [template case, default the newest]   -> working folder /home/claude/work (engine in ink/, voice in vo/)
set -e; U=$(cd "$(dirname "$0")" && pwd); W=/home/claude/work; mkdir -p $W/ink $W/vo /tmp/o
C=${1:-$(ls $U/cases | sort | tail -1)}; echo "template: $C"
cp $U/engine/* $W/ink/; cp $U/cases/$C/*.js $U/cases/$C/env07.json $W/ink/ 2>/dev/null || true; cp $U/cases/$C/lines.json $U/cases/$C/mix.py $W/; cp $U/voice/*.py $W/; cp $U/voice/*.wav $W/vo/ 2>/dev/null || true; cp $U/engine/pv.sh /tmp/o/pv.sh
cd $W/ink; [ -d node_modules/@napi-rs ] || { npm init -y >/dev/null; npm i --no-fund --no-audit @napi-rs/canvas @fontsource/montserrat @fontsource/poppins @fontsource/special-elite >/dev/null; }
if [ ! -f $W/vv/ok ]; then python3 -m venv $W/vv; . $W/vv/bin/activate; pip install -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu
 pip install -q --no-deps chatterbox-tts==0.1.7 s3tokenizer==0.3.0; pip install -q librosa==0.11.0 transformers==5.2.0 diffusers==0.29.0 safetensors==0.5.3 conformer pyloudnorm omegaconf einops onnx spacy-pkuseg pykakasi soundfile faster-whisper resemble-perth setuptools huggingface_hub scipy; pip uninstall -y -q kernels || true
 python -c "from chatterbox.tts import ChatterboxTTS; import faster_whisper,scipy; print('VOICE OK')" && touch $W/vv/ok; fi
# the voices: made again with Kokoro when they are not there (wav files are not in git)
if [ ! -f $W/vo/ref_nar.wav ]; then . $W/vv/bin/activate; pip install -q kokoro-onnx; mkdir -p $W/kk; cd $W; for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s kk/$f ] || curl -sSL -o kk/$f https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done; python ref.py; fi
echo "READY: cd $W/ink"
