# 🎨 AI Image Generator using Pre-trained Models

This project implements a Text-to-Image generation system using the **Stable Diffusion** pre-trained model. It allows users to input a text prompt and generate high-quality, artistic images in real-time via a web interface.

## 🚀 Features
- **Pre-trained Model:** Uses `runwayml/stable-diffusion-v1-5` from Hugging Face.
- **Prompt Engineering:** Supports both positive and negative prompts for high-precision image control.
- **Web UI:** Integrated with **Gradio** for an easy-to-use interactive interface.
- **GPU Accelerated:** Optimized to run on NVIDIA GPUs (T4) via PyTorch.

## 🛠️ Tech Stack
- **Language:** Python
- **Libraries:** `diffusers`, `transformers`, `accelerate`, `torch`
- **UI Framework:** `Gradio`
- **Platform:** Google Colab / Jupyter Notebook

## 📖 How to Run
1. Open the `.ipynb` notebook in Google Colab.
2. Change the Runtime to **GPU (T4)**.
3. Run the cells in order.
4. Click the Gradio public link to launch the web app!

## 🖼️ Example Result
*Prompt: "A futuristic cyberpunk city street in Tokyo, neon signs reflecting in rain puddles, 8k resolution"*

<img width="512" height="512" alt="image" src="https://github.com/user-attachments/assets/c622b95d-479f-42d4-9c92-9ae06d2d272a" />

## 📜 License
MIT License
