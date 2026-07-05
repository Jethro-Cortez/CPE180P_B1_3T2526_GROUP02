import gradio as gr

def generate_caption(image):
    if image is None:
        return "Please upload an image."

    width, height = image.size

    if width > height:
        orientation = "landscape"
    elif height > width:
        orientation = "portrait"
    else:
        orientation = "square"

    return f"The uploaded image is a {orientation} image with a resolution of {width}x{height} pixels."

demo = gr.Interface(
    fn=generate_caption,
    inputs=gr.Image(type="pil", label="Upload Image"),
    outputs=gr.Textbox(label="Generated Caption"),
    title="Image Captioning System"
)

demo.launch(server_name="0.0.0.0", server_port=7860)