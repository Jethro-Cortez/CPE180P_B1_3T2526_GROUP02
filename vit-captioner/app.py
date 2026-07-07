import gradio as gr
from PIL import Image
import torch
from transformers import AutoProcessor, AutoModelForCausalLM

model_name = "microsoft/git-base-coco"

processor = AutoProcessor.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)

device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)

def generate_caption(image):
    if image is None:
        return "Please upload an image."

    image = image.convert("RGB")

    inputs = processor(images=image, return_tensors="pt").to(device)

    generated_ids = model.generate(
        pixel_values=inputs.pixel_values,
        max_length=30
    )

    caption = processor.batch_decode(generated_ids, skip_special_tokens=True)[0]
    return caption

demo = gr.Interface(
    fn=generate_caption,
    inputs=gr.Image(type="pil", label="Upload Image"),
    outputs=gr.Textbox(label="Generated Caption"),
    title="Image Captioning System"
)

demo.launch(server_name="0.0.0.0", server_port=7860, inbrowser=True)
