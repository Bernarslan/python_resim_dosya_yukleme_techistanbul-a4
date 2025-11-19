from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Resim(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    baslik = db.Column(db.String(100))          
    dosya_yolu = db.Column(db.String(200))      
    tarih = db.Column(db.DateTime, default=datetime.now) 

    def __repr__(self):
        return f"<Resim {self.baslik}>"

