from flask import Blueprint, request, jsonify
from app import db
from app.models.collection import Collection
from app.models.collection_resource import CollectionResource
from app.models.resource import Resource
from app.models.usage_log import UsageLog
import jwt
import os

collections_bp = Blueprint('collections', __name__)

def get_current_user_id(req):
    auth_header = req.headers.get('Authorization')
    if not auth_header or not auth_header.startswith('Bearer '):
        return None
    token = auth_header.split(' ')[1]
    try:
        data = jwt.decode(token, os.getenv('SECRET_KEY', 'dev-secret-key-change-me'), algorithms=['HS256'])
        return data['student_id']
    except:
        return None

@collections_bp.route('', methods=['GET'])
def get_my_collections():
    student_id = get_current_user_id(request)
    if not student_id:
        return jsonify({'error': 'Unauthorized'}), 401

    collections = Collection.query.filter_by(student_id=student_id).all()
    result = []
    for c in collections:
        c_dict = c.to_dict()
        c_dict['resource_count'] = CollectionResource.query.filter_by(collection_id=c.collection_id).count()
        result.append(c_dict)
    return jsonify(result), 200

@collections_bp.route('', methods=['POST'])
def create_collection():
    student_id = get_current_user_id(request)
    if not student_id:
        return jsonify({'error': 'Unauthorized'}), 401

    try:
        data = request.get_json()
        if not data or not data.get('name'):
            return jsonify({'error': 'Collection name is required'}), 400

        new_collection = Collection(
            student_id=student_id,
            name=data['name'],
            description=data.get('description', '')
        )
        db.session.add(new_collection)
        db.session.commit()

        result = new_collection.to_dict()
        result['resource_count'] = 0
        return jsonify(result), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@collections_bp.route('/<int:collection_id>', methods=['GET'])
def get_collection(collection_id):
    student_id = get_current_user_id(request)
    if not student_id:
        return jsonify({'error': 'Unauthorized'}), 401

    collection = Collection.query.filter_by(collection_id=collection_id, student_id=student_id).first()
    if not collection:
        return jsonify({'error': 'Collection not found'}), 404

    items = CollectionResource.query.filter_by(collection_id=collection_id).all()
    return jsonify({
        'collection': collection.to_dict(),
        'items': [item.to_dict() for item in items]
    }), 200

@collections_bp.route('/<int:collection_id>/add', methods=['POST'])
def add_resource_to_collection(collection_id):
    student_id = get_current_user_id(request)
    if not student_id:
        return jsonify({'error': 'Unauthorized'}), 401

    collection = Collection.query.filter_by(collection_id=collection_id, student_id=student_id).first()
    if not collection:
        return jsonify({'error': 'Collection not found'}), 404

    data = request.get_json()
    resource_id = data.get('resource_id')
    if not resource_id:
        return jsonify({'error': 'Resource ID is required'}), 400

    resource = Resource.query.get(resource_id)
    if not resource:
        return jsonify({'error': 'Resource not found'}), 404

    existing = CollectionResource.query.filter_by(collection_id=collection_id, resource_id=resource_id).first()
    if existing:
        return jsonify({'message': 'Resource already in this collection'}), 200

    new_item = CollectionResource(
        collection_id=collection_id,
        resource_id=resource_id,
        notes=data.get('notes', '')
    )
    db.session.add(new_item)

    # Log the save action
    log = UsageLog(student_id=student_id, resource_id=resource_id, action_type='save')
    db.session.add(log)

    db.session.commit()
    return jsonify({'message': 'Resource saved successfully'}), 201

@collections_bp.route('/<int:collection_id>/remove/<int:resource_id>', methods=['DELETE'])
def remove_resource_from_collection(collection_id, resource_id):
    student_id = get_current_user_id(request)
    if not student_id:
        return jsonify({'error': 'Unauthorized'}), 401

    item = CollectionResource.query.filter_by(collection_id=collection_id, resource_id=resource_id).first()
    if not item:
        return jsonify({'error': 'Resource not found in collection'}), 404

    db.session.delete(item)
    db.session.commit()
    return jsonify({'message': 'Resource removed from collection'}), 200

@collections_bp.route('/<int:collection_id>', methods=['DELETE'])
def delete_collection(collection_id):
    student_id = get_current_user_id(request)
    if not student_id:
        return jsonify({'error': 'Unauthorized'}), 401

    collection = Collection.query.filter_by(collection_id=collection_id, student_id=student_id).first()
    if not collection:
        return jsonify({'error': 'Collection not found'}), 404

    try:
        CollectionResource.query.filter_by(collection_id=collection_id).delete()
        db.session.delete(collection)
        db.session.commit()
        return jsonify({'message': 'Collection deleted successfully'}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500