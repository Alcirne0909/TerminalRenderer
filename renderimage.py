from renderengine import renderer
from PIL import Image
def renderImage(imagename):
    currentRenderer = renderer()
    currentRenderer.image = Image.open(f"images/{imagename}").convert("RGB")
    currentRenderer.renderImage()
