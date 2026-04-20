import streamlit as st
from PIL import Image

from api_calling import note_generator, audio_transcription, quiz_generator

st.title("Note Summary and Quizz Generator")
st.markdown("Upload upto 3 images to generate note summery and quizz")
st.divider()

with st.sidebar:
    st.header("Controls")

    # images

    images=st.file_uploader(
        "Upload photos of your note",
        type=['jpg', 'jpeg','png'],
        accept_multiple_files=True
    )

    pil_images =[]

    for img in  images:
        pil_img=Image.open(img)
        pil_images.append(pil_img)

    if images:
        if len(images)>3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Image Uploaded")
            
            col = st.columns(len(images))

            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)

    #difficulty
    selected_option=st.selectbox(
        "Enter Difficulty Level",
        ("Easy", "Medium", "Hard"),
        index = None
    )


    btn = st.button("Click the button to initiate AI", type="primary")

if btn:
    if not images:
        st.error("You Must Upload 1 image")
    if not selected_option:
        st.error("Must select a Difficulty Level")
    
    if images and selected_option:

        #note

        with st.container(border=True):
            st.subheader("Your Note")

            #it will be replaced by API call
            with st.spinner("AI is writing notes for you"):
                generated_note=note_generator(pil_images)
                st.markdown(generated_note)

        #audio

        with st.container(border=True):
            st.subheader("Audio Transcription")

            with st.spinner("AI is generating a speech"):
                generated_note = generated_note.replace("#"," ")
                generated_note = generated_note.replace("*"," ")
                generated_note = generated_note.replace("-"," ")
                generated_note = generated_note.replace("'"," ")
                generated_note = generated_note.replace("\""," ")
                audio_transcript = audio_transcription(generated_note)
                st.audio(audio_transcript)

        #quiz

        with st.container(border=True):
            st.subheader(f"Quiz- (**{selected_option}**)")
            with st.spinner("Generating Quiz"):
                quizes = quiz_generator(pil_images, selected_option)
                st.text(quizes)