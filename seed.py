import os
from app import create_app, db
from models import User, Note


def seed_database():
    app = create_app()

    with app.app_context():
        db.create_all()

        if User.query.first():
            print('Database already seeded. Skipping...')
            return

        print('Seeding database...')

        user1 = User(username='john_doe', email='john@example.com')
        user1.set_password('password123')

        user2 = User(username='jane_smith', email='jane@example.com')
        user2.set_password('password123')

        user3 = User(username='bob_wilson', email='bob@example.com')
        user3.set_password('password123')

        db.session.add_all([user1, user2, user3])
        db.session.commit()

        notes_data = [
            {
                'user': user1,
                'title': 'Welcome to Productivity App',
                'content': 'This is your first note. You can create, edit, and delete notes here.',
                'category': 'welcome',
                'is_pinned': True
            },
            {
                'user': user1,
                'title': 'Shopping List',
                'content': 'Milk\nEggs\nBread\nButter\nCheese',
                'category': 'personal',
                'is_pinned': False
            },
            {
                'user': user1,
                'title': 'Project Ideas',
                'content': '1. Build a weather app\n2. Create a recipe manager\n3. Make a habit tracker',
                'category': 'work',
                'is_pinned': True
            },
            {
                'user': user1,
                'title': 'Meeting Notes - Team Standup',
                'content': 'Discussed:\n- Frontend progress\n- Backend API status\n- Testing coverage',
                'category': 'work',
                'is_pinned': False
            },
            {
                'user': user1,
                'title': 'Book Recommendations',
                'content': '- Clean Code by Robert Martin\n- The Pragmatic Programmer\n- Design Patterns',
                'category': 'personal',
                'is_pinned': False
            },
            {
                'user': user2,
                'title': 'Jane\'s First Note',
                'content': 'Hello from Jane! This is my first note in the productivity app.',
                'category': 'welcome',
                'is_pinned': True
            },
            {
                'user': user2,
                'title': 'Grocery List',
                'content': 'Apples\nBananas\nOranges\nGrapes',
                'category': 'personal',
                'is_pinned': False
            },
            {
                'user': user2,
                'title': 'Work Tasks',
                'content': '- Complete API documentation\n- Review pull requests\n- Write unit tests',
                'category': 'work',
                'is_pinned': True
            },
            {
                'user': user3,
                'title': 'Bob\'s Welcome',
                'content': 'Hey there! This is Bob\'s welcome note.',
                'category': 'welcome',
                'is_pinned': True
            },
            {
                'user': user3,
                'title': 'Fitness Goals',
                'content': '- Run 5km three times a week\n- Go to the gym\n- Do yoga daily',
                'category': 'health',
                'is_pinned': False
            }
        ]

        for note_data in notes_data:
            note = Note(
                title=note_data['title'],
                content=note_data['content'],
                category=note_data['category'],
                is_pinned=note_data['is_pinned'],
                user_id=note_data['user'].id
            )
            db.session.add(note)

        db.session.commit()

        print('Database seeded successfully!')
        print(f'Created {User.query.count()} users')
        print(f'Created {Note.query.count()} notes')


if __name__ == '__main__':
    seed_database()