import requests
from PIL import Image
from io import BytesIO
API_KEY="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"

def generateinpaintingimage(prompt, image_path, mask_path):
    api_url="https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-inpainting"
    headers={"Authorization": f"Bearer{API_KEY}"}

    with open(image_path, "rb") as img_file:
        image_data=img_file.read()
    with open(mask_path, "rb") as mask_file:
        mask_data=mask_file.read()
    payload={"inputs", prompt}

    files={"image":("image.png", image_data, "image/png"),
           "mask":("mask.png", mask_data, "image/png")}
    
    response=requests.post(api_url, headers=headers, data=payload, files=files)
    if response.status_code==200:
        inpainted_image=Image.open(BytesIO(response.content))
        return inpainted_image
    else:
        raise Exception(f"request failed with this status code: {response.status_code}, {response.text}")
    
def main():
    print("welcome to the inpainting and restoration system!\n this activity allows you to restore or transform parts of an existing image.\n-just provide a base image, a mask indicating the areas to modify, and a text prompt describing the desired change!")
    print("- also, type 'exit' at any time to quit...\n")

    while True:
        prompt=input("Enter a desc for the inpainting or type exit or quit\n-")
        if prompt.lower()=="exit" or prompt.lower()=="quit":
            print("aww man\n ok fine see you later")
            break
        image_path=input("enter the path to the base image (for example: base_image.png)\n-")
        if image_path.lower()=="exit":
            print("aww mann ok fine see you later")
            break

        mask_path=input("enter the path to the mask image (for example: mask.png)\n-")
        if mask_path.lower()=="exit":
            print("aww mann ok fine see you later")
            break

        try:
            print("\nprocessing inpainting...\n-")
            result_image=generateinpaintingimage(prompt, image_path, mask_path)
            result_image.show()
            save=input("Do you want to save this?(y/n)\n-")
            if save=='y':
                file_name=input("ok, enter a name for the image file (example: base_image, with no extension)\n-")
                result_image.save(f"{file_name}.png")
                print(f"ok, image saved as '{file_name}.png'\n")
            print("-"*80+"\n")
        except Exception as e:
            print(f"An error occured: {e}\n-")

if __name__=="__main__":
    main()
    