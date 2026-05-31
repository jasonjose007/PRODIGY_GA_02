# ==============================================================================
# PROJECT: AI Image Generator with Pre-trained Stable Diffusion
# ==============================================================================

# 1. INSTALL DEPENDENCIES
# These libraries are required to run the model and the web interface
!pip install diffusers transformers accelerate gradio

import torch
from diffusers import StableDiffusionPipeline
import gradio as gr

# 2. LOAD THE PRE-TRAINED MODEL
print("Loading AI model... This may take a few minutes.")
model_id = "runwayml/stable-diffusion-v1-5"

# We use float16 to save memory and speed up generation on the GPU
pipe = StableDiffusionPipeline.from_pretrained(
    model_id, 
    torch_dtype=torch.float16
)
pipe = pipe.to("cuda") # Sends the model to the GPU
print("Model loaded successfully!")

# 3. IMAGE GENERATION FUNCTION
def generate_image(prompt, negative_prompt):
    """
    Function to take text prompts and return a generated image
    """
    print(f"Generating image for: {prompt}")
    
    # The AI generates the image here
    image = pipe(
        prompt=prompt, 
        negative_prompt=negative_prompt, 
        num_inference_steps=30, 
        guidance_scale=7.5
    ).images[0]
    
    return image

# 4. BUILDING THE WEB USER INTERFACE (UI)
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🎨 AI Image Generator")
    gr.Markdown("Created with Stable Diffusion and Gradio. Enter your prompt to create art!")
    
    with gr.Row():
        with gr.Column():
            # Input fields
            prompt_input = gr.Textbox(
                label="What do you want to see?", 
                placeholder="e.g. A majestic floating castle in the sky, digital art, 8k",
                lines=3
            )
            neg_prompt_input = gr.Textbox(
                label="What to avoid (Negative Prompt)", 
                value="blurry, distorted, low quality, low resolution, grainy, watermark, text, deformed",
                lines=2
            )
            generate_btn = gr.Button("🚀 Generate Image", variant="primary")
        
        with gr.Column():
            # Output field
            image_output = gr.Image(label="Generated Result")

    # Linking the button to the function
    generate_btn.click(
        fn=generate_image, 
        inputs=[prompt_input, neg_prompt_input], 
        outputs=image_output
    )

# 5. LAUNCH THE APP
# share=True creates a public URL you can share with others
demo.launch(share=True)
