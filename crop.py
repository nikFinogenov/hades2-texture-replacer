from PIL import Image

def crop_image(
    input_path: str,
    output_path: str,
    x: int,
    y: int,
    width: int,
    height: int
):
    # Open the PNG image
    img = Image.open(input_path)

    # Calculate crop box (left, upper, right, lower)
    crop_box = (x, y, x + width, y + height)

    # Crop region
    cropped = img.crop(crop_box)

    # Save result
    cropped.save(output_path)
    print(f"Cropped image saved to: {output_path}")


# Example usage:
crop_image(
    input_path="C:\\Program Files (x86)\\Steam\\steamapps\\common\\Hades II\\Content\\Packages\\1080p\\Hephaestus\\textures\\atlases\\Hephaestus_HephaestusGlint00.png",
    output_path="output.png",
    x=1840,        # top-left X
    y=806,         # top-left Y
    width=130,
    height=23
)
