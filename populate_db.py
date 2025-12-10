from app import app, db
from models import NPTDiet

npt_database = {
    'kabiven_900_1026': {'name':'Kabiven 900 kcal','volume':1026,'amino_acids':34,'nitrogen':5.4,'lipids':40,'carbohydrates':100,'total_kcal':900,'non_protein_kcal':800,'na':32,'k':24,'mg':4,'ca':2,'po4':10,'osmolarity':1060,'access':'Central'},
    'kabiven_1400_1540': {'name':'Kabiven 1400 kcal','volume':1540,'amino_acids':51,'nitrogen':8.1,'lipids':60,'carbohydrates':150,'total_kcal':1400,'non_protein_kcal':1200,'na':48,'k':36,'mg':6,'ca':3,'po4':15,'osmolarity':1060,'access':'Central'},
    'kabiven_1900_2053': {'name':'Kabiven 1900 kcal','volume':2053,'amino_acids':68,'nitrogen':10.8,'lipids':80,'carbohydrates':200,'total_kcal':1900,'non_protein_kcal':1600,'na':64,'k':48,'mg':8,'ca':4,'po4':20,'osmolarity':1060,'access':'Central'},
    'kabiven_2300_2566': {'name':'Kabiven 2300 kcal','volume':2566,'amino_acids':85,'nitrogen':13.5,'lipids':100,'carbohydrates':250,'total_kcal':2300,'non_protein_kcal':2000,'na':80,'k':60,'mg':10,'ca':5,'po4':25,'osmolarity':1060,'access':'Central'},
    'kabiven_p_1000_1440': {'name':'Kabiven Peripheral 1000 kcal','volume':1440,'amino_acids':34,'nitrogen':5.4,'lipids':51,'carbohydrates':97,'total_kcal':1000,'non_protein_kcal':900,'na':32,'k':24,'mg':4,'ca':2,'po4':11,'osmolarity':750,'access':'Periférico'},
    'kabiven_p_1400_1920': {'name':'Kabiven Peripheral 1400 kcal','volume':1920,'amino_acids':45,'nitrogen':7.2,'lipids':68,'carbohydrates':130,'total_kcal':1400,'non_protein_kcal':1200,'na':43,'k':32,'mg':5.3,'ca':2.7,'po4':14,'osmolarity':750,'access':'Periférico'},
    'kabiven_p_1700_2400': {'name':'Kabiven Peripheral 1700 kcal','volume':2400,'amino_acids':57,'nitrogen':9,'lipids':85,'carbohydrates':162,'total_kcal':1700,'non_protein_kcal':1500,'na':53,'k':40,'mg':6.7,'ca':3.3,'po4':18,'osmolarity':750,'access':'Periférico'},
    'smof_1100_986': {'name':'SmofKabiven 1100 kcal','volume':986,'amino_acids':50.3,'nitrogen':7.9,'lipids':37.5,'carbohydrates':125.2,'total_kcal':1100,'non_protein_kcal':900,'na':40.4,'k':29.6,'mg':5,'ca':2.5,'po4':12.8,'osmolarity':1500,'access':'Central'},
    'smof_1600_1477': {'name':'SmofKabiven 1600 kcal','volume':1477,'amino_acids':75.3,'nitrogen':11.8,'lipids':56.1,'carbohydrates':187.6,'total_kcal':1600,'non_protein_kcal':1300,'na':60.6,'k':44.3,'mg':7.5,'ca':3.7,'po4':19.2,'osmolarity':1500,'access':'Central'},
    'smof_2200_1970': {'name':'SmofKabiven 2200 kcal','volume':1970,'amino_acids':100.5,'nitrogen':15.8,'lipids':74.9,'carbohydrates':250.2,'total_kcal':2200,'non_protein_kcal':1800,'na':80.8,'k':59.1,'mg':10,'ca':4.9,'po4':25.6,'osmolarity':1500,'access':'Central'},
    'smof_2700_2463': {'name':'SmofKabiven 2700 kcal','volume':2463,'amino_acids':125.6,'nitrogen':19.7,'lipids':93.6,'carbohydrates':312.8,'total_kcal':2700,'non_protein_kcal':2200,'na':101,'k':73.9,'mg':12.6,'ca':6.2,'po4':32,'osmolarity':1500,'access':'Central'},
    'smof_p_800_1206': {'name':'SmofKabiven Peripheral 800 kcal','volume':1206,'amino_acids':38.6,'nitrogen':6.1,'lipids':33.8,'carbohydrates':85.6,'total_kcal':800,'non_protein_kcal':700,'na':30.2,'k':22.9,'mg':3.9,'ca':1.9,'po4':9.9,'osmolarity':850,'access':'Periférico'},
    'smof_p_1000_1448': {'name':'SmofKabiven Peripheral 1000 kcal','volume':1448,'amino_acids':46.3,'nitrogen':7.4,'lipids':40.5,'carbohydrates':102.8,'total_kcal':1000,'non_protein_kcal':800,'na':36.2,'k':27.5,'mg':4.6,'ca':2.3,'po4':11.9,'osmolarity':850,'access':'Periférico'},
    'smof_p_1300_1904': {'name':'SmofKabiven Peripheral 1300 kcal','volume':1904,'amino_acids':60.9,'nitrogen':9.7,'lipids':53.3,'carbohydrates':135.2,'total_kcal':1300,'non_protein_kcal':1100,'na':47.6,'k':36.2,'mg':6.1,'ca':3,'po4':15.6,'osmolarity':850,'access':'Periférico'}
}

def seed():
    with app.app_context():
        for key, data in npt_database.items():
            if not NPTDiet.query.get(key):
                diet = NPTDiet(key=key, **data)
                db.session.add(diet)
        db.session.commit()
        print(">>> Banco de dados populado com Sucesso!")

if __name__ == '__main__':
    seed()
