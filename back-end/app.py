from flask import Flask, request, jsonify
from flask_cors import CORS
import pretty_midi
import os

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload', methods=['POST'])
def upload_midi():
    file = request.files['file']
    path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(path)

    chords = generate_chords(path)
    return jsonify({'chords': chords})

def generate_chords(midi_path):
    midi_data = pretty_midi.PrettyMIDI(midi_path)
    melody_notes = []

    for instrument in midi_data.instruments:
        if not instrument.is_drum:
            for note in instrument.notes:
                melody_notes.append(note.pitch)
                print(f"Note: {note.pitch}, Start: {note.start}, End: {note.end}")

    # Just for debugging: print all notes
    print("All melody notes:", melody_notes)

    # Dummy logic: return simple chords
    chords = []
    for pitch in melody_notes[:4]:  # Just use first 4 notes
        root = pitch % 12
        chord = [root, (root + 4) % 12, (root + 7) % 12]
        chords.append(chord)

    return chords

if __name__ == '__main__':
    app.run(port=5000)