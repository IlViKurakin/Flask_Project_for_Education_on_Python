from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Учебное "хранилище" задач в памяти (перезапуск — данные исчезнут)
tasks = [
    {"id": 1, "title": "Выучить Flask", "done": False},
    {"id": 2, "title": "Написать первый сайт", "done": True},
]


@app.route("/")
def index():
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title", "").strip()
    if title:
        tasks.append({"id": len(tasks) + 1, "title": title, "done": False})
    return redirect(url_for("index"))


@app.route("/toggle/<int:task_id>")
def toggle_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = not task["done"]
            break
    return redirect(url_for("index"))


@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return redirect(url_for("index"))


@app.route("/api/tasks")
def api_tasks():
    return {"tasks": tasks}


if __name__ == "__main__":
    app.run(debug=True)
