from flask import Blueprint, render_template, request, abort
from app.services.vehicle_service import get_vehicles, get_vehicle_by_id
from app.services.recommendations import rank_vehicles

bp = Blueprint('main', __name__)


@bp.get('/')
def index():
    filters = {key: request.args.get(key, '').strip() for key in
               ('make', 'model', 'location', 'min_price', 'max_price', 'min_year', 'max_year')}
    vehicles, error = get_vehicles(filters)
    return render_template('index.html', vehicles=vehicles, filters=filters, db_error=error)


@bp.get('/vehicle/<int:vehicle_id>')
def vehicle_detail(vehicle_id):
    vehicle, error = get_vehicle_by_id(vehicle_id)
    if error:
        return render_template('vehicle_detail.html', vehicle=None, db_error=error), 503
    if vehicle is None:
        abort(404)
    return render_template('vehicle_detail.html', vehicle=vehicle, db_error=None)


@bp.get('/compare')
def compare():
    ids = request.args.getlist('id', type=int)
    if not ids or len(ids) > 4:
        return render_template('compare.html', vehicles=[], db_error=None,
                               notice='Select between one and four vehicle IDs.')
    vehicles, error = get_vehicles({'ids': ids})
    return render_template('compare.html', vehicles=vehicles, db_error=error, notice=None)


@bp.route('/recommend', methods=['GET', 'POST'])
def recommend():
    preferences = {key: request.values.get(key, '').strip() for key in
                   ('budget', 'min_year', 'fuel_type', 'transmission')}
    vehicles, error = get_vehicles({})
    ranked = rank_vehicles(vehicles, preferences) if not error else []
    return render_template('recommend.html', vehicles=ranked, preferences=preferences, db_error=error)
