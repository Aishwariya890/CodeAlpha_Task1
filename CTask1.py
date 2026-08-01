import os
from deep_translator import GoogleTranslator
from gtts import gTTS
import gradio as gr

# Language mapping for the UI
LANGUAGES = {
    "Auto Detect": "auto",
    "English": "en",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Italian": "it",
    "Hindi": "hi",
    "Chinese (Simplified)": "zh-CN",
    "Japanese": "ja",
    "Arabic": "ar",
    "Portuguese": "pt"
}

def translate_and_speak(text, src_lang, target_lang):
    if not text or not text.strip():
        return "", None
    
    try:
        src_code = LANGUAGES[src_lang]
        target_code = LANGUAGES[target_lang]
        
        # Perform translation
        translator = GoogleTranslator(source=src_code, target=target_code)
        translated_text = translator.translate(text)
        
        # Generate speech audio file
        tts = gTTS(text=translated_text, lang=target_code if target_code != 'auto' else 'en')
        audio_path = "translated_speech.mp3"
        tts.save(audio_path)
        
        return translated_text, audio_path
    except Exception as e:
        return f"Error during translation: {str(e)}", None

# Construct the Gradio Interface
with gr.Blocks(title="CodeAlpha Language Translator") as demo:
    gr.Markdown("# 🌐 CodeAlpha AI Language Translation Tool")
    gr.Markdown("Translate text between languages and play back the audio result.")
    
    with gr.Row():
        with gr.Column():
            src_dropdown = gr.Dropdown(
                choices=list(LANGUAGES.keys()), 
                value="Auto Detect", 
                label="Source Language"
            )
            input_text = gr.Textbox(
                lines=5, 
                placeholder="Enter text to translate...", 
                label="Input Text"
            )
            translate_btn = gr.Button("Translate", variant="primary")
            
        with gr.Column():
            target_dropdown = gr.Dropdown(
                choices=[lang for lang in LANGUAGES.keys() if lang != "Auto Detect"], 
                value="Spanish", 
                label="Target Language"
            )
            output_text = gr.Textbox(
                lines=5, 
                label="Translated Text"
            
            )
            audio_output = gr.Audio(
                label="Text-to-Speech", 
                type="filepath"
            )
    
    # Action trigger
    translate_btn.click(
        fn=translate_and_speak,
        inputs=[input_text, src_dropdown, target_dropdown],
        outputs=[output_text, audio_output]
    )

if __name__ == "__main__":
    demo.launch()