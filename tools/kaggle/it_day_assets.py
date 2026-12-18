# Runs on Kaggle (GPU T4). Generates per-scene voiceover (VieNeu-TTS) and images (SDXL).
# The local orchestrator (tools/kaggle_run.py) injects the project's scenes.json below.
import glob
import json
import os
import pathlib
import subprocess
import sys
import textwrap
import time
import traceback

PROJECT = json.loads(r'''__PROJECT_JSON__''')
STAGES = __STAGES__

OUT = pathlib.Path("/kaggle/working/out")
(OUT / "voice").mkdir(parents=True, exist_ok=True)
(OUT / "images").mkdir(parents=True, exist_ok=True)
STATUS = {"stages": {}, "started": time.time()}


def log(*a):
    print(time.strftime("[%H:%M:%S]"), *a, flush=True)


def sh(cmd):
    log("$", cmd)
    subprocess.run(cmd, shell=True, check=True)


def save_status():
    (OUT / "status.json").write_text(json.dumps(STATUS, ensure_ascii=False, indent=2), encoding="utf-8")


def run_stage(name, fn):
    t0 = time.time()
    try:
        fn()
        STATUS["stages"][name] = {"ok": True, "seconds": round(time.time() - t0, 1)}
    except Exception as e:  # keep going: one failed stage must not lose the other's output
        traceback.print_exc()
        STATUS["stages"][name] = {"ok": False, "error": f"{type(e).__name__}: {e}", "seconds": round(time.time() - t0, 1)}
    save_status()


# ---------------------------------------------------------------- voice (isolated venv)
VOICE_WORKER = textwrap.dedent(
    r'''
    import json, sys, pathlib
    from vieneu import Vieneu

    project = json.load(open(sys.argv[1], encoding="utf-8"))
    ref = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else None
    out = pathlib.Path("/kaggle/working/out/voice")

    tts = Vieneu()
    pairs = list(tts.list_preset_voices())
    (out / "presets.json").write_text(json.dumps(pairs, ensure_ascii=False), encoding="utf-8")
    print("presets:", pairs, flush=True)

    def find(name):
        for label, vid in pairs:
            if name and (name == vid or name in label):
                return vid
        return None

    if ref:
        tts.add_voice("custom", ref)
        kw = {"voice": "custom"}
        print("using cloned voice from", ref, flush=True)
    else:
        vid = find((project.get("voice") or {}).get("preset"))
        kw = {"voice": vid} if vid else {}
        print("using preset", kw or "default", flush=True)

    for s in project["scenes"]:
        audio = tts.infer(s["narration"], **kw)
        tts.save(audio, str(out / f"{s['id']}.wav"))
        print("voiced", s["id"], flush=True)

    # Short samples of the editors' picks so the person can choose a voice by ear.
    if project.get("voice_samples"):
        line = "Xin chào, đây là giọng đọc thử cho video một ngày làm việc của dân IT."
        (out / "samples").mkdir(exist_ok=True)
        for name in project["voice_samples"]:
            vid = find(name)
            if vid:
                tts.save(tts.infer(line, voice=vid), str(out / "samples" / f"{name}.wav"))
    '''
)


def stage_voice():
    venv = "/tmp/ttsenv"  # outside /kaggle/working so it is not saved as output
    py = f"{venv}/bin/python"
    sh("pip install -q uv")
    sh(f"uv venv -q --python 3.11 {venv}")
    sh(f"uv pip install -q --python {py} torch==2.8.0 torchaudio==2.8.0 --index-url https://download.pytorch.org/whl/cu128")
    sh(f'uv pip install -q --python {py} "transformers==4.57.6" vieneu soundfile')
    pathlib.Path("/tmp/voice_worker.py").write_text(VOICE_WORKER, encoding="utf-8")
    pathlib.Path("/tmp/project.json").write_text(json.dumps(PROJECT, ensure_ascii=False), encoding="utf-8")
    refs = sorted(glob.glob("/kaggle/input/**/ref.wav", recursive=True))
    ref = refs[0] if refs else ""
    sh(f"{py} /tmp/voice_worker.py /tmp/project.json '{ref}'")


# ---------------------------------------------------------------- images (Kaggle's own env)
def stage_images():
    # scenes.json can pick the look: image_model (HF repo, tried first), image_lora {repo, weight_name, scale},
    # image_scheduler ("euler_a"), image_steps, image_guidance. Absent -> photoreal RealVisXL as before.
    sh("pip install -q -U diffusers accelerate" + (" peft" if PROJECT.get("image_lora") else ""))
    import torch
    from diffusers import AutoencoderKL, EulerAncestralDiscreteScheduler, StableDiffusionXLPipeline

    vae = AutoencoderKL.from_pretrained("madebyollin/sdxl-vae-fp16-fix", torch_dtype=torch.float16)
    pipe = None
    wanted = [PROJECT["image_model"]] if PROJECT.get("image_model") else []
    for repo in (*wanted, "SG161222/RealVisXL_V4.0", "stabilityai/stable-diffusion-xl-base-1.0"):
        try:
            pipe = StableDiffusionXLPipeline.from_pretrained(repo, vae=vae, torch_dtype=torch.float16)
            STATUS["image_model"] = repo
            break
        except Exception as e:
            log("could not load", repo, e)
    if pipe is None:
        raise RuntimeError("no SDXL model could be loaded")
    if PROJECT.get("image_scheduler") == "euler_a":
        pipe.scheduler = EulerAncestralDiscreteScheduler.from_config(pipe.scheduler.config)
    lora = PROJECT.get("image_lora")
    if lora:
        try:
            pipe.load_lora_weights(lora["repo"], weight_name=lora.get("weight_name"))
            pipe.fuse_lora(lora_scale=lora.get("scale", 0.8))
            STATUS["image_lora"] = lora["repo"]
        except Exception as e:
            log("LoRA failed, continuing without it:", e)
    pipe.to("cuda")
    pipe.set_progress_bar_config(disable=True)

    style = PROJECT.get("image_style", "")
    negative = PROJECT.get("image_negative", "")
    seeds = PROJECT.get("image_seeds", [11, 22])
    for s in PROJECT["scenes"]:
        prompt = f"{s['image']}, {style}"
        for k, seed in enumerate(seeds):
            g = torch.Generator("cuda").manual_seed(seed)
            img = pipe(prompt, negative_prompt=negative, width=1344, height=768,
                       num_inference_steps=PROJECT.get("image_steps", 30), guidance_scale=PROJECT.get("image_guidance", 5.0),
                       generator=g).images[0]
            img.save(OUT / "images" / f"{s['id']}_{'abcdefgh'[k]}.png")
        log("images", s["id"])


# ---------------------------------------------------------------- music bed (MusicGen, CC-BY-NC weights)
def stage_music():
    import scipy.io.wavfile
    import torch
    from transformers import AutoProcessor, MusicgenForConditionalGeneration

    (OUT / "music").mkdir(exist_ok=True)
    proc = AutoProcessor.from_pretrained("facebook/musicgen-small")
    model = MusicgenForConditionalGeneration.from_pretrained("facebook/musicgen-small").to("cuda")
    prompt = PROJECT.get("music_prompt", "calm lo-fi hip hop beat, soft electric piano, warm, 85 bpm, no vocals")
    inputs = proc(text=[prompt], padding=True, return_tensors="pt").to("cuda")
    sr = model.config.audio_encoder.sampling_rate
    with torch.no_grad():
        audio = model.generate(**inputs, do_sample=True, guidance_scale=3.0, max_new_tokens=1500)  # ~30 s
    scipy.io.wavfile.write(OUT / "music" / "bed.wav", rate=sr, data=audio[0, 0].float().cpu().numpy())
    log("music bed written")


if "voice" in STAGES:
    run_stage("voice", stage_voice)
if "images" in STAGES:
    run_stage("images", stage_images)
if "music" in STAGES:
    run_stage("music", stage_music)
STATUS["finished"] = time.time()
save_status()
log("done", json.dumps(STATUS["stages"], ensure_ascii=False))
