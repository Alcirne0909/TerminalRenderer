from renderengine import renderer
from PIL import Image
def renderImage(imagename):
    currentRenderer = renderer()
    currentRenderer.image = Image.open(imagename).convert("RGB")
    currentRenderer.DrawScreen()
