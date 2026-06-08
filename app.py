"""
AI Poster Generator
Student ID: 314612505

An agent-assisted generative AI app that integrates:
1. LLM-based prompt engineering via OpenRouter API
2. Diffusion-based image generation via Hugging Face Diffusers
3. Interactive UI via Gradio

The app accepts Chinese or English user input. The LLM converts the idea into an
English text-to-image prompt, and Stable Diffusion generates the image.
"""

import json
import os
import re
from typing import Dict, Tuple

import gradio as gr
import torch
from diffusers import StableDiffusionPipeline
from openai import OpenAI


# =========================
# Basic configuration
# =========================
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", "")
OPENROUTER_MODEL = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
DIFFUSION_MODEL_ID = os.getenv("DIFFUSION_MODEL_ID", "runwayml/stable-diffusion-v1-5")

DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
DTYPE = torch.float16 if DEVICE == "cuda" else torch.float32


# =========================
# OpenRouter LLM client
# =========================
def get_openrouter_client() -> OpenAI | None:
    """Create an OpenRouter client if an API key is available."""
    if not OPENROUTER_API_KEY:
        return None

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=OPENROUTER_API_KEY,
    )


client = get_openrouter_client()


# =========================
# Diffusion model loading
# =========================
def load_diffusion_pipeline() -> StableDiffusionPipeline:
    """Load the Stable Diffusion pipeline."""
    pipe = StableDiffusionPipeline.from_pretrained(
        DIFFUSION_MODEL_ID,
        torch_dtype=DTYPE,
        safety_checker=None,
        requires_safety_checker=False,
    )
    pipe = pipe.to(DEVICE)

    # Lower memory usage on Colab T4 or similar GPUs.
    pipe.enable_attention_slicing()

    return pipe


pipe = load_diffusion_pipeline()


# =========================
# LLM prompt engineering
# =========================
def fallback_prompt_engineering(user_topic: str, style: str) -> Dict[str, str]:
    """
    Fallback prompt generation when no OpenRouter API key is available.
    This keeps the app runnable, but for the final homework demo, it is recommended
    to set OPENROUTER_API_KEY so the LLM module is actually used.
    """
    image_prompt = (
        f"A high-quality {style} poster about: {user_topic}. "
        "Detailed composition, clear main subject, cinematic lighting, balanced layout, "
        "professional digital art, sharp focus, high detail."
    )
    negative_prompt = "blurry, low quality, distorted, bad anatomy, watermark, unreadable text"
    title = "AI Generated Poster"

    return {
        "title": title,
        "image_prompt": image_prompt,
        "negative_prompt": negative_prompt,
        "source": "Fallback template, no API key detected",
    }


def parse_llm_json(text: str) -> Dict[str, str]:
    """Parse JSON returned by the LLM. Uses a robust fallback if the model adds extra text."""
    try:
        return json.loads(text)
    except Exception:
        pass

    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(0))
        except Exception:
            pass

    return {
        "title": "AI Generated Poster",
        "image_prompt": text[:1200],
        "negative_prompt": "blurry, low quality, distorted, watermark, unreadable text",
        "source": "Raw LLM response fallback",
    }


def improve_prompt(user_topic: str, style: str) -> Dict[str, str]:
    """
    Use an LLM to convert a user idea into a structured English image prompt.
    The user input may be Chinese or English.
    """
    if client is None:
        return fallback_prompt_engineering(user_topic, style)

    system_prompt = """
You are a professional prompt engineer for text-to-image diffusion models.
Your task is to convert a user's idea into a clear and detailed English prompt.
The user may write in Chinese or English.
Return only valid JSON. Do not include markdown code blocks.
""".strip()

    user_prompt = f"""
User idea: {user_topic}
Preferred style: {style}

Please return the result in this JSON format:
{{
  "title": "a short English title",
  "image_prompt": "a detailed English text-to-image prompt including subject, scene, composition, lighting, color, style, and quality details",
  "negative_prompt": "a short English negative prompt listing unwanted elements"
}}
""".strip()

    try:
        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.7,
        )
        text = response.choices[0].message.content
        result = parse_llm_json(text)
        result["source"] = f"OpenRouter LLM: {OPENROUTER_MODEL}"
        return result

    except Exception as exc:
        result = fallback_prompt_engineering(user_topic, style)
        result["source"] = f"LLM API failed, fallback used. Error: {exc}"
        return result


def format_llm_output(prompt_data: Dict[str, str]) -> str:
    """Format the LLM output for display in the Gradio textbox."""
    return (
        f"Title:\n{prompt_data.get('title', '')}\n\n"
        f"Image Prompt:\n{prompt_data.get('image_prompt', '')}\n\n"
        f"Negative Prompt:\n{prompt_data.get('negative_prompt', '')}\n\n"
        f"Source:\n{prompt_data.get('source', '')}"
    )


# =========================
# Main generation function
# =========================
def generate_image_app(
    user_topic: str,
    style: str,
    guidance_scale: float,
    num_steps: int,
) -> Tuple[str, object]:
    """Generate prompt with LLM and image with diffusion model."""
    if not user_topic or not user_topic.strip():
        return "Please enter an idea before generating.", None

    prompt_data = improve_prompt(user_topic.strip(), style)
    image_prompt = prompt_data.get("image_prompt", "")
    negative_prompt = prompt_data.get("negative_prompt", "")

    image = pipe(
        prompt=image_prompt,
        negative_prompt=negative_prompt,
        guidance_scale=float(guidance_scale),
        num_inference_steps=int(num_steps),
    ).images[0]

    return format_llm_output(prompt_data), image


# =========================
# Gradio interface
# =========================
with gr.Blocks(title="AI Poster Generator") as demo:
    gr.Markdown("# AI Poster Generator")
    gr.Markdown("This app uses an LLM to improve the prompt and a diffusion model to generate an image.")

    with gr.Row():
        with gr.Column():
            user_topic = gr.Textbox(
                label="Enter your idea",
                placeholder="例如：一張未來城市中的環保能源展覽海報",
                lines=3,
            )

            style = gr.Dropdown(
                choices=[
                    "realistic",
                    "anime",
                    "cinematic",
                    "watercolor",
                    "cyberpunk",
                    "minimal poster",
                    "product advertisement",
                ],
                value="cinematic",
                label="Image style",
            )

            guidance_scale = gr.Slider(
                minimum=3,
                maximum=12,
                value=7.5,
                step=0.5,
                label="Guidance Scale",
            )

            num_steps = gr.Slider(
                minimum=10,
                maximum=50,
                value=25,
                step=1,
                label="Inference Steps",
            )

            generate_btn = gr.Button("Generate")

        with gr.Column():
            llm_output = gr.Textbox(
                label="LLM Prompt Engineering Output",
                lines=10,
            )
            output_image = gr.Image(label="Generated Image")

    generate_btn.click(
        fn=generate_image_app,
        inputs=[user_topic, style, guidance_scale, num_steps],
        outputs=[llm_output, output_image],
    )


if __name__ == "__main__":
    demo.launch(share=True)
