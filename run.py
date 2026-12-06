from app import create_app
from app.seed import seed_demo_data

if __name__ == "__main__":
    app = create_app()
    if seed_demo_data(app):
        print("Demo data added: student@demo.com / staff@demo.com, password demo123")
    app.run(debug=True)
