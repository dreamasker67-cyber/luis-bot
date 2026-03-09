from flask import Flask, request, jsonify
import google.generativeai as genai
import os

app = Flask(__name__)

# --- AYARLAR ---
GEMINI_KEY = "AIzaSyARuOX5HFBTECUbLMrS71Q8QlZXHY6TUUc" 
SAHIB_NOMRE = "994517892421" 

genai.configure(api_key=GEMINI_KEY)

# Luisin xarakteri
system_instruction = (
    "Sən Luis-sən, Əsgərin sadiq asistanısan. "
    "Samsung A10-dan idarə olunursan. "
    "Cavabların qısa və məntiqli olsun."
)

model = genai.GenerativeModel(
    model_name='gemini-1.5-flash',
    system_instruction=system_instruction
)

@app.route('/')
def home():
    return "Luis Sistemi Aktivdir! 🚀"

@app.route("/chat", methods=['POST'])
def chat():
    data = request.json
    msg = data.get("query", "")
    sender = data.get("sender", "")
    
    # Yalnız sənin nömrəndən gələn mesajlara cavab verir
    if SAHIB_NOMRE in str(sender):
        try:
            response = model.generate_content(msg)
            return jsonify({"replies": [{"message": response.text}]})
        except Exception as e:
            return jsonify({"replies": [{"message": f"Xəta: {str(e)}"}]})
    
    return jsonify({"replies": []})

if __name__ == "__main__":
    # Render üçün port ayarı
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
