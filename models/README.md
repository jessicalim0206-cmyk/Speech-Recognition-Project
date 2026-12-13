# Models

The app uses `faster-whisper-small` (about 486 MB) for both English and Indonesian.
It is downloaded automatically on the first run into `models/faster-whisper-small`.

Manual download:

    huggingface-cli download Systran/faster-whisper-small --local-dir models/faster-whisper-small

The model files are not stored in this repository (they are listed in .gitignore).
