from website import create_app

app = create_app()

if __name__ == '__main__':  # it will run only we run this file and not import this anywhere
    app.run(debug=True)

