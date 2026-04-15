from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from marshmallow import ValidationError
from models import db, Note, User
from utils.schemas import NoteSchema, NoteUpdateSchema

notes_bp = Blueprint('notes', __name__, url_prefix='/notes')

note_schema = NoteSchema()
note_update_schema = NoteUpdateSchema()


@notes_bp.route('', methods=['GET'])
@jwt_required()
def get_notes():
    user_id = get_jwt_identity()

    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    category = request.args.get('category')
    search = request.args.get('search')

    if per_page > 50:
        per_page = 50

    query = Note.query.filter_by(user_id=user_id)

    if category:
        query = query.filter_by(category=category)

    if search:
        query = query.filter(
            db.or_(
                Note.title.ilike(f'%{search}%'),
                Note.content.ilike(f'%{search}%')
            )
        )

    query = query.order_by(Note.is_pinned.desc(), Note.updated_at.desc())

    pagination = query.paginate(page=page, per_page=per_page, error_out=False)

    return jsonify({
        'notes': [note.to_dict() for note in pagination.items],
        'total': pagination.total,
        'page': pagination.page,
        'per_page': pagination.per_page,
        'pages': pagination.pages,
        'has_next': pagination.has_next,
        'has_prev': pagination.has_prev
    }), 200


@notes_bp.route('/<int:note_id>', methods=['GET'])
@jwt_required()
def get_note(note_id):
    user_id = get_jwt_identity()

    note = Note.query.get(note_id)

    if not note:
        return jsonify({'error': 'Note not found'}), 404

    if note.user_id != user_id:
        return jsonify({'error': 'Access forbidden'}), 403

    return jsonify({'note': note.to_dict()}), 200


@notes_bp.route('', methods=['POST'])
@jwt_required()
def create_note():
    user_id = get_jwt_identity()

    json_data = request.get_json()

    if not json_data:
        return jsonify({'error': 'No input data provided'}), 400

    try:
        data = note_schema.load(json_data)
    except ValidationError as err:
        return jsonify({'error': 'Validation error', 'messages': err.messages}), 400

    note = Note(
        title=data.get('title'),
        content=data.get('content'),
        category=data.get('category', 'general'),
        is_pinned=data.get('is_pinned', False),
        user_id=user_id
    )

    db.session.add(note)
    db.session.commit()

    return jsonify({
        'message': 'Note created successfully',
        'note': note.to_dict()
    }), 201


@notes_bp.route('/<int:note_id>', methods=['PATCH'])
@jwt_required()
def update_note(note_id):
    user_id = get_jwt_identity()

    note = Note.query.get(note_id)

    if not note:
        return jsonify({'error': 'Note not found'}), 404

    if note.user_id != user_id:
        return jsonify({'error': 'Access forbidden'}), 403

    json_data = request.get_json()

    if not json_data:
        return jsonify({'error': 'No input data provided'}), 400

    try:
        data = note_update_schema.load(json_data)
    except ValidationError as err:
        return jsonify({'error': 'Validation error', 'messages': err.messages}), 400

    if 'title' in data:
        note.title = data['title']
    if 'content' in data:
        note.content = data['content']
    if 'category' in data:
        note.category = data['category']
    if 'is_pinned' in data:
        note.is_pinned = data['is_pinned']

    db.session.commit()

    return jsonify({
        'message': 'Note updated successfully',
        'note': note.to_dict()
    }), 200


@notes_bp.route('/<int:note_id>', methods=['DELETE'])
@jwt_required()
def delete_note(note_id):
    user_id = get_jwt_identity()

    note = Note.query.get(note_id)

    if not note:
        return jsonify({'error': 'Note not found'}), 404

    if note.user_id != user_id:
        return jsonify({'error': 'Access forbidden'}), 403

    db.session.delete(note)
    db.session.commit()

    return jsonify({'message': 'Note deleted successfully'}), 200


@notes_bp.route('/stats', methods=['GET'])
@jwt_required()
def get_note_stats():
    user_id = get_jwt_identity()

    total_notes = Note.query.filter_by(user_id=user_id).count()
    pinned_notes = Note.query.filter_by(user_id=user_id, is_pinned=True).count()

    categories = db.session.query(
        Note.category,
        db.func.count(Note.id)
    ).filter_by(user_id=user_id).group_by(Note.category).all()

    category_counts = {cat: count for cat, count in categories}

    return jsonify({
        'total_notes': total_notes,
        'pinned_notes': pinned_notes,
        'category_counts': category_counts
    }), 200