from flask import Flask, request, jsonify, send_from_directory
import os
from werkzeug.utils import secure_filename
from datetime import datetime
import traceback
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
# 🔹 กำหนดโฟลเดอร์แบบ full path เพื่อหลีกเลี่ยง PermissionError บน Windows
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# API รับไฟล์
@app.route('/upload', methods=['POST'])
def upload_file():
    try:
        if 'image' not in request.files:
            return jsonify({'error': 'No file part'}), 400

        file = request.files['image']
        if file.filename == '':
            return jsonify({'error': 'No selected file'}), 400

        # 🔹 ใช้ secure_filename + timestamp
        filename = datetime.now().strftime("%Y%m%d%H%M%S_") + secure_filename(file.filename)
        file_path = os.path.join(UPLOAD_FOLDER, filename)

        # 🔹 save ไฟล์
        file.save(file_path)

        # 🔹 URL ผ่าน ngrok (เปลี่ยนให้ตรงกับ URL ของคุณ)
        file_url = f"https://8ac09bc9bda4.ngrok-free.app/uploads/{filename}"
        return jsonify({'fileName': filename, 'fileUrl': file_url})

    except Exception as e:
        traceback.print_exc()  # แสดง error แบบละเอียด
        return jsonify({'error': str(e)}), 500

# ให้เข้าถึงไฟล์ได้ผ่าน URL
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    try:
        return send_from_directory(UPLOAD_FOLDER, filename)
    except Exception as e:
        traceback.print_exc()
        return jsonify({'error': str(e)}), 404

if __name__ == '__main__':
    # 🔹 เพิ่ม debug=True เพื่อดู error แบบ real-time
    app.run(host='0.0.0.0', port=5000, debug=True)
