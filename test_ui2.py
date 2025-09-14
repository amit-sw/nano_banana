from google import genai
from PIL import Image
from io import BytesIO

import streamlit as st

# Configure the client with your API key
client = genai.Client(api_key=st.secrets['GEMINI_API_KEY'])

def one_run():
    
    image = Image.open("last.png")
    st.image(image, caption="Original image")

    prompt = """Update the image to ..."""
    prompt = st.text_input("Nano prompt", value=prompt, label_visibility="collapsed")
    if st.button("Create"):

        # Call the API to generate content
        response = client.models.generate_content(
            model="gemini-2.5-flash-image-preview",
            contents=[prompt, image],
        )

        # The response can contain both text and image data.
        # Iterate through the parts to find and save the image.
        for part in response.candidates[0].content.parts:
            if part.text is not None:
                print(part.text)
            elif part.inline_data is not None:
                image = Image.open(BytesIO(part.inline_data.data))
                image.save("last.png")
                st.image(image, caption = "Updated image")
            
            
if __name__ == "__main__":
    one_run()