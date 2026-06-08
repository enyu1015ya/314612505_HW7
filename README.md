# AI Poster Generator: An Agent-Assisted LLM and Diffusion-Based Image Generation App

**Student ID:** 314612505

## 1. Project Overview

This project is the final integration project for the **Deep Generative Models** course. The goal is to build an interactive generative AI application by integrating a Large Language Model (LLM) and a diffusion-based image generation model.

The application allows users to enter a simple idea in Chinese or English. The system first uses an LLM to transform the user input into a high-quality English text-to-image prompt. Then, a Stable Diffusion pipeline generates an image based on the optimized prompt. The final application is wrapped with a Gradio interface so that users can interact with it easily.

中文說明：本專題建立一個 AI 海報生成器。使用者只需要輸入中文或英文主題，系統會先利用大型語言模型進行提示詞優化，再使用擴散模型生成對應圖片。此系統可降低使用者撰寫英文 prompt 的門檻，並展示 LLM 與 Diffusion Model 的整合應用。

---

## 2. Main Features

- Accepts Chinese or English user input.
- Uses an LLM for prompt engineering through OpenRouter API.
- Generates a structured image prompt, negative prompt, and title.
- Uses Stable Diffusion for image generation.
- Provides adjustable generation parameters:
  - Image style
  - Guidance scale
  - Inference steps
- Provides an interactive Gradio web interface.

---

## 3. System Architecture

```text
User Input
    ↓
Gradio Web Interface
    ↓
LLM Prompt Engineering Module
    ↓
Structured Image Prompt / Negative Prompt / Title
    ↓
Stable Diffusion Image Generation Pipeline
    ↓
Generated Image + LLM Prompt Output
```

### Module Description

| Module | Description |
|---|---|
| User Interface | Built with Gradio. It allows users to enter an idea and adjust generation parameters. |
| LLM Prompt Engineering | Uses OpenRouter API to convert user input into a detailed English image prompt. |
| Diffusion Model | Uses Hugging Face Diffusers and Stable Diffusion to generate images. |
| Output Module | Displays the LLM-generated prompt and the generated image. |

---

## 4. Technologies Used

- Python
- Gradio
- OpenRouter API
- OpenAI-compatible API format
- Hugging Face Diffusers
- Stable Diffusion
- PyTorch
- Google Colab
- AI Agent assistance for planning, code generation, debugging, and documentation

---

## 5. Project Structure

```text
HW7_AI_Poster_Generator/
│
├── app.py
├── requirements.txt
├── README.md
├── workflow_log.md
├── 314612505_HW7.txt
├── 314612505_HW7.png
├── HW7_colab_template.ipynb
├── .gitignore
│
├── prompts/
│   └── demo_prompts.md
│
├── docs/
│   └── colab_run_guide.md
│
├── screenshots/
│   ├── demo_main.png
│   ├── demo_01_initial_ui.jpg
│   ├── demo_02_style_selection.jpg
│   ├── demo_03_processing.jpg
│   ├── demo_04_lunar_cafe_result.jpg
│   ├── demo_05_cyberpunk_night_market_result.jpg
│   ├── demo_06_product_ad_result.jpg
│   ├── demo_07_ai_robot_classroom_result.jpg
│   ├── demo_08_anime_magic_result.jpg
│   └── demo_09_green_energy_city_result.jpg
│
└── outputs/
    ├── lunar_cafe_result.jpg
    ├── cyberpunk_night_market_result.jpg
    ├── product_ad_result.jpg
    ├── ai_robot_classroom_result.jpg
    ├── anime_magic_result.jpg
    └── green_energy_city_result.jpg
```

---

## 6. How to Run on Google Colab

### Step 1: Enable GPU

In Colab, select:

```text
Runtime → Change runtime type → GPU
```

中文介面：

```text
執行階段 → 變更執行階段類型 → GPU
```

### Step 2: Install Dependencies

```python
!pip install gradio diffusers transformers accelerate safetensors openai pillow torch
```

### Step 3: Set OpenRouter API Key

```python
import os
from getpass import getpass

os.environ["OPENROUTER_API_KEY"] = getpass("Please enter your OpenRouter API Key: ")
```

The API key should be created from your OpenRouter account. Do not upload your API key to GitHub.

### Step 4: Run the App

If the project files are already uploaded to Colab:

```python
!python app.py
```

After running the command, Gradio will provide a temporary public URL. Open that URL to use the app.

---

## 7. How to Run Locally

### Step 1: Clone the Repository

```bash
git clone <your-github-repository-link>
cd HW7_AI_Poster_Generator
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Set OpenRouter API Key

For Windows PowerShell:

```powershell
$env:OPENROUTER_API_KEY="your_api_key_here"
```

For macOS/Linux:

```bash
export OPENROUTER_API_KEY="your_api_key_here"
```

### Step 4: Start the App

```bash
python app.py
```

---

## 8. Example Demo Inputs

### Example 1: Future Green Energy City

```text
一張未來城市中的環保能源展覽海報，有太陽能板、風力發電機、綠色建築與乾淨的天空，整體風格要有科技感與電影感
```

Recommended setting:

```text
Image style: cinematic
Guidance Scale: 7.5
Inference Steps: 25
```

### Example 2: AI Robot Learning Assistant

```text
一個友善的 AI 機器人正在教學生學習程式設計，背景是現代化教室，桌上有筆電與螢幕，畫面溫暖且有科技感
```

Recommended setting:

```text
Image style: realistic
Guidance Scale: 8.5
Inference Steps: 35
```

### Example 3: Cyberpunk Taiwan Night Market

```text
一個未來感的台灣夜市，街道上有霓虹燈、攤販、行人與機器人服務員，整體呈現賽博龐克風格，畫面熱鬧且色彩鮮明
```

Recommended setting:

```text
Image style: cyberpunk
Guidance Scale: 8
Inference Steps: 25
```

---

## 9. Demo Screenshots

### Main Demo

![Main Demo](screenshots/demo_main.png)

### Additional Demo Screenshots

#### Initial User Interface
![Initial UI](screenshots/demo_01_initial_ui.jpg)

#### Style Selection
![Style Selection](screenshots/demo_02_style_selection.jpg)

#### Processing State
![Processing](screenshots/demo_03_processing.jpg)

#### Lunar Café Result
![Lunar Café](screenshots/demo_04_lunar_cafe_result.jpg)

#### Cyberpunk Taiwan Night Market Result
![Cyberpunk Night Market](screenshots/demo_05_cyberpunk_night_market_result.jpg)

#### Eco-Friendly Product Advertisement Result
![Product Advertisement](screenshots/demo_06_product_ad_result.jpg)

#### AI Robot Classroom Result
![AI Classroom](screenshots/demo_07_ai_robot_classroom_result.jpg)

#### Anime Fantasy Result
![Anime Fantasy](screenshots/demo_08_anime_magic_result.jpg)

#### Green Energy City Result
![Green Energy City](screenshots/demo_09_green_energy_city_result.jpg)

---

## 10. Demonstration Materials

The final submission screenshot is included as:

```text
314612505_HW7.png
```

This screenshot shows the user input, generation settings, LLM prompt output, and diffusion-generated image.

---

## 11. Notes

- The OpenRouter API key should not be uploaded to GitHub.
- If no API key is provided, the app will use a fallback prompt template, but for the final homework demo, the LLM API should be used to satisfy the LLM integration requirement.
- GPU is recommended for diffusion model inference.
- If image generation is too slow, reduce the inference steps to 10–15.

---

## 12. Submission

Please submit two files:

1. `314612505_HW7.txt`  
   This file should contain the public GitHub repository link or Google Drive sharing link.

2. `314612505_HW7.png`  
   This file is the demonstration screenshot.
