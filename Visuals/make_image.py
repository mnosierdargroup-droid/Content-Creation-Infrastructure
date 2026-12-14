#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
make_image.py - توليد صورة محلياً (FLUX.1 [schnell] أو أي موديل diffusers).

FLUX.1 [schnell] موديل مفتوح برخصة Apache-2.0، بيشتغل على جهازك،
من غير أي API ولا فلوس. على كارت شاشة محترم بيبقى سريع، وعلى المعالج بطيء.

قبل أول استخدام:
    pip install torch diffusers transformers accelerate safetensors pillow

الاستخدام:
    python3 make_image.py --prompt "خلفية بيضاء نضيفة، ظل خفيف، ستايل شركات" --out out/bg.png

مهم: التوليد بالذكاء الاصطناعي مش مناسب للوجوه أو اللوجوهات الرسمية،
لأنه بيعيد رسمها. اللوجوهات بنستخدم صورها الأصلية زي ما هي.
"""

import argparse
import os
import sys


def main() -> None:
    p = argparse.ArgumentParser(description="توليد صورة محلياً.")
    p.add_argument("--prompt", required=True)
    p.add_argument("--out", default="out/image.png")
    p.add_argument("--model", default="black-forest-labs/FLUX.1-schnell")
    p.add_argument("--steps", type=int, default=4)
    p.add_argument("--width", type=int, default=1024)
    p.add_argument("--height", type=int, default=1024)
    p.add_argument("--seed", type=int, default=None)
    args = p.parse_args()

    try:
        import torch
        from diffusers import AutoPipelineForText2Image
    except ImportError:
        sys.exit("محتاج: pip install torch diffusers transformers accelerate safetensors pillow")

    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.bfloat16 if device == "cuda" else torch.float32
    print(f"بنحمّل الموديل على {device} (أول مرة بس بينزل، بعدها بيبقى محفوظ) ...")

    pipe = AutoPipelineForText2Image.from_pretrained(
        args.model, torch_dtype=dtype
    ).to(device)
    if device == "cpu":
        pipe.enable_attention_slicing()

    generator = None
    if args.seed is not None:
        generator = torch.Generator(device=device).manual_seed(args.seed)

    image = pipe(
        prompt=args.prompt,
        num_inference_steps=args.steps,
        width=args.width,
        height=args.height,
        guidance_scale=0.0 if "schnell" in args.model else 3.5,
        generator=generator,
    ).images[0]

    os.makedirs(os.path.dirname(os.path.abspath(args.out)) or ".", exist_ok=True)
    image.save(args.out)
    print(f"الصورة جاهزة: {args.out}")


if __name__ == "__main__":
    main()
