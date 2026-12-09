"""Ta première vraie vidéo : un seul compte (Modal), aucun autre service.

1) pip install modal        puis      modal setup        (crée / connecte ton compte Modal)
2) modal run first_video.py --prompt "a physiotherapist shows a gentle back stretch in a bright clinic, warm morning light"
3) modal volume get asad-out premiere_video.mp4 .         (télécharge la vidéo sur ton ordinateur)

Le 1er lancement est long (téléchargement du modèle, quelques minutes). Les suivants sont bien plus rapides.
Il génère un clip de 5 secondes. Le coût GPU de ce test est de quelques centimes de dollar.
"""
import modal

app = modal.App("asad-first-video")
OUT = modal.Volume.from_name("asad-out", create_if_missing=True)
WEIGHTS = modal.Volume.from_name("asad-weights", create_if_missing=True)
IMAGE = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("ffmpeg", "libgl1")
    .pip_install("torch", "diffusers>=0.35.0", "transformers", "accelerate", "sentencepiece",
                 "ftfy", "imageio", "imageio-ffmpeg", "pillow")
    .env({"HF_HOME": "/weights"})
)


@app.function(image=IMAGE, gpu="L40S", volumes={"/out": OUT, "/weights": WEIGHTS}, timeout=1800)
def make(prompt: str):
    import time
    import torch
    from diffusers import LTXPipeline
    from diffusers.utils import export_to_video

    pipe = LTXPipeline.from_pretrained("Lightricks/LTX-Video", torch_dtype=torch.bfloat16).to("cuda")
    t0 = time.time()
    frames = pipe(prompt=prompt, negative_prompt="blurry, distorted, deformed, text, watermark, low quality",
                  width=704, height=480, num_frames=121, num_inference_steps=40).frames[0]
    export_to_video(frames, "/out/premiere_video.mp4", fps=24)
    OUT.commit()
    print(f"Clip de 5 s généré en {time.time() - t0:.0f} s de GPU.")


@app.local_entrypoint()
def main(prompt: str = "a physiotherapist shows a gentle back stretch in a bright clinic, warm morning light"):
    make.remote(prompt)
    print("Terminé. Télécharge ta vidéo avec : modal volume get asad-out premiere_video.mp4 .")