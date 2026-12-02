from flask import Blueprint, request, jsonify
from app import db
from app.models.resource import Resource
from app.models.usage_log import UsageLog

resources_bp = Blueprint('resources', __name__)

@resources_bp.route('', methods=['GET'])
def get_all_resources():
    query = Resource.query
    resource_type = request.args.get('type')
    if resource_type == 'open_access':
        query = query.filter(Resource.is_open_access == True)

    resources = query.all()
    return jsonify({
        'count': len(resources),
        'resources': [r.to_dict() for r in resources]
    }), 200

@resources_bp.route('/search', methods=['GET'])
def search_resources():
    q = request.args.get('q', '').strip()

    if not q:
        return jsonify({'error': 'Search query is required'}), 400

    search_term = f"%{q}%"
    results = Resource.query.filter(
        (Resource.title.ilike(search_term)) |
        (Resource.authors.ilike(search_term)) |
        (Resource.abstract.ilike(search_term))
    ).all()

    # Log the search query for analytics
    log = UsageLog(action_type='search', query_text=q)
    db.session.add(log)
    db.session.commit()

    return jsonify({
        'query': q,
        'count': len(results),
        'resources': [r.to_dict() for r in results]
    }), 200

@resources_bp.route('/<int:resource_id>', methods=['GET'])
def get_resource(resource_id):
    resource = Resource.query.get(resource_id)
    if not resource:
        return jsonify({'error': 'Resource not found'}), 404
    return jsonify(resource.to_dict()), 200