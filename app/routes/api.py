from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user

api_bp = Blueprint('api', __name__)


@api_bp.route('/analytics/spending')
@login_required
def analytics_spending():
    from app.services.analytics_service import AnalyticsService
    date_range = request.args.get('date_range', 'last_12m')
    data = AnalyticsService.get_spending_by_category(current_user.id, date_range)
    return jsonify(data)


@api_bp.route('/analytics/points')
@login_required
def analytics_points():
    from app.services.analytics_service import AnalyticsService
    date_range = request.args.get('date_range', 'last_12m')
    data = AnalyticsService.get_points_by_month(current_user.id, date_range)
    return jsonify(data)
