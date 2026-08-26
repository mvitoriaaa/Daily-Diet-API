from datetime import datetime

from flask import Flask, request, jsonify

from database import db
from models.meal import Meal

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///daily_diet.db'

db.init_app(app)


def parse_date_time(value):
    """Converte uma string ISO em datetime. Retorna None se não vier nada."""
    if not value:
        return None
    try:
        return datetime.fromisoformat(value)
    except (ValueError, TypeError):
        return None


@app.route('/meals', methods=['POST'])
def create_meal():
    data = request.get_json()

    if not data or not data.get("name"):
        return jsonify({"message": "O campo 'name' é obrigatório"}), 400

    new_meal = Meal(
        name=data["name"],
        description=data.get("description", ""),
        date_time=parse_date_time(data.get("date_time")) or datetime.now(),
        is_on_diet=data.get("is_on_diet", False),  # se a refeição está dentro da dieta ou não
    )
    db.session.add(new_meal)
    db.session.commit()
    return jsonify({"message": "Refeição registrada com sucesso!", "id": new_meal.id}), 201


@app.route('/meals', methods=['GET'])
def get_meals():
    meals = Meal.query.all()
    return jsonify({
        "meals": [meal.to_dict() for meal in meals],
        "total_meals": len(meals)
    })


@app.route('/meals/<int:meal_id>', methods=['GET'])
def get_meal(meal_id):
    meal = db.session.get(Meal, meal_id)
    if not meal:
        return jsonify({"message": "Refeição não encontrada"}), 404
    return jsonify(meal.to_dict())  # retorna a refeição encontrada


@app.route('/meals/<int:meal_id>', methods=['PUT'])
def update_meal(meal_id):
    meal = db.session.get(Meal, meal_id)
    if not meal:
        return jsonify({"message": "Refeição não encontrada"}), 404

    data = request.get_json()
    meal.name = data.get("name", meal.name)
    meal.description = data.get("description", meal.description)
    if data.get("date_time"):
        meal.date_time = parse_date_time(data["date_time"]) or meal.date_time
    meal.is_on_diet = data.get("is_on_diet", meal.is_on_diet)

    db.session.commit()
    return jsonify({"message": "Refeição atualizada com sucesso!"})  # atualização da refeição


@app.route('/meals/<int:meal_id>', methods=['DELETE'])
def delete_meal(meal_id):
    meal = db.session.get(Meal, meal_id)
    if not meal:
        return jsonify({"message": "Refeição não encontrada"}), 404

    db.session.delete(meal)
    db.session.commit()
    return jsonify({"message": "Refeição deletada com sucesso!"})  # deleção da refeição


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
