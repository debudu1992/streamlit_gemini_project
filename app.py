import streamlit as st
from appi_calling import note_generator, audio_transcription, quiz_generator

from PIL import Image

##Title
st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 2 images to generate Note summary and Quizes")

st.divider()

with st.sidebar:
    st.header("Controls")

    ## Image
    images=st.file_uploader(
        "Upload the photos of your note",
        type=['jpg','jpeg', 'png'],
        accept_multiple_files=True
              
    )
    pil_images = []

    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

    if images:
        if len(images)>2:
            st.error("Upload at max 2 images")

        else:
            st.subheader("Uploaded Images")
            col = st.columns(len(images)) ## crate col equal to no. of images          

            for i,img in enumerate(images):
                with col[i]:
                    st.image(img)

    #difficulty
    selected_option= st.selectbox(
        "Enter the difficulty of your quiz",
        ("Easy", "Medium", "Hard"),
        index=None

    )
    
    # if selected_option: # it is covered at the pressed section
    #     st.markdown(f"You selected **{selected_option}** as difficulty of your quiz" )
    # else:
    #     st.error("You must select a difficulty")

    pressed = st.button("Click the button to initiate AI", type="primary")

if pressed:
    if not images:
        st.error('you must upload 1 image')
    if not selected_option:
        st.error("You must select a difficulty")
    
    if images and selected_option:

        #note
        with st.container(border=True):
            st.subheader("Your Note")
            # the below portion will be replace by api call

            with st.spinner("AI is writing notes for you"):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)

        #Audio transcript
        with st.container(border=True):
            st.subheader("Audio Transcription")
            # the below portion will be replace by api call
            with st.spinner("AI is generating audio transcript for you"):
               
               # clearing the markdown
               generated_notes = generated_notes.replace("#","")
               generated_notes = generated_notes.replace("*","")
               generated_notes = generated_notes.replace("-","")
               generated_notes = generated_notes.replace("'","")
               generated_notes = generated_notes.replace("","")

               audio_transcript = audio_transcription(generated_notes)
               st.audio(audio_transcript)

        #quiz
        with st.container(border=True):
            st.subheader(f"Quiz({selected_option}) Difficulty")
            # the below portion will be replace by api call
            with st.spinner("AI is generating the quizes"):
                quizes = quiz_generator(pil_images, selected_option)

                st.markdown(quizes)


