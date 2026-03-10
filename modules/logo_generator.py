from diffusers import StableDiffusionPipeline
import torch

pipe = StableDiffusionPipeline.from_pretrained(
    "stabilityai/stable-diffusion-xl-base-1.0",
    torch_dtype=torch.float16
)

pipe.to("cuda" if torch.cuda.is_available() else "cpu")


def generate_logo(prompt):

    image = pipe(prompt).images[0]

    return image