import os
from flask import Flask, render_template, request, redirect
from werkzeug.utils import secure_filename
from models import db, Resim

app = Flask(__name__)

ana_dizin = os.path.abspath(os.path.dirname(__file__))

yukleme_klasoru = os.path.join(ana_dizin, 'static', 'uploads')
veritabani_yolu = os.path.join(ana_dizin, 'galeri.db')

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + veritabani_yolu
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['YUKLEME_KLASORU'] = yukleme_klasoru

db.init_app(app)

if not os.path.exists(yukleme_klasoru):
    os.makedirs(yukleme_klasoru)

with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def anasayfa():
    if request.method == 'POST':
        try:
            gelen_dosya = request.files['dosya_sec']
            gelen_baslik = request.form['baslik_gir']

            if gelen_dosya:
                temiz_isim = secure_filename(gelen_dosya.filename)
                kayit_yeri = os.path.join(app.config['YUKLEME_KLASORU'], temiz_isim)
                gelen_dosya.save(kayit_yeri)

                yeni_resim = Resim(baslik=gelen_baslik, dosya_yolu=temiz_isim)
                db.session.add(yeni_resim)
                db.session.commit()
                return redirect('/')
        except Exception as hata:
            return f"Hata oluştu: {hata}"

    resimler = Resim.query.order_by(Resim.tarih.desc()).all()
    return render_template('index.html', resim_listesi=resimler)

if __name__ == '__main__':
    app.run(debug=True)