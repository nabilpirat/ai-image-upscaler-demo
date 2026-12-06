import argparse
from pathlib import Path
from PIL import Image, ImageFilter

def upscale(input_path: Path, output_path: Path, scale: int = 4, sharpen: bool = True):
    img = Image.open(input_path).convert('RGB')
    new_size = (img.width * scale, img.height * scale)
    upscaled = img.resize(new_size, Image.Resampling.LANCZOS)
    if sharpen:
        upscaled = upscaled.filter(ImageFilter.UnsharpMask(radius=1.2, percent=120, threshold=3))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    upscaled.save(output_path, quality=95)
    return new_size

def main():
    parser = argparse.ArgumentParser(description='Local AI-style image upscaler demo')
    parser.add_argument('input', type=Path, help='Input image path')
    parser.add_argument('-o', '--output', type=Path, default=None, help='Output image path')
    parser.add_argument('-s', '--scale', type=int, choices=[2, 3, 4], default=4, help='Upscale factor (default: 4)')
    parser.add_argument('--no-sharpen', action='store_true', help='Disable unsharp mask')
    args = parser.parse_args()

    input_path = args.input
    if not input_path.exists():
        raise FileNotFoundError(f'Input image not found: {input_path}')

    suffix = input_path.suffix or '.png'
    output_path = args.output or input_path.with_name(f'{input_path.stem}_x{args.scale}{suffix}')
    new_size = upscale(input_path, output_path, args.scale, not args.no_sharpen)
    print(f'Upscaled {input_path} -> {output_path} ({new_size[0]}x{new_size[1]})')

if __name__ == '__main__':
    main()
