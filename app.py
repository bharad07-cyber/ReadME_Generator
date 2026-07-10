from flask import Flask, render_template, request, make_response

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)


@app.route("/", methods=["GET", "POST"])
def home():

    generated = ""

    if request.method == "POST":

        name = request.form.get("name", "")
        bio = request.form.get("bio", "")
        skills = request.form.get("skills", "")
        projects = request.form.get("projects", "")
        github = request.form.get("github", "")
        linkedin = request.form.get("linkedin", "")

        skill_list = "\n".join(
            [f"- {x.strip()}" for x in skills.split(",") if x.strip()]
        )

        project_list = "\n".join(
            [f"- {x.strip()}" for x in projects.split(",") if x.strip()]
        )

        generated = f"""# Hi 👋 I'm {name}

## {bio}

---

## 🚀 Skills

{skill_list}

---

## 📂 Projects

{project_list}

---

## 🌐 Connect with Me

- GitHub: {github}
- LinkedIn: {linkedin}

⭐ Thanks for visiting my profile!
"""

    return render_template("index.html", generated=generated)


@app.route("/download", methods=["POST"])
def download():

    generated = request.form.get("generated", "")

    response = make_response(generated)

    response.headers["Content-Disposition"] = "attachment; filename=README.md"
    response.headers["Content-Type"] = "text/markdown"

    return response


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
