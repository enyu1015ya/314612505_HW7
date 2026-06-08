# Workflow Log: Agent-Driven Integration Project

## Project Title

AI Poster Generator: An Agent-Assisted LLM and Diffusion-Based Image Generation App

## Student ID

314612505

## Development Tools

| Tool | Purpose |
|---|---|
| ChatGPT | Ideation, architecture planning, task decomposition, code generation assistance, debugging suggestions, and documentation drafting |
| Google Colab | Development and model inference environment |
| OpenRouter | LLM API backend for prompt engineering |
| Hugging Face Diffusers | Diffusion model inference pipeline |
| Gradio | Interactive web app interface |
| GitHub | Source code and documentation submission |

---

# Phase 1: Ideation and Planning

## Goal

The goal of this phase was to define a feasible final project that satisfies the course requirement of integrating Large Language Models and/or Diffusion Models into a functional generative AI application.

## Key Prompt Used

```text
Please propose several final project ideas for a Deep Generative Models course. The project must include a functional interactive app and should use LLMs, diffusion models, or both. The project should be feasible to implement in Google Colab.
```

## Agent Output Summary

The agent suggested several possible applications, including an AI story-to-image generator, a RAG-based assistant, and an AI poster generator. The AI Poster Generator was selected because it clearly combines LLM prompt engineering and diffusion-based image generation.

## Final Project Decision

The selected project is an **AI Poster Generator**. The user can input a simple idea in Chinese or English. The system uses an LLM to convert the idea into an optimized English prompt, and then Stable Diffusion generates an image based on the prompt.

---

# Phase 2: Architecture Design and Task Decomposition

## Key Prompt Used

```text
Break the AI Poster Generator project into implementation tasks. Define the system architecture, frontend-backend connection, and data exchange format between the LLM and diffusion model.
```

## Task Decomposition

1. Build a Gradio interface for user input.
2. Use OpenRouter API as the LLM backend.
3. Ask the LLM to return a structured image prompt, negative prompt, and title.
4. Parse the LLM output and send the prompt to a Stable Diffusion pipeline.
5. Display the LLM output and generated image in the Gradio interface.
6. Prepare README, workflow log, demo screenshots, and final submission files.

## Architecture

```text
User Input
    ↓
Gradio UI
    ↓
LLM Prompt Engineering through OpenRouter
    ↓
Structured English Prompt / Negative Prompt / Title
    ↓
Stable Diffusion Pipeline
    ↓
Generated Image and Display Output
```

---

# Phase 3: Code Generation and Implementation

## Key Prompt Used

```text
Generate Python code for a Gradio app that accepts Chinese or English user input, calls an OpenRouter LLM API to improve the prompt, and uses Hugging Face Diffusers to generate an image with Stable Diffusion.
```

## Agent-Assisted Implementation

The agent helped generate the main `app.py` structure, including:

- Environment variable handling for `OPENROUTER_API_KEY`
- OpenRouter API client initialization
- LLM prompt engineering function
- JSON parsing and fallback prompt logic
- Stable Diffusion pipeline loading
- Gradio interface construction

## Technical Bottlenecks and Resolutions

| Bottleneck | Resolution with Agent Assistance |
|---|---|
| The user wanted to input Chinese text but generate images with an English prompt. | The LLM prompt was modified to explicitly state that the user may write in Chinese or English and that the output should be an English text-to-image prompt. |
| OpenRouter API key setup was unclear. | The agent explained how to create an OpenRouter API key and enter it in Colab using `getpass`. |
| Function definition cells in Colab produced no output. | The agent clarified that defining functions in Python does not produce visible output unless the function is called. |
| Image generation could be slow in Colab. | The inference steps were kept adjustable, and the app used float16 on GPU with attention slicing to reduce memory usage. |
| The Gradio interface needed to be simple and suitable for screenshots. | The final interface retained a simple layout with input, style selector, guidance scale, inference steps, LLM output, and generated image. |

---

# Phase 4: Interface Encapsulation and Finalization

## Key Prompt Used

```text
Help me finalize the Gradio interface and prepare all required homework files, including README.md, workflow_log.md, screenshots, and final submission file names using my student ID 314612505.
```

## Final Interface

The final interface includes:

- A text input box for the user idea
- A style dropdown menu
- A guidance scale slider
- An inference steps slider
- A Generate button
- A textbox for the LLM prompt engineering output
- An image display area for the generated result

## Demo Materials

The final main demo image is named:

```text
314612505_HW7.png
```

The GitHub repository also includes additional screenshots in the `screenshots/` folder:

```text
screenshots/demo_main.png
screenshots/demo_01_initial_ui.jpg
screenshots/demo_02_style_selection.jpg
screenshots/demo_03_processing.jpg
screenshots/demo_04_lunar_cafe_result.jpg
screenshots/demo_05_cyberpunk_night_market_result.jpg
screenshots/demo_06_product_ad_result.jpg
screenshots/demo_07_ai_robot_classroom_result.jpg
screenshots/demo_08_anime_magic_result.jpg
screenshots/demo_09_green_energy_city_result.jpg
```

---

# Final Result

The final app successfully demonstrates an agent-assisted generative AI workflow. It integrates:

1. LLM-based prompt engineering
2. Diffusion-based image generation
3. A Gradio interactive interface
4. A documented Agent Workflow Log
5. Demo screenshots showing that the app runs successfully

The final submission files are:

```text
314612505_HW7.txt
314612505_HW7.png
```
