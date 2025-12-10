from flask import Flask, render_template, request, jsonify
from models import db, NPTDiet, ConversionHistory
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///npt.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    diets = NPTDiet.query.order_by(NPTDiet.name).all()
    return render_template('index.html', diets=diets)

@app.route('/api/calculate', methods=['POST'])
def calculate():
    data = request.json
    try:
        prescribed = NPTDiet.query.get(data['prescribed_key'])
        available = NPTDiet.query.get(data['available_key'])
        rate = float(data['rate'])
        duration = float(data['duration'])

        # Cálculos Matemáticos (Backend Python)
        prescribed_vol_total = rate * duration
        factor = prescribed_vol_total / prescribed.volume if prescribed.volume else 0
        
        # Nutrientes prescritos totais
        p_nutrients = {
            'amino_acids': prescribed.amino_acids * factor,
            'non_protein_kcal': prescribed.non_protein_kcal * factor,
            'lipids': prescribed.lipids * factor,
            'carbohydrates': prescribed.carbohydrates * factor,
            'na': prescribed.na * factor,
            'k': prescribed.k * factor,
            'mg': prescribed.mg * factor,
            'ca': prescribed.ca * factor,
            'po4': prescribed.po4 * factor
        }

        # Lógica de Equivalência (Priorizando Aminoácidos)
        if available.amino_acids > 0:
            final_volume = (p_nutrients['amino_acids'] / available.amino_acids) * available.volume
        else:
            final_volume = 0
            
        new_rate = final_volume / duration

        # Nutrientes da nova dieta
        avail_factor = final_volume / available.volume
        a_nutrients = {
            'amino_acids': available.amino_acids * avail_factor,
            'non_protein_kcal': available.non_protein_kcal * avail_factor,
            'lipids': available.lipids * avail_factor,
            'carbohydrates': available.carbohydrates * avail_factor,
            'na': available.na * avail_factor,
            'k': available.k * avail_factor,
            'mg': available.mg * avail_factor,
            'ca': available.ca * avail_factor,
            'po4': available.po4 * avail_factor
        }

        return jsonify({
            'success': True,
            'new_rate': round(new_rate, 1),
            'total_volume': round(final_volume, 1),
            'available_diet': available.to_dict(),
            'prescribed_diet': prescribed.to_dict(),
            'prescribed_nutrients': p_nutrients,
            'available_nutrients': a_nutrients,
            'duration': duration
        })

    except Exception as e:
        print(e)
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
