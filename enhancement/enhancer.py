import torch
import cv2
import numpy as np
from PIL import Image
from torchvision import transforms
from pathlib import Path

from enhancement.model import enhance_net_nopool


BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "models" / "Epoch99.pth"

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")


class NightImageEnhancer:

    def __init__(self):

        self.model = enhance_net_nopool().to(DEVICE)

        checkpoint = torch.load(
            MODEL_PATH,
            map_location=DEVICE,
            weights_only=True
        )

        self.model.load_state_dict(checkpoint)
        self.model.eval()

        self.transform = transforms.ToTensor()

        print("Zero-DCE model loaded successfully!")
        print("Using device:", DEVICE)

    def enhance(self, image_path, output_path):

        image = Image.open(image_path).convert("RGB")

        original_size = image.size

        image_tensor = self.transform(image).unsqueeze(0).to(DEVICE)

        with torch.no_grad():

            _, enhanced_image, _ = self.model(image_tensor)

        enhanced_image = torch.clamp(enhanced_image, 0, 1)

        enhanced_image = enhanced_image.squeeze(0).cpu()

        enhanced_image = transforms.ToPILImage()(enhanced_image)

        enhanced_image = enhanced_image.resize(original_size)

        enhanced_image.save(output_path)

        return output_path
