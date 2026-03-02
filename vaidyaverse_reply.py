import os
from gtts import gTTS
import subprocess
import platform


def play_audio(output_filepath):
    os_name = platform.system()

    if os_name == "Darwin":
        subprocess.run(["afplay", output_filepath])
    elif os_name == "Windows":
        subprocess.run([
            "powershell",
            "-c",
            f'(New-Object Media.SoundPlayer "{output_filepath}").PlaySync();'
        ])
    elif os_name == "Linux":
        subprocess.run(["aplay", output_filepath])


def text_to_speech_with_gtts(input_text, output_filepath, language="en"):

    audioobj = gTTS(
        text=input_text,
        lang=language,
        slow=False
    )

    audioobj.save(output_filepath)
    play_audio(output_filepath)

    return output_filepath
