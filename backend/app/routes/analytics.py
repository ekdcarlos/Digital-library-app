from flask import Blueprint, jsonify, request
from app import db
from app.models.usage_log import UsageLog
from app.models.resource import Resource
from app.models.user import User
from sqlalchemy import func
import jwt
import os

analytics_bp = Blueprint('analytics', __name__)

@analytics_bp.route('/stats', methods=['GET'])
def get_stats():
    # 1. Verify User and Check Role
    auth_header = request.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Bearer '):
        return jsonify({'error': 'Unauthorized'}), 401
    
    token = auth_header.split(' ')[1]
    try:
        data = jwt.decode(token, os.getenv('SECRET_KEY', 'dev-secret-key-change-me'), algorithms=['HS256'])
        if data.get('role') != 'admin':
            return jsonify({'error': 'Access denied. Admins only.'}), 403
    except:
        return jsonify({'error': 'Invalid token'}), 401

    # 2. Fetch Metrics
    total_searches = UsageLog.query.filter_by(action_type='search').count()
    total_saves = UsageLog.query.filter_by(action_type='save').count()
    total_users = User.query.count()
    total_resources = Resource.query.count()

    # 3. Top Search Queries (Format for Recharts: {name: 'query', count: 5})
    top_searches = db.session.query(
        UsageLog.query_text, func.count(UsageLog.query_text).label('count')
    ).filter(UsageLog.action_type == 'search').group_by(UsageLog.query_text).order_by(func.count(UsageLog.query_text).desc()).limit(5).all()
    
    top_searches_data = [{'name': s[0], 'count': s[1]} for s in top_searches if s[0]]

    # 4. Most Saved Resources (Format for Recharts: {name: 'title', count: 5})
    top_saved = db.session.query(
        UsageLog.resource_id, func.count(UsageLog.resource_id).label('count')
    ).filter(UsageLog.action_type == 'save').group_by(UsageLog.resource_id).order_by(func.count(UsageLog.resource_id).desc()).limit(5).all()

    top_saved_data = []
    for s in top_saved:
        res = Resource.query.get(s[0])
        if res:
            # Truncate long titles for the chart
            short_title = res.title[:20] + '...' if len(res.title) > 20 else res.title
            top_saved_data.append({'name': short_title, 'count': s[1]})

    return jsonify({
        'metrics': {
            'total_searches': total_searches,
            'total_saves': total_saves,
            'total_users': total_users,
            'total_resources': total_resources
        },
        'top_searches': top_searches_data,
        'top_saved_resources': top_saved_data
    }), 200