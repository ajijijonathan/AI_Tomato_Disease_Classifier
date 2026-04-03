import os
import openai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Supported languages
# OpenRouter API configuration (replace with your API key)
OPENROUTER_API_KEY = os.getenv('OPENROUTER_API_KEY')
if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY environment variable is not set. Please set it in your .env file.")
# Model id to use on OpenRouter. Make configurable by environment variable.
OPENROUTER_MODEL = os.getenv('OPENROUTER_MODEL', 'gpt-3.5-turbo')
from flask import Flask, request, jsonify, render_template
from keras.layers import TFSMLayer
from tensorflow.keras.preprocessing.image import load_img, img_to_array
import os
import tensorflow as tf
from io import BytesIO
from flask import redirect, url_for, flash
from werkzeug.utils import secure_filename

# Get the absolute base directory of the current file
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Initialize Flask app with absolute static folder path
STATIC_FOLDER = os.path.join(BASE_DIR, 'static')
app = Flask(__name__, static_folder=STATIC_FOLDER)

MODEL_PATH = os.path.join(BASE_DIR, 'models', 'my_tomato_model')  # Ensure correct directory
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model directory not found at {MODEL_PATH}")
model = TFSMLayer(MODEL_PATH, call_endpoint='serving_default')

# Supported languages
LANGUAGES = {
    'en': 'English',
    'ha': 'Hausa',
    'ig': 'Igbo',
    'yo': 'Yoruba',
    'pg': 'Pidgin'
}

# Simple translations for UI text (extend as needed)
TRANSLATIONS = {
    'Tomato Disease Classifier': {
        'en': 'Tomato Disease Classifier',
        'ha': 'Mai Gane Cututtukan Tumatir',
        'ig': 'Nyocha Ọrịa Tomato',
        'yo': 'Oluyẹwo Arun Tomati',
        'pg': 'Tomato Sickness Checker'
    },
    'Upload an image for prediction': {
        'en': 'Upload an image for prediction',
        'ha': 'Loda hoto don hasashe',
        'ig': 'Bulite onyonyo maka amụma',
        'yo': 'Po aworan fun asọtẹlẹ',
        'pg': 'Put foto make AI check am'
    },
    'Upload and Predict': {
        'en': 'Upload and Predict',
        'ha': 'Loda kuma hasashe',
        'ig': 'Bulite ma mee amụma',
        'yo': 'Po ati sọtẹlẹ',
        'pg': 'Put am, make AI yan you'
    },
    'Prediction': {
        'en': 'Prediction',
        'ha': 'Hasashe',
        'ig': 'Amụma',
        'yo': 'Asọtẹlẹ',
        'pg': 'Wetin AI think'
    },
    'Tips for Farmers': {
        'en': 'Tips for Farmers',
        'ha': 'Shawarwari ga manoma',
        'ig': 'Ndụmọdụ maka ndị ọrụ ugbo',
        'yo': 'Awọn imọran fun awọn agbe',
        'pg': 'Advice for Farmers'
    },
    'AI Chat for Farmers': {
        'en': 'AI Chat for Farmers',
        'ha': 'AI Chat ga manoma',
        'ig': 'AI Chat maka ndị ọrụ ugbo',
        'yo': 'AI Chat fun awọn agbe',
        'pg': 'AI Chat for Farmers'
    },
    'Contribute a local tomato image for AI training': {
        'en': 'Contribute a local tomato image for AI training',
        'ha': 'Aika hoto na tumatir don horar da AI',
        'ig': 'Nyefee onyonyo tomato mpaghara maka ọzụzụ AI',
        'yo': 'Fi aworan tomati agbegbe ranṣẹ fun ikẹkọ AI',
        'pg': 'Put your tomato foto make AI sabi more'
    },
    'Submit Image': {
        'en': 'Submit Image',
        'ha': 'Aika hoto',
        'ig': 'Nyefee onyonyo',
        'yo': 'Fi aworan ranṣẹ',
        'pg': 'Send foto'
    },
    'Label (e.g. disease name)': {
        'en': 'Label (e.g. disease name)',
        'ha': 'Alama (misali: sunan cuta)',
        'ig': 'Mkpado (d. aha ọrịa)',
        'yo': 'Aami (apẹẹrẹ: orukọ arun)',
        'pg': 'Wetin dey for foto (e.g. sickness name)'
    },
    'Ask a question...': {
        'en': 'Ask a question...',
        'ha': 'Tambayi tambaya...',
        'ig': 'Jụọ ajụjụ...',
        'yo': 'Beere ibeere...',
        'pg': 'Ask AI anything...'
    },
    'Send': {
        'en': 'Send',
        'ha': 'Aika',
        'ig': 'Zipu',
        'yo': 'Firanṣẹ',
        'pg': 'Send am'
    },
    'tips': {
        'en': [
            {'title': 'Bacterial Spot', 'desc': 'Avoid overhead watering and ensure crop rotation.'},
            {'title': 'Early Blight', 'desc': 'Prune lower leaves and treat early with fungicides.'},
            {'title': 'Late Blight', 'desc': 'Remove infected plants to limit spread.'}
        ],
        'ha': [
            {'title': 'Cututtukan Kwayoyin', 'desc': 'Guja shayar da ruwa daga sama kuma tabbatar da jujjuyawar amfanin ƙasa.'},
            {'title': 'Cututtukan Farko', 'desc': 'Gyara ƙananan ganye kuma yi maganin farko da maganin naman kwayoyin.'},
            {'title': 'Cututtukan Marigo', 'desc': 'Cire shuke-shuken da suka kamu don iyakance yaduwa.'}
        ],
        'ig': [
            {'title': 'Ọrịa Bakteria', 'desc': 'Zere ịgba mmiri n\'elu na ntụgharị ihe ọkụkụ.'},
            {'title': 'Ọrịa Mbụ', 'desc': 'Belata akwụkwọ ala ma gwọọ mbụ na ọgwụ nje.'},
            {'title': 'Ọrịa Ọgwụgwụ', 'desc': 'Wepụ osisi ndị metụtara iji belata mgbasa.'}
        ],
        'yo': [
            {'title': 'Aarun Bakteria', 'desc': 'Yago fun omi lati oke ati rii daju yi awọn irugbin pada.'},
            {'title': 'Aarun Ibẹrẹ', 'desc': 'Ge awọn ewe isalẹ ki o si tọju ni kutukutu pẹlu oogun fungus.'},
            {'title': 'Aarun Pẹ', 'desc': 'Yọ awọn irugbin ti o ni arun kuro lati dinku itankale.'}
        ],
        'pg': [
            {'title': 'Bacterial Spot', 'desc': 'No water from top, make sure change crops.'},
            {'title': 'Early Blight', 'desc': 'Cut low leaves, treat early with fungicide.'},
            {'title': 'Late Blight', 'desc': 'Remove sick plants to stop spread.'}
        ]
    }
}

# Define class labels
class_labels = [
    'Bacterial_spot', 'Early_blight', 'Late_blight', 'Leaf_Mold',
    'Septoria_leaf_spot', 'Spider_mites_Two-spotted_spider_mite',
    'Target_Spot', 'Tomato_healthy', 'Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato_mosaic_virus'
]

@app.route('/')
def index():
    lang = request.args.get('lang', 'en')
    if lang not in LANGUAGES:
        lang = 'en'
    return render_template('index.html', lang=lang, translations=TRANSLATIONS)
@app.route('/collect-image', methods=['POST'])
def collect_image():
    """Collect local images for dataset building (local storage only)."""
    if 'localImage' not in request.files:
        flash('No file part')
        return redirect(url_for('index'))
    file = request.files['localImage']
    label = request.form.get('label', 'unknown')
    if file.filename == '':
        flash('No selected file')
        return redirect(url_for('index'))
    if file:
        filename = secure_filename(file.filename)
        save_dir = os.path.join(BASE_DIR, 'collected_images', label)
        os.makedirs(save_dir, exist_ok=True)
        file.save(os.path.join(save_dir, filename))
        flash('Image successfully uploaded for dataset!')
        return redirect(url_for('index'))
@app.route('/ai-chat', methods=['POST'])
def ai_chat():
    """Handle AI chat using OpenRouter API."""
    user_message = request.json.get('message', '')
    lang = request.json.get('lang', 'en')
    if not user_message:
        return jsonify({'response': 'No message provided.'}), 400
    # OpenRouter API call (compatible with OpenAI API)
    try:
        import requests
        headers = {
            "Authorization": f"Bearer {OPENROUTER_API_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": OPENROUTER_MODEL,
            "messages": [
                {"role": "system", "content": "You are an agricultural assistant for tomato farmers. Reply in " + LANGUAGES.get(lang, 'English')},
                {"role": "user", "content": user_message}
            ]
        }
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json=payload
        )
        # Parse JSON safely and handle multiple possible response shapes from OpenRouter
        try:
            data = response.json()
        except Exception:
            return jsonify({'response': 'Error: non-JSON response from AI service', 'status_code': response.status_code}), 502

        # If the API returned an error payload, return it
        if response.status_code >= 400:
            # Try to include useful info for debugging
            err_msg = data.get('error') or data.get('message') or str(data)
            # If the error indicates an invalid model id, provide actionable guidance
            if isinstance(err_msg, str) and ('not a valid model' in err_msg or 'Invalid model' in err_msg or 'is not a valid model' in err_msg):
                suggestion = (
                    f"The model id '{OPENROUTER_MODEL}' appears invalid. "
                    "Set the environment variable OPENROUTER_MODEL to a valid model id supported by your OpenRouter account, "
                    "for example: setx OPENROUTER_MODEL \"gpt-4o-mini\" (or whatever model your provider offers)."
                )
                return jsonify({'response': f'AI service error: {err_msg}', 'suggestion': suggestion, 'raw': data}), 502
            return jsonify({'response': f'AI service error: {err_msg}', 'raw': data}), 502

        answer = None

        # Common OpenAI-like shape: choices -> [ { message: { content: ... } } ]
        try:
            choices = data.get('choices')
            if isinstance(choices, list) and len(choices) > 0:
                first = choices[0]
                # message.content (chat completions)
                if isinstance(first, dict) and 'message' in first and isinstance(first['message'], dict):
                    answer = first['message'].get('content')
                # older completions: text
                elif isinstance(first, dict) and 'text' in first:
                    answer = first.get('text')
        except Exception:
            answer = None

        # OpenRouter may also return results/output in different keys; try common alternatives
        if not answer:
            # top-level 'output' or 'result' keys
            if 'output' in data:
                out = data['output']
                if isinstance(out, list) and len(out) > 0:
                    # try to extract text-like content
                    if isinstance(out[0], dict):
                        # some providers use out[0].get('content') or out[0].get('text')
                        answer = out[0].get('content') or out[0].get('text')
                    elif isinstance(out[0], str):
                        answer = out[0]
            elif 'result' in data:
                r = data['result']
                if isinstance(r, dict):
                    answer = r.get('content') or r.get('text')

        # Fallback: if still no answer, try to find any string in the first level values
        if not answer:
            for k, v in data.items():
                if isinstance(v, str) and len(v) > 0:
                    answer = v
                    break

        if not answer:
            # Give the caller useful debug information instead of a KeyError
            return jsonify({'response': 'AI returned an unexpected response format', 'keys': list(data.keys()), 'raw_sample': data}), 502

        return jsonify({'response': answer})
    except Exception as e:
        return jsonify({'response': f'Error: {str(e)}'}), 500

@app.route('/predict', methods=['POST'])
def predict():
    """Handle image upload and prediction."""
    if 'image' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    try:
        # Convert the uploaded file to a file-like object
        img = load_img(BytesIO(file.read()), target_size=(150, 150))  # Match model input size
        img_array = img_to_array(img) / 255.0
        img_array = tf.expand_dims(img_array, 0)

        # Make prediction using TFSMLayer (call as function)
        predictions = model(img_array)
        # If output is a dict, get the first value
        if isinstance(predictions, dict):
            output = predictions.get('outputs')
            if output is None:
                output = list(predictions.values())[0]
        else:
            output = predictions
        output = output.numpy()
        predicted_index = int(tf.argmax(output[0]).numpy())
        predicted_label = class_labels[predicted_index]

        return jsonify({'class': predicted_label, 'confidence': float(tf.reduce_max(output[0]) * 100)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.secret_key = 'your_secret_key'  # Needed for flash messages
    app.run(debug=True, host='0.0.0.0', port=8080)
