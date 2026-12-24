# Dead Air • 11:59

Original 92-second animated pilot for OpenWood. The MP4 is a demo screening copy. It does not change project approvals or release gates. The characters are illustrated and animated procedurally, including eye movements, speech amplitude, rain, light, traffic and handset motion. No voice impersonation, music or third-party video.

## Reproduce locally

Use a clean work directory, Python 3.11, FFmpeg with libx264, and install kokoro-onnx 0.6.1, soundfile, scipy, numpy, opencv-python-headless and onnxruntime. From the [Kokoro ONNX release](https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0) save kokoro-v1.0.int8.onnx as work/cast.onnx and voices-v1.0.bin as work/voices.bin. The [Kokoro model card](https://huggingface.co/hexgrad/Kokoro-82M) documents model provenance. The stock af_heart voice plays both Mara and the radio. am_michael plays Elias.

From the repository root run in order

    python film/dialogue.py
    python film/mix.py
    python film/picture.py
    npm run build

The dialogue pass reuses existing work/v*.wav files. Move changed takes aside before regenerating. The mixer writes work/mix.wav and lib/pilot-cues.json. It synthesizes storm, phone and radio effects with filtered noise, impulses and bell partials. The renderer writes public/dead-air.mp4 and public/pilot-cover.webp. These scripts overwrite their respective generated outputs. The theater uses the packaged film for the demo only. An uploaded release master takes precedence.
