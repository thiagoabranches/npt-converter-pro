from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class NPTDiet(db.Model):
    __tablename__ = 'npt_diets'
    key = db.Column(db.String(50), primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    volume = db.Column(db.Float, nullable=False)
    access = db.Column(db.String(20), nullable=False)
    osmolarity = db.Column(db.Float)
    
    # Nutrientes
    amino_acids = db.Column(db.Float)
    nitrogen = db.Column(db.Float)
    lipids = db.Column(db.Float)
    carbohydrates = db.Column(db.Float)
    total_kcal = db.Column(db.Float)
    non_protein_kcal = db.Column(db.Float)
    na = db.Column(db.Float)
    k = db.Column(db.Float)
    mg = db.Column(db.Float)
    ca = db.Column(db.Float)
    po4 = db.Column(db.Float)

    def to_dict(self):
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

class ConversionHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    prescribed_diet = db.Column(db.String(100))
    available_diet = db.Column(db.String(100))
    rate = db.Column(db.Float)
    duration = db.Column(db.Float)
    timestamp = db.Column(db.DateTime, default=db.func.current_timestamp())
